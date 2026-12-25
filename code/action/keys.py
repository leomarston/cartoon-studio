"""Drawings that exist only once: Wick's poses and the change."""
from cast import *
import re, random
_num=re.compile(r'-?\d+(?:\.\d+)?')
def mix(a,b,t):
    """in-between of two path strings with the same commands"""
    if t<=0: return a
    if t>=1 and t<=1: return b
    n=[float(x) for x in _num.findall(b)]; i=iter(n)
    return _num.sub(lambda m: f"{float(m.group())+(next(i)-float(m.group()))*t:.2f}", a)
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def out(t): t=min(max(t,0),1); return 1-(1-t)**3
def back(t,s=2.2): t=min(max(t,0),1)-1; return t*t*((s+1)*t+s)+1

COAT="M -30,-246 L 26,-248 L 62,-176 L 112,-58 L 84,-66 L 60,-46 L 22,-62 L -10,-40 L -44,-60 L -86,-36 L -132,-52 L -78,-160 Z"

def boots(p, spread=0, lift=0, rot=0):
    with piv(p,40,-30,-rot,dx=spread,dy=-lift):
        b2="M 30,-46 L 34,-16 L 30,0 L 96,0 Q 108,-6 100,-20 L 70,-28 L 66,-48 Z"
        p.shape("M 34,-90 L 42,-30 L 57,-32 L 52,-90 Z", C['skin'])
        p.shape(b2, C['boot2'], "M 26,-50 L 44,-50 L 48,-18 L 44,4 L 26,4 Z", C['boot2_s'])
        p.line("M 32,-7 L 102,-7", .7); p.line("M 60,-28 L 72,-34", .6); p.line("M 56,-34 L 70,-41", .6)
    with piv(p,-30,-30,rot,dx=-spread,dy=-lift):
        p.shape("M -34,-90 L -40,-36 L -22,-34 L -16,-90 Z", C['skin'])
        b="M -58,-62 L -56,-14 L -64,0 L 12,0 Q 24,-4 18,-18 L -8,-30 L -6,-64 Z"
        p.shape(b, C['boot'], "M -66,-70 L -40,-70 L -38,-22 L -48,4 L -70,4 Z", C['boot_s'])
        p.line("M -58,-51 L -7,-53", .7); p.line("M -61,-8 L 17,-8", .7)

def coat(p, c=COAT):
    p.shape(c, C['sail'], "M -34,-250 L -18,-250 L -46,-160 L -66,-30 L -150,-30 L -110,-160 Z", C['sail_s'])
    p.fill("M 36,-150 L 78,-156 L 130,-40 L 84,-40 L 60,-30 L 30,-50 Z", C['red'], clip=c)
    p.line("M 36,-150 L 78,-156", .7); p.line("M 36,-150 L 31,-60", .8); p.line(c)
    for x0,y0,x1,y1 in ((44,-157,46,-144),(56,-159,58,-146),(68,-161,71,-148),(29,-132,41,-131),(28,-112,40,-111),(27,-92,39,-91)): p.line(f"M {x0},{y0} L {x1},{y1}", .55, taper=.8)
    p.line("M 18,-240 L 34,-160 L 26,-60", .9); p.line("M -12,-42 L 0,-112", .8); p.line("M -50,-62 L -40,-104",.6)
    p.shape("M -40,-150 L -6,-146 L -8,-112 L -36,-118 Z", C['sail_s'], w=.6)
    for x,y in ((8,-200),(16,-156)): grommet(p, x, y)

def fist(p, x, y, rot=0, s=1):
    with p.push(x,y,s,rot=rot):
        p.shape("M -20,14 L -24,-8 L -14,-24 L 8,-28 L 24,-18 L 24,8 L 10,20 Z", C['skin'], "M -26,0 L -8,6 L 0,24 L -30,24 Z", C['skin_s'], w=.9)
        p.line("M -6,-26 L -4,-10", .6); p.line("M 6,-27 L 8,-11", .6)

