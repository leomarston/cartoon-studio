"""st2_set.py: Stickup 2. A square with a tree, what is under it, a train that would rather be a mole, and those who get on. python3 st2_set.py -> /tmp/st2set.jpg"""
from st_set import *
GND=800.
EA0,EA1,EA2,EA3='#8A5A3C','#6E4430','#543428','#3C2622';GRS,GRD='#7CC26A','#4F9A5A'
MOB,MOBD,MOBL='#6E5A6A','#4C3C4C','#8E7888';PNK,PNKD,PNKL='#F59AA6','#CC6478','#FFC8CC'
# ------------------------------------------------------------------ people one can marry, and others
FO=dict(gelin=dict(h=300.,w=26.,sk='#F2B88C',skd='#CC8A62'),damat=dict(h=330.,w=30.,sk='#D9A072',skd='#B27850'),foto=dict(h=280.,w=36.,sk='#E9AE7E',skd='#C27F58'),diva=dict(h=310.,w=66.,sk='#F2B88C',skd='#CC8A62'),bad=dict(h=250.,w=48.,sk='#EDB08A',skd='#C98A62'),biz=dict(h=300.,w=32.,sk='#8A5A40',skd='#6A4030'))
Q0=dict(at=(0.,0.),face=1,s=1.,yaw=.3,lid=0.,px=0.,py=0.,pr=1.,brow=0.,ang=0.,m=mo(10.,0,.4),hl=None,hr=None,kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,step=None,bob=0.,tilt=0.,rot=0.,p=(0.,0.),c=(0.,0.),h=(0.,0.),lb=0,rb=0,veil=0.,fl=None,fr=None,hap=0,legs=1,cheek=.6)
def folk(c,w,q,lw=5.,t=0,hand=None):
    q={**Q0,**q};S=FO[w];H_=S['h'];W_=S['w'];sk,skd=S['sk'],S['skd'];G=Pic(c,lw,(1.2,1.7));c.save();c.translate(*map(float,q['at']));q['rot'] and (c.translate(0,-H_*.6),c.rotate(q['rot']),c.translate(0,H_*.6));c.scale(q['face']*q['s'],q['s']);b=q['bob'];ph=q['step']
    hip=(q['p'][0],-H_*.44+q['p'][1]+b);ch=(q['c'][0],-H_*.74+q['c'][1]+b);hd=(q['h'][0]+q['yaw']*4,-H_*.80-46+q['h'][1]+b);ax=atan2(ch[1]-hip[1],ch[0]-hip[0])+pi/2;C=lambda x,y,z=None:add(ch,rot((x,y),ax))+(() if z is None else (0,));V=lambda x,y,z=None:add(hip,rot((x,y),ax*.4))+(() if z is None else (0,));X=q['yaw']*13;out={}
    COL=dict(gelin=('#FFFFFF','#CFD6EA'),damat=('#2E3A66','#1E2748'),foto=('#E0A23C','#B0762A'),diva=('#8A2F6E','#5E1C4C'),bad=(sk,skd),biz=('#5A6A8A','#3E4C68'))[w];TR=dict(damat=('#2E3A66','#1E2748'),foto=('#4A5A48','#344032'),biz=('#3E4C68','#2A3650')).get(w,(sk,skd))
    if q['legs']:
        for i,s in enumerate((-1,1)):
            f=(q['fl'] if s<0 else q['fr']) or (s*W_*.5+(0 if ph is None else 40*sin(ph+i*pi)),0. if ph is None else -20*max(0,cos(ph+i*pi)),0.);P=V(s*W_*.42,0);k,e,_=ik(P,add((f[0],f[1]),(-2,-12)),H_*.22,H_*.22,-1,1.3);G.group([(tube([P,k,e],[13,11,9] if w not in('bad','diva') else [15,12,9]),TR[0])],[(tube([add(P,(6,0)),add(k,(6,0)),add(e,(5,0))],[6,6,5]),TR[1])]);G.group([(move(B([(-13,-15,0),(-14,-3),(-10,0,0),(26,0,0),(28,-7),(11,-17,0)]),f[0],f[1],f[2]),dict(gelin='#FFFFFF',bad=sk,diva='#FFD23F').get(w,'#2A2A38'))])
    SH={s:C(s*W_*.86,4) for s in(-1,1)};L=(H_*.20,H_*.19)
    def arm(s):
        g=(q['hl'] if s<0 else q['hr']) or (s*(W_+16),-H_*.40+b);kd,a,bd=(q['kl'],q['al'],q['bl']) if s<0 else (q['kr'],q['ar'],q['br']);e,w_,_=ik(SH[s],g,*L,bd,1.35);aa=atan2(w_[1]-e[1],w_[0]-e[0]) if a is None else a;out[s]=(w_,aa);sl=w not in('bad','gelin','diva');th=(12,11,10) if w!='diva' else (17,15,12);G.group([(p,sk if w!='gelin' else sk) for p in handp(w_,aa,kd,.84,-1 if s>0 else 1)]+[(tube([SH[s],e,w_],[th[0]-2,th[1]-2,8]),sk)],[(tube([add(SH[s],(3,6)),add(e,(3,5)),add(w_,(2,4))],[5,5,4]),skd)],root=[(SH[s][0],SH[s][1],11)])
        if sl: G.group([(tube([SH[s],e,lerpp(e,w_,.88)],list(th)),COL[0])],[(tube([add(SH[s],(4,8)),add(e,(4,6)),add(lerpp(e,w_,.88),(4,5))],[6,6,5]),COL[1])],root=[(SH[s][0],SH[s][1],11)])
        elif w=='gelin': G.group([(ell(*SH[s],16,14),COL[0])],[(ell(SH[s][0]+7,SH[s][1]+6,13,11),COL[1])]);G.group([(tube([lerpp(e,w_,.1),lerpp(e,w_,.88)],[10,9.5],False),'#FFFFFF')])
        elif w=='diva': G.group([(tube([lerpp(e,w_,.45),lerpp(e,w_,.72)],[14,13],False),'#FFD23F')])
    q['lb'] and arm(-1);q['rb'] and arm(1)
    if w=='gelin': sw=q['veil'];G.group([(B([V(-W_*.8,-12,0),(-78+sw*10,-26,0),(-40,-12),(0,-20),(44,-10),(84+sw*10,-26,0),V(W_*.8,-12,0)]),COL[0])],[(B([V(6,-20,0),(34,-14,0),(120,-14,0),(120,-160,0),V(60,-20,0)]),COL[1])]+[(tube([V(-14,4),(-34,-30)],[2,2]),COL[1]),(tube([V(0,4),(2,-28)],[2,2]),COL[1])])
    if w=='diva': G.group([(B([V(-W_*.9,-20,0),(-W_*1.5,-10,0),(0,-2),(W_*1.5,-10,0),V(W_*.9,-20,0)]),COL[0])],[(B([V(16,-30,0),(50,0,0),(150,0,0),(150,-170,0),V(90,-30,0)]),COL[1]),(tube([(-W_*1.5,-20),(0,-12),(W_*1.5,-20)],[7,7,7]),'#FFD23F')])
    if w=='bad': G.group([(B([V(-W_*1.0,-20,0),(-W_*1.15,-H_*.16,0),(W_*1.15,-H_*.16,0),V(W_*1.0,-20,0)]),'#FFFFFF')],[(B([V(16,-30,0),(26,0,0),(100,0,0),V(90,-30,0)]),'#CFD6EA'),(tube([(-W_*1.2,-H_*.16-12),(W_*1.2,-H_*.16-12)],[4,4],False),'#3E9FD0')])
    k=1.2 if w in('diva','bad') else 1.
    G.group([(B([C(-W_*.7,-16),C(-W_*1.0*k,14),V(-W_*.9*k,-6),V(-W_*.8*k,6,0),V(W_*.8*k,6,0),V(W_*.9*k,-6),C(W_*1.0*k,14),C(W_*.7,-16),C(0,-24)]),COL[0])],[(B([C(W_*.2+X*.4,-40,0),V(W_*.35+X*.3,10,0),V(W_*3,10,0),C(W_*3,-40,0)]),COL[1])]+([(B([C(-12+X*.5,-26,0),C(12+X*.5,-26,0),C(X*.5,26,0)]),'#FFFFFF'),(ell(*C(X*.5,44),3.5,3.5),'#FFD23F')] if w in('damat','biz') else [(B([C(-20+X*.5,-24,0),C(20+X*.5,-24,0),C(X*.5,4)]),sk)] if w in('gelin','diva') else [(ell(*C(-14+X,16),3,3),skd),(ell(*C(18+X,16),3,3),skd),(ell(*V(X,-14),3,4),skd)] if w=='bad' else [(tube([C(-W_,30),C(W_,30)],[6,6],False),'#FFF1DC')]))
    if w=='damat': G.group([(B([C(X*.5-16,-22,0),C(X*.5,-14),C(X*.5+16,-22,0),C(X*.5+16,-4,0),C(X*.5,-11),C(X*.5-16,-4,0)]),'#E8423F')],lw=lw*.7);G.group([(ell(*C(-W_*.5,8),7,7),'#FF6F9C')],lw=lw*.6)
    if w=='diva': G.group([(ell(*C(s*24+X*.6,6),25,23),'#FFD23F') for s in(-1,1)],[(ell(*C(s*24+X*.6+8,12),20,18),'#D9A02A') for s in(-1,1)])
    def head():
        c.save();c.translate(*map(float,hd));c.rotate(math.degrees(q['tilt']));fx=X*1.2;R=1.
        if w=='gelin': v=q['veil'];G.fill(B([(-30,-46,0),(20,-50),(34,-20),(10,40+0*v),(-20+v*10,170,0),(-90+v*30,150),(-62+v*10,40)]),'#FFFFFF',.55);edge(c,B([(-30,-46,0),(20,-50),(34,-20),(10,40),(-20+v*10,170,0),(-90+v*30,150),(-62+v*10,40)]),3,'#B8C2DE');G.group([(ell(-26-X*.4,-34,22,20),'#5A3226')],[(ell(-20-X*.4,-28,17,15),'#3E2018')])
        if w=='diva': [G.group([(tube([(s*36,-10),(s*52,30),(s*50,86)],[15,14,7]),'#F2C44E')],[(tube([(s*36+5,0),(s*52+5,34),(s*50+3,80)],[5,5,3]),'#C9962A')]+[(tube([(s*50-9,22+i*20),(s*50+9,30+i*20)],[2,2],False),'#C9962A') for i in range(3)]) for s in(-1,1)]
        G.group([(tube([(-2,20),(-3,46)],[10,11],False),skd)]);[G.group([(ell(s*39-X*.6,2,8,11),sk)]) for s in(-1,1)]
        fat=1.12 if w in('diva','bad') else 1.;G.group([(B([(-37*fat+X*.2,-14),(-26,-36),(0,-41),(26,-36),(37*fat+X*.2,-14),(36*fat+X*.3,14),(16*fat+X*.5,36),(X*.7,41),(-14*fat+X*.5,36),(-34*fat+X*.3,14)]),sk)],[(B([(20+X*.6,-50,0),(27+X*.6,0),(10+X*.6,46,0),(80,46,0),(80,-50,0)]),skd)])
        q['cheek'] and [F(c,ell(fx+s*24,14,8,5),'#E8664A',.45*q['cheek']) for s in(-1,1)]
        for i,s in enumerate((-1,1)):
            ex,ey=fx+s*16*(1-.1*abs(q['yaw'])),-6.;l=q['lid'];a,b_=10.,12.5
            if l>=.95: ln(c,[(ex-9,ey+(2 if not q['hap'] else 4)),(ex,ey+(7 if not q['hap'] else -5)),(ex+9,ey+(2 if not q['hap'] else 4))],4.4,INK,1.,True);continue
            E=ell(ex,ey,a,b_);F(c,E,'#FFFFFF');G.clip(E,lambda:(F(c,ell(ex+q['px']*4.5,ey+q['py']*5.5,5.2*q['pr'],6.6*q['pr']),INK),F(c,ell(ex+q['px']*4.5+1.7,ey+q['py']*5.5-2.4,1.8,2),'#FFFFFF'),l>.02 and F(c,R_(ex-20,ey-40,40,40-b_+l*2*b_),skd)));yy=ey-b_+max(0,l)*2*b_;ln(c,[(ex-a-2,ey-4+max(0,l)*14),(ex,yy-1),(ex+a+2,ey-5+max(0,l)*14)],4.4,INK,1.,True)
            if w in('gelin','diva'): ln(c,[(ex+s*a,ey-4),(ex+s*(a+7),ey-9)],3.4,INK)
            hc=dict(gelin='#5A3226',damat='#2A2030',foto='#8A4A2A',diva='#D9A02A',bad='#8A7A70',biz='#1E1820')[w];by=ey-20-q['brow']*7;g=q['ang'];ln(c,[(ex-s*9,by+3+g*6),(ex+s*2,by-1),(ex+s*11,by+3-g*4)],5,hc,1.,True)
        ln(c,[(fx+2,2),(fx+9,9),(fx+1,11)],3.4,skd if 0 else mixc(skd,INK,.35));m=q['m'];mx,my=fx+m['x']*6,24.
        if m['o']>.06: h=17*m['o'];P=B([(mx-m['w'],my-m['c']*4,0),(mx,my-2),(mx+m['w'],my-m['c']*4,0),(mx+m['w']*.62,my+h*.85),(mx,my+h),(mx-m['w']*.62,my+h*.85)]);F(c,P,'#5A1530');G.clip(P,lambda:(F(c,ell(mx,my+h+2,m['w']*.7,h*.5),'#F06A6A'),F(c,R_(mx-40,my-20,80,19),'#FFFFFF')));edge(c,P,3.6)
        else: ln(c,[(mx-m['w'],my-m['c']*5),(mx,my+m['c']*4),(mx+m['w'],my-m['c']*5)],3.8,INK if w not in('gelin','diva') else '#B8304A',1.,True)
        if w=='gelin': G.group([(B([(-41,0,0),(-44,-30),(-20,-52),(14,-52),(42,-28),(41,-2,0),(26+X*.5,-26),(4+X*.5,-34,0),(-22+X*.5,-24)]),'#5A3226')],[(B([(16,-60,0),(24,-30),(44,0,0),(70,0,0),(70,-60,0)]),'#3E2018')]);[G.group([(ell(-26+i*13,-44-3*sin(i*.8),7,7),('#FF9DB4','#FFFFFF')[i%2])],lw=lw*.55) for i in range(5)]
        if w=='damat': G.group([(B([(-41,-2,0),(-46,-34),(-22,-56),(20,-60),(48,-40),(42,-4,0),(34+X*.4,-24),(-30+X*.4,-28)]),'#2A2030')],[(tube([(-24,-44),(6,-50)],[3,2]),'#5A4A66')])
        if w=='foto': G.group([(B([(-50,-28,0),(-40,-46),(0,-60),(40,-46),(50,-28,0),(0,-34)]),'#C2455E')],[(B([(12,-70,0),(14,-28,0),(60,-28,0),(60,-70,0)]),'#8F2B47')]);G.group([(ell(4,-62,6,5),'#C2455E')])
        if w=='diva': G.group([(B([(-46,-18,0),(-42,-46),(0,-64),(42,-46),(46,-18,0),(0,-28)]),'#C9D2DE')],[(B([(12,-70,0),(16,-20,0),(60,-20,0),(60,-70,0)]),'#8F98AE'),(tube([(-46,-24),(0,-33),(46,-24)],[5,5,5]),'#FFD23F')]);[G.group([(B([(s*38,-38,0),(s*66,-46),(s*84,-86,0),(s*70,-66),(s*40,-56,0)]),'#FFF1DC')],[(B([(s*52,-30,0),(s*90,-80,0),(s*74,-40,0)]),'#D3C6B8')]) for s in(-1,1)]
        if w=='bad': G.group([(B([(-46,-14,0),(-48,-40),(-10,-62),(34,-56),(50,-28),(46,-12,0),(0,-28)]),'#FF9DB4')],[(ell(x,y,4,4),'#FFFFFF') for x,y in((-28,-36),(-2,-48),(26,-40))])
        if w=='biz': G.group([(B([(-42,0,0),(-44,-34),(0,-54),(44,-34),(42,-2,0),(34,-24),(-30,-26)]),'#1E1820')]);[(edge(c,ell(fx+s*16,-6,14,14),3.4)) for s in(-1,1)];ln(c,[(fx-3,-6),(fx+3,-6)],3.4)
        c.restore()
    head();q['lb'] or arm(-1);q['rb'] or arm(1);hand and hand(G,*out[-1],*out[1]);c.restore();return out
