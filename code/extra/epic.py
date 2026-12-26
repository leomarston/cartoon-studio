"""epic.py: how it looks in their heads. Long legs, black shadows, a pitch with a horizon. Two lights only: the sun and the dark.
python3 epic.py -> /tmp/epic.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon']
from toon import *
IK='#1B0F26'
def P_(c,w=6.,ink=IK): return Pic(c,w,(1.2,1.8),ink)
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def eg(c,p,w=4.,cl=IK): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
def ln(c,P,w,cl=IK,a=1.): c.drawPath(poly(P,False),skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def inside(c,p,f): c.save();c.clipPath(p,True);f();c.restore()
def sh(P,dx,dy): return [(p[0]+dx,p[1]+dy)+tuple(p[2:]) for p in P]
# skin, its shadow, hair, shine on the hair, shirt, shadow, shorts, socks, shoes, iris
WHO=dict(nino=dict(sk='#E8A06A',sd='#A9553F',hr='#2C2140',hl='#6A5BB0',st='#F7C93E',sts='#C9812A',so='#2F3C86',sos='#1D2457',sk2='#F6EFDF',sk2s='#B9A6B5',bo='#E0423C',bos='#8E2036',iris='#F0A02C',iris2='#8A3E1E',band='#E0423C',bands='#8E2036'),
 opa=dict(sk='#EBB088',sd='#B06A52',hr='#EDEAF4',hl='#FFFFFF',st='#C83A44',sts='#7F1F3A',so='#F4EEE2',sos='#B3A3BC',sk2='#C83A44',sk2s='#7F1F3A',bo='#2A2038',bos='#120B1C',iris='#5FB6D8',iris2='#27608E',band='#F4EEE2',bands='#B3A3BC'))
# ------------------------------------------------------------------ a head
HD=dict(at=(0.,0.),s=1.,tilt=0.,yaw=.4,nod=0.,eye=1.,lid=0.,px=0.,py=0.,pr=1.,brow=0.,ang=.5,m='shut',mo=0.,wind=(-1.,-.1),ruf=1.,sweat=0.,fire=0.,fl=1)
def spikes(L,W_,t,ph=0.):
    """each lock: root a, root b, where its tip is, how much the wind takes it"""
    o=[]
    for i,(ax,ay,bx,by,tx,ty,w) in enumerate(L):
        k=w*(1+.10*sin(t*.55+i*1.3+ph));T=(tx+W_[0]*k,ty+W_[1]*k+4*sin(t*.6+i*2.1+ph)*w/60.);m1=((ax+T[0])/2+(T[1]-ay)*.16,(ay+T[1])/2-(T[0]-ax)*.16);m2=((bx+T[0])/2+(T[1]-by)*.10,(by+T[1])/2-(T[0]-bx)*.10);o.append(blob([(ax,ay,0),m1,(*T,0),m2,(bx,by,0)]))
    return o
HAIR=dict(nino=dict(back=[(-66,-70,-78,10,-150,-60,74),(-80,-30,-70,48,-158,20,70),(-74,10,-44,74,-128,84,54),(-40,-96,-76,-46,-128,-132,66),(6,-104,-52,-84,-66,-172,58),(48,-92,-10,-100,14,-176,46),(74,-66,24,-98,78,-142,34)],
  front=[(-74,-72,-34,-86,-82,-16,16),(-44,-88,0,-92,-40,-14,14),(-8,-92,36,-90,4,-26,12),(26,-92,66,-74,44,-12,10),(54,-84,78,-54,82,-20,8)]),
 opa=dict(back=[(-60,-70,-80,10,-170,-20,96),(-80,-30,-74,50,-186,50,110),(-76,10,-50,80,-170,118,100),(-40,-96,-76,-46,-150,-96,90),(6,-104,-52,-84,-90,-150,70),(48,-92,-10,-100,-6,-160,52)],front=[(-62,-66,-20,-86,-84,-40,20),(-24,-88,34,-88,-20,-52,16),(24,-90,72,-54,66,-34,10)]))
def head(c,who,q,t=0,lw=6.):
    q={**HD,**q};s=WHO[who];G=P_(c,lw);c.save();c.translate(*q['at']);c.scale(q['fl']*q['s'],q['s']);c.rotate(math.degrees(q['tilt']));yw,nd=q['yaw'],q['nod'];X=yw*24;Y=nd*16;W_=(q['wind'][0]*q['fl'] if False else q['wind'][0],q['wind'][1]);H_=HAIR[who];rf=q['ruf']
    # hair behind
    bk=spikes(H_['back'],W_,t);cap_=ell(-6,-34,82,74);G.group([(p,s['hr']) for p in bk]+[(cap_,s['hr'])],[(p_,s['hl']) for p_ in [tube([(-52+i*22,-104+6*i%9),(-66+i*20,-76)],[2,7]) for i in range(4)]])
    # ears
    for sg in(-1,1):
        if sg*yw<.75: G.group([(blob([(sg*66-X*.7,-14),(sg*84-X*.7,-18),(sg*82-X*.7,8),(sg*66-X*.7,22)]),s['sk'])],[(ell(sg*74-X*.7,2,7,12),s['sd'])],lw=lw*.8)
    fc=blob([(-68+X*.2,-40),(-70+X*.1,4),(-54+X*.4,48),(-20+X*.8,82+Y*.4),(4+X*.9,92+Y*.5),(26+X*.8,80+Y*.4),(58+X*.3,46),(70+X*.1,4),(68+X*.2,-40),(40,-78),(-40,-78)])
    # the dark side: a hard edge from the brow to the chin
    G.group([(fc,s['sk'])],[(blob([(46+X*.5,-90,0),(34+X*.8,-30),(50+X*.7,6),(30+X*.9,40),(14+X*.9,100,0),(120,110,0),(120,-90,0)]),s['sd']),(blob([(-90,-90,0),(90,-90,0),(86,-34),(40,-30),(0,-22),(-40,-30),(-90,-34)]),s['sd'],.85)])
    # eyes: a wedge of lash, a tall iris
    for sg in(-1,1):
        ex=X+sg*31*(1-.14*max(0,sg*yw));ey=2+Y;k=q['eye']*(1-.16*max(0,sg*yw));o=1-q['lid']
        c.save();c.translate(ex,ey);c.scale(sg*k,k)
        if o<.08: F(c,blob([(-20,4,0),(0,9),(22,0,0),(0,13)]),IK);c.restore();continue
        E=blob([(-20,-4*o-1),(-8,-17*o),(12,-17*o),(23,-6*o),(17,11),(0,15),(-15,10)]);F(c,E,'#FFFDF4')
        def in_():
            u=sg*q['px']*11-2;v=q['py']*8-1;r=q['pr'];F(c,ell(u,v,11.5*r,15*r),s['iris2']);F(c,ell(u,v+4,8.5*r,9*r),s['iris']);F(c,ell(u,v,5*r,7.5*r),IK);F(c,ell(u-sg*4.5*r,v-6*r,4.2*r,4.8*r),'#FFFFFF');F(c,ell(u+sg*4*r,v+7*r,2.*r,2.2*r),'#FFFFFF')
            F(c,blob([(-26,-24,0),(26,-24,0),(26,-10*o),(4,-11*o),(-24,-4*o)]),s['sd'],.55)
        inside(c,E,in_);F(c,blob([(-24,0,0),(-20,-9*o),(-8,-20*o),(12,-21*o),(26,-10*o),(36,-15*o,0),(28,-1),(23,-5*o),(12,-14*o),(-8,-13*o),(-18,-3)]),IK);ln(c,[(16,14),(2,17),(-10,14)],2.6);c.restore()
        # brow
        g=q['ang'];yb=-30+Y-q['brow']*8;c.save();c.translate(ex,yb);c.scale(sg,1);c.rotate(math.degrees(-g*.62)*-1 if False else math.degrees(g*-.0));P=[(-26,6+g*15,0),(-14,-4+g*9),(12,-9-g*6),(32,-3-g*11,0),(12,1-g*3),(-12,8+g*10)];F(c,blob(P),s['hr'] if who!='opa' else '#CFC8E0');who=='opa' and eg(c,blob(P),3.4);c.restore()
        if q['fire']: F(c,ell(ex,ey,5*q['fire'],5*q['fire']),'#FFFFFF')
    # nose, plaster
    F(c,blob([(X*1.5+2,22+Y,0),(X*1.5+12,34+Y),(X*1.5-4,37+Y,0),(X*1.5+2,32+Y)]),s['sd'])
    if who=='nino': G.group([(move(rrect(-19,-7,38,14,5),X*1.35-2,24+Y,-.16),'#F9DDB4')],[(rrect(X*1.35-9,14+Y,14,20,2),'#E9B987')],lw=lw*.5)
    if who=='opa': G.group([(blob([(X*1.2,40+Y),(X*1.2+22,38+Y),(X*1.2+46,54+Y),(X*1.2+66,48+Y,0),(X*1.2+40,72+Y),(X*1.2+8,60+Y),(X*1.2,56+Y),(X*1.2-8,60+Y),(X*1.2-40,72+Y),(X*1.2-66,48+Y,0),(X*1.2-46,54+Y),(X*1.2-22,38+Y)]),s['hr'])],[(tube([(X*1.2-60,66+Y),(X*1.2,60+Y),(X*1.2+60,66+Y)],[6,8,6]),'#B9B2D2')],lw=lw*.8)
    # mouth
    mx,my=X*1.15,56+Y;m=q['m'];o=q['mo']
    if who=='opa': my+=12
    if m=='shut': F(c,blob([(mx-17,my,0),(mx,my-3),(mx+18,my+2,0),(mx,my+1)]),IK)
    elif m=='smirk': F(c,blob([(mx-14,my+2,0),(mx+4,my+3),(mx+24,my-9,0),(mx+6,my+7)]),IK)
    elif m=='grit':
        p=blob([(mx-24,my-7,0),(mx,my-9),(mx+25,my-9,0),(mx+20,my+9),(mx,my+12),(mx-19,my+10)]);F(c,p,'#FFFDF4');inside(c,p,lambda:([ln(c,[(mx-24+i*8,my-14),(mx-24+i*8,my+16)],2.2) for i in range(7)],ln(c,[(mx-30,my+1),(mx+30,my+1)],2.2)));eg(c,p,4.4)
    elif m=='shout':
        h=30*o+6;p=blob([(mx-20-6*o,my-10,0),(mx,my-13),(mx+22+6*o,my-11,0),(mx+18,my+h*.6),(mx,my+h),(mx-16,my+h*.6)]);F(c,p,'#5B1030');inside(c,p,lambda:(F(c,ell(mx,my+h+2,18,h*.45),'#D8505E'),F(c,rrect(mx-40,my-22,80,17,2),'#FFFDF4')));eg(c,p,4.6)
    if m=='blow': F(c,blob([(mx+6,my-16,0),(mx+36,my-8),(mx+34,my+10),(mx+4,my+16,0)]),s['sd'])
    # hair in front, and the band
    if who=='nino':
        bd=blob([(-74,-50,0),(-30,-60),(20,-61),(74,-52,0),(74,-30,0),(20,-38),(-30,-37),(-74,-28,0)]);
        tl=[blob([(-68,-40,0),(-120+W_[0]*40,-52+8*sin(t*.5)),(-176+W_[0]*70,-30+16*sin(t*.5+1),0),(-120+W_[0]*40,-34+8*sin(t*.5)),(-68,-30,0)]),blob([(-68,-38,0),(-108+W_[0]*36,-22+8*sin(t*.5+.7)),(-150+W_[0]*60,8+16*sin(t*.5+1.8),0),(-104+W_[0]*36,-8+8*sin(t*.5+.7)),(-66,-28,0)])];G.group([(p,s['band']) for p in tl],[(move(p,0,9),s['bands']) for p in tl],lw=lw*.8);G.group([(bd,s['band'])],[(blob([(40,-70,0),(46,-20,0),(90,-20,0),(90,-70,0)]),s['bands'])],lw=lw*.8)
        fr=spikes([(a,b,c_,d,e+X*.6,f_,g) for a,b,c_,d,e,f_,g in H_['front']],W_,t,2.);cr=blob([(-78,-58,0),(-66,-86),(-46,-100),(-10,-110),(30,-106),(62,-84),(78,-54,0),(40,-72),(0,-76),(-40,-70)]);G.group([(cr,s['hr'])]+[(p,s['hr']) for p in fr],[(tube([(-40,-90),(-8,-98),(28,-90)],[4,9,4]),s['hl'])]+[(tube([((a+c_)/2,(b+d)/2+6),(lerp((a+c_)/2,e+X*.6,.5),lerp((b+d)/2,f_,.6))],[5,1.5]),s['hl']) for a,b,c_,d,e,f_,g in H_['front'][:3]],lw=lw*.8)
    else:
        fr=spikes(H_['front'],W_,t,2.);cr=blob([(-76,-40),(-64,-84),(-10,-108),(44,-98),(76,-56),(74,-44),(34,-66),(-30,-66)]);G.group([(cr,s['hr'])]+[(p,s['hr']) for p in fr],[(tube([(-60,-46),(-10,-66),(50,-56)],[5,9,5]),'#B9B2D2')],lw=lw*.8)
    if q['sweat']: u=q['sweat'];p=blob([(60+30*u,-20-30*u,0),(70+30*u,-2-30*u),(60+30*u,8-30*u),(50+30*u,-2-30*u)]);F(c,p,'#CFF0FA');eg(c,p,3.6)
    c.restore()
# ------------------------------------------------------------------ a body made of long bones. J: joints with their thickness, near things are big
def limb(c,G,P,parts,dk,L=(10,12),lw=None,root=None):
    """P: [(x,y,r)..]; parts: [(from,to,colour,shadow,extra width)] along it"""
    pts=[p[:2] for p in P];rs=[p[2] for p in P];Q=spline(pts,6.);n=len(Q);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];u=d/d[-1];R=np.interp(u,np.linspace(0,1,len(rs)),rs);o=[];sd=[]
    for a,b,cl,cs,w in parts:
        i,j=int(np.searchsorted(u,a)),max(int(np.searchsorted(u,a))+2,int(np.searchsorted(u,b))+1);S=Q[i:j];r=R[i:j]*w
        if len(S)<2: continue
        p=tube(S,r,False,(1,1) if a<=0 and b>=1 else (a<=0,b>=1));o.append((p,cl));sd.append((p,cl));sd.append((tube(S+np.array(L)*np.mean(r)/22.,r*.86,False),cs))
    G.group([x for x in o],sd,lw=lw,root=root)
def shoe(c,G,x,y,a,s,cl,cs,sole=False,fl=1):
    """(x,y): the ankle; a: where the toes point"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s*fl);b=blob([(-24,-18),(-30,8),(-26,26,0),(62,28,0),(70,14),(52,-2),(26,-12),(12,-26)]);G.group([(b,cl)],[(blob([(-40,8,0),(10,12),(80,10,0),(80,40,0),(-40,40,0)]),cs)],lw=G.lw/s**.5 if s>1 else G.lw);G.group([(rrect(-30,22,100,10,4),'#F6EFDF')]+[(rrect(-24+i*24,30,12,9,2),IK) for i in range(4)],lw=G.lw*.6/s**.5);[ln(c,[(14+i*11,-20+i*6),(26+i*11,-6+i*5)],5,'#F6EFDF') for i in range(3)];c.restore()