def grab(p, t):
    """both hands behind the head on the hood. t 0..1: hood comes up and over"""
    boots(p, 6)
    y=-t*70
    # hood stands up behind the head like a black sail
    h0="M -86,-262 L -132,-330 L -120,-420 L -60,-470 L 20,-474 L 90,-430 L 104,-340 L 70,-262 Z"
    h1="M -92,-262 L -126,-360 L -104,-470 L -40,-560 L 40,-560 L 110,-470 L 110,-350 L 74,-262 Z"
    h=mix(h0,h1,t); p.shape(h, C['red']); p.fill(mix("M -70,-270 L -108,-332 L -98,-408 L -48,-450 L 16,-452 L 74,-416 L 86,-336 L 58,-270 Z","M -74,-270 L -104,-360 L -84,-456 L -30,-536 L 32,-536 L 90,-460 L 90,-350 L 60,-270 Z",t), C['inner'])
    coat(p)
    with p.push(0,8+t*10,1,.98-.05*t): head(p, dx=3, brow=2, mood=2 if t>.5 else 1)
    # arms: up from the shoulders, sleeves slide down
    p.shape(f"M 24,-232 L 66,-196 L 128,-240 L {158},{-330+y*.5} L {112},{-352+y*.5} L 84,-286 Z", C['sail_s'])
    p.shape(f"M 158,{-330+y*.5} L 112,{-352+y*.5} L 116,{-366+y*.5} L 164,{-342+y*.5} Z", C['inner'], w=.8)
    p.shape(f"M 124,{-352+y*.5} L 148,{-342+y*.5} L 134,{-392+y} L 110,{-396+y} Z", C['skin'], w=.9)
    fist(p, 118, -408+y, -20, 1.05)
    s=f"M -40,-236 L -84,-192 L -154,-232 L -190,{-326+y*.5} L -140,{-352+y*.5} L -100,-282 Z"
    p.shape(s, C['sail'], f"M -60,-200 L -100,-216 L -160,{-330+y*.5} L -200,{-320+y*.5} L -170,-220 L -90,-180 Z", C['sail_s'])
    p.shape(f"M -190,{-326+y*.5} L -140,{-352+y*.5} L -146,{-368+y*.5} L -198,{-340+y*.5} Z", C['inner'], w=.8)
    p.shape(f"M -178,{-346+y*.5} L -152,{-356+y*.5} L -122,{-396+y} L -142,{-406+y} Z", C['skin'], w=.9)
    fist(p, -134, -414+y, 16, 1.1)

def hooded(p, grin=1.0, look=0):
    """hood down over the face: one triangle, only chin and grin are left"""
    boots(p, 4)
    coat(p)
    p.shape("M 24,-226 L 62,-190 L 120,-128 L 150,-84 L 108,-62 L 70,-112 L 30,-160 Z", C['sail_s'])
    p.shape("M 150,-84 L 108,-62 L 116,-50 L 156,-74 Z", C['inner'], w=.8)
    slv="M -48,-232 L -10,-216 L -26,-160 L -40,-88 L -112,-84 L -104,-156 L -76,-212 Z"
    p.shape(slv, C['sail'], "M -80,-232 L -58,-222 L -84,-156 L -92,-76 L -124,-76 L -116,-170 Z", C['sail_s'])
    p.shape("M -40,-88 L -112,-84 L -108,-68 L -46,-72 Z", C['inner'], w=.8)
    p.shape("M -84,-300 L -140,-330 L -172,-300 L -166,-250 L -130,-236 L -80,-246 Z", C['red_s'])     # the slumped end
    h="M -92,-228 L -106,-300 L -94,-368 L -52,-416 L 10,-428 L 66,-408 L 98,-358 L 104,-296 L 88,-236 L 10,-214 Z"
    p.shape(h, C['red'], "M -110,-220 L -62,-250 L -56,-340 L -20,-400 L 30,-440 L -60,-440 L -120,-330 Z", C['red_s'])
    p.line("M -60,-388 L -8,-404 L 44,-396", .8); p.line("M -76,-300 L -66,-350", .7)
    o="M -8,-318 L 40,-336 L 88,-322 L 90,-286 L 66,-250 L 24,-240 L -6,-266 Z"
    p.shape(o, C['inner'])
    p.fill("M 0,-300 L 86,-304 L 82,-280 L 62,-254 L 28,-246 L 4,-268 Z", C['skin'], clip=o); p.fill("M -10,-322 L 92,-326 L 90,-296 L -8,-292 Z", p.ink_col, clip=o)
    if grin>0: p.shape("M 18,-284 L 74,-290 L 66,-268 L 34,-264 Z", C['white'], w=.9); p.line("M 38,-286 L 40,-266", .5); p.line("M 56,-288 L 56,-267", .5)
    p.line("M 88,-300 Q 120,-270 104,-232 Q 96,-210 112,-190", 1.5, c=C['rope'], taper=.8)

