"""Action test. python3 film.py out.mp4 [shot ...]   or   python3 film.py sheet out.jpg shot step"""
import sys, subprocess, random
from keys import *; import cast, harbour as hb
GY=985
def lerp(a,b,t): return a+(b-a)*t
def seg(t,a,b): return min(max((t-a)/(b-a),0),1)

class Cam:
    """world point X on the ground stands at screen (sx,sy), zoom z"""
    def __init__(s,X,sx=960,z=1.,sy=960,shake=0,t=0,roll=0):
        r=random.Random(t*7+1); s.z=z; s.cx=X-960-(sx-960)/z; s.cy=GY-540-(sy-540)/z; s.jx=r.uniform(-1,1)*shake; s.jy=(1 if t%2 else -1)*shake*.8; s.roll=roll
    def open(s, back=True):
        p=Pen(1920,1080,'#0b1418'); p.lw=4.2; p.c.save(); p.c.translate(s.jx,s.jy)
        if s.roll: p.c.translate(960,540); p.c.rotate(s.roll); p.c.scale(1.06+.012*abs(s.roll),1.06+.012*abs(s.roll)); p.c.translate(-960,-540)
        if back: s.layer(p,('sky','far','mid','ground'))
        p.push(960,540,s.z); p.m[-1]=p.m[-1]@np.array([[1,0,-960-s.cx],[0,1,-540-s.cy],[0,0,1.]]); return p
    def layer(s,p,only):
        for k,f,im in hb.layers():
            if k in only:
                c=p.c; c.save(); c.translate(960,540); c.scale(s.z,s.z); c.translate(-960-s.cx*f,-540-s.cy*(.5+.5*f)); c.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()

# ------------------------------------------------------------------ effects, all cut shapes
def tri(p,x,y,a,l,w,c,al=1):
    ca,sa=math.cos(a),math.sin(a); p.fill([(np.array([[x-sa*w,y+ca*w],[x+ca*l,y+sa*l],[x+sa*w,y-ca*w]]),True)],c,al)
def rays(p,x,y,n,r0,r1,w,c,seed=0,al=1,inward=False):
    """long thin wedges around a point; inward: they thin out towards it"""
    r=random.Random(seed)
    for i in range(n):
        a=2*math.pi*(i+r.random()*.8)/n; q=r0*r.uniform(.9,1.5); l=r1*r.uniform(.6,1.1); ca,sa=math.cos(a),math.sin(a)
        if inward: tri(p,x+ca*(q+l),y+sa*(q+l),a+math.pi,l,w*r.uniform(.5,1.4),c,al)
        else: tri(p,x+ca*q,y+sa*q,a,l,w*r.uniform(.5,1.4),c,al)
def star(p,x,y,r,c,n=9,k=.45,rot=0,line=True):
    P=[(x+math.cos(rot+math.pi*i/n)*r*(1 if i%2==0 else k)*(1+.22*math.sin(i*2.7)),y+math.sin(rot+math.pi*i/n)*r*(1 if i%2==0 else k)*(1+.22*math.sin(i*2.7))) for i in range(2*n)]
    q=[(np.array(P+[P[0]]),True)]; p.fill(q,c); line and p.line(q,1.1)
def puff(p,x,y,r,u,c='#9dbdb3',cs='#6a948d',seed=0):
    """dust: flat, no line, torn edge; grows, breaks, is gone. u 0..1"""
    if u<0 or u>=1: return
    g=random.Random(seed); s=r*(.55+.95*out(u)); k=1-ease(seg(u,.3,1)); B=[]
    for i in range(6):
        a=-math.pi*(i+.5)/6+g.uniform(-.2,.2); d=s*g.uniform(.45,.95)*(.35+u); q=s*g.uniform(.34,.55)*k; X,Y=x+math.cos(a)*d*1.6,y+math.sin(a)*d*.62
        if q<3: continue
        B.append([(X+math.cos(2*math.pi*j/9+i)*q*g.uniform(.72,1.15)*1.25,min(Y+math.sin(2*math.pi*j/9+i)*q*g.uniform(.62,1.),y+12)) for j in range(9)])
    for P in B: p.fill([(np.array([(a+q*.0+6,b+9) for a,b in P]+[(P[0][0]+6,P[0][1]+9)]),True)],cs)
    for P in B: p.fill([(np.array(P+[P[0]]),True)],c)
def shards(p,t,x,y,n,seed,cols,v=30,g=2.9,spread=1.25,size=(26,90),floor=GY):
    """splinters: t in frames since the hit"""
    if t<0: return
    r=random.Random(seed)
    for i in range(n):
        a=-math.pi/2+r.uniform(-spread,spread); s=v*r.uniform(.45,1.15); X=x+r.uniform(-60,60)+math.cos(a)*s*t; Y=y+math.sin(a)*s*t+.5*g*t*t; w=r.uniform(*size); h=w*r.uniform(.16,.34); rot=r.uniform(0,360)+t*r.uniform(-34,34)
        if Y>floor+30 and t>4: continue
        with p.push(X,Y,1,rot=rot):
            q=f"M {-w*.5},{-h*.5} L {w*.36},{-h*.6} L {w*.55},{-h*.1} L {w*.4},{h*.5} L {-w*.42},{h*.45} L {-w*.56},{h*.05} Z"; p.fill(q,cols[i%len(cols)]); p.line(q,.8)

WOOD=(hb.B['ground_l'],hb.B['ground'],'#5b8a86')
def aim(X,k,wx,wy,r): return ((X-wx)/k,(wy-GY)/k,r)          # world point -> claw of a monster that looks left

def monster(p,X,claw,open_=28,k=.86,y=GY,arm=True,lampdir=8,guard=0,sy=None,rot=0):
    with p.push(X,y,-k,sy or k,rot=rot): cast.dredger(p,open_=open_,claw=claw,arm=arm,lampdir=lampdir,guard=guard)

# ------------------------------------------------------------------ 0  two different boots
def s0(t):
    X=1340; cam=Cam(X,930,lerp(6.6,7.2,t/11),840,0,t); p=cam.open()
    p.c.save(); p.c.resetMatrix(); p.c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Color=col('#0c1d24',.42))); p.c.restore()
    p.fill(f"M {X-260},{GY-24} L {X+120},{GY-60} L {X+270},{GY-20} L {X+230},{GY+40} L {X-240},{GY+60} Z",C['lamp'],.34)
    s=ease(seg(t,2,11)); hb.shadow(p,X-6,GY+4,120,18,lean=-.4)
    x=lerp(X+330,X-300,s)                                                     # the claw's shadow, with its teeth, takes the light away
    p.fill(f"M {X+330},{GY-90} L {x+40},{GY-80} L {x+66},{GY-56} L {x},{GY-44} L {x+48},{GY-22} L {x-26},{GY-8} L {x+36},{GY+12} L {x-40},{GY+30} L {x+30},{GY+60} L {X+330},{GY+90} Z",hb.B['front'],.80)
    b=0 if t<7 else (1 if t%2 else -1)*1.2
    with p.push(X+b,GY,.66,.66*(1-.06*ease(seg(t,6,9)))): wick(p,arm=12+2*math.sin(t*1.9),mood=1)
    return p

