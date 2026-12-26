"""cup3_set.py: Undercup 3. The Dark House. Those who live in it can't stand the light. python3 cup3_set.py -> /tmp/cup3set.jpg"""
from cup_set import *
from cup1 import P_,Gait,sprint,star,puffs,layer,over_,bm,put,iris,DY,spot
WL=830.;FY=1060.;CH0=230.                    # where the wall meets the floor; where they play; the candle, new
SKS['port']=dict(h=1.24,rib=28.,kind=2,sock='#F7A325',hat=cap('#D6413C','#8E2430'),gl='#FFD37A')
TER,TERD,TERL='#B4573C','#8A3D33','#D67A4C';STN,STND,STNL='#7D6BB8','#5B4B98','#A493D6'
BL='#0A0416'
# ------------------------------------------------------------------ the ones who live here
BT=dict(gro=dict(s=1.35,fur='#8C52C4',fd='#63359A',w=1.18,h=.94),lan=dict(s=1.22,fur='#4F7FC6',fd='#345A9C',w=.80,h=1.22),win=dict(s=.62,fur='#C678DC',fd='#9A4FB4',w=1.05,h=.92),fan=dict(s=.62,fur='#7A4FB0',fd='#553484',w=1.,h=1.))
WG,WGD,EAR='#D2467F','#9A2C62','#FF9DB4';AMB='#FFC23A'
REST=((-74.,-104.,pi/2+.10,.20,92.),(74.,-104.,pi/2-.10,-.20,92.));HIDE=((-52.,-202.,-.10,.30,62.),(52.,-200.,pi+.10,-.30,62.))
OPEN=((-120.,-190.,pi+.35,-.62,96.),(120.,-190.,-.35,.62,96.));FLAP=((-112.,-120.,pi-.30,-.55,96.),(112.,-120.,.30,.55,96.))
B0=dict(at=(0.,0.),face=1,wl=REST[0],wr=REST[1],eye=1.,px=0.,py=0.,pr=1.,brow=0.,o=0.,cv=.4,yaw=0.,tilt=0.,rot=0.,sq=1.,fl=None,fr=None,lean=0.,ear=0.,front=1,peek=0.,up=0,s=1.,lid=0.,hap=0.,blow=0.)
def bat(c,n,q,lw=5.,t=0,only=False):
    """wl, wr: (wrist x, y, where the wing points, how far it is open, how long). up: hangs from the ceiling at `at`. only: nothing but the eyes"""
    S=BT[n];q={**B0,**q};s=S['s']*q['s'];c.save();c.translate(*map(float,q['at']));q['rot'] and c.rotate(q['rot']);c.scale(q['face']*s,s)
    if q['up']: c.scale(1,-1);c.translate(0,0)
    lw=lw/s**.6;G=Gp(c,lw);w,h=S['w'],S['h'];fur,fd=S['fur'],S['fd'];X=q['yaw']*17;ln=q['lean'];sh_=-138*h;hy=-190*h;hx=ln*1.5
    def wing(sg,W_4):
        wx,wy,a,sp,L=W_4;P=(sg*38*w+ln*.8,sh_);e,wr,_=ik(P,(wx,wy*h),62.,62.,-sg if wy*h>sh_ else sg,1.6);T=[polar(wr,a+sp*i,L*(1.,1.02,.88)[i]) for i in range(3)];hip=(sg*34*w+ln*.3,-52*h);cov=abs(wx)<58 and wy*h<sh_-20;md=lambda p,r,k:lerpp(lerpp(p,r,.5),wr if k else P,.26)
        if cov: G.group([(blob([lerpp(e,wr,.72)+(0,),e,md(e,hip,0),hip+(0,),(sg*30*w,-96*h),(sg*40*w,-134*h)]),WG)],[(blob([lerpp(e,wr,.3)+(0,),e+(0,),md(e,hip,0),hip+(0,)]),WGD,.55)]);G.group([(tube([P,e,wr],[13,10,8]),fur)],root=[(P[0],P[1],15)]);G.group([(blob([add(wr,(sg*9,-12)),T[0]+(0,),md(T[0],T[1],1),T[1]+(0,),md(T[1],T[2],1),T[2]+(0,),add(wr,(sg*8,14))]),WG)],[(tube([wr,T[1]],[4,2.5]),WGD)]);return
        G.group([(blob([P+(0,),e,wr+(0,),T[0]+(0,),md(T[0],T[1],1),T[1]+(0,),md(T[1],T[2],1),T[2]+(0,),md(T[2],hip,0),hip+(0,)]),WG)],[(tube([wr,T[1]],[4,2.5]),WGD),(blob([lerpp(P,wr,.2)+(0,),md(T[1],T[2],1),T[2]+(0,),md(T[2],hip,0),hip+(0,)]),WGD,.55)]);G.group([(tube([P,e,wr],[13,10,8]),fur)],root=[(P[0],P[1],15)]);G.group([(tube([wr,T[0]],[7,3]),fur),(tube([wr,polar(wr,a-sp*1.6,20)],[6,3]),'#FFF0CE')],lw=lw*.8)
    if not only:
        for sg,F_ in((-1,q['fl']),(1,q['fr'])):
            if F_ is None: F_=(sg*20*w,0.,0.)
            P=(sg*17*w+ln*.2,-42*h);k,e,_=ik(P,add((F_[0],F_[1]),(0,-10)),24*h,24*h,-sg,1.5);G.group([(tube([P,k,e],[9,8,7]),'#2BC4B6')],[(tube([lerpp(k,e,.1),lerpp(k,e,.5)],[10,10],False,(0,0)),'#FFF0CE')]);G.group([(move(blob([(-9,-16,0),(-10,-2),(-6,0,0),(20,0,0),(24,-6),(12,-14),(6,-18,0)]),F_[0],F_[1],F_[2]),'#35304A')])
        if not q['front']: wing(-1,q['wl']);wing(1,q['wr'])
        G.group([(blob([(-46*w+ln*.2,-60*h),(-44*w+ln*.8,-128*h),(ln,-156*h),(44*w+ln*.8,-128*h),(46*w+ln*.2,-60*h),(24*w,-28*h),(-24*w,-28*h)]),fur)],[(blob([(14*w+ln,-170*h,0),(24*w+ln*.6,-90*h),(6*w,-20*h,0),(90,-20*h,0),(90,-170*h,0)]),fd),(blob([(-24*w+ln*.6,-120*h),(ln*.8,-132*h),(20*w+ln*.6,-116*h),(18*w,-60*h),(-20*w,-58*h)]),mixc(fur,'#FFE9F2',.45))])
    c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));c.scale(1/q['sq']**.5,q['sq'])
    if not only:
        for sg in(-1,1):
            ea=q['ear'];ex=sg*34*w-X*.5;G.group([(blob([(ex-sg*22,-24,0),(ex-sg*10+sg*ea*14,-92-10*(1-ea)),(ex+sg*22+sg*ea*34,-124+ea*52,0),(ex+sg*38+sg*ea*16,-66+ea*24),(ex+sg*18,-4,0)]),fur)],[(blob([(ex-sg*9,-28,0),(ex-sg*1+sg*ea*14,-80-8*(1-ea)),(ex+sg*18+sg*ea*28,-104+ea*46,0),(ex+sg*25+sg*ea*12,-62+ea*22),(ex+sg*12,-16,0)]),EAR)])
        G.group([(blob([(-56*w,-4),(-50*w,-36),(-24*w,-54),(-8,-62,0),(0,-50),(10,-62,0),(26*w,-54),(50*w,-36),(56*w,-4),(68*w,12,0),(50*w,24),(54*w,38,0),(28*w,44),(0,48),(-28*w,44),(-54*w,38,0),(-50*w,24),(-68*w,12,0)]),fur)],[(blob([(26*w+X*.4,-80,0),(36*w+X*.4,0),(18*w,60,0),(90,60,0),(90,-80,0)]),fd),(ell(X,16,30*w,24),mixc(fur,'#FFE9F2',.45))])
    for i,sg in enumerate((-1,1)):
        ex,ey=X+sg*25*w,-10.;r=20.*(1 if n!='win' else 1.22);v=q['eye']*(1-q['lid']) if not(only and q.get('shut')) else 0
        if q['peek'] and sg==1: v=q['peek']
        elif q['peek']: v=0.
        if v<.1:
            only or (G.line([(ex-13,ey-(3 if q['hap'] else -3)+3),(ex,ey+(5 if not q['hap'] else -5)+2),(ex+13,ey-(3 if q['hap'] else -3)+3)],5.5,CREAM,(.6,.6)));continue
        E=ell(ex,ey,r,r*v);only and F(c,ell(ex,ey,r*1.5,r*1.5*v),AMB,.16);F(c,E,AMB)
        def in_(): u,z=ex+q['px']*r*.5,ey+q['py']*r*.5;F(c,ell(u,z,r*.30*q['pr'],r*.62*q['pr']),'#2A0E1E');F(c,ell(u+3,z-6,3.4,3.4),'#FFFFFF')
        G.clip(E,in_);only or edge(c,E,lw*.66)
        b=q['brow'];only or b and G.line([(ex-sg*16,ey-r*v-6+b*10),(ex+sg*16,ey-r*v-8-b*4)],7,CREAM,(.6,.6))
    if not only:
        G.group([(blob([(X-10,14),(X-9,3),(X,-9,0),(X+9,3),(X+10,14),(X,19)]),EAR)],[(ell(X-4,11,2.4,3.4),'#7A2348'),(ell(X+4,11,2.4,3.4),'#7A2348')],lw=lw*.7)
        o,cv=q['o'],q['cv'];mx,my=X*1.1,29.;mw=20.*w
        if q['blow']: G.group([(ell(mx+8,my,8,9),'#5B1830')],lw=lw*.7)
        elif o>.05: mp=blob([(mx-mw,my-cv*6),(mx,my-2),(mx+mw,my-cv*6),(mx+mw*.6,my+20*o),(mx-mw*.6,my+20*o)]);G.group([(mp,'#5B1830')],[(ell(mx,my+20*o+4,mw*.6,9),'#F0707A')],lw=lw*.7);[G.group([(poly([(mx+sg*mw*.62-4.5,my-2),(mx+sg*mw*.62+4.5,my-2),(mx+sg*mw*.62,my+11)]),'#FFFDF6')],lw=lw*.4) for sg in(-1,1)]
        else: G.line([(mx-mw,my-cv*6),(mx,my+cv*4),(mx+mw,my-cv*6)],5,CREAM,(.5,.5));[G.group([(poly([(mx+sg*mw*.55-4.5,my),(mx+sg*mw*.55+4.5,my),(mx+sg*mw*.55,my+12)]),'#FFFDF6')],lw=lw*.4) for sg in(-1,1)]
    c.restore()
    if not only and q['front']: wing(-1,q['wl']);wing(1,q['wr'])
    c.restore()