# ---- the bag: one outline of 12 points that goes from triangle to sail to star
BAG=dict(
 tri ="M 6,-408 L 74,-388 L 110,-318 L 122,-200 L 128,-62 L 60,-46 L 0,-42 L -70,-46 L -136,-60 L -126,-204 L -110,-320 L -62,-390 Z",
 sq  ="M 14,-300 L 80,-262 L 126,-200 L 160,-120 L 176,-46 L 80,-34 L 0,-32 L -90,-34 L -184,-46 L -164,-124 L -122,-206 L -66,-268 Z",
 pear="M 6,-450 L 84,-408 L 140,-316 L 176,-200 L 150,-96 L 74,-56 L 0,-50 L -84,-58 L -160,-102 L -182,-210 L -146,-322 L -76,-412 Z",
 rnd ="M 4,-600 L 150,-566 L 250,-460 L 286,-320 L 240,-176 L 126,-92 L 0,-66 L -136,-94 L -252,-184 L -292,-326 L -252,-466 L -140,-570 Z",
 pr  ="M 6,-470 L 104,-436 L 330,-520 L 214,-250 L 170,-112 L 80,-62 L 0,-54 L -88,-62 L -170,-110 L -196,-222 L -160,-336 L -84,-424 Z",
 rl  ="M 4,-590 L 146,-560 L 246,-456 L 286,-316 L 236,-170 L 122,-90 L 0,-66 L -136,-90 L -430,-90 L -300,-320 L -470,-560 L -150,-566 Z",
 sag ="M 4,-520 L 130,-500 L 236,-420 L 300,-300 L 270,-150 L 140,-70 L 0,-52 L -150,-72 L -284,-156 L -308,-306 L -238,-424 L -124,-502 Z",
 full="M 4,-690 L 196,-650 L 318,-520 L 356,-360 L 300,-200 L 150,-104 L 0,-76 L -160,-108 L -312,-208 L -362,-366 L -320,-528 L -186,-652 Z",
 star="M 10,-560 L 230,-760 L 250,-500 L 470,-420 L 260,-300 L 130,-150 L 4,-20 L -130,-150 L -260,-306 L -480,-420 L -256,-506 L -240,-770 Z")
PATCH=dict(tri="M 34,-150 L 78,-156 L 112,-50 L 30,-46 Z", sq="M 40,-140 L 110,-150 L 164,-44 L 34,-36 Z", pear="M 30,-220 L 116,-232 L 146,-104 L 24,-70 Z", pr="M 32,-240 L 150,-262 L 176,-120 L 26,-76 Z", rl="M 40,-326 L 186,-346 L 200,-156 L 30,-108 Z", rnd="M 40,-330 L 190,-350 L 200,-160 L 30,-110 Z",
           sag="M 40,-290 L 190,-310 L 220,-120 L 30,-74 Z", full="M 40,-390 L 240,-410 L 256,-190 L 30,-124 Z", star="M 30,-400 L 210,-420 L 130,-190 L 10,-110 Z")