def camera_(c,x,y,s=1.,lw=4.): c.save();c.translate(x,y);c.scale(s,s);G=Pic(c,lw);G.group([(rrect(-34,-24,68,48,7),'#3A3A4A'),(rrect(-14,-34,28,14,4),'#3A3A4A')],[(R_(8,-40,40,80),'#26263A')]);G.group([(ell(4,2,17,17),'#8F98AE')],[(ell(4,2,11,11),'#26263A'),(ell(0,-2,4,4),'#FFFFFF')]);G.group([(rrect(18,-44,20,18,3),'#FFF3B0')]);c.restore()
def ring_(c,x,y,r=12.,a=0.,sx=1.,sp=0.,lw=3.4):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(max(.15,abs(sx)),1);c.drawPath(ell(0,0,r,r),skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=r*.46+2*lw));c.drawPath(ell(0,0,r,r),skia.Paint(AntiAlias=True,Color=col('#FFD23F'),Style=skia.Paint.kStroke_Style,StrokeWidth=r*.46));p=poly([(0,-r*1.9),(r*.7,-r*1.25),(0,-r*.7),(-r*.7,-r*1.25)]);F(c,p,'#FF4A5E');edge(c,p,lw);c.restore();sp and st_star(c,x+r*.6,y-r*1.6,r*1.3*sp,'#FFFFFF',t_a(sp),4,.3,0)
t_a=lambda v:v*1.2
# ------------------------------------------------------------------ the train
CL_=330.                                   # one carriage, nose to nose
ME0=dict(g=0.,ey=0.,paw=0.,dig=0.,door=0.,sniff=0.,lid=.45,px=0.,py=0.,s=1.,sleep=0.,m=0.,face=1,st=1,riders=None,wh=1.,look=None,happy=0,pl=None,pr_=None)
def car(c,i,n,q,lw,t):
    """one carriage, (0,0) in the middle between the wheels, driving to the right"""
    G=Pic(c,lw,(1.3,2.));g=q['g'];rd,rdd=mixc('#E8423F',MOB,g*.9),mixc('#B42B35',MOBD,g*.9);L=CL_/2-10
    if q['wh']>0: [G.group([(ell(x,-12,16,16),'#3A3A4A')],[(ell(x,-12,6,6),'#8F98AE')]) for x in(-L+50,-L+92,L-92,L-50)]
    first=i==0;body=B([(-L,-26,0),(-L,-170),(-L+16,-184),(L-60,-184),(L-22,-170),(L,-120),(L+4,-60),(L-4,-26,0)]) if first else B([(-L,-26,0),(-L,-172),(-L+14,-184),(L-14,-184),(L,-172),(L,-26,0)])
    G.group([(body,rd)],[(R_(-L-20,-190,2*L+60,22),mixc('#FFF1DC',MOBL,g*.7)),(R_(-L-20,-60,2*L+60,50),rdd),(R_(-L-20,-72,2*L+60,7),'#FFF1DC')])
    d=q['door']
    for x,w in((-L+22,52),(-L+82,0),(18,52) if not first else (0,48)):
        if w: F(c,rrect(x,-156,w,58,8),GLS);F(c,poly([(x+4,-156),(x+w*.5,-156),(x+w*.2,-98),(x+4,-98)]),GLSL);q['riders'] and q['riders'](c,G,i,x,w);edge(c,rrect(x,-156,w,58,8),4)
        else:
            F(c,R_(x,-160,70,126),'#FFE9B8' if d>.05 else GLS);[ (F(c,R_(x+(0 if s<0 else 35+35*d),-160,35*(1-d),126),rd),edge(c,R_(x+(0 if s<0 else 35+35*d),-160,max(1,35*(1-d)),126),3.6),d<.7 and F(c,rrect(x+(0 if s<0 else 35+35*d)+8,-150,max(1,19-35*d*.5),54,5),GLSL)) for s in(-1,1)];edge(c,R_(x,-160,70,126),4)
    if not first: x=L-74;F(c,rrect(x,-156,52,58,8),GLS);F(c,poly([(x+4,-156),(x+26,-156),(x+10,-98),(x+4,-98)]),GLSL);edge(c,rrect(x,-156,52,58,8),4)
    if g>.05: R=random.Random(i*7);[ln(c,[(x,y),(x-8,y+14)],4,MOBD,g*.8) for x,y in[(R.uniform(-L+10,L-30),R.uniform(-176,-40)) for _ in range(16)] if not -160<y<-96]