def fist(c,G,x,y,a,s,cl,cs,op=False):
    k=handp((x,y),a,'offen' if op else 'faust',s,1);G.group([(p,cl) for p in k],[(ell(x+cos(a)*20*s+8*s,y+sin(a)*20*s+12*s,16*s,14*s),cs)])
BODY=dict(sl=(0,0,20),el=(0,0,17),hl=(0,0,14),sr=(0,0,20),er=(0,0,17),hr=(0,0,14),pl=(0,0,30),kl=(0,0,24),fl=(0,0,17),pr=(0,0,30),kr=(0,0,24),fr=(0,0,17),tl=0.,tr=0.,sfl=1.,sfr=1.,al=None,ar=None,opl=False,opr=False,head=dict(),neck=20.,front='r',fll=1,flr=1,tor=1.)
def body(c,who,J,t=0,lw=6.,cape=None):
    """l is the far side, r the near one"""
    J={**BODY,**J};s=WHO[who];G=P_(c,lw);L=(11,14)
    def leg(k):
        p,kn,f=J['p'+k],J['k'+k],J['f'+k];ft=J['t'+k];sf=J['sf'+k];fl_=J['fl'+k];limb(c,G,[p,kn,f],[(.0,1.,s['sk'],s['sd'],1.),(.66,1.,s['sk2'],s['sk2s'],1.12),(.62,.69,s['st'],s['sts'],1.22),(.0,.40,s['so'],s['sos'],1.24)],None,L);shoe(c,G,f[0],f[1],ft,sf,s['bo'],s['bos'],fl=fl_)
    def arm(k):
        a,e,h=J['s'+k],J['e'+k],J['h'+k];an=J['a'+k];an=atan2(h[1]-e[1],h[0]-e[0]) if an is None else an;fist(c,G,h[0],h[1],an,h[2]/14.*1.05,s['sk'],s['sd'],J['op'+k]);limb(c,G,[a,e,h],[(.0,1.,s['sk'],s['sd'],1.),(.0,.36,s['st'],s['sts'],1.32),(.33,.38,s['so'] if who=='nino' else s['band'],s['sos'],1.36)],None,L)
    near,far=(('r','l') if J['front']=='r' else ('l','r'));arm(far);cape and cape(c,G);leg(far)
    leg(near)
    a,b,p,q=J['sl'],J['sr'],J['pl'],J['pr'];T=blob([(a[0],a[1]-a[2]*.9),(b[0],b[1]-b[2]*.9),(b[0]+(b[0]-a[0])*.06+b[2]*.5,b[1]+b[2]*.6),(q[0]+q[2]*1.05,q[1]-6),(q[0]+q[2]*.8,q[1]+q[2]*.5),(p[0]-p[2]*.8,p[1]+p[2]*.5),(p[0]-p[2]*1.05,p[1]-6),(a[0]-(b[0]-a[0])*.06-a[2]*.5,a[1]+a[2]*.6)])
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;nx,ny=(p[0]+q[0])/2,(p[1]+q[1])/2;hd=J['head'];ha=hd.get('at',(mx,my-100));ne=tube([(mx,my),(lerp(mx,ha[0],.6),lerp(my,ha[1]+50*hd.get('s',1.),.6))],[J['neck'],J['neck']*.9]);G.group([(ne,s['sk'])],[(tube([(mx+10,my),(lerp(mx,ha[0],.6)+10,lerp(my,ha[1],.6)+16)],[J['neck']*.8]*2),s['sd'])])
    w=hypot(b[0]-a[0],b[1]-a[1]);G.group([(T,s['st'])],[(blob([(mx+w*.10,my-60,0),(mx+w*.05,(my+ny)/2),(nx-w*.05,ny+80,0),(nx+w*2,ny+80,0),(mx+w*2,my-60,0)]),s['sts']),(tube([(lerp(a[0],p[0],.42)-40,lerp(a[1],p[1],.42)),((mx+nx)/2,(my+ny)/2),(lerp(b[0],q[0],.42)+40,lerp(b[1],q[1],.42))],[w*.055,w*.055,w*.055]),s['so'] if who=='nino' else s['band'])])
    head(c,who,hd,t,lw);arm(near)