# ------------------------------------------------------------------ 1  the claw comes down
def beam(p,x0,y0,x1,y1,w,a=.30):
    """the lamp eye is a searchlight: one hard cone and its pool on the planks"""
    p.fill(f"M {x0},{y0-26} L {x0},{y0+34} L {x1-w*.9},{y1+26} L {x1+w},{y1-20} Z",C['lamp'],a); p.fill(f"M {x0},{y0} L {x0},{y0+30} L {x1-w*.5},{y1+18} L {x1+w*.35},{y1-10} Z",C['lamp'],a*.7)
    p.fill(f"M {x1-w},{y1+4} L {x1-w*.6},{y1-20} L {x1+w*.5},{y1-24} L {x1+w*1.05},{y1-4} L {x1+w*.6},{y1+24} L {x1-w*.5},{y1+30} Z",C['lamp'],a*1.5)

def s1(t):
    hit=11; X=1340; K=1.0; MX=2300; sh=0 if t<hit else 26*math.exp(-(t-hit)*.28)
    cam=Cam(1560,850,1.03+.05*ease(seg(t,0,34)),1000,sh,t); p=cam.open()
    # everything outside the light is night
    p.c.save(); p.c.resetMatrix(); p.c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Color=col('#0c1d24',.42))); p.c.restore()
    up=ease(seg(t,0,8)); d=seg(t,9,hit)
    cx,cy,cr=(X+470+30*up,300-90*up,6-34*up) if t<9 else (lerp(X+420,X+70,d),lerp(220,GY-400,d**1.6),lerp(-28,84,d))
    pull=0
    if t>hit+8: pull=8*math.sin((t-hit)*1.7)*seg(t,hit+8,hit+12); cy-=abs(pull)*1.3
    lx=lerp(1010,X,ease(seg(t,0,4))) if t<12 else lerp(X,1070,ease(seg(t,15,27)))              # sweeps, finds him, loses him, finds him again
    ld=lerp(26,12,ease(seg(t,0,4))) if t<12 else lerp(12,20,ease(seg(t,15,27)))
    hx,hy=MX-K*206,GY-K*868
    beam(p,hx,hy,lx,GY,190,.30 if t>0 else .2)
    s=ease(seg(t,3,hit)); hb.shadow(p,X-10,GY+4,lerp(120,480,s),lerp(18,70,s),lean=-.2,a=.95)
    hb.shadow(p,MX-30,GY,1150,100)
    monster(p,MX,aim(MX,K,cx,cy,cr+pull*.4),k=K,open_=lerp(34,20,d) if t<hit else 13,lampdir=ld-8,guard=-8+5*math.sin(t*.5))
    if 9<=t<hit+1:         # smear of the big claw
        e=min(GY-20,cy+420); q=f"M {X+90},90 L {X+390},30 L {X+430},220 L {X+270},{e-140} L {X+60},{e} L {X-150},{e-50} L {X-80},{e-280} Z"; p.fill(q,C['must'],.96); p.fill(f"M {X+330},60 L {X+372},96 L {X+150},{e-70} L {X+80},{e-36} Z",p.ink_col); p.fill(f"M {X+100},120 L {X+150},100 L {X-20},{e-70} L {X-110},{e-70} Z",C['must_s'])
    if t>=hit:
        puff(p,X-90,GY-10,190,(t-hit)/13,seed=3); puff(p,X+190,GY-6,160,(t-hit)/12,seed=5); shards(p,t-hit,X,GY-20,20,4,WOOD,v=34)
        p.fill(f"M {X-190},{GY+6} L {X-90},{GY-16} L {X+10},{GY-6} L {X+140},{GY-18} L {X+215},{GY+8} L {X+110},{GY+26} L {X+10},{GY+16} L {X-80},{GY+30} Z",hb.B['front'])
        for k_,(a_,l_) in enumerate(((3.3,210),(2.75,150),(.35,230),(-.15,170),(1.2,120))): tri(p,X+math.cos(a_)*170,GY+6+math.sin(a_)*18,a_*(1 if abs(a_)<1.6 else 1),l_*seg(t,hit,hit+3),7,hb.B['front'])
    if t<=hit+1 and t>=hit: star(p,X,GY-60,280 if t==hit else 380,C['lamp'] if t==hit else C['wind_l'],9,rot=t)
    # Wick
    if t<8:
        b=ease(seg(t,3,7)); 
        with p.push(X,GY,.66*(1+.05*b),.66*(1-.16*b)): wick(p,arm=17+22*b+3*math.sin(t*1.8),mood=1 if t<4 else 2,dy=-7,dx=4,brow=5*b)
    elif t<18:
        u=seg(t,8,18); x=lerp(X-20,1130,out(u)*.4+u*.6); y=GY-90-210*math.sin(math.pi*min(u*1.02,1)); a=lerp(24,-34,u)
        with p.push(x,y,-.66,.66,rot=a): dive(p,1-abs(u-.4))
        if t<13: 
            for i in range(4): p.line(f"M {x+190+i*10},{y-46+i*28} L {x+330+40*(i%2)},{y-10+i*30}",1.2,c=C['wind_l'],taper=.05)
    elif t<25:
        u=seg(t,18,25); x=lerp(1130,1075,out(u))
        with p.push(x,GY,.66*(1+.12*math.sin(math.pi*u)),.66*(1-.10*math.sin(math.pi*u))): roll(p,-t*62)
        puff(p,1130,GY,60,(t-18)/8,seed=9)
    else:
        u=seg(t,25,29); q=1-.22*(1-back(u)); 
        with p.push(1066,GY,.66*(2-q),.66*q): wick(p,arm=30-13*u,mood=2 if t<31 else 1,dx=6,brow=3)
        puff(p,1050,GY,70,(t-25)/8,seed=11)
    cam.layer(p,('front',))
    # a wall of night close to us on the left, so he is trapped between two big shapes
    m,p.m=p.m,[np.eye(3)]; o=-14*seg(t,0,34); p.fill(f"M -10,1090 L -10,-10 L {150+o},-10 L {120+o},300 L {176+o},330 L {150+o},760 L {214+o},1090 Z",hb.B['front']); p.fill(f"M {120+o},300 L {176+o},330 L {150+o},760 L {138+o},760 L {156+o},342 Z",hb.B['front_l']); p.m=m
    return p