def paw(c,x,y,a,s,lw,side=1):
    """made for one thing"""
    if s<.03: return
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s*side);G=Pic(c,lw/s**.5);G.group([(tube([(20+52*cos(b),52*sin(b)*1.05),(20+92*cos(b),92*sin(b)*1.0)],[11,5],False),'#FFF1DC') for b in(-1.05,-.55,-.08,.40,.88)]+[(B([(-20,-20),(6,-48),(48,-52),(72,-20),(70,24),(40,50),(0,42),(-20,20)]),PNK)],[(B([(-20,10),(30,20),(80,10,0),(80,70,0),(-20,70,0)]),PNKD)]+[(ell(20+46*cos(b),46*sin(b),9,9),PNKL) for b in(-1.05,-.55,-.08,.40,.88)]);c.restore()
def snout(c,q,lw,t):
    """what a front end can turn into"""
    L=CL_/2-10;G=Pic(c,lw,(1.3,2.));e=q['ey'];sn=q['sniff'];k=1+.10*sin(t*1.6)*sn;up=10*sin(t*1.6+.5)*sn
    if e<.02: # an ordinary face
        F(c,B([(L-52,-160),(L-22,-154),(L-4,-116),(L-4,-104,0),(L-52,-104,0)]),GLSL);edge(c,B([(L-52,-160),(L-22,-154),(L-4,-116),(L-4,-104,0),(L-52,-104,0)]),4);G.group([(ell(L-10,-46,11,13),'#FFF3B0')]);return
    F(c,B([(L-52,-160),(L-22,-154),(L-4,-116),(L-4,-104,0),(L-52,-104,0)]),GLSL);edge(c,B([(L-52,-160),(L-22,-154),(L-4,-116),(L-4,-104,0),(L-52,-104,0)]),4)
    tip=(L+86*e*k,-74-up*.6);G.group([(B([(L-60,-104,0),(L-10,-112),(tip[0]-26,tip[1]-26),(tip[0],tip[1]-8),(tip[0]-4,tip[1]+20),(L+10,-30),(L-60,-26,0)]),MOB)],[(B([(L-70,-50),(L+20,-52),(tip[0],tip[1]+8),(tip[0],20,0),(L-70,0,0)]),MOBD)])
    [G.group([(tube([tip,add(tip,polar((0,0),a+.12*sin(t*1.8+i)*sn,30*e))],[8,5.5]),PNK)],lw=lw*.7) for i,a in enumerate((-1.5,-.95,-.4,.15,.7,1.25,1.8))];G.group([(ell(tip[0],tip[1],17*e,17*e),PNK)],[(ell(tip[0]+6,tip[1]+6,13*e,13*e),PNKD),(ell(tip[0]-5,tip[1]-6,5,4),PNKL)],lw=lw*.8)
    for ex,ey,r in((L-40,-128,15.),(L+4,-122,17.)):
        r*=e;l=q['lid'];G.group([(ell(ex,ey,r*1.35,r*1.3),MOB)],lw=lw*.7);E=ell(ex,ey,r,r);
        if q['sleep']>.5 or l>=.95 or q['happy']: ln(c,[(ex-r*.8,ey+2),(ex,ey+(r*.5 if not q['happy'] else -r*.5)),(ex+r*.8,ey+2)],5,INK,1.,True);continue
        F(c,E,'#FFF6C8');G.clip(E,lambda:(F(c,ell(ex+q['px']*r*.4,ey+q['py']*r*.4,r*.42,r*.46),INK),l>.02 and F(c,R_(ex-40,ey-r-60,80,60+l*2*r),MOBD)));edge(c,E,lw*.6);l>.02 and ln(c,[(ex-r*1.1,ey-r+l*2*r),(ex+r*1.1,ey-r+l*2*r)],4.4)
    if q['m']: P=B([(L+30,-46,0),(L+66,-54,0),(L+58,-46+26*q['m']),(L+36,-40+18*q['m'])]);F(c,P,'#8E1F3C');edge(c,P,4);F(c,R_(L+52,-52,9,11),'#FFFFFF')
    else: ln(c,[(L+22,-44),(L+44,-40),(L+66,-54)],5,INK,1.,True)
    if q['st']: sticker(c,'mole',L-70,-48,26,-.1,1.,.5*(1 if e<1 else .3),lw=4.)