# ------------------------------------------------------------------ the place
SK=dict(day=('#FFB347','#FF7E3D','#E2483D','#A92C52','#5B1F55'),blue=('#8FE3E8','#4FB9DB','#2C82C4','#23549E','#1C2F6E'),night=('#7A5BC0','#4E3A9A','#33257A','#211858','#130E38'))
def pitch(c,cx=960.,hy=520.,sky='day',t=0,grass=('#2FA36B','#27905F','#0F4B4A'),curve=60.,stand=True,vx=None,W0=-400,W1=2320,sun=True,seed=3):
    """the ground is a planet. (cx,hy): where the horizon is highest"""
    S=SK[sky];n=len(S);F(c,rrect(W0,-600,W1-W0,2400,0),S[-1])
    for i in range(n-1,-1,-1): r=260+i*230;F(c,ell(cx,hy+40,r*1.9,r*1.05),S[i])
    if sun: F(c,ell(cx,hy-20,150,150),'#FFF1C4')
    R=random.Random(seed)
    for i in range(7):    # clouds like torn paper
        x=(R.uniform(W0,W1)+t*(1.+i*.2))%(W1-W0)+W0;y=hy-R.uniform(150,460);w=R.uniform(160,420);F(c,blob([(x-w,y,0),(x-w*.4,y-18),(x,y-34),(x+w*.5,y-14),(x+w,y+4,0),(x+w*.3,y+12),(x-w*.4,y+9)]),mixc(S[0],'#FFFFFF',.45),.85)
    yh=lambda x:hy+curve*((x-cx)/960.)**2
    if stand:   # roofs, chimneys, windows: the crowd
        x=W0;i=0
        while x<W1:
            w=R.uniform(70,150);h=R.uniform(60,150);y=yh(x+w/2);F(c,poly([(x,y+20),(x,y-h),(x+w*.5,y-h-w*.36),(x+w,y-h),(x+w,y+20)]),'#3A1B45' if i%2 else '#4C2350')
            for j in range(int(w/20)):
                for k in range(int(h/24)): on=(R.random()+.18*sin(t*.35+j*2+k+i))>.42;on and F(c,rrect(x+8+j*20,y-h+10+k*24,10,13,1),'#FFE9A6')
            x+=w-4;i+=1
    X=np.linspace(W0,W1,40);g=[(float(x),float(yh(x))) for x in X];F(c,poly(g+[(W1,1800),(W0,1800)]),grass[0]);vx=cx if vx is None else vx
    c.save();c.clipPath(poly(g+[(W1,1800),(W0,1800)]),True);[F(c,poly([(vx+(a)*30,hy-20),(vx+(a+1)*30,hy-20),(vx+(a+1)*430,1500),(vx+a*430,1500)]),grass[1]) for a in range(-14,14,2)];F(c,blob([(W0,hy+330,0),(cx-300,hy+390),(cx+500,hy+350),(W1,hy+420,0),(W1,1800,0),(W0,1800,0)]),grass[2],.35);c.restore();ln(c,g,9,'#F6F2DC')
    return yh