# ------------------------------------------------------------------ 2  the change
def lining(f):
    keep=dict(C); C.update(sail=C['storm'],sail_s=C['storm_s'],red=C['storm_l'],red_s=C['storm']); 
    try: f()
    finally: C.update(keep)

def s2(t):
    X=1040; k=.66
    z=lerp(2.55,2.75,seg(t,0,16)) if t<17 else lerp(2.75,1.42,ease(seg(t,18,31))) if t<36 else 1.12
    sh=0
    if t in(37,38,39): sh=22-6*(t-37)
    if 45<=t<50: sh=18-4*(t-45)
    cam=Cam(X,880 if t<36 else 850,z,1010 if t<36 else 985,sh,t); p=cam.open(back=not 36<=t<=37)
    def me(f,sx=1.,sy=1.,dy=0,rot=0):
        with p.push(X,GY+dy,k*sx,k*sy,rot=rot): f()
    if t<36: hb.shadow(p,X,GY+3,lerp(200,460,seg(t,22,34)),40,lean=-.5,a=.8)
    if t<6: u=back(seg(t,0,5)); me(lambda:grab(p,u),1-.04*u,1+.05*u)
    elif t<8: me(lambda:hooded(p,1),1.16,.74)
    elif t<10: me(lambda:hooded(p,1),.95,1.07 if t==8 else 1.02)
    elif t<17:                                 # hold: a sack with two boots
        w=1.10 if t==10 else .97 if t==11 else 1; tap=12*(t in(13,15)); 
        me(lambda:bag(p,'tri','sq',.06*math.sin(t*.9),bootrot=tap),w,2-w)
    elif t<22: u=ease(seg(t,17,21)); me(lambda:bag(p,'tri','sq',u),1-.12*u+.03*(t%2),1+.02*(t%2))
    elif t<32:                                 # three gulps of wind
        # something in there fights its way out: one corner, then the other side
        if t<24: a,b,u='sq','pear',back(seg(t,22,23.5))
        elif t<26: a,b,u='pear','pr',back(seg(t,23.4,25))
        elif t<28: a,b,u='pr','rnd',back(seg(t,25.4,27))
        elif t<30: a,b,u='rnd','rl',back(seg(t,27.4,29))
        else: a,b,u='rl','full',back(seg(t,29.4,31))
        lift=lerp(0,60,seg(t,25,32)); me(lambda:bag(p,a,b,u,bootrot=34*math.sin(t*1.6)*seg(t,24,28)),1+.02*(-1)**t,1-.02*(-1)**t,-lift)
        v=seg(t,22,31); rays(p,X,GY-230,20,280+90*v,520,7,C['wind_l'],seed=t,al=.8,inward=True)
    elif t<36:                                 # wrong way round: the lining outside, the boots on top
        s=[(1.05,.98),(1.16,.86),(.90,1.10),(.62,.70)][t-32]
        def f():
            with p.push(0,-380,s[0],-s[1]): p.m[-1]=p.m[-1]@np.array([[1,0,0],[0,1,380],[0,0,1.]]); lining(lambda:bag(p,'full','rnd',.3 if t<35 else 1,bootrot=40*(-1)**t,bootscale=1.5))
        me(f,1,1,-60); rays(p,X,GY-330,30,260 if t<35 else 170,640,10,C['wind_l'],seed=t,inward=True)
    elif t==36:                                # two flat frames
        p.c.clear(col(C['red'])); x,y=p.pts(np.array([[X,GY-330.]]))[0]
        q=Pen.__new__(Pen); m,p.m=p.m,[np.eye(3)]; rays(p,x,y,26,120,1700,46,C['sail'],seed=5); star(p,x,y,330,p.ink_col,8,.42,.3,False); star(p,x,y,150,C['lamp'],8,.42,.5,False); p.m=m
    elif t==37:
        p.c.clear(col('#0d1319')); m,p.m=p.m,[np.eye(3)]; rays(p,870,470,30,330,1500,30,C['wind_s'],seed=8,inward=True); p.m=m
        p.sil=C['sail']
        with p.push(X,GY+40,1.34,1.26): boot(p,1.4); cast.gale(p,na=-120,nf=30,fa=-60)
        p.sil=None
    else:
        SL=45; u=t-38; s=1+.30*math.exp(-u*.45)*math.cos(u*1.1); q=1-.24*math.exp(-u*.45)*math.cos(u*1.1); a=out(seg(t,38,45)); slap=t-SL
        h=0 if slap<0 else math.exp(-slap*.34)*math.cos(slap*.75)               # how far his chest is knocked in
        fl=.7*math.sin(t*.75)*(.5+.5*math.exp(-max(0,t-38)*.1))+1.4*h
        hb.shadow(p,X-20,GY+6,440,64)
        W=lambda P: np.c_[P[:,0]-np.where(P[:,1]<0,1,0)*(150*h*np.exp(-((P[:,1]+480)/170)**2)+.05*h*-P[:,1]), P[:,1]]
        eye=0 if slap<5 else .5 if slap==5 else 1; brow=lerp(-.2,1,ease(seg(slap,8,11)))
        with p.push(X,GY,.90*s,.90*q,warp=W):
            boot(p,1.4); cast.gale(p,eye=eye,brow=brow,mouth=3 if 0<=slap<4 else 0 if slap<10 else 1,patch=0 if slap<0 else 1+.45*math.exp(-slap*.9),prot=0 if slap<0 else 12*math.exp(-slap*.5)*math.cos(slap*1.4),na=-95*(1-a)+64*h-12*seg(slap,8,12),nf=24*(1-a)+30*h-18*seg(slap,8,12),fa=-46*(1-a)-58*h,ff=-30*h,flap=fl,head=(-46*h,-30*(1-a),-16*h+3*math.sin(t*.33)))
            if -4<=slap<0:                     # the patch arrives last, from behind the camera side
                v=seg(t,SL-5,SL); x,y=lerp(-1250,60,v),lerp(-900,-486,v)-150*math.sin(math.pi*v)
                with p.push(x,y,1.1+.5*v,1.0-.1*(1-v),rot=-430*(1-v)): cast.face(p,0,0,0)
                p.line(f"M {x-330},{y-90} L {x-110},{y-20}",1.8,c=C['wind_l'],taper=.05); p.line(f"M {x-280},{y+20} L {x-110},{y+30}",1.6,c=C['wind_l'],taper=.05)
        if slap in(0,1):
            with p.push(X,GY,.90,.90): star(p,150,-486,210+80*slap,C['wind_l'],11,.60,.2*slap)
            with p.push(X,GY,.90*s,.90*q,warp=W), p.push(128,-486,1.42-.2*slap): cast.face(p,0,0,3)
        if t<47: x,y=p.pts(np.array([[X,GY-420.]]))[0]; m,p.m=p.m,[np.eye(3)]; rays(p,x,y,26,lerp(430,900,seg(t,38,44)),700,12*(1-seg(t,38,47)),C['wind_l'],seed=t); p.m=m
        puff(p,X-120,GY,170,(t-38)/12,seed=2); puff(p,X+140,GY,170,(t-38)/12,seed=6)
        shards(p,t-38,X,GY-10,9,8,WOOD,v=20)
    cam.layer(p,('front',)) if t>=38 else None
    return p