class Trail:
    """where the front has been, the rest follows"""
    def __init__(s,f,t0,t1,n=6): s.f=f;P=[f(t0+i/float(n)) for i in range(int((t1-t0)*n)+1)];s.P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(s.P,axis=0).T))];s.d=d;s.t0=t0;s.n=n
    def at(s,t,back):
        i=clamp((t-s.t0)*s.n,0,len(s.P)-1.001);j=int(i);D=s.d[j]+(s.d[j+1]-s.d[j])*(i-j)-back
        if D<=0: p,q_=s.P[0],s.P[1];u=q_-p;u=u/(hypot(*u)+1e-9);return (p[0]+u[0]*D,p[1]+u[1]*D)
        k=min(int(np.searchsorted(s.d,D)),len(s.P)-1);a=(D-s.d[k-1])/(s.d[k]-s.d[k-1]+1e-9);p=s.P[k-1]+(s.P[k]-s.P[k-1])*a;return (float(p[0]),float(p[1]))
def metro(c,q,t,trail=None,at=None,n=3,lw=5.6,cars=None):
    """cars: explicit [(x, y, angle)], or a trail to follow. (x,y) is on the rails under the middle"""
    q={**ME0,**q};s=q['s']
    if cars is None:
        if trail is None: cars=[(at[0]-i*CL_*s*q['face'],at[1],0.) for i in range(n)]
        else:
            cars=[]
            for i in range(n): a=trail.at(t,i*CL_*s);b=trail.at(t,(i+.86)*CL_*s);cars.append(((a[0]+b[0])/2,(a[1]+b[1])/2,atan2(a[1]-b[1],a[0]-b[0])))
    fl=[]
    for x,y,a in cars: f=-1 if cos(a)<-.02 else 1;fl.append((x,y,a if f>0 else a-pi,f*(q['face'] if trail is None and len(cars)>0 and q['face']<0 else 1)))
    def dr(i,f):
        x,y,a,fc=fl[i];c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*fc,s);c.translate(0,0);f();c.restore()
    for i in range(len(cars)-1): # the bellows
        x,y,a,fc=fl[i];x2,y2,a2,fc2=fl[i+1];p=add((x,y),rot((-fc*(CL_/2-14)*s,-100*s),a));p2=add((x2,y2),rot((fc2*(CL_/2-14)*s,-100*s),a2));Pic(c,lw).group([(tube([p,p2],[58*s,58*s],False,(0,0)),'#3A3A4A')])
    pw=q['paw'];dg=q['dig']
    L=CL_/2-10;PL=q['pl'] or (lambda:((L-20,-40),.5+1.2*sin(t*1.1)*dg,1.))();PR_=q['pr_'] or ((L-50,-30),.7-1.2*sin(t*1.1)*dg,1.)
    if pw>.02: dr(0,lambda:(Pic(c,lw).group([(tube([(L-70,-70),PL[0]],[26*pw,22*pw]),MOBD)]),paw(c,*PL[0],PL[1],1.05*pw,lw,1)))
    for i in range(len(cars)-1,-1,-1): dr(i,lambda:(car(c,i,len(cars),q,lw/s**.5,t),i==0 and snout(c,q,lw/s**.5,t)))
    if pw>.02 and not q.get('nopr'): dr(0,lambda:(Pic(c,lw).group([(tube([(L-110,-60),PR_[0]],[30*pw,25*pw]),MOB)],[(tube([(L-110,-46),add(PR_[0],(0,10))],[10*pw,9*pw]),MOBD)]),paw(c,*PR_[0],PR_[1],1.2*pw,lw,1)))
    return fl