def bag(p, a, b, t, hole=0.0, bootrot=0, bootlift=0, brown=True, wrinkle=1, bootscale=1):
    """t runs from key a to key b. hole 0..1: the storm inside comes out through the knot"""
    o=mix(BAG[a],BAG[b],t); q=mix(PATCH[a],PATCH[b],t)
    P=flat(o)[0][0]; cx,cy=P.mean(0); lo=P[:,1].max()
    with p.push(0, lo+44*bootscale-bootlift, bootscale): 
        if brown: boots(p, 4, 0, bootrot)
        else:
            with p.push(20,0,1,rot=bootrot): boot(p)
    p.shape(o, C['sail'])
    x0,y0=P.min(0); x1,y1=P.max(0); w,h=x1-x0,y1-y0
    p.fill(f"M {x0-9},{y0} L {x0+w*.30},{y0} L {x0+w*.20},{y0+h*.45} L {x0+w*.34},{y0+h*.80} L {x0+w*.62},{y1+9} L {x0-9},{y1+9} Z", C['sail_s'], clip=o)
    p.fill(q, C['red'], clip=o); p.line(q, .8, clip=o)
    cp=f"M {x0-9},{y0-9} L {x1+9},{y0-9} L {x1+9},{y0+h*.16} L {x0+w*.80},{y0+h*.25} L {x0+w*.66},{y0+h*.21} L {x0+w*.50},{y0+h*.29} L {x0+w*.34},{y0+h*.22} L {x0+w*.18},{y0+h*.27} L {x0-9},{y0+h*.18} Z"
    p.fill(cp, C['red'], clip=o); p.fill(f"M {x0-9},{y0-9} L {x0+w*.32},{y0-9} L {x0+w*.24},{y0+h*.3} L {x0-9},{y0+h*.3} Z", C['red_s'], clip=[(np.array(x_),True) for x_ in [flat(cp)[0][0]]] if False else o) if False else None
    p.line(cp, .8, clip=o)
    # seams run to the knot
    kx,ky=cx+w*.02,y0+h*.46
    for i in np.linspace(0,len(P),13)[:-1].astype(int):
        x,y=P[i]; mx,my=(x+kx)/2+(y-ky)*.10,(y+ky)/2-(x-kx)*.10
        if wrinkle: p.line(f"M {x},{y} Q {mx},{my} {kx+(x-kx)*.16},{ky+(y-ky)*.16}", .75, taper=.15)
    if hole>0:
        r=hole; n=14; pts=[]
        for i in range(n):
            a_=2*math.pi*i/n; k=(1.0 if i%2 else .55)*r; pts.append((kx+math.cos(a_)*w*.62*k, ky+math.sin(a_)*h*.60*k))
        hp=[(np.array(pts+[pts[0]]),True)]; p.shape(hp, C['storm_s'])
        p.fill([(np.array([(kx+(x-kx)*.55,ky+(y-ky)*.55) for x,y in pts]),True)], C['wind_l'])
    else:
        with p.push(kx,ky,min(1.6,w/260)):
            p.shape("M -14,-8 L 0,-16 L 14,-8 L 12,10 L -10,12 Z", C['rope'], w=.8)
            p.line("M -6,10 Q -20,34 -10,56", 1.3, c=C['rope'], taper=.8); p.line("M 6,10 Q 20,30 16,50", 1.3, c=C['rope'], taper=.8)
    p.line(o)

# ------------------------------------------------------------------ more of Wick
def dive(p, s=1.0):
    """flat out in the air, flying right, sleeves first. Centre at 0,0"""
    with p.push(0,0,1.0+.12*s,1-.10*s):
        p.shape("M -150,-6 L -232,-34 L -242,-16 L -160,20 Z", C['skin'])
        with p.push(-236,-26,.9,rot=82): boot(p)
        p.shape("M -140,22 L -214,40 L -214,56 L -140,44 Z", C['skin'])
        with p.push(-214,48,.82,rot=100):
            p.shape("M -20,-50 L -18,-14 L -24,0 L 40,0 Q 50,-6 42,-20 L 14,-28 L 12,-52 Z", C['boot2'])
        p.shape("M 60,-40 L 150,-66 L 236,-60 L 240,-24 L 150,-16 L 70,0 Z", C['sail_s'])
        c="M 70,-52 L 86,-4 L 60,44 L -60,72 L -170,96 L -150,64 L -186,46 L -150,20 L -190,-6 L -148,-30 L -172,-66 L -50,-66 Z"
        p.shape(c, C['sail'], "M 90,10 L -40,36 L -200,40 L -200,110 L 90,90 Z", C['sail_s'])
        p.fill("M -80,-70 L -80,-20 L -200,-10 L -190,-80 Z", C['red'], clip=c); p.line("M -80,-68 L -80,-20 L -188,-8", .8, clip=c); p.line(c)
        p.line("M 40,-30 L -90,-10", .8); p.line("M 30,20 L -110,44", .8)
        p.shape("M 66,-56 L 20,-98 L -50,-124 L -76,-104 L -40,-70 L 30,-44 Z", C['red'], "M -80,-100 L 10,-70 L 70,-50 L 40,-30 L -90,-70 Z", C['red_s'])
        with p.push(92,232,.86,rot=14): head(p, dx=2, brow=6)
        p.shape("M 40,6 L 130,-4 L 226,20 L 220,58 L 126,52 L 44,48 Z", C['sail'], "M 40,34 L 230,40 L 220,70 L 40,60 Z", C['sail_s'])
        p.shape("M 226,20 L 220,58 L 232,60 L 240,22 Z", C['inner'], w=.8)