# ------------------------------------------------------------------ eyes, and nothing round them
def keyes(c,who,q):
    s=SP[who];R0=rest(who);q={**K0,**q};hx,hy=q['head'] if q['head'] is not None else R0['head'];c.save();c.translate(*map(float,q['at']));sp=q.get('spin');sp and (c.translate(0,-130),c.rotate(sp),c.translate(0,130));c.scale(q['face']*q['s'],q['s']);c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));sq=q['sq'];c.scale(1/sq**.5,sq);yw,nd=q['yaw'],q['nod'];X=yw*24;Y=nd*13;hk=dict(tona=1.,goyo=1.06,mirna=.72)[who];c.scale(hk,hk);fx=X*1.1;ew,eh,gap=dict(tona=(19.,23.,20.),goyo=(17.,20.,19.),mirna=(21.,22.,23.))[who]
    for i,sg in enumerate((-1,1)):
        ex=fx+sg*gap*(1-.12*abs(yw));ey=-3+Y;a,b=ew*(1-.14*max(0,sg*yw))*q['eye'],eh*q['eye'];E=ell(ex,ey,a,b);L=q['lid'][i];g=q['ang']*sg
        if L>=.96: continue
        c.save();c.clipPath(E,True);F(c,E,'#FFFDF6');r=7.4*q['pr'];u,v=ex+q['px']*(a-r*.8),ey+q['py']*(b-r*.8);F(c,ell(u,v,r,r*1.15),'#20131F')
        if L>.02 or g: yy=ey-b+max(L,0)*2*b;F(c,poly([(ex-40,ey-70),(ex+40,ey-70),(ex+40,yy-g*17),(ex-40,yy+g*17)]),BL)
        c.restore()
    c.restore()