def tie(c,y,x0,x1): F(c,R_(x0,y,x1-x0,9),'#8F98AE');[F(c,R_(x,y+9,46,12),'#5A3E34') for x in np.arange(x0,x1,90)]
# ------------------------------------------------------------------ places
TX_=1900.                                  # the tree
GRX=1120.                                  # the grating
def plaza(c):
    """x -400..4200, ground at 800"""
    sky(c,-600,-1200,5400,2100,700);[cloud(c,x,y,s) for x,y,s in((200,-420,1.4),(1500,-700,1.1),(3100,-500,1.6),(4200,-300,1.2))];far(c,-600,4800,540,9);R=random.Random(31);x=-520.;i=3
    while x<4700: w=R.choice((250,340,420));h=R.choice((440,560,640));house(c,x,w,h,730,R,i*3+1,True);x+=w+(4 if i%4 else 130);i%4==0 and cypress(c,x-65,730,R.uniform(260,340));i+=1
    F(c,R_(-600,726,5400,1400),'#D9C6AC');F(c,R_(-600,726,5400,40),'#E8D9C2');[F(c,poly([(TX_+i*150,766),(TX_+i*150+70,766),(TX_+i*230+110,1200),(TX_+i*230,1200)]),'#CBB598',.8) for i in range(-20,20)]
    # the tree everybody meets under
    F(c,ell(TX_,810,420,60),'#1E1A34',.16);F(c,B([(TX_-90,806,0),(TX_-46,560),(TX_-120,380),(TX_-60,400,0),(TX_,520),(TX_+70,380,0),(TX_+130,360),(TX_+52,570),(TX_+96,806,0),(TX_+40,790),(TX_,808,0),(TX_-40,790)]),'#8A5E48');F(c,B([(TX_+10,800,0),(TX_+12,560),(TX_+70,380,0),(TX_+130,360),(TX_+52,570),(TX_+96,806,0)]),'#6A4434')
    for a,b,r,cl in((-330,190,170,'#4A9660'),(330,170,180,'#3E8456'),(-180,80,220,'#5FAE6A'),(200,60,230,'#4A9660'),(0,-60,260,'#5FAE6A'),(-260,250,140,'#5FAE6A'),(90,130,190,'#74C27A'),(-90,180,170,'#74C27A'),(300,250,130,'#4A9660')): F(c,ell(TX_+a,b,r,r*.82),cl)
    F(c,R_(TX_-190,770,380,16),'#C2703E');[F(c,R_(TX_+a,786,12,34),'#3A3A4A') for a in(-170,158)]
    # stairs down, and a sign
    X=520.;F(c,R_(X,640,240,170),'#3E4664');F(c,R_(X+16,660,208,150),'#1E1A34');[F(c,R_(X+16+i*12,790-i*22,208-i*24,8),'#5A6488') for i in range(5)];F(c,R_(X-14,626,268,22),'#5A6488');F(c,R_(X+110,470,14,160),'#5A6488');F(c,ell(X+117,430,56,56),'#E8423F');F(c,ell(X+117,430,43,43),'#FFF6E6');F(c,B([(X+94,452,0),(X+94,412,0),(X+117,434,0),(X+140,412,0),(X+140,452,0),(X+130,452,0),(X+130,432,0),(X+117,446,0),(X+104,432,0),(X+104,452,0)]),'#E8423F')
    grate(c)