# ------------------------------------------------------------------ 3  the catch
NA=(-12,-16,20,1.46); FA=(-26,80,22,1.2); CL=(470,290,5)
def s3(t):
    hit=4; u=out(seg(t,hit,24)); X=lerp(1240,960,u); sh=0 if t<hit else 24*math.exp(-(t-hit)*.22)+(4 if t>24 else 0)
    cam=Cam(lerp(1500,1300,u),930,1.06+.10*ease(seg(t,8,34)),985,sh,t,roll=-1.5*seg(t,4,20)); p=cam.open()
    MX=lerp(2330,1990,u) if t>=hit else 2330; j=(1 if t%2 else -1)*(3 if t>22 else 0)
    hb.shadow(p,X,GY+6,440,64); hb.shadow(p,MX-30,GY,900,90)
    lean=lerp(0,-.27,seg(t,hit,hit+3)) if t<24 else lerp(-.27,.10,ease(seg(t,25,33)))
    W=lambda P: np.c_[P[:,0]-lean*P[:,1]*np.clip(-P[:,1]/700,0,1.2), P[:,1]]
    d=seg(t,0,hit); wx=lerp(2100,X+CL[0],d)+j; wy=GY-CL[1]; o=30+3*math.sin(t*2)*(t>hit)
    # skid marks and squeaking boot
    if t>hit:
        p.fill(f"M {X+20},{GY-4} L 1262,{GY-10} L 1250,{GY+6} L {X+20},{GY+10} Z",hb.B['ground_d'],.95); p.fill(f"M {X+40},{GY+1} L 1200,{GY-3} L {X+40},{GY+6} Z",hb.B['front'],.8)
    g=dict(eye=1 if t<hit+1 or t>=25 else -1,brow=1,mouth=2 if t<27 else 1,flap=math.sin(t*.95)*(1.2 if t<25 else .6),head=(lerp(0,-34,seg(t,4,8))+lerp(0,40,seg(t,25,33)),0,lerp(0,-9,seg(t,4,8))+lerp(0,12,seg(t,25,33))))
    arm=ease(seg(t,0,hit))
    na,nf,nh,ns=lerp(10,NA[0],arm)+j,lerp(0,NA[1],arm),lerp(0,NA[2],arm),lerp(1,NA[3],arm); fa,ff,fh=lerp(-20,FA[0],arm)-j,lerp(-20,FA[1],arm),lerp(0,FA[2],arm)
    monster(p,MX,aim(MX,.86,wx,wy,CL[2]),open_=o,arm=False,lampdir=8+lerp(0,8,seg(t,24,32)),guard=8*math.sin(t*.9))
    with p.push(X,GY,.92,warp=W): 
        boot(p,1.4); cast.gale_far(p,fa,ff,fh,FA[3],1); cast.gale(p,arms=False,**g)
    with p.push(MX,GY,-.86,.86): cast.dredger_arm(p,o,aim(MX,.86,wx,wy,CL[2]))
    if t<hit:
        x=wx; p.fill(f"M {x+40},{wy-150} L {x+760},{wy-60} L {x+900},{wy+20} L {x+700},{wy+80} L {x+20},{wy+140} Z",C['must'],.9); p.fill(f"M {x+80},{wy-60} L {x+700},{wy-20} L {x+80},{wy+10} Z",p.ink_col); p.fill(f"M {x+80},{wy+60} L {x+640},{wy+40} L {x+60},{wy+110} Z",C['must_s'])
    with p.push(X,GY,.92,warp=W): cast.gale_far(p,fa,ff,fh,FA[3],2); cast.gale_plate(p,g['flap']); cast.gale_near(p,na,nf,nh,ns)
    if hit<=t<hit+3: star(p,X+230,wy,[300,400,250][t-hit],[C['lamp'],C['wind_l'],C['lamp']][t-hit],11,.5,t)
    if t>hit+1:                    # the boot ploughs up the planks behind it
        g_=random.Random(77); n=int(3+9*out(seg(t,hit,22)))
        for i in range(n):
            l=g_.uniform(70,150); x=X-52-g_.uniform(0,90)-i*4; y=GY-8-g_.uniform(0,16)-i*5.5; r=-24-g_.uniform(0,52)+(4*(-1)**(t+i) if t<24 else 0)
            with p.push(x,y,1,rot=r):
                o=f"M {-l*.5},-9 L {l*.42},-11 L {l*.52},-2 L {l*.44},8 L {-l*.44},10 L {-l*.56},1 Z"; p.fill(o,WOOD[i%3]); p.fill(f"M {-l*.6},2 L {l*.6},1 L {l*.6},14 L {-l*.6},14 Z",hb.B['ground_d'],clip=o); p.line(o,.8)
    if t>=hit:
        for i in range(4): puff(p,lerp(1240,960,out(seg(4+i*4,hit,24)))+110,GY+4,60,(t-4-i*4)/9,seed=20+i)
        if t<24:
            for i in range(7): y=GY-700+i*92; p.line(f"M {X+250+90*(i%3)},{y} L {X+520+140*(i%2)},{y+8}",1.3,c=C['wind_l'],taper=.05)
            m=random.Random(t)
            for i in range(5): tri(p,X-20,GY-8,-math.pi+m.uniform(-.1,.7),m.uniform(50,130),4,C['lamp'])
    cam.layer(p,('front',)); return p