def deyes(c,q):
    q={**D0,**q};c.save();c.translate(*map(float,q['at']));q.get('rot') and (c.translate(0,-60),c.rotate(q['rot']),c.translate(0,60));c.scale(q['face']*q['s'],q['s']);si=q['sit'];shx,shy=lerp(38.,30.,si),lerp(-66.,-80.,si);c.translate(shx+26+q['head'][0],shy-40+q['head'][1]);c.rotate(math.degrees(q['tilt']))
    for i,ex in enumerate((2,23)):
        a,b=(11,13) if i==0 else (9.5,12);E=ell(ex,-20,a,b)
        if q['lid']>=.95 or q['happy']: continue
        c.save();c.clipPath(E,True);F(c,E,'#FFFDF6');F(c,ell(ex+q['px']*5,-20+q['py']*6,5*q['pr'],5.8*q['pr']),'#20131F');q['lid']>.02 and F(c,rrect(ex-20,-60,40,40-b+q['lid']*2*b,0),BL);c.restore()
    c.restore()
# ------------------------------------------------------------------ the candle
def flame(c,x,y,t,s=1.,lean=0.):
    for r,cl,a in((92,'#FFB84D',.10),(56,'#FFC96A',.16)): F(c,ell(x,y-20*s,r*s,r*s*1.1),cl,a)
    k=1+.07*sin(t*1.9)+.05*sin(t*3.1);w=3*sin(t*1.3)+lean*26
    for f,cl in((1.,'#FF8A1F'),(.68,'#FFC23A'),(.36,'#FFF6D8')): F(c,blob([(x-13*s*f,y-10*s),(x+w*.5-4*f*s,y-34*s*f*k),(x+w*s,y-(10+58*f)*s*k,0),(x+w*.5+9*s*f,y-32*s*f*k),(x+13*s*f,y-10*s),(x,y+3*s)]),cl)