def grate(c): F(c,poly([(GRX-120,812),(GRX+120,812),(GRX+146,850),(GRX-146,850)]),'#6A6478');F(c,poly([(GRX-106,817),(GRX+106,817),(GRX+128,845),(GRX-128,845)]),'#1A1428');[ln(c,[(GRX-104+i*18.9,817),(GRX-126+i*22.9,845)],6,'#8F98AE') for i in range(12)]
def table_(c,x,y,cl='#E8423F'): F(c,R_(x-5,y-86,10,86),'#3A3A4A');F(c,R_(x-46,y-94,92,12),'#FFF6E6');F(c,poly([(x-50,y-94),(x+50,y-94),(x+38,y-62),(x-38,y-62)]),cl);F(c,R_(x-28,y-6,56,8),'#3A3A4A')
def soil(c,x0,x1,y0,y1,seed=3,dark=0.):
    """what a town stands on, cut open"""
    dk=lambda cl:mixc(cl,'#1A1020',dark);F(c,R_(x0,y0,x1-x0,y1-y0),dk(EA0));R=random.Random(seed);H_=y1-y0
    for k,(u,cl) in enumerate(((.18,EA1),(.46,EA2),(.76,EA3))): yy=y0+u*H_;F(c,B([(x0-50,y1+50,0),(x0-50,yy,0)]+[(x0+(x1-x0)*i/14.,yy+34*sin(i*1.9+k*2)) for i in range(1,14)]+[(x1+50,yy,0),(x1+50,y1+50,0)]),dk(cl))
    n=int((x1-x0)*H_/26000)
    for i in range(n):
        x,y=R.uniform(x0,x1),R.uniform(y0+50,y1);r=R.uniform(9,34);F(c,ell(x,y,r*1.3,r,R.random()),dk(('#A8785A','#4A3028','#8F7A70')[i%3]),.75)
    for i in range(int((x1-x0)/420)): # things people lost, and what was here before them
        x=x0+(i+.3+.4*R.random())*420;y=y0+R.uniform(.24,.92)*H_;k=i%6;c.save();c.translate(x,y);c.rotate(R.uniform(-40,40));BO_=dk('#F0E2C4')
        if k==0: [F(c,p,BO_) for p in(R_(-50,-7,100,14),ell(-52,-8,12,12),ell(-52,8,12,12),ell(52,-8,12,12),ell(52,8,12,12))]
        elif k==1: F(c,B([(-60,30,0),(-60,-10),(-20,-40),(40,-34),(66,-6),(60,14),(10,30,0)]),BO_);F(c,ell(6,-14,11,12),dk(EA2));[F(c,poly([(-10+j*14,24),(2+j*14,24),(-4+j*14,40)]),BO_) for j in range(5)]
        elif k==2: F(c,rrect(-46,-30,92,60,8),dk('#A8662E'));F(c,R_(-46,-8,92,9),dk('#FFD23F'));F(c,rrect(-9,-14,18,20,3),dk('#FFD23F'));[F(c,ell(-30+j*20,-34,11,9),dk('#FFD23F')) for j in range(4)]
        elif k==3: c.drawPath(ell(0,0,54,54),skia.Paint(AntiAlias=True,Color=col(dk('#C8B49C')),Style=skia.Paint.kStroke_Style,StrokeWidth=22));c.drawPath(ell(0,0,20,20),skia.Paint(AntiAlias=True,Color=col(dk('#C8B49C')),Style=skia.Paint.kStroke_Style,StrokeWidth=14))
        elif k==4: F(c,B([(-30,40,0),(-40,0),(-18,-30),(-24,-50,0),(24,-50,0),(18,-30),(40,0),(30,40,0)]),dk('#D9774A'));F(c,R_(-37,-4,74,10),dk('#FFF1DC'))
        else: [F(c,ell(j*17-50,8*sin(j*1.4),11,10),dk('#F59AA6')) for j in range(7)]
        c.restore()
def cutaway(c):
    """x -200..7200: the street on top, y 800..2300 below"""
    sky(c,-600,-900,8400,1800,700);[cloud(c,x,y,s) for x,y,s in((300,-200,1.4),(1900,-420,1.1),(3700,-260,1.6),(5400,-400,1.3),(6900,-240,1.2))];far(c,-600,7800,640,13);R=random.Random(8);x=-500.;i=0
    while x<7600: w=R.choice((240,330,420,290));h=R.choice((360,460,560));house(c,x,w,h,790,R,i*4+1,True);x+=w+(4 if i%4 else 170);i%4==0 and cypress(c,x-85,790,R.uniform(240,330));i+=1
    F(c,R_(-600,788,8400,40),'#E8D9C2');F(c,R_(-600,822,8400,20),'#9A8876');soil(c,-600,7800,840,2300,5)
    for x in range(-500,7700,640): F(c,R_(x,840,26,190),'#8F98AE');F(c,R_(x+17,840,9,190),'#6A7288');F(c,R_(x-10,900,46,16),'#A8B0C4')
    F(c,R_(-600,1024,8400,30),'#8F98AE');F(c,R_(-600,1042,8400,12),'#6A7288')
def station(c):
    """the platform. rails at 960"""
    F(c,R_(-900,-700,4200,2600),'#F4E9D2');[F(c,R_(-900+i*70,-700+j*44+0,66,40),mixc('#F4E9D2',('#2E9FB0','#FFFFFF')[(i*3+j)%7==0 and 0 or 1],.35 if (i*5+j*3)%11 else .8)) for i in range(60) for j in range(34)];F(c,R_(-900,420,4200,46),'#E8423F');F(c,R_(-900,466,4200,8),'#B42B35')
    [ (F(c,R_(x,-700,90,1500),'#E3D2B4'),F(c,R_(x+58,-700,32,1500),'#C4AE8C')) for x in(-500,700,1900,3100)];F(c,R_(-900,-300,4200,60),'#5A6488');[ (F(c,R_(x,-240,240,26),'#FFF6D8'),F(c,poly([(x-60,800),(x,-214),(x+240,-214),(x+300,800)]),'#FFF6D8',.10)) for x in(-200,1000,2200)]
    for x in(200,1400,2600): F(c,rrect(x-190,110,380,170,26),'#1FA88A');F(c,rrect(x-176,124,352,142,18),'#FFF6E6');F(c,ell(x-90,182,46,40),'#5FAE6A');F(c,R_(x-97,200,14,48),'#8A5E48');[F(c,rrect(x-20,150+j*36,(150,110,70)[j],16,8),'#2A2438') for j in range(3)]
    F(c,R_(1080,-240,240,30),'#8F98AE');[F(c,R_(1086+i*20,-240,6,30),'#1A1428') for i in range(12)]
    F(c,R_(-900,980,4200,500),'#2A2438');F(c,R_(-900,800,4200,26),'#D9C6AC') if 0 else None;tie(c,960,-900,3300)