def goal(c,x,y,w,h,lw=7.):
    P=[(x-w/2,y),(x-w/2,y-h),(x+w/2,y-h),(x+w/2,y)];[ln(c,[(x-w/2+i*w/10,y-h),(x-w/2+i*w/10,y)],1.8,'#F6F2DC',.6) for i in range(1,10)];[ln(c,[(x-w/2,y-h+i*h/6),(x+w/2,y-h+i*h/6)],1.8,'#F6F2DC',.6) for i in range(1,6)];ln(c,P,lw*2.1);ln(c,P,lw,'#FFFDF4')
def rays(c,x,y,n,r0,t,cl='#FFFFFF',a=.9,seed=0,w=1.,R1=2300.):
    """speed, coming out of one point"""
    R=random.Random(seed+int(t//2)*17)
    for i in range(n): an=R.uniform(0,2*pi);r=r0*R.uniform(.8,1.7);d=w*R.uniform(.004,.016);F(c,poly([polar((x,y),an,r),polar((x,y),an-d,R1),polar((x,y),an+d,R1)]),cl,a)
def dash(c,n,t,y0,y1,cl='#FFFFFF',a=.85,seed=0,v=160.,sl=0.,w=(3,11),L=(260,900)):
    """speed, along the ground"""
    R=random.Random(seed)
    for i in range(n): y=R.uniform(y0,y1);l=R.uniform(*L);h=R.uniform(*w);x=2300-((R.uniform(0,3200)+t*v*R.uniform(.8,1.3))%3200);F(c,poly([(x,y),(x+l*.5,y-h/2+sl*l*.5),(x+l,y+sl*l),(x+l*.5,y+h/2+sl*l*.5)]),cl,a)
def ball(c,x,y,r,a=0.,sq=1.,sa=0.,lw=5.,hot=0.):
    """in their heads it's made of leather"""
    c.save();c.translate(x,y);c.rotate(math.degrees(sa));c.scale(sq,1/sq);c.rotate(math.degrees(a-sa));B=ell(0,0,r,r);F(c,ell(0,0,r+lw,r+lw),IK);F(c,B,'#FFFDF4')
    def in_():
        pent=lambda x_,y_,q,an:poly([polar((x_,y_),an+i*2*pi/5,q) for i in range(5)]);F(c,pent(0,0,r*.40,-pi/2),IK)
        for i in range(5): an=-pi/2+i*2*pi/5;p=polar((0,0),an,r*.96);F(c,pent(*p,r*.36,an+pi/5*0),IK);ln(c,[polar((0,0),an,r*.38),polar((0,0),an,r*.70)],r*.055);b=polar((0,0),an+pi/5,r*.72);[ln(c,[b,polar((0,0),an+z,r*.70)],r*.05) for z in(0,2*pi/5)];ln(c,[b,polar((0,0),an+pi/5,r*1.1)],r*.05)
    inside(c,B,in_);c.rotate(-math.degrees(a-sa));inside(c,B,lambda:F(c,blob([(r*.2,-r*1.5,0),(r*.66,0),(r*.1,r*.9),(-r*.7,r*1.2,0),(r*1.8,r*1.8,0),(r*1.8,-r*1.5,0)]),'#3A2A66' if not hot else '#E2483D',.40));c.restore()
def mitt(c,x,y,a,s=1.,fl=1,lw=6.,grab=0.,t=0):
    """an oven mitt, the size of a barn door"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*fl,s);G=P_(c,lw/s**.5);g=grab;b=blob([(-62,90,0),(-70,10),(-66,-70),(-30,-126),(18,-128),(52,-84),(56,-14),(52,90,0)]);th=blob([(44,30),(60,-6),(96-24*g,-50),(118-34*g,-40),(112-30*g,0),(80-10*g,50),(50,64)]);G.group([(th,'#E0423C'),(b,'#E0423C')],[(ell(-40+(i%3)*40+(20 if (i//3)%2 else 0)-10,-96+(i//3)*46,9.5,9.5),'#FFE9D0') for i in range(12)]+[(ell(92-22*g,-16,8,8),'#FFE9D0')]+[(blob([(14,-150,0),(24,-60),(6,20),(20,100,0),(140,100,0),(140,-150,0)]),'#7F1F3A',.62)]);G.group([(rrect(-74,76,138,40,10),'#F6EFDF')],[(rrect(10,70,80,60,4),'#B9A6B5')]);ln(c,[(50,34),(58,8)],6);c.restore()
def giant(c,x,y,s=1.,t=0,arms=1.,ga=0.,eyes=1.,lean=0.,look=(0.,0.),lw=6.,al=None,ar=None,rim='#FF7E3D'):
    """the keeper: a mountain with two eyes. (x,y) between its feet"""
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(math.degrees(lean));br=6*sin(t*.12);D='#2A1838';D2='#1B0F26';G=P_(c,lw/s**.5)
    b=blob([(-150,0,0),(-170,-150),(-250,-330-br),(-216,-450-br),(-110,-500-br),(110,-500-br),(216,-450-br),(250,-330-br),(170,-150),(150,0,0),(40,0,0),(24,-110),(0,-130),(-24,-110),(-40,0,0)]);G.group([(b,D)],[(blob([(-300,-600,0),(-196,-420),(-150,-160),(-120,20,0),(-300,20,0)]),rim,.9)])
    hd=blob([(-84,-500-br),(-96,-570-br),(-70,-650-br),(0,-676-br),(70,-650-br),(96,-570-br),(84,-500-br),(0,-470-br)]);cap=blob([(-98,-598-br),(-80,-668-br),(0,-704-br),(80,-668-br),(98,-598-br),(40,-612-br),(-40,-612-br)]);bk=blob([(-60,-690-br,0),(-120,-716-br),(-150,-690-br),(-96,-650-br,0)])
    G.group([(hd,D2)],[(blob([(-120,-700-br,0),(-76,-600-br),(-80,-480-br,0),(-140,-480-br,0)]),rim,.9)]);G.group([(cap,'#3E8E7E'),(bk,'#3E8E7E')],[(blob([(-10,-730-br,0),(10,-640-br),(0,-590-br,0),(140,-590-br,0),(140,-730-br,0)]),'#1F5552')])
    if eyes>0: [ (F(c,blob([(sg*14+look[0]*10,-560-br+look[1]*8,0),(sg*36+look[0]*10,-578*1.-br+look[1]*8+(1-eyes)*14),(sg*66+look[0]*10,-584-br+look[1]*8+(1-eyes)*18,0),(sg*44+look[0]*10,-552-br+look[1]*8)]),'#FFF1C4')) for sg in(-1,1)]
    for sg,h in((-1,al or (-330,-300)),(1,ar or (330,-300))):
        S=(sg*200,-420-br);e,w,_=ik(S,h,190,180,sg*-1*(1 if h[1]>-420 else -1),1.4);G.group([(tube([S,e,w],[62,50,42]),D)],[(tube([add(S,(-26,-22)),add(e,(-22,-20)),add(w,(-18,-16))],[24,18,14]),rim,.85)],root=[(S[0],S[1],50)]);mitt(c,w[0],w[1],atan2(w[1]-e[1],w[0]-e[0])+pi/2+sg*.15,.95,-sg,lw,ga,t)
    c.restore()
if __name__=='__main__':
    S=skia.Surface(2400,1900);c=S.getCanvas()
    c.save();c.clipRect(skia.Rect.MakeWH(1920,1080));pitch(c);goal(c,1500,560,300,150);giant(c,1500,640,.42)
    # running to the right, near leg forward
    run=dict(sl=(640,520,22),el=(560,600,18),hl=(640,650,15),sr=(700,540,26),er=(800,600,21),hr=(860,500,18),pl=(560,740,32),kl=(440,820,26),fl=(300,760,18),pr=(610,750,38),kr=(780,770,31),fr=(800,930,22),tl=2.4,tr=.35,sfl=1.,sfr=1.3,head=dict(at=(760,420),s=1.,yaw=.7,m='grit',tilt=.08,ang=.9))
    body(c,'nino',run,0);ball(c,1010,960,52,.4);c.restore()
    c.save();c.translate(1920,0);c.clipRect(skia.Rect.MakeWH(480,1080));F(c,rrect(0,0,480,1080,0),'#E2483D');rays(c,240,300,60,200,0,'#FF7E3D');head(c,'nino',dict(at=(240,290),s=1.9,yaw=.25,m='shut',ang=.8));head(c,'opa',dict(at=(250,800),s=1.7,yaw=-.35,m='smirk',ang=.3));c.restore()
    c.save();c.translate(0,1100);F(c,rrect(0,0,2400,800,0),'#23549E');head(c,'nino',dict(at=(260,360),s=1.9,yaw=.6,m='shout',mo=1.,ang=.9,eye=1.1));mitt(c,760,420,0,2.);mitt(c,1200,420,.3,2.,-1,grab=1.);[ball(c,1560+i*200,300,80,i*.6,1+.25*i,.3) for i in range(3)];head(c,'nino',dict(at=(1700,600),s=1.2,yaw=-.5,m='smirk',ang=.2,lid=.3));c.restore()
    S.makeImageSnapshot().save('/tmp/epic.jpg',skia.kJPEG)