# ------------------------------------------------------------------ 4  the spin and the hit
def towel(P,v,t):
    """the monster hangs on its claw like a wet towel: the further from the hand, the later it follows"""
    ox,oy=250,-430; dx,dy=P[:,0]-ox,P[:,1]-oy; d=np.clip(np.hypot(dx,dy)/900,0,1.3); a=-(1.05*v+.12*math.sin(t*1.9))*d**1.4; c,s=np.cos(a),np.sin(a); st=1+.28*v*d
    return np.c_[ox+(dx*c-dy*s)*st, oy+(dx*s+dy*c)*st]
TURNS=[0,13,23,31,38,44]                       # half turns, faster and faster
def s4(t):
    X=1000
    if t>=47: return smash(t-47)
    i=max(j for j,a in enumerate(TURNS) if a<=t) if t<44 else 4; A=math.pi*(i+((t-TURNS[i])/(TURNS[i+1]-TURNS[i]) if i else ((t/13)**2.2))) if t<44 else math.pi*5
    v=seg(t,0,38); z=lerp(1.06,.92,ease(seg(t,0,16))); cam=Cam(1080,900,z,985,3+9*v,t,roll=-5*ease(seg(t,4,16))+3.0*math.sin(A)*v); p=cam.open()
    ca,sa=math.cos(A),math.sin(A); k=.80*(1+.42*sa); R=lerp(1010,700,ease(seg(t,0,7))) if t<7 else lerp(700,760,v); mx,my=X+ca*R,GY-lerp(0,300,ease(seg(t,3,24)))+90*sa
    rot=ca*lerp(0,-58,ease(seg(t,3,22))); fl=-1 if ca>=0 else 1; wd=max(.38,abs(ca)); st=1+.35*v
    hb.shadow(p,X,GY+6,460,66); hb.shadow(p,mx,GY+10,620*(1+.3*sa),70,a=.6)
    def mon():
        bend=.00052*v*(1.0)
        with p.push(mx,my,1,rot=rot):
            with p.push(0,0,fl*k*wd*st,k*(1-.10*v),warp=(lambda P: towel(P,v,t)) if v>.05 else None):
                q=(np.linalg.inv(p.m[-1])@(p.m[-3]@np.array([X+(1 if ca>=0 else -1)*330*max(.25,abs(ca)),GY-lerp(290,400,ease(seg(t,3,12))),1.])))
                cast.dredger(p,open_=20,claw=(float(np.clip(q[0],240,900)),float(np.clip(q[1],-900,-120)),-rot*.0+math.degrees(math.atan2(0,1))+abs(rot)*1.0),lampdir=-20+30*math.sin(t),guard=20*math.sin(t*1.3))
    def ribbon(front):
        # one smear per half turn, in the colours of the monster
        n=26; w0=A-1.5*v-.5
        for c,o,w in ((C['must'],-270,230),(p.ink_col,-190,40),(C['must_s'],-400,90),(p.ink_col,-330,26)):
            up,dn=[],[]
            for q in range(n+1):
                a=w0+(A-w0)*q/n
                if (math.sin(a)>=0)!=front: 
                    if len(up)>2: P=np.array(up+dn[::-1]+[up[0]]); p.fill([(P,True)],c,.95)
                    up,dn=[],[]; continue
                s=.80*(1+.42*math.sin(a)); x=X+math.cos(a)*R; y=GY-300*ease(seg(t,3,24))+90*math.sin(a)+o*s; e=w*s*(q/n)**.8*.5; up.append((x,y-e)); dn.append((x,y+e))
            if len(up)>2: P=np.array(up+dn[::-1]+[up[0]]); p.fill([(P,True)],c,.95)
    if t>9: ribbon(False)
    if sa<0 and t<44: mon()
    # the storm in the middle
    if t<6:
        b=math.sin(math.pi*t/6)
        with p.push(X,GY,.92*(1-.10*b),.92*(1+.08*b),warp=lambda P: np.c_[P[:,0]-.10*b*P[:,1],P[:,1]]): boot(p,1.4); cast.gale_far(p,*FA,1); cast.gale(p,brow=1,mouth=1 if t<2 else 2,arms=False,flap=1.4)
    else:
        with p.push(X,GY,.92+.04*math.sin(t*2.1)):
            boot(p,1.4); twister(p,A*180/math.pi*1.0+t*(16+22*v),v=v,t=t)
            for h0,h1 in ((8,12),(18,21),(27,30),(34,36),(41,43)):                    # the face goes past once per half turn
                if h0<=t<h1: patch_pass(p,(t-h0+.5)/(h1-h0))
        # the harbour loses small things to it
        for n,(fn,a0,rr,hh,t0,sc) in enumerate(((hat,.6,430,560,10,1.0),(lantern,2.7,520,330,14,1.0),(net,4.4,470,700,19,1.1))):
            if t>=t0:
                th=A*.8+a0+t*.10; inn=out(seg(t,t0,t0+7)); r_=lerp(1500,rr,inn); z_=math.sin(th)
                if (z_>=0) or t%2: 
                    with p.push(X+math.cos(th)*r_,GY-lerp(80,hh,inn)+60*z_,sc*(1+.35*z_),rot=t*(23+9*n)): fn(p)
    if t>9 : ribbon(True)
    if sa>=0 and t<44: mon()
    if t<6:
        with p.push(X,GY,.92): cast.gale_far(p,*FA,2); cast.gale_near(p,*NA)
    r=random.Random(t)
    for j in range(int(4+10*v)):
        y=GY-r.uniform(40,800); x=X+r.uniform(-800,800); p.line(f"M {x-170},{y+20} Q {x},{y-16} {x+170},{y+14}",1.2,c=C['wind_l'],taper=.05)
    if t>12: puff(p,X-60,GY,110,(t%8)/8,seed=t//8); puff(p,X+70,GY,110,((t+4)%8)/8,seed=50+t//8)
    if t>=44:
        q=(t-44)/3; x=lerp(1500,2500,q); y=lerp(560,430,q); p.fill(f"M {x-1000},{y+210} L {x-100},{y-120} L {x+200},{y-60} L {x+230},{y+60} L {x-60},{y+150} Z",C['must']); p.fill(f"M {x-800},{y+140} L {x+60},{y-20} L {x+60},{y+20} Z",p.ink_col); p.fill(f"M {x-700},{y+170} L {x+20},{y+70} L {x-40},{y+130} Z",C['must_s'])
    cam.layer(p,('front',)); return p

def smash(t):
    """containers and crane stay in the picture: we must see what was hit"""
    cam=Cam(2290,900,1.0,985,30*math.exp(-t*.2),t); p=cam.open(back=t>1); hx,hy=2500,500
    if t<2:
        a,b=((C['lamp'],'#10151c'),('#10151c',C['must']))[t]; p.c.clear(col(a)); m,p.m=p.m,[np.eye(3)]; x,y=1040,470
        rays(p,x,y,34,150,1700,40,b if t==0 else C['wind_s'],seed=3+t,al=1); p.m=m
        # silhouettes of the stack and the monster folded into it
        c='#10151c' if t==0 else C['sail']
        for bx,by,w,h in ((2280,560,420,250),(2420,330,380,232),(2700,560,520,250),(2800,330,420,232)):
            with p.push(bx+w/2,by+h/2,1,rot=(6 if by<400 else -3)*(1+t)): p.fill(hb.R(-w/2,-h/2,w,h),c)
        star(p,hx-60,hy,300+70*t,C['red'] if t==0 else C['red'],10,.5,.4*t,False); star(p,hx-60,hy,150,C['sail'] if t==0 else '#10151c',10,.5,.2,False)
        p.sil=C['must'] if t==0 else '#10151c'
        with p.push(hx-20,hy+330,-.62,.78,rot=26): cast.dredger(p,claw=(300,-900,-80),guard=60)
        p.sil=None; return p
    u=t
    # the stack takes the hit: a hole, and one box comes down
    star(p,hx-10,hy-20,190,hb.B['front'],9,.55,.3,False)
    v=u-2; a=min(74,2.2*v*v*.5); 
    with p.push(2440+9*v,min(330+232+.9*v*v,GY-40),1,rot=-a):
        p.shape(hb.R(-20,-232,380,232),hb.B['mid_l'],hb.R(-20,-60,380,60),hb.B['mid']); [p.fill(hb.R(14+q*34,-216,10,196),hb.B['mid_d'],.6) for q in range(10)]
    # it comes to pieces
    puff(p,hx-60,hy+80,330,(u-1)/15,seed=1); puff(p,hx+190,hy+120,280,(u-2)/15,seed=2); puff(p,hx-240,GY-40,240,(u-3)/14,seed=3)
    shards(p,u,hx-40,hy,26,9,(C['must'],C['must_s'],C['iron'],C['iron_l'],C['must_l']),v=34,size=(30,130),spread=1.7)
    for i,(vx,vy,f) in enumerate(((-24,-30,lambda:(p.push(0,0,.8),bucket(p,20),p.pop())),(-9,-40,lambda:lamp(p)),(15,-34,lambda:leg(p,(-60,-20),(40,-90),(150,40),C['iron'],C['iron_s'])),(-34,-18,lambda:leg(p,(-70,0),(30,-60),(130,50),C['iron'],C['iron_s'],.9)),(6,-26,lambda:p.shape("M -120,-60 L 60,-90 L 140,-10 L 60,70 L -110,60 Z",C['must'],"M -130,0 L 150,-10 L 150,90 L -130,90 Z",C['must_s'])))):
        with p.push(hx-40+vx*u,hy+vy*u+1.35*u*u*.5,.86,rot=u*(-17+11*i)): f()
    cam.layer(p,('front',)); return p

def lamp(p,lid=0,look=0,hatch=0):
    """the monster's eye. lid 0 open .. 1 shut; hatch 0..1: the shut lid swings up and it is hollow"""
    p.shape("M -40,-34 L 10,-64 L 70,-74 L 92,70 L 20,62 L -36,30 Z", C['iron'], "M -44,0 L 90,20 L 96,80 L -44,80 Z", C['iron_s'])
    e="M 70,-74 L 128,-88 L 152,-2 L 142,82 L 92,70 Q 74,0 70,-74 Z"; p.shape(e, C['lamp'] if not hatch else hb.B['front']); 
    if not hatch: p.fill(f"M {108+look},-30 L {132+look},-34 L {136+look},24 L {114+look},28 Z", p.ink_col, clip=e)
    y=lerp(0,118,lid)
    if hatch:
        with piv(p,74,-78,-118*hatch): p.shape("M 62,-84 L 132,-100 L 162,-4 L 150,92 L 84,80 Z", C['iron'], "M 60,20 L 160,10 L 160,100 L 60,100 Z", C['iron_s'])
    else: p.shape(f"M 56,{-90} L 134,-110 L 158,{-44+y} L 76,{-26+y} Z", C['iron'])

# ------------------------------------------------------------------ 5  scrap rains
FALL=[(3,1720,'plate'),(6,560,'leg'),(9,1900,'bucket'),(11,330,'cog'),(15,1610,'leg2'),(19,1330,'lamp')]
def s5(t):
    X=1010; sh=0; TINK=11
    for f,x,k in FALL:
        if k!='cog' and f<=t<f+4: sh=max(sh,(16 if k in('bucket','plate') else 9)*(1-(t-f)/4))
    cam=Cam(1060,930,1.02,985,sh,t); p=cam.open(); hb.shadow(p,X,GY+6,440,64)
    def piece(k):
        if k=='plate':
            q="M -170,-10 L -120,-96 L 60,-110 L 170,-40 L 150,6 L -150,8 Z"; p.shape(q,C['must'],"M -180,-40 L 180,-50 L 180,20 L -180,20 Z",C['must_s']); barnacle(p,-40,-92,20); barnacle(p,40,-100,14); p.line("M -140,-46 L 150,-56",.9)
        elif k=='leg': leg(p,(-90,-6),(-10,-96),(110,0),C['iron'],C['iron_s'])
        elif k=='leg2': leg(p,(80,-8),(0,-70),(-130,-2),C['iron'],C['iron_s'],.9)
        elif k=='bucket':
            with p.push(120,-120,1,rot=150): bucket(p,16)
        elif k=='cog':
            P=[(math.cos(math.pi*i/8)*(46 if i%2 else 62),-52+math.sin(math.pi*i/8)*(46 if i%2 else 62)) for i in range(16)]; o=[(np.array(P+[P[0]]),True)]; p.shape(o,C['iron_l'],"M -70,-50 L 70,-40 L 70,20 L -70,20 Z",C['iron']); p.fill("M -14,-52 L 0,-66 L 14,-52 L 0,-38 Z",p.ink_col)
        else:
            with p.push(0,-66,-1.15,1.15,rot=8): lamp(p,ease(seg(t,26,31)),look=lerp(0,14,seg(t,22,24)))
    def fall(f,x,k,s):
        h=7
        if t<f-h: return
        if t<f:
            u=(t-f+h)/h; y=GY-1100*(1-u**1.5); 
            with p.push(x,y,s*.92,s*1.2,rot=(1-u)*120): piece(k)
            for q in (-50,0,50): p.line(f"M {x+q},{y-420} L {x+q},{y-200}",1.4,c=C['wind_l'],taper=.05)
        else:
            u=t-f; b=abs(math.sin(u*.62))*70*math.exp(-u*.34) if k!='plate' else abs(math.sin(u*.7))*26*math.exp(-u*.4); sq=1-.30*math.exp(-u*1.1)
            hb.shadow(p,x,GY+3,250*s,30,lean=-.4)
            with p.push(x,GY-b,s*(2-sq),s*sq,rot=10*math.exp(-u*.35)*math.sin(u*.9)): piece(k)
            puff(p,x-90,GY,86,u/9,seed=int(x)); puff(p,x+90,GY,80,u/9,seed=int(x)+1)
    for f,x,k in FALL[:1]+FALL[2:3]: fall(f,x,k,1.0)
    # Gale stands in the rain of iron and does not care; every hit lifts his shoulders
    j=0
    for f,x,k in FALL:
        if t>=f and k!='cog': j+=math.exp(-(t-f)*.45)*math.cos((t-f)*1.1)
    lk=ease(seg(t,22,26)); a=ease(seg(t,6,10)); cl=math.sin(t*1.55)          # first he dusts his hands off
    th=(t-TINK)*1.25*math.exp(-max(0,t-TINK)*.02) if TINK<=t<TINK+10 else 0; hx=math.cos(th) if TINK<=t<TINK+10 else 1; hx=hx if abs(hx)>.12 else .12
    tk=math.exp(-(t-TINK)*.5)*math.cos((t-TINK)*1.2) if t>=TINK else 0; fix=ease(seg(t,18,20))*(1-ease(seg(t,21,23)))
    na=lerp(-10+11*cl,-8,a)-66*fix; nf=lerp(-26-5*cl,-16,a)-62*fix; fa=lerp(50-9*cl,14,a); ff=lerp(66+5*cl,26,a)
    eye=.05 if t in(TINK+1,TINK+2,29) else 1.15 if TINK+2<t<TINK+9 else lerp(.62,1,lk); brow=lerp(lerp(.5,-.9,seg(t,TINK,TINK+2)),-.3,lk)
    g=dict(eye=eye,brow=brow,mouth=1 if t<TINK else 3 if t<TINK+7 else 0,flap=.5*math.sin(t*.5)+.5*j,head=(20*lk,-8*j+14*lk+26*tk,3*math.sin(t*.3)+13*lk+(8*math.sin(t*1.4) if TINK<=t<TINK+10 else 0),hx),prot=5*lk)
    W=lambda P: np.c_[P[:,0]-(.10*lk*-1)*-P[:,1]*np.clip(-P[:,1]/700,0,1.2), P[:,1]]
    with p.push(X,GY,.92*(1+.02*j),.92*(1-.03*j),warp=W):
        boot(p,1.4); cast.gale_far(p,fa,ff,20 if t>8 else 40,1,1); cast.gale(p,arms=False,**g); cast.gale_far(p,fa,ff,20 if t>8 else 40,1,2); cast.gale_plate(p,g['flap']); cast.gale_near(p,na,nf,-12 if t>8 else 20)
    # a cog finds the empty hood
    if TINK-7<=t<TINK+16:
        cx,cy=X+22,GY-880*.92
        if t<TINK: u=(t-TINK+7)/7; x,y=cx,cy-700*(1-u**1.4)
        else: u=t-TINK; x=cx-31*u; y=min(cy-30*u+5.2*u*u,GY-40)
        if t in(TINK,TINK+1): star(p,cx,cy+20,90+30*(t-TINK),C['lamp'],8,.5,.3)
        if y<GY or t<TINK+16:
            with p.push(x,y,.92,rot=t*31): piece('cog')
    for f,x,k in (FALL[1],FALL[4],FALL[5]): fall(f,x,k,.92 if k!='lamp' else 1.0)
    cam.layer(p,('front',)); return p

# ------------------------------------------------------------------ 6  who was in there
def water(p,t,x,top):
    """a bucket of it falls out of the coat"""
    if t<0 or t>15: return
    y0=lerp(top,GY-10,seg(t,3,11)**1.5); y1=lerp(top,GY+4,seg(t,0,5)**1.4); w=95+14*math.sin(t*2.2)
    if y1-y0>6:
        q=f"M {x-w*.7},{y0} L {x+w*.6},{y0-12} L {x+w},{lerp(y0,y1,.4)} L {x+w*.8},{lerp(y0,y1,.7)} L {x+w*1.2},{y1} L {x-w*1.2},{y1} L {x-w*.9},{lerp(y0,y1,.6)} L {x-w},{lerp(y0,y1,.3)} Z"
        p.shape(q,C['wind'],f"M {x-w*1.4},{y0-20} L {x-w*.3},{y0-20} L {x-w*.5},{y1+10} L {x-w*1.4},{y1+10} Z",C['wind_s'])
        for i in range(3): p.line(f"M {x-30+i*36},{y0+20} L {x-24+i*34},{y1-14}",.9,c=C['wind_l'],taper=.05)
    if t>=5:
        u=seg(t,5,14)
        for i in range(9):
            a=-math.pi*(i+.5)/9; l=(210+60*(i%2))*out(u); X,Y=x+math.cos(a)*l*1.4,GY+math.sin(a)*l*.8+260*u*u; r=26*(1-u)
            if r>3 and Y<GY+10: P=f"M {X},{Y-r*1.5} L {X+r*.8},{Y+r*.2} L {X},{Y+r} L {X-r*.8},{Y+r*.2} Z"; p.fill(P,C['wind']); p.line(P,.8)

def s6(t):
    BX=1130; K=.56; sh=0; LX=1470
    cam=Cam(1262,960,2.32,945,sh,t); p=cam.open(); hb.shadow(p,LX-20,GY+3,250,28,lean=-.3); cx=1300
    wet=ease(seg(t,42,49))
    if wet>0: p.fill(f"M {cx-210*wet},{GY+4} L {cx-110*wet},{GY-9} L {cx+130*wet},{GY-7} L {cx+220*wet},{GY+7} L {cx+80*wet},{GY+20} L {cx-130*wet},{GY+18} Z",C['wind_s'],.95); p.fill(f"M {cx-130*wet},{GY+4} L {cx+60*wet},{GY-2} L {cx+30*wet},{GY+5} Z",C['wind_l'],.8)
    pop=6; oh=back(seg(t,pop,pop+3)) if t>=pop else 0; rt=9*(-1)**t if 2<t<pop else 0
    with p.push(LX,GY-66+(-6 if rt>0 else 0),-1.15,1.15,rot=8+rt*.7): lamp(p,1,hatch=oh)
    if pop<=t<pop+7: puff(p,LX-120,GY-60,50,(t-pop)/7,seed=4)
    up=1; cu=seg(t,pop+1,pop+6); cx=lerp(LX-60,1300,out(cu)); cyy=GY-lerp(40,0,cu)-60*math.sin(math.pi*cu); snap=0
    for f_ in (16,20,24,66):
        if f_<=t<f_+3: snap=[1,.4,.9][t-f_]
    hit=41; hw=math.exp(-(t-hit)*.3)*math.cos((t-hit)*.9) if t>=hit else 0; f0=52; fw=math.exp(-(t-f0-4)*.35)*math.cos((t-f0-4)*1.0) if t>=f0+4 else 0
    ang=1 if t<30 else lerp(1,-.3,seg(t,30,33)) if t<f0+6 else lerp(-.3,1,seg(t,f0+8,f0+12)); sq=1-.22*hw-.30*fw
    if t<30:                       # only the boot and the point of the giant are in the picture
        n=0
        for f_ in (16,20,24):
            if f_<=t<f_+4: n=(-1)**t*5
        with p.push(BX,GY,.92): boot(p,1.4) if n==0 else (p.push(0,0,1,rot=n),boot(p,1.4),p.pop()); cast.gale(p,arms=False,brow=-.4)
    else:                          # pssst
        u=t-30; W=BX-20
        if u<4:
            s=[(1.7,1.35),(1.35,1.0),(.95,.72),(.86,.90)][u]
            with p.push(W,GY,.66*s[0],.66*s[1]): bag(p,'sag' if u<2 else 'pear','sq',[0,.5,.5,1][u],bootrot=16*(-1)**u)
            rays(p,W,GY-200,18,150,330,5,C['wind_l'],seed=t)
        else:
            b=math.exp(-(u-4)*.4)*math.cos((u-4)*1.0); fr=lerp(0,-84,back(seg(t,36,40),1.4))+(3*math.sin(t*2.6) if 40<=t<57 else 0); fr=lerp(fr,0,ease(seg(t,60,65)))
            with p.push(W,GY,.66*(1+.10*b),.66*(1-.14*b)): wick(p,arm=17,mood=1 if t<f0+3 else 0,dx=5,dy=5 if t<62 else 0,brow=4,farm=fr)
    # the sleeve is full of harbour
    sx,sy=1238,GY-212
    if 40<=t<54: 
        a=seg(t,40,43); e=seg(t,50,54); y0=lerp(sy,GY-60,e**1.4); y1=lerp(sy,GY-70 if t<44 else GY,a**1.3); w=lerp(15,24,a)+3*math.sin(t*2.3); w*=1-.5*e
        q=f"M {sx-8},{y0-6} L {sx+18},{y0+2} L {sx+44+w},{lerp(y0,y1,.45)} L {cx-14+w*1.3},{y1} L {cx-14-w*1.5},{y1} L {sx+34-w},{lerp(y0,y1,.5)} L {sx+2-w*.4},{lerp(y0,y1,.2)} Z"
        p.shape(q,C['wind'],f"M {sx-60},{y0-20} L {sx+4},{y0-10} L {cx-24-w*.3},{y1+6} L {cx-80},{y1+6} Z",C['wind_s']); p.line(f"M {sx+12},{y0+14} L {cx-8},{y1-10}",.8,c=C['wind_l'],taper=.05)
    if t>pop:
        land=1-.30*math.exp(-max(0,t-pop-6)*.6)*math.cos((t-pop-6)*1.0) if t>=pop+6 else 1.08
        if t>=pop+4: hb.shadow(p,cx+30,GY+3,230,26,lean=-.3)
        with p.push(cx,cyy,K*(2-sq)*(2-land),K*sq*land,rot=-26*(1-cu)): crab(p,up,snap,ang,look=0 if t<30 else -2)
    if 42<=t<54:                   # splash off the monster's head
        for i in range(10):
            u=((t-42)+i*1.7)%7/7; a=-math.pi*(i+.5)/10; l=130*out(u); X,Y=cx-14+math.cos(a)*l*1.2,GY-112+math.sin(a)*l*.6+150*u*u; r=15*(1-u)
            if r>2 and Y<GY+6: P=f"M {X},{Y-r*1.5} L {X+r*.8},{Y+r*.2} L {X},{Y+r} L {X-r*.8},{Y+r*.2} Z"; p.fill(P,C['wind']); p.line(P,.7)
    if t>=f0:                      # and the last thing in the sleeve
        u=t-f0; top=GY-K*212*sq-8
        if u<4: v=(u+1)/5; x=lerp(sx+16,cx-20,v); y=lerp(sy+4,top,v**1.5); r=lerp(70,10,v); bd=.5
        else: x=cx-20; y=top-abs(math.sin((u-4)*.62))*34*math.exp(-(u-4)*.28); bd=lerp(.55,.42,seg(u,4,14))+1.2*math.sin((u-4)*1.5)*math.exp(-(u-4)*.10); r=5*math.sin(u*.9)*math.exp(-(u-4)*.08)
        with p.push(x,y,.50,rot=r): fish(p,bd)
        if u in(4,5): rays(p,cx-20,top,11,70+16*(u-4),70,5,C['wind_l'],seed=u)
    return p

SHOTS=[('s0',12),('s1',34),('s2',58),('s3',36),('s4',62),('s5',34),('s6',78)]
def frames(names):
    for n,k in SHOTS:
        if n in names:
            for t in range(k): yield globals()[n](t).rgb()
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        import cv2
        n=sys.argv[3]; st=int(sys.argv[4]); a=int(sys.argv[5]) if len(sys.argv)>5 else 0; b=int(sys.argv[6]) if len(sys.argv)>6 else dict(SHOTS)[n]
        T=list(range(a,b,st)); ims=[]
        for t in T: im=cv2.resize(cv2.cvtColor(globals()[n](t).rgb(),cv2.COLOR_RGB2BGR),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(im,str(t),(8,30),0,1,(255,255,255),3); cv2.putText(im,str(t),(8,30),0,1,(0,0,0),1); ims.append(im)
        while len(ims)%4: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]),[1,86])
    else:
        want=sys.argv[2:] or [n for n,_ in SHOTS]
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
        for im in frames(want): f.stdin.write(np.ascontiguousarray(im).tobytes())
        f.stdin.close(); assert f.wait()==0