def platform(c): F(c,R_(-900,1010,4200,900),'#B8A48E');F(c,R_(-900,1010,4200,26),'#EAD9BE');F(c,R_(-900,1036,4200,12),'#FFC83D')
def roomf(kind):
    """a room with a floor at 800 and the ground under it"""
    def f(c):
        if kind=='bath':
            F(c,R_(-900,-600,3600,1400),'#A8DCD8');[F(c,R_(-900+i*80,300+j*80,76,76),('#D6F2EE','#8ECCC8')[(i+j)%5==0]) for i in range(46) for j in range(7)];F(c,R_(-900,286,3600,16),'#2E9FB0');F(c,rrect(250,-140,260,240,10),'#FFF6E6');F(c,rrect(266,-124,228,208,6),SKM);F(c,R_(374,-124,12,208),'#FFF6E6');F(c,ell(330,-40,50,18),'#FFFFFF')
            F(c,rrect(1240,-60,220,280,110),'#8A5E48');F(c,rrect(1258,-42,184,244,92),'#CFF0F4');F(c,poly([(1300,-20),(1350,-30),(1290,150),(1262,120)]),'#FFFFFF',.6);F(c,rrect(1210,420,280,70,20),'#FFFFFF');F(c,R_(1320,490,60,310),'#E6EEF2');[F(c,R_(x,340,16,90),'#8F98AE') for x in(1342,)];F(c,rrect(-60,300,150,300,4),'#FF9DB4');F(c,R_(-80,290,190,14),'#8F98AE')
        elif kind=='opera':
            F(c,R_(-900,-900,3800,1700),'#5A1230');[F(c,B([(x,-900,0),(x+30,0),(x+6,800,0),(x+90,800,0),(x+110,0),(x+90,-900,0)]),'#7A1C40') for x in range(-900,2900,150)]
            F(c,R_(-300,-300,2500,1100),'#2A2A5A');[F(c,ell(x,y,4,4),'#FFF6D8') for x,y in[(random.Random(i).uniform(-280,2180),random.Random(i+99).uniform(-280,400)) for i in range(60)]];F(c,ell(1700,-60,110,110),'#FFF3C8');F(c,B([(-300,800,0),(-300,560),(100,420),(500,540),(900,400),(1300,530),(1700,440),(2200,560,0),(2200,800,0)]),'#3E3E78');[F(c,poly([(x,800),(x+70,480),(x+140,800)]),'#1F4E46') for x in(-240,-60,1880,2020)]
            for s in(-1,1): X=950+s*1250;F(c,B([(X,-900,0),(X+s*60,-300),(X+s*20,300),(X-s*160,430,0),(X-s*40,800,0),(X+s*700,800,0),(X+s*700,-900,0)]),'#C2253A');[F(c,B([(X+s*(60+i*90),-900,0),(X+s*(90+i*90),0),(X+s*(20+i*100),800,0),(X+s*(50+i*100),800,0),(X+s*(120+i*90),0)]),'#8E1628') for i in range(5)]
            F(c,B([(-400,-900,0),(2300,-900,0),(2300,-330,0)]+[(2300-i*225,-330+(90 if i%2 else 0)) for i in range(1,12)]+[(-400,-330,0)]),'#C2253A');[F(c,ell(-400+i*225,-330+(84 if i%2 else -6),20,26),'#FFD23F') for i in range(13)]
        else:
            F(c,R_(-900,-900,3800,1700),'#E8DEC8');[ (F(c,R_(x,-900,130,1700),'#F6EEDC'),F(c,R_(x+90,-900,40,1700),'#CDBE9E'),F(c,R_(x-20,740,170,60),'#F6EEDC'),F(c,R_(x-20,-420,170,40),'#F6EEDC')) for x in(-560,140,1500,2200)];F(c,ell(820,-160,320,320),'#9ADCD6');F(c,R_(500,-160,640,660),'#9ADCD6');F(c,R_(820,-160,320,660),'#8AD0CB');[F(c,R_(x,-480+(60 if x!=815 else 0),10,980-(60 if x!=815 else 0)),'#F6EEDC') for x in(610,815,1020)];[F(c,R_(500,y,640,10),'#F6EEDC') for y in(-160,90,340)];F(c,rrect(-330,120,330,240,4),'#8A5E48');F(c,rrect(-310,140,290,200,2),'#5FAE6A');F(c,rrect(1720,100,360,260,4),'#8A5E48');F(c,rrect(1740,120,320,220,2),'#E09A3C')
        F(c,R_(-900,800,3800,34),dict(bath='#E6EEF2',opera='#C98A4A',musea='#C9B7A2')[kind]);F(c,R_(-900,826,3800,14),dict(bath='#8ECCC8',opera='#7A4E2A',musea='#8E7C6A')[kind]);kind=='opera' and [F(c,R_(-900+i*120,800,5,26),'#9A6432') for i in range(32)];soil(c,-900,2900,840,1900,dict(bath=2,opera=4,musea=6)[kind])
    return f
def tub(c,x,y,lw=5.): G=Pic(c,lw);[G.group([(tube([(x+a,y-30),(x+a*1.12,y-4)],[9,13]),'#FFD23F')]) for a in(-170,170)];G.group([(B([(x-250,y-190,0),(x-230,y-60),(x-160,y-22),(x+160,y-22),(x+230,y-60),(x+250,y-190,0)]),'#FFFFFF'),(tube([(x-254,y-190),(x+254,y-190)],[13,13],False),'#FFFFFF')],[(B([(x+90,y-210,0),(x+110,y-10,0),(x+300,y-10,0),(x+300,y-210,0)]),'#CFD6EA')])
def duck(c,x,y,s=1.,a=0.,lw=4.): c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Pic(c,lw);G.group([(B([(-34,-8),(-26,8),(16,10),(30,-6),(18,-20),(-10,-18),(-40,-26,0)]),'#FFD23F'),(ell(16,-34,17,16),'#FFD23F')],[(B([(-30,4),(0,2),(30,-4),(30,20,0),(-30,20,0)]),'#E0A62A')]);G.group([(B([(28,-38,0),(46,-32),(28,-26,0)]),'#FF8A3C')],lw=lw*.7);F(c,ell(20,-38,3.4,4),INK);c.restore()
def dino(c,x,y,s=1.,lw=4.6,jaw=0.,t=0,a=0.):
    """a hundred million years, and never late. (0,0): under its feet"""
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=Pic(c,lw);BN,BD='#F6EACB','#CDB88E'
    def bn(p,q,w): d=atan2(q[1]-p[1],q[0]-p[0]);n=(-sin(d)*w*.6,cos(d)*w*.6);G.group([(tube([p,q],[w*.6,w*.6],False),BN)]+[(ell(e[0]+k*n[0],e[1]+k*n[1],w*.8,w*.8),BN) for e in(p,q) for k in(-1,1)])
    for hx in(-40.,0.): k=(hx+50,-150);bn((hx,-250),k,13);bn(k,(hx+6,-50),11);G.group([(tube([(hx+6,-50),(hx+16,-12),(hx+56,-6)],[9,9,6]),BN)])
    P=[(-420,-250),(-300,-262),(-180,-270),(-60,-282),(60,-320),(140,-390),(210,-450)];Q=spline(P,26.);[G.group([(ell(p[0],p[1],10+6*min(1,i/8.),9+6*min(1,i/8.)),BN),(tube([(p[0],p[1]),(p[0]-6,p[1]-22)],[5,3],False),BN)],lw=lw*.75) for i,p in enumerate(Q)]
    for i in range(6): X=-50+i*26;Y=-292-i*9;G.group([(tube([(X,Y),(X+18,Y+50),(X+2,Y+96-i*7)],[6,5.5,3.5]),BN)],lw=lw*.75)
    bn((90,-300),(130,-240),7);bn((130,-240),(166,-252),6);c.save();c.translate(214,-456);G.group([(B([(0,26,0),(20,40+jaw*30),(120,50+jaw*56),(150,40+jaw*60),(140,30+jaw*50),(40,16+jaw*10,0)]),BN)]+[(poly([(50+j*18,30+jaw*(14+j*7)),(62+j*18,31+jaw*(16+j*7)),(56+j*18,14+jaw*(14+j*7))]),BN) for j in range(5)]);G.group([(B([(-30,-6),(-20,-46),(30,-58),(100,-30),(160,-14),(166,14),(120,24),(30,28),(-16,24)]),BN)]+[(poly([(46+j*20,20),(60+j*20,20),(54+j*20,40)]),BN) for j in range(6)],[(B([(20,10),(100,10),(170,6,0),(170,40,0),(0,40,0)]),BD)]);F(c,ell(16,-22,15,17),INK);F(c,ell(70,-12,14,8),INK);F(c,ell(138,-2,7,5),INK);F(c,ell(18,-20,4,4),'#FFFFFF');c.restore();c.restore()