def roll(p, a):
    """a ball of coat with two boots, turned by a"""
    with p.push(0,-110,1,rot=a):
        o="M 0,-116 L 74,-92 L 112,-24 L 100,54 L 40,104 L -40,104 L -100,52 L -114,-26 L -70,-94 Z"
        with p.push(96,30,.9,rot=-70): boot(p)
        p.shape(o, C['sail'], "M -120,-60 L -40,-10 L 40,60 L 100,60 L 60,120 L -120,120 Z", C['sail_s'])
        p.fill("M 0,-120 L 80,-100 L 120,-20 L 20,-30 Z", C['red'], clip=o); p.line("M 2,-116 L 20,-30 L 112,-22", .8); p.line(o)
        p.line("M -70,-60 Q 0,-20 -10,60", .9); p.line("M -90,10 Q -40,20 -30,80", .7)
        p.shape("M 10,-70 L 60,-96 L 92,-70 L 84,-30 L 40,-24 Z", C['hair'])

# ------------------------------------------------------------------ the twister
def twister(p, a, v=0.0, t=0):
    """a storm like a peeled apple: three wide ribbons of cloth and cloud climb from the boot to the rim,
    the night shows between the coils. a = angle in degrees, the edge is torn anew every two frames"""
    A=math.radians(a); H=700
    def w(u): return 14+120*u+250*u**2.1
    def sw(u): return (58*math.sin(A*.29+u*3.0)*u*(1.2-u)+30*v*math.sin(A*.5)*u)
    R=[('storm','storm_s',0.0,1.55,.150),('sail','sail_s',2.1,1.75,.115),('red','red_s',4.15,1.65,.070)]
    parts=[]
    for m,(c,cs,ph,turns,th) in enumerate(R):
        n=int(turns*30); r=random.Random(m*31+t//2); up,dn,zz=[],[],None
        def flush():
            if len(up)>2: parts.append((zz,sum(y for _,y in up)/len(up),c,cs,list(up),list(dn)))
        for i in range(n+1):
            s=i/n; ang=-A+ph+s*turns*2*math.pi; z=math.cos(ang); u=s*1.02; e=min(1,s*7)*min(1,(1-s)*5+.12)
            W=w(u); x=sw(u)+W*math.sin(ang); y=-58-H*u+z*W*.17; h=H*th*(.22+.95*u)*e*.5; j=r.uniform(-.16,.22)*h
            q=((x,y-h-j),(x+(6 if z>0 else -6)*u,y+h+j*.6))
            side=z>=0
            if zz is None: zz=side
            if side!=zz:
                up.append(q[0]); dn.append(q[1]); flush(); up,dn=[q[0]],[q[1]]; zz=side
            else: up.append(q[0]); dn.append(q[1])
        flush()
    for front in (False,True):
        for zz,_,c,cs,up,dn in sorted([q for q in parts if q[0]==front],key=lambda q:q[1]):
            o=[(np.array(up+dn[::-1]+[up[0]]),True)]; p.fill(o,C[c] if front else C[cs])
            if front:                                   # one hard shadow along the lower edge
                m_=[((a_[0]*.32+b_[0]*.68),(a_[1]*.32+b_[1]*.68)) for a_,b_ in zip(up,dn)]; p.fill([(np.array(m_+dn[::-1]+[m_[0]]),True)],C[cs],clip=o)
            p.line(o,.95)
    # torn ends whip off the rim
    for j_ in range(3):
        B=-A*1.0+j_*2.1; x,z=math.sin(B),math.cos(B); W=w(1.0); bx,by=sw(1.0)+W*x*.92,-58-H+z*W*.16; l=(190+60*j_)*(1+.4*v)
        q=f"M {bx},{by-34} Q {bx+x*l*.6},{by-64} {bx+x*l},{by-20+z*20} L {bx+x*l*.62},{by-8+z*16} L {bx+x*l*.84},{by+34+z*20} Q {bx+x*l*.4},{by+20} {bx-x*20},{by+30} Z"; p.shape(q,C['sail'] if z>-.1 else C['sail_s'],w=.9)
    for i in range(6):                                  # threads of air
        u=.12+.16*i; th=A*1.3+i*1.7; W=w(u)*1.3; x=sw(u); y=-60-H*u; p.line(f"M {x-W},{y+18} Q {x},{y-16+34*math.cos(th)} {x+W},{y-12}",1.1,c=C['wind_l'],taper=.04)

def patch_pass(p, s):
    """the face shoots across the storm, stretched. s 0..1 from left to right"""
    x=lerp_(-330,330,s); q=math.sin(math.pi*s)
    with p.push(x,-560,.80*(1+2.0*q),.80*(1-.22*q),skew=-.3): face(p,1,1,2)
def lerp_(a,b,t): return a+(b-a)*t

def hat(p):
    p.shape("M -44,4 L -30,-34 L 26,-38 L 42,0 Z",'#3a4a57'); p.shape("M -74,8 L -44,-2 L 44,-6 L 78,2 L 40,14 L -44,18 Z",'#3a4a57',"M -80,8 L 80,4 L 60,20 L -60,24 Z",'#263440'); p.fill("M -40,-6 L -36,-16 L 34,-20 L 40,-8 Z",C['must_l'])
def lantern(p):
    p.line("M -14,-52 Q 0,-76 14,-52",1.4,taper=.8); p.shape("M -20,-52 L 20,-54 L 26,-40 L -26,-38 Z",C['iron']); p.shape("M -22,-38 L 22,-40 L 26,14 L -26,16 Z",C['lamp']); p.line("M -2,-38 L 0,14",.9); p.shape("M -28,14 L 28,12 L 24,28 L -24,30 Z",C['iron'])
def net(p):
    o="M -90,-20 L -30,-60 L 40,-50 L 96,-6 L 60,40 L 0,60 L -64,36 Z"; p.line(o,1.6,c=C['rope'],taper=.8)
    for q in ("M -60,-40 L 30,50","M -10,-58 L 78,18","M -84,0 L 0,58","M 30,-52 L -64,34","M 80,-20 L 0,58","M -30,-60 L -86,-10"): p.line(q,1.0,c=C['rope'],taper=.8)
    p.shape("M -100,-26 L -84,-34 L -76,-16 L -92,-10 Z",C['red'],w=.8); p.shape("M 90,-14 L 106,-10 L 100,8 L 86,2 Z",C['red'],w=.8)

# ------------------------------------------------------------------ what is left of the monster
def can(p, lid=0):
    b="M -86,-66 L 70,-78 L 74,58 L -84,66 Z"
    p.shape("M 70,-78 Q 104,-8 74,58 Q 46,-8 70,-78 Z", C['iron_s'])
    p.shape(b, '#9aa39c', "M -90,20 L 80,10 L 80,70 L -90,80 Z", '#6d7772')
    p.fill("M -52,-69 L 38,-76 L 41,59 L -50,64 Z", C['must'], clip=b); p.fill("M -52,24 L 42,16 L 42,70 L -52,70 Z", C['must_s'], clip=b)
    # a label without a word: one fish
    p.fill("M -34,-6 L -8,-26 L 16,-16 L 32,-28 L 30,10 L 14,0 L -10,12 Z", p.ink_col); p.fill("M -20,-10 L -14,-13 L -12,-8 L -17,-5 Z", C['must_l'])
    p.line("M -52,-69 L -50,64", .8); p.line("M 38,-76 L 41,59", .8); p.line("M -70,-67 L -68,65", .6); p.line("M 56,-77 L 59,58", .6)

def crab(p, up=1.0, snap=0.0, anger=1.0, look=0, tin=True):
    """hermit crab in a tin can, looks left. up 0..1: how far it is out"""
    if tin:
      with p.push(150,-70,1,rot=8): 
        with p.push(0,0,-1,1): can(p)
    if up<=0: return
    X=60-120*up
    for i,(dx,dy) in enumerate(((-10,0),(30,4),(66,0))):
        p.shape(f"M {X+70+dx},-52 L {X+34+dx},{-74+dy} L {X+8+dx},0 L {X+44+dx},{-56+dy} L {X+78+dx},-36 Z", C['must_s'], w=.8)
    b=f"M {X+20},-104 L {X+70},-124 L {X+120},-112 L {X+130},-50 L {X+90},-28 L {X+30},-34 L {X+4},-66 Z"
    p.shape(b, C['must'], f"M {X},-60 L {X+140},-70 L {X+140},-20 L {X},-20 Z", C['must_s'])
    p.fill(f"M {X+74},-130 L {X+92},-130 L {X+100},-20 L {X+84},-20 Z", p.ink_col, clip=b); p.line(b)
    # eyes on stalks, one lid like the lamp
    for ex,ey,r in ((X+30,-176,24),(X+82,-186,20)):
        p.line(f"M {ex+4},{-110} L {ex},{ey+r*.6}", 3.0, taper=1); p.line(f"M {ex+4},{-110} L {ex},{ey+r*.6}", 1.4, c=C['must'], taper=1)
        e=f"M {ex-r},{ey-r*.7} L {ex+r*.8},{ey-r} L {ex+r},{ey+r*.6} L {ex-r*.6},{ey+r} Z"
        p.shape(e, C['lamp']); p.fill(f"M {ex-r*.6+look},{ey-r*.2} L {ex-r*.05+look},{ey-r*.3} L {ex+look},{ey+r*.5} L {ex-r*.5+look},{ey+r*.5} Z", p.ink_col, clip=e)
        p.shape(f"M {ex-r*1.2},{ey-r*(.9-.7*anger)} L {ex-r*.9},{ey-r*1.5} L {ex+r},{ey-r*1.5} L {ex+r*1.1},{ey-r*.55} Z", C['iron'], w=.9)
    p.line(f"M {X+14},-62 L {X+34},-56 L {X+54},-64", 1.0)
    # the big little claw
    with p.push(X+6,-70,1,rot=-30-20*snap):
        p.shape("M 6,-12 L -40,-24 L -52,2 L 0,12 Z", C['must_s'], w=.9)
        with p.push(-52,-10,.34,rot=180): bucket(p, 8+30*snap)

def fish(p, bend=0):
    f=lambda X: np.c_[X[:,0], X[:,1]+bend*((X[:,0]/110)**2)*26]
    with p.push(0,0,1,warp=f):
        p.shape("M 60,-4 L 116,-34 L 104,0 L 118,32 L 60,8 Z", C['wind_s'])
        b="M -110,2 L -70,-30 L -10,-40 L 44,-22 L 72,0 L 40,24 L -20,34 L -74,24 Z"
        p.shape(b, C['wind'], "M -120,6 L 80,2 L 60,50 L -90,50 Z", C['wind_s'])
        p.shape("M -20,-40 L 10,-62 L 30,-28 Z", C['wind_s'], w=.8)
        p.fill("M -84,-14 L -66,-18 L -62,-4 L -78,0 Z", C['white']); p.fill("M -78,-12 L -70,-13 L -69,-5 L -76,-4 Z", p.ink_col)
        p.line("M -48,-26 Q -36,0 -50,24", .8); p.line("M -108,6 L -88,8", .8)