def candle(c,x,y,h,a=0.,lit=1,t=0,w=15.,s=1.,ember=0,lw=4.4,lean=0.,fl=True):
    """stands at x, y. gives back where the flame is"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Pic(c,lw,(0,0),SKI);k=min(1.,h/60.);G.group([(rrect(-w,-h,2*w,h,w*.35),'#FFF0CE')]+[(tube([(sx*w*.7,-h+2),(sx*w*.86,-h+l*k)],[w*.34,w*.44]),'#FFF0CE') for sx,l in((-1,58),(1,34))]+[(ell(0,-h,w*1.02,w*.36),'#FFF0CE')],[(rrect(w*.30,-h-6,w,h+10,0),'#E8C68A'),(ell(0,-h,w*.66,w*.20),'#FFD890')]);line_(c,[(0,-h),(2,-h-12)],3.4,'#3A2230')
    if ember: F(c,ell(2,-h-12,4,4),'#FF5A2A');F(c,ell(2,-h-12,11,11),'#FF5A2A',.25)
    if lit and fl: flame(c,2,-h-12,t,1.,lean)
    c.restore();return add((x,y),rot((2*s,(-h-34)*s),a))
def straw(c,x,y,L,phi,w=5.,lit=0,t=0,d=1):
    """what is left of it, the same length. phi: how far it has gone over, pi is all the way"""
    n=22;P=[(x,y)];a=-pi/2
    for i in range(n): aa=-pi/2+d*phi*((i+.5)/n);P.append(polar(P[-1],aa,L/n))
    G=Pic(c,4.4,(0,0),SKI);G.group([(tube(P,[w+1.2*sin(i*1.7) for i in range(n+1)]),'#FFF0CE')],[(tube([add(p,(w*.5,w*.3)) for p in P],[w*.32]*(n+1)),'#E8C68A')]);e=P[-1];b=polar(e,-pi/2+d*phi,10);line_(c,[e,b],3.4,'#3A2230');return b
# ------------------------------------------------------------------ the hall
GLL,GLR=420.,3180.;RY=FY-352.             # the two rings
def ringg(c,x,part,sg=1,lw=6.):
    """a ring of stone on a post. part: back, front"""
    G=Gp(c,lw);cl,cd=(TERL,TERD) if sg<0 else (STNL,STND);w=62.
    if part=='back': G.group([(blob([(x-34,FY-12,0),(x-26,RY+120,0),(x+26,RY+120,0),(x+34,FY-12,0)]),cl)],[(rrect(x+6,RY+100,60,400,0),cd)]);G.group([(rrect(x-60,FY-26,120,34,6),cl)],[(rrect(x+10,FY-30,80,50,0),cd)]);[G.line([(x-22,FY-70-j*46),(x+22,FY-70-j*46)],4,cd) for j in range(3)]
    o,i=ell(x,RY,w*1.55,128),ell(x,RY,w*.95,84);p=skia.Op(o,i,skia.PathOp.kDifference_PathOp);sd_=skia.Op(move(ell(x,RY,w*1.55,128),44,18),p,skia.PathOp.kIntersect_PathOp)
    c.save();c.clipRect(skia.Rect.MakeLTRB(x-300,RY-300,x,RY+300) if part=='back' else skia.Rect.MakeLTRB(x,RY-300,x+300,RY+300));F(c,p,tone(cl));F(c,sd_,tone(cd));[F(c,ell(x+cos(a)*w*1.25,RY+sin(a)*106,8,10),AMB if j%2 else '#2BC4B6') for j,a in enumerate(np.arange(0,6.2,.5236))];edge(c,o,lw+1);edge(c,i,lw);c.restore()
def pillar(c,x,w=84.):
    F(c,rrect(x-w,-420,2*w,WL+420+60,0),TERD);F(c,rrect(x-w,-420,w*1.2,WL+480,0),TER)
    for j in range(7):
        y=-330+j*170;F(c,rrect(x-w,y,2*w,16,0),'#2BC4B6' if j%2 else AMB);R=random.Random(int(x)+j);k=R.randrange(3)
        if k==0: [F(c,poly([(x-w+i*42,y+130),(x-w+21+i*42,y+50),(x-w+42+i*42,y+130)]),'#F2B08A',.8) for i in range(4)]
        elif k==1: F(c,ell(x,y+92,46,46),'#F2B08A',.9);F(c,ell(x,y+92,26,26),TERD);F(c,ell(x,y+92,10,10),AMB)
        else: [line_(c,[(x-54,y+52+i*24),(x-14,y+66+i*24),(x+18,y+52+i*24),(x+56,y+66+i*24)],9,'#F2B08A',.8) for i in range(3)]
    edge(c,rrect(x-w,-500,2*w,WL+560,0),7);F(c,rrect(x-w-34,-240,2*w+68,60,6),TER);edge(c,rrect(x-w-34,-240,2*w+68,60,6),7)
PIL=(1000.,1800.,2600.)
def hall(c):
    W_(0.);F(c,rrect(-1000,-900,5800,WL+900,0),TER);R=random.Random(3)
    for j in range(13):
        y=-420+j*98;[(F(c,rrect(x+3,y+3,w-6,92,8),mixc(TER,(TERD,TERL)[R.randrange(2)],R.uniform(.05,.42))) ) for i in range(24) for x,w in[(-1000+i*250+(125 if j%2 else 0),250)]]
    # the frieze: somebody's night, in clay
    F(c,rrect(-1000,300,5800,250,0),TERD);[F(c,rrect(-1000,y,5800,14,0),AMB) for y in(300,536)]
    for i in range(20):
        x=-1000+133.3+i*266.67;k=i%3
        if k==0: [F(c,blob([(x,350,0),(x+sg*50,380),(x+sg*120,346,0),(x+sg*108,430),(x+sg*78,420,0),(x+sg*56,470),(x+sg*34,440,0),(x,500,0)]),'#F2B08A') for sg in(-1,1)];F(c,ell(x,400,34,38),'#F2B08A');[F(c,poly([(x+sg*30,392),(x+sg*36,336),(x+sg*6,372)]),'#F2B08A') for sg in(-1,1)];[F(c,ell(x+sg*13,400,8,10),TERD) for sg in(-1,1)]
        elif k==1: F(c,ell(x,424,74,74),'#F2B08A');F(c,ell(x+30,412,66,66),TERD);[F(c,ell(x+a,424+b,7,7),AMB) for a,b in((44,-40),(66,10),(30,30))]
        else: [F(c,poly([(x-90+j*36,500-j*30),(x-54+j*36,500-j*30),(x-54+j*36,512),(x-90+j*36,512)]),'#F2B08A') for j in range(5)]
    [pillar(c,x) for x in PIL+(200.,3400.)]
    F(c,rrect(-1000,WL,5800,1500,0),'#6E3A5E');line_(c,[(-1000,WL),(4800,WL)],7,CREAM)
    for i in range(-14,30): F(c,poly([(1800+i*180,WL+4),(1800+(i+1)*180,WL+4),(1800+(i+1)*420,2000),(1800+i*420,2000)]),'#5C2E54') if i%2 else None
    for y in(WL+96,WL+250,WL+480): line_(c,[(-1000,y),(4800,y)],4,'#4A2448')
    for x in PIL+(200.,3400.): F(c,rrect(x-110,WL+6,220,66,6),TER);F(c,rrect(x+10,WL+6,100,66,6),TERD);edge(c,rrect(x-110,WL+6,220,66,6),7)
    line_(c,[(-1000,FY+30),(4800,FY+30)],7,CHK,.8);c.drawPath(ell(1800,FY+30,330,70),skia.Paint(AntiAlias=True,Color=col(CHK,.8),Style=skia.Paint.kStroke_Style,StrokeWidth=7))
    # beams under the roof, somewhere to hang
    F(c,rrect(-1000,-900,5800,520,0),'#3A1C40');[ (F(c,rrect(-1000,y,5800,34,0),'#8A5240'),line_(c,[(-1000,y),(4800,y)],5,CREAM),line_(c,[(-1000,y+34),(4800,y+34)],5,CREAM)) for y in(-400,)]
def hangers(c,t,hide,x0=-200.,x1=3800.,only=False,vis=None):
    """the public. hide 0..1"""
    R=random.Random(12);n=int((x1-x0)/118.)
    for i in range(n):
        x=x0+(i+.5)*118+R.uniform(-14,14);ph=R.random()*6;s=R.uniform(.86,1.12);v=1. if vis is None else vis(i,x);up=R.randrange(2)
        if v<=0: continue
        q=dict(at=(x,-366.+up*0),up=1,s=s,wl=HIDE[0] if hide else REST[0],wr=HIDE[1] if hide else REST[1],eye=(0. if hide else 1.)*v,px=.7*sin(t*.05+ph),py=-.5,cv=-.5 if hide else .5,rot=3*sin(t*.09+ph))
        if (t+int(ph*20))%70<3: q['eye']=.02
        bat(c,'fan',q,4.6,t,only)
def scale_(c,x,y,nl,nr,tip,lw=5.):
    """left: hers. right: theirs. tip -1..1, down on the right is plus"""
    G=Gp(c,lw);G.group([(rrect(x-90,y-22,180,26,6),STNL)],[(rrect(x+10,y-24,100,40,0),STND)]);G.group([(tube([(x,y-20),(x,y-300)],[13,9]),STNL)]);a=tip*.26;R=170.
    G.group([(tube([(x-R*cos(a),y-300-R*sin(a)),(x+R*cos(a),y-300+R*sin(a))],[8,8]),AMB)]);G.group([(ell(x,y-300,20,20),AMB)])
    for sg,n_,cl in((-1,nl,ORA),(1,nr,'#D2467F')):
        px,py=x+sg*R*cos(a),y-300+sg*R*sin(a);[line_(c,[(px,py),(px+d,py+120)],3.4) for d in(-58,58)];R_=random.Random(5);[G.group([(ell(px-34+(j%3)*34+(17 if j>2 else 0),py+110-(j//3)*22,17,13,.2),cl)],lw=3.6) for j in range(n_)];G.group([(blob([(px-68,py+116,0),(px-50,py+142),(px,py+152),(px+50,py+142),(px+68,py+116,0)]),STNL)])
# ------------------------------------------------------------------ outside
def outside(c):
    """the door. the post is at x=0"""
    W_(0.);F(c,rrect(-2600,-1800,6000,4000,0),'#1A0B38');F(c,ell(200,200,1700,1000),'#2A1258');Q=random.Random(8);x=-2500.
    while x<3200: w=Q.choice((110,150,200));h=Q.uniform(140,520);F(c,rrect(x,-1700,w,900+h,0),'#12062A');F(c,poly([(x,-800+h),(x+w,-800+h),(x+w/2,-740+h)]),'#12062A');[F(c,rrect(x+16+j*34,-830+h-i*52,14,20,1),ORA,.55) for i in range(5) for j in range(int(w//40)) if Q.random()<.35];x+=w+Q.uniform(10,60)
    # a house with its eyes shut
    for i,(a,b,y) in enumerate(((-900,1260,FY-60),(-760,1120,-130),(-600,960,-420),(-430,790,-640))):
        y1=[FY,-90,-380,-600][i];top=[-130,-420,-640,-800][i];F(c,rrect(a,top,b-a,y1-top,0),(STN,STND,STN,STND)[i]);[F(c,rrect(a+8+j*120,top+30+r_*88,112,80,8),mixc((STN,STND,STN,STND)[i],STND if (j*7+r_*3)%5<2 else STNL,.35)) for j in range(int((b-a)//120)) for r_ in range(int((y1-top)//88))];F(c,rrect(a-26,top-26,b-a+52,52,8),STNL);edge(c,rrect(a-26,top-26,b-a+52,52,8),7);line_(c,[(a,top+26),(a,y1)],7);line_(c,[(b,top+26),(b,y1)],7)
    for sg in(-1,1): ex=180+sg*230;line_(c,[(ex-120,-250),(ex-60,-216),(ex,-206),(ex+60,-216),(ex+120,-250)],16);[line_(c,[(ex+d,-214+abs(d)*.14),(ex+d*1.3,-176+abs(d)*.08)],9) for d in(-80,-30,30,80)]
    F(c,blob([(120,-200),(180,-250),(240,-200),(270,-150),(180,-120),(90,-150)]),STNL);edge(c,blob([(120,-200),(180,-250),(240,-200),(270,-150),(180,-120),(90,-150)]),7)
    F(c,rrect(-2600,FY-34,6000,1500,0),PI0);line_(c,[(-2600,FY-34),(3400,FY-34)],7);[F(c,poly([(180+i*170,FY-30),(180+(i+1)*170,FY-30),(180+(i+1)*360,2200),(180+i*360,2200)]),PI1) for i in range(-13,14,2)]
    for sx in(-560.,900.): line_(c,[(sx,FY-20),(sx,FY-420)],12);F(c,ell(sx,FY-460,120,130),ORA,.14);F(c,ell(sx,FY-460,44,54),ORAL);edge(c,ell(sx,FY-460,44,54),6);F(c,ell(sx,FY-456,22,32),'#FFF0CE')
def doorway(c,op,notch=0.,slab=True):
    """op: 1 open. the notch in the post"""
    F(c,rrect(60,FY-520,300,520,0),'#07020F')
    if slab: c.save();c.clipRect(skia.Rect.MakeLTRB(60,FY-520,360,FY));x=60+300*op;F(c,rrect(x,FY-520,300,520,0),TER);[F(c,rrect(x+20+i*90,FY-500+j*126,80,116,8),TERL if (i+j)%2 else TERD) for i in range(3) for j in range(4)];[line_(c,[(x+150+sg*60-34,FY-300),(x+150+sg*60,FY-286),(x+150+sg*60+34,FY-300)],9) for sg in(-1,1)];line_(c,[(x+2,FY-520),(x+2,FY)],8);c.restore()
    edge(c,rrect(60,FY-520,300,520,0),7)
    for px in(-60,360): F(c,rrect(px,FY-540,120,540,4),STNL);F(c,rrect(px+76,FY-540,44,540,4),STN);[ (F(c,rrect(px+18,FY-520+j*96,60,70,10),STND),F(c,ell(px+48,FY-486+j*96,(12,18,9)[j%3],12),STNL)) for j in range(5) if not(px<0 and j in(2,3))];edge(c,rrect(px,FY-540,120,540,4),7)
    F(c,rrect(-110,FY-620,640,90,6),STNL);F(c,rrect(-110,FY-560,640,30,6),STN);edge(c,rrect(-110,FY-620,640,90,6),7);[F(c,ell(-60+i*90,FY-582,16,16),AMB if i%2 else '#D2467F') for i in range(7)]
    if notch: u=notch;line_(c,[(-34,FY-CH0),(-34+88*u,FY-CH0)],15,SKI);line_(c,[(-34,FY-CH0+7),(-34+88*u,FY-CH0+7)],4)
# ------------------------------------------------------------------ light and the lack of it
YY,XX=np.mgrid[0:270,0:480].astype(np.float32)
def lightmap(lx,ly,r,g=1.):
    """steps, as if somebody had painted it"""
    d=np.sqrt((XX*4-lx)**2+((YY*4-ly)*1.12)**2)/max(r,1.);f=np.zeros_like(d)
    for rr,a in((.46,.34),(.78,.30),(1.12,.24),(1.5,.12)): f+=a*np.clip((rr-d)/.05+.5,0,1)
    f*=g;m=np.dstack([.17+f*.62,.07+f*.90,.12+f*1.0]);return cv2.resize(np.clip(m,0,1.04),(1920,1080),interpolation=cv2.INTER_LINEAR)
def shine(wall,ch,lx,ly,r,g=1.,grow=1.42,fl=None):
    """wall: a picture; ch: the figures with their alpha. their shadows are bigger than they are"""
    al=cv2.resize(ch[...,3],(480,270),interpolation=cv2.INTER_AREA);X,Y=lx/4.,ly/4.;M=np.float32([[grow,0,X*(1-grow)],[0,grow,Y*(1-grow)]]);s=cv2.warpAffine(al,M,(480,270));s=cv2.GaussianBlur(s,(0,0),1.3);s=cv2.resize(s,(1920,1080),interpolation=cv2.INTER_LINEAR)
    if fl is not None: s[int(clamp(fl,0,1080)):]=0
    k=cv2.convertScaleAbs(s,alpha=-.62,beta=255) if 0 else 255-cv2.convertScaleAbs(s,alpha=.60);o=cv2.multiply(wall,cv2.merge([k]*3),scale=1/255.);o=over_(o,ch);return cv2.multiply(o.astype(np.float32),lightmap(lx,ly,r,g),dtype=cv2.CV_8U)
def lines(im):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);b=cv2.GaussianBlur(g,(0,0),4.);return cv2.convertScaleAbs(cv2.absdiff(g,b),alpha=5.2,beta=-50*0)
def echo(im,R,t,base=(22,4,10)):
    """R: (t0, x, y, colour, how far, how long) on the screen. a noise goes out and touches everything once"""
    out=np.empty((1080,1920,3),np.uint8);out[:]=base;L=[r for r in R if r[0]<=t<r[0]+r[5]]
    if not L: return out
    e=lines(im)
    for t0,x,y,cl,rr,n in L:
        u=(t-t0+1)/float(n+1);r=rr*(1-(1-u)**2.2);d=np.sqrt((XX*4-x)**2+(YY*4-y)**2);m=np.exp(-((d-r)/(60+90*u))**2)*(1-u)**.55+np.where(d<r,.42*(1-u)**1.2,0)*np.clip(1.2-d/rr,0,1);m=cv2.resize((np.clip(m,0,1)*255).astype(np.uint8),(1920,1080),interpolation=cv2.INTER_LINEAR);v=cv2.multiply(e,m,scale=1/255.);h=cl.lstrip('#');k=[int(h[i:i+2],16)/255. for i in(4,2,0)];out=cv2.add(out,cv2.merge([cv2.convertScaleAbs(v,alpha=q) for q in k]))
    return out
def rings_(c,R,t):
    for t0,x,y,cl,rr,n in R:
        if t0<=t<t0+n:
            u=(t-t0+1)/float(n+1);r=rr*(1-(1-u)**2.2);c.drawPath(ell(x,y,r,r),skia.Paint(AntiAlias=True,Color=col(cl,.95*(1-u)**1.1),Style=skia.Paint.kStroke_Style,StrokeWidth=12*(1-u)+1.5))
            if u<.5: c.drawPath(ell(x,y,r*.6,r*.6),skia.Paint(AntiAlias=True,Color=col(cl,.6*(1-u*2)),Style=skia.Paint.kStroke_Style,StrokeWidth=6*(1-u)))
if __name__=='__main__':
    from cup2 import N_,eyes
    R=[]
    def mat(k,cx,cy): m=skia.Matrix();m.setAll(k,0,960-cx*k,0,k,540-cy*k,0,0,1);return m
    W_(0.);B=bm('hall',.75,-1000,-900,5800,2500,hall)
    def ppl(c):
        hangers(c,0,1);ringg(c,2150,'back');ball(c,1720,FY-34);ringg(c,2150,'front')
        kid(c,'tona',P_('tona',at=(1500,FY),yaw=.6,m=ME(12,.3,-.5),hr=(56.,-150.),kr='faust',ar=-pi/2,br=-1,brow=1.2,**eyes(-.3,.9,-.1,.6)));bat(c,'gro',dict(at=(1700,FY),face=-1,wl=HIDE[0],wr=HIDE[1],cv=-.8));bat(c,'lan',dict(at=(1960,FY),wl=OPEN[0],wr=OPEN[1],o=.8));bat(c,'win',dict(at=(1830,FY)));kid(c,'goyo',P_('goyo',at=(1150,FY),**eyes(.3,.8)));dog(c,dict(at=(1310,FY+10)))
    k,cx,cy=.86,1640.,640.;m=mat(k,cx,cy);w=put(B,.75,-1000,-900,k,cx,cy,(0,0));ch=layer(ppl,m);fx,fy=(1562-cx)*k+960,(FY-390-cy)*k+540
    o=shine(w,ch,fx,fy,900,1.,1.42,(WL-cy)*k+540);o=over_(o,layer(lambda c:candle(c,1560,FY-150,200),m));R.append(o)
    full=over_(w,ch);RR=[(0,900,700,ORAL,1500,20),(4,1400,500,'#7CF0E0',900,16)];o=echo(full,RR,8);o=over_(o,layer(lambda c:rings_(c,RR,8),skia.Matrix()));o=over_(o,layer(lambda c:(keyes(c,'tona',P_('tona',at=(1500,FY),yaw=.6,**eyes(-.3,.9,-.1,.6))),bat(c,'gro',dict(at=(1700,FY),face=-1),5,0,True),hangers(c,0,0,only=True),deyes(c,dict(at=(1310,FY+10)))),m));R.append(o)
    def out(f,k,cx,cy): S=skia.Surface(1920,1080);c=S.getCanvas();c.concat(mat(k,cx,cy));f(c);R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    def d(c): outside(c);doorway(c,.0,1.);skel(c,'port',dict(at=(-190,FY),yaw=.4,hr=(150.,-240.),kr='zeig',ar=0.,br=-1));candle(c,-20,FY,CH0);kid(c,'tona',P_('tona',at=(520,FY+30),face=-1));kid(c,'goyo',P_('goyo',at=(700,FY+30),face=-1));dog(c,dict(at=(860,FY+40),face=-1,sit=1.))
    out(d,.50,180,250);out(d,1.5,0,FY-220);out(lambda c:(hall(c),scale_(c,1400,FY,1,3,.8),ringg(c,2100,'back',-1),ringg(c,2100,'front',-1)),.7,1700,560);out(lambda c:(outside(c),doorway(c,1.,1.),[straw(c,-300+i*220,FY+20,CH0,p) for i,p in enumerate((0.,.6,1.6,2.5,pi))],bat(c,'win',dict(at=(900,FY),wl=HIDE[0],wr=OPEN[1],peek=.6,o=.7)),bat(c,'gro',dict(at=(1100,FY),wl=FLAP[0],wr=FLAP[1])),[candle(c,-420-i*80,FY+20,h) for i,h in enumerate((24,50,84,140,180))]),1.0,300,FY-240)
    cv2.imwrite('/tmp/cup3set.jpg',np.vstack([np.hstack([cv2.resize(q,(1150,647),interpolation=cv2.INTER_AREA) for q in R[i:i+2]]) for i in range(0,6,2)]),[1,92])