CVX,CVY=0.,900.                            # the middle of the nest, its floor
def nest(c):
    """under the tree: where it all ends up"""
    soil(c,-2200,2200,-900,1700,9,.25);F(c,B([(-1250,900),(-1180,300),(-760,-170),(0,-330),(760,-190),(1200,280),(1260,900),(900,1010),(0,1040),(-900,1010)]),'#3A2430');F(c,B([(-1100,900),(-1010,340),(-640,-60),(0,-200),(660,-80),(1040,330),(1110,900),(700,960),(0,985),(-760,960)]),'#4E3038');F(c,ell(0,420,760,480),'#6A4242',.55);F(c,ell(0,520,520,380),'#8A5A4A',.45)
    for i,(x,w) in enumerate(((-520,26),(-300,40),(-90,54),(130,46),(340,34),(560,24))): R=random.Random(i);L=R.uniform(260,520);F(c,tube([(x*.45,-560),(x*.8,-260),(x,-60),(x+R.uniform(-60,60),-60+L*.5),(x+R.uniform(-90,90),-60+L)],[w*1.3,w,w*.7,w*.4,3]),'#8A5E48' if i%2 else '#7A5240')
    F(c,B([(-1180,880,0),(-700,866),(0,850),(700,868),(1180,880,0),(980,1000),(0,1046),(-980,1000)]),'#3A2430')
def hoard(c,x,y,w,n,seed=2,front=False,lw=4.2):
    """everything that ever fell through a grating"""
    R=random.Random(seed);G=Pic(c,lw)
    for i in range(n):
        u=R.uniform(-1,1);X=x+u*w;Y=y-(1-abs(u))**.8*150*R.random()**.6*(0 if front else 1)+R.uniform(-8,12);k=R.randrange(9);a=R.uniform(-60,60);c.save();c.translate(X,Y);c.rotate(a);cl=R.choice(('#E8423F','#FFC83D','#3E9FD0','#1FA88A','#FF9DB4','#8A5CD6','#FFF1DC'))
        if k==0: G.group([(rrect(-46,-30,92,60,8),cl)],[(R_(-46,4,92,30),mixc(cl,INK,.25))]);G.group([(tube([(-16,-30),(-14,-44),(14,-44),(16,-30)],[4,4,4,4]),'#5A3E34')])
        elif k==1: G.group([(B([(-50,0,0),(-30,-34),(0,-44),(30,-34),(50,0,0),(24,-8),(0,0,0),(-24,-8)]),cl)],[(B([(0,-50,0),(0,0,0),(60,0,0),(60,-50,0)]),mixc(cl,INK,.2))]);ln(c,[(0,-6),(0,44)],5)
        elif k==2: G.group([(B([(-24,-40,0),(0,-40,0),(2,-4),(34,2),(34,16,0),(-24,16,0)]),cl)],[(R_(-30,8,70,10),INK)])
        elif k in(3,4): [(F(c,ell(j*15-15,(j%2)*8,12,12),INK),F(c,ell(j*15-15,(j%2)*8,9,9),'#FFD23F')) for j in range(3)]
        elif k==5: G.group([(ell(-16,0,12,12),'#C9D2DE'),(R_(-6,-4,44,8),'#C9D2DE'),(R_(24,2,6,12),'#C9D2DE')],[(ell(-16,0,5,5),INK)])
        elif k==6: ring_(c,0,0,11,0,1.,0,2.6) if 0 else (c.drawPath(ell(0,0,12,12),skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=11)),c.drawPath(ell(0,0,12,12),skia.Paint(AntiAlias=True,Color=col('#FFD23F'),Style=skia.Paint.kStroke_Style,StrokeWidth=5.5)))
        elif k==7: G.group([(ell(0,0,26,26),cl)],[(ell(8,8,20,20),mixc(cl,INK,.2)),(tube([(-26,0),(0,6),(26,0)],[4,4,4]),'#FFFFFF')])
        else: [edge(c,ell(s*17,0,14,13),5) for s in(-1,1)];ln(c,[(-4,-2),(4,-2)],5);ln(c,[(31,-2),(46,-10)],4)
        c.restore()
if __name__=='__main__':
    R=[]
    def shot(f,k,cx,cy): S=skia.Surface(1920,1080);c=S.getCanvas();c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    def a(c): plaza(c);folk(c,'gelin',dict(at=(1500.,870.)));folk(c,'damat',dict(at=(1350.,870.)));folk(c,'foto',dict(at=(1000.,880.)));kit(c,dict(at=(2160.,880.),s=.72));folk(c,'diva',dict(at=(2500.,880.),m=mo(16,1.,0.)));folk(c,'bad',dict(at=(2760.,880.)));folk(c,'biz',dict(at=(2960.,880.)));table_(c,3150,870)
    shot(a,.62,1960,560);MQ=dict(g=1.,ey=1.,paw=1.,sniff=1.,s=1.)
    def b(c): cutaway(c);T_=Trail(lambda t:(900+t*30,1500+260*sin(t*.05)),0,100);[F(c,tube([T_.at(80,d) for d in range(0,2600,60)],[122]*44),'#3A2430')];metro(c,dict(MQ,dig=1.),80,T_,lw=5.6)
    shot(b,.62,2700,1150);shot(lambda c:(station(c),metro(c,{},0,None,(1500.,960.)),platform(c),folk(c,'biz',dict(at=(700.,1090.)))),.62,1000,560);shot(lambda c:(roomf('bath')(c),tub(c,800,800),metro(c,dict(MQ,happy=0,door=1.),4,None,(1650.,1500.),1)),.60,900,560)
    shot(lambda c:(roomf('opera')(c),folk(c,'diva',dict(at=(900.,800.),s=1.2,m=mo(18,1.2,0),hl=(-120.,-240.),hr=(120.,-240.),bl=-1,br=1))),.55,950,300);shot(lambda c:(roomf('musea')(c),dino(c,800,800,1.3)),.55,900,300)
    shot(lambda c:(nest(c),hoard(c,0,900,900,120),metro(c,dict(MQ,sleep=1.,wh=0),0,None,None,3,5.6,[(330,880,.05),(0,800,.0),(-330,860,-.2)])),.62,0,420);shot(lambda c:(F(c,R_(-900,-900,3000,3000),SKM),metro(c,dict(MQ,m=1.,lid=0.),0,None,(400.,600.),1),ring_(c,900,300,40,.2,1.,1.),camera_(c,1100,300,2.),duck(c,700,200,2.),cat(c,dict(at=(1200.,700.),s=2.))),1.0,700,400)
    cv2.imwrite('/tmp/st2set.jpg',np.vstack([np.hstack([cv2.resize(q,(1150,647),interpolation=cv2.INTER_AREA) for q in R[i:i+2]]) for i in range(0,8,2)]),[1,92])
