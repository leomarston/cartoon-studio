"""Wick, Gale, the Dredger. Ground is y=0, up is negative, everyone looks right."""
from ink import *

C = dict(cop='#e27a3c', cop_s='#9d4726', cop_l='#ffc792',   # copper: only the clapper is this colour, nothing else
         sail='#dcd3bd', sail_s='#a59c8b', red='#b23a2e', red_s='#7f2824', skin='#c48963', skin_s='#985f45', hair='#231f2b',
         boot='#3d6a5e', boot_s='#284742', boot2='#7c5238', boot2_s='#543626', white='#ece9dc', inner='#5d5142', rope='#8a7350',
         storm='#2b3b48', storm_s='#1a252e', storm_l='#4a6573', wind='#86aeb0', wind_s='#5d8488', hand='#b5d3cb', hand_s='#7fa5a3', wind_l='#cfe0da',
         must='#b8922f', must_s='#7d6223', must_l='#d2b04e', iron='#2f3236', iron_s='#1d1f23', iron_l='#565a5c', lamp='#f3e6b4', barn='#8f8f7c', barn_s='#64665a')

def piv(p, x, y, rot=0, dx=0, dy=0, sx=1, sy=None):
    """turn everything inside about x,y"""
    p.push(x+dx, y+dy, sx, sy, rot); p.m[-1] = p.m[-1] @ np.array([[1,0,-x],[0,1,-y],[0,0,1.]]); return p

def grommet(p, x, y, r=5):
    p.fill(f"M {x-r},{y} L {x},{y-r} L {x+r},{y} L {x},{y+r} Z", p.ink_col)

def wick(p, arm=17, mood=1, dx=0, dy=0, brow=0, farm=0, shut=False, tilt=0):
    # ---- legs
    p.shape("M -34,-80 L -40,-36 L -22,-34 L -16,-80 Z", C['skin'])
    p.shape("M 34,-80 L 42,-30 L 57,-32 L 52,-80 Z", C['skin'])
    b2="M 30,-46 L 34,-16 L 30,0 L 96,0 Q 108,-6 100,-20 L 70,-28 L 66,-48 Z"
    p.shape(b2, C['boot2'], "M 26,-50 L 44,-50 L 48,-18 L 44,4 L 26,4 Z", C['boot2_s'])
    p.line("M 32,-7 L 102,-7", .7); p.line("M 60,-28 L 72,-34", .6); p.line("M 56,-34 L 70,-41", .6)
    boot="M -58,-62 L -56,-14 L -64,0 L 12,0 Q 24,-4 18,-18 L -8,-30 L -6,-64 Z"
    p.shape(boot, C['boot'], "M -66,-70 L -40,-70 L -38,-22 L -48,4 L -70,4 Z", C['boot_s'])
    p.line("M -58,-51 L -7,-53", .7); p.line("M -61,-8 L 17,-8", .7)
    # ---- far sleeve, too long, the cuff hangs open
    with piv(p,30,-210,farm):
        p.shape("M 22,-226 L 70,-190 L 124,-112 L 148,-84 L 108,-62 L 70,-112 L 30,-160 Z", C['sail_s'])
        p.shape("M 148,-84 L 108,-62 L 116,-50 L 154,-74 Z", C['inner'], w=.8)
    # ---- coat: one big triangle of sailcloth
    coat="M -30,-246 L 26,-248 L 62,-176 L 112,-58 L 84,-66 L 60,-46 L 22,-62 L -10,-40 L -40,-60 L -74,-38 L -104,-54 L -62,-160 Z"
    p.shape(coat, C['sail'], "M -34,-250 L -18,-250 L -46,-160 L -66,-30 L -150,-30 L -110,-160 Z", C['sail_s'])
    if not p.sil:
        p.fill("M 36,-150 L 78,-156 L 116,-58 L 84,-60 L 60,-40 L 30,-60 Z", C['red'], clip=coat)
        p.line("M 36,-150 L 78,-156", .7); p.line("M 36,-150 L 31,-60", .8); p.line(coat)
        for x0,y0,x1,y1 in ((44,-157,46,-144),(56,-159,58,-146),(68,-161,71,-148),(29,-132,41,-131),(28,-112,40,-111),(27,-92,39,-91)):
            p.line(f"M {x0},{y0} L {x1},{y1}", .55, taper=.8)
    p.line("M 18,-240 L 34,-160 L 26,-60", .9)
    p.line("M -12,-42 L 0,-112", .8); p.line("M -50,-62 L -40,-104",.6); p.line("M 60,-48 L 62,-88", .6)
    # an older patch, same cloth
    p.shape("M -40,-150 L -6,-146 L -8,-112 L -36,-118 Z", C['sail_s'], w=.6)
    for x,y in ((8,-200),(16,-156)): grommet(p, x, y)
    # ---- hood: the peak of the sail, hanging back
    p.shape("M -24,-244 L -74,-240 L -128,-262 L -150,-306 L -128,-338 L -84,-336 L -40,-300 L 4,-264 L 36,-252 L 28,-230 L -4,-226 Z", C['red'],
            "M -170,-310 L -128,-286 L -74,-256 L -10,-240 L 36,-240 L 20,-216 L -80,-220 L -170,-250 Z", C['red_s'])
    p.line("M -112,-322 L -70,-296", .7)
    grommet(p, -130, -312, 4.5)
    p.line("M -134,-308 Q -160,-290 -152,-258 Q -148,-240 -158,-226", 1.5, c=C['rope'], taper=.8)
    # ---- near sleeve, away from the coat so the arm reads
    with piv(p,-34,-226,arm):
        slv="M -48,-232 L -10,-216 L -26,-160 L -40,-88 L -112,-84 L -104,-156 L -76,-212 Z"
        p.shape(slv, C['sail'], "M -80,-232 L -58,-222 L -84,-156 L -92,-76 L -124,-76 L -116,-170 Z", C['sail_s'])
        p.shape("M -40,-88 L -112,-84 L -108,-68 L -46,-72 Z", C['inner'], w=.8)
        p.line("M -28,-170 L -58,-156", .7); p.line("M -33,-136 L -56,-128", .6)
    with piv(p,6,-248,tilt): head(p, mood=mood, dx=dx, brow=brow, dy=dy, shut=shut)

E1="M -4,-346 L 34,-338 L 34,-314 Q 26,-298 12,-300 Q -4,-304 -6,-326 Z"
E2="M 50,-338 L 69,-345 L 71,-328 Q 68,-306 58,-304 Q 48,-308 48,-322 Z"

def head(p, dx=0, brow=0, mouth=0, mood=0, dy=0, shut=False):
    """mood 0: grin, 1: this will be uncomfortable, 2: gritted teeth"""
    p.fill("M -14,-262 L 22,-262 L 22,-236 L -10,-236 Z", C['skin_s'])
    p.shape("M -46,-332 Q -78,-348 -76,-318 Q -72,-294 -46,-298 Z", C['skin'], "M -64,-326 L -50,-326 L -50,-304 Z", C['skin_s'], w=.9)
    face="M -52,-392 L -54,-316 L -38,-274 L 4,-250 L 34,-248 L 62,-266 Q 82,-280 78,-300 L 66,-322 L 72,-348 L 62,-398 Z"
    p.shape(face, C['skin'], "M -60,-330 L -44,-322 L -28,-280 L 12,-256 L 40,-254 L 30,-236 L -60,-260 Z", C['skin_s'])
    if shut: p.line("M -4,-330 L 14,-321 L 33,-330",1.5,corner=70); p.line("M 49,-330 L 60,-322 L 71,-331",1.5,corner=70)
    else:
        for e in (E1, E2): p.fill(e, C['white'])
        p.fill(f"M {13+dx},{-342+dy} L {28+dx},{-339+dy} L {28+dx},{-316+dy} L {20+dx},{-309+dy} L {12+dx},{-317+dy} Z", p.ink_col, clip=E1)
        p.fill(f"M {57+dx},{-342+dy} L {67+dx},{-345+dy} L {67+dx},{-320+dy} L {62+dx},{-313+dy} L {56+dx},{-320+dy} Z", p.ink_col, clip=E2)
        p.line("M -8,-346 L 36,-336", 1.5, taper=.5); p.line("M 48,-337 L 71,-345", 1.4, taper=.5)
        p.line("M 2,-301 Q 12,-296 24,-300", .6)
    # nose is a wedge that breaks the line of the eyes
    p.fill("M 42,-326 L 60,-302 L 42,-296 Z", C['skin']); p.line("M 44,-326 L 61,-302 L 42,-296", 1.0)
    if mood==0: p.line("M 14,-276 Q 34,-268 56,-282", 1.1); p.line("M 58,-287 L 53,-277", .7)
    elif mood==1: p.line("M 16,-272 L 28,-277 L 40,-272 L 58,-279", 1.1, corner=60); p.line("M 12,-277 L 18,-268", .7)
    else:
        m="M 12,-284 L 60,-290 L 56,-266 L 20,-264 Z"; p.shape(m, C['white'], w=.9); p.line("M 14,-274 L 58,-278",.6); [p.line(f"M {x},-288 L {x},-264",.5) for x in (26,38,49)]
    p.line("M 28,-262 L 40,-263", .6)
    for x,y in ((6,-290),(17,-286),(-3,-296)): p.fill(f"M {x},{y} L {x+4},{y-1} L {x+5},{y+3} L {x+1},{y+4} Z", C['skin_s'])
    if mood==1:      # one brow up, one down
        p.fill(f"M -10,{-354-brow} L 30,{-364-brow} L 38,{-354-brow} L -8,{-343-brow} Z", C['hair']); p.fill(f"M 48,{-356+brow} L 72,{-360+brow} L 73,{-351+brow} L 50,{-346+brow} Z", C['hair'])
    else:
        p.fill(f"M -10,{-364-brow} L 36,{-352+brow} L 36,{-343+brow} L -8,{-353-brow} Z", C['hair']); p.fill(f"M 48,{-351+brow} L 72,{-362-brow} L 73,{-353-brow} L 50,{-343+brow} Z", C['hair'])
    # hair: wet and heavy; one lock hangs over the near eye and across the cheek
    p.shape("M -56,-318 L -74,-352 L -70,-392 L -46,-424 L -6,-438 L 34,-434 L 62,-418 L 82,-388 L 92,-352 L 78,-366 L 66,-384 L 62,-364 L 44,-392 "
            "L 22,-398 L 12,-372 L 8,-338 L 14,-300 L 2,-282 L -12,-316 L -16,-352 L -26,-372 L -34,-346 L -42,-316 L -50,-340 Z", C['hair'])
    p.shape("M -52,-414 L -84,-432 L -96,-458 L -66,-446 L -26,-434 Z", C['hair'], w=.9)
    p.line("M 0,-388 Q -4,-350 4,-306", .6, c='#3a3446')

# ------------------------------------------------------------------ Gale
def slab(p, open_=0):
    """a hand made of wind: flat plate, four cut fingers. Wrist at 0,0, fingers go right."""
    q="M -26,-44 L 40,-84 L 150,-96 L 176,-70 L 150,-58 L 196,-52 L 208,-22 L 162,-14 L 200,-4 L 202,26 L 154,28 L 180,42 L 170,68 L 110,74 L 36,60 L -24,42 Z"
    p.shape(q, C['hand'], "M -30,20 L 60,24 L 130,44 L 210,40 L 200,90 L -40,90 Z", C['hand_s'])
    p.line("M 150,-58 L 92,-50", .8); p.line("M 162,-14 L 96,-12", .8); p.line("M 154,28 L 100,24", .8)
    th="M 20,-66 L 34,-112 L 78,-138 L 104,-122 L 84,-100 L 74,-70 Z"
    p.shape(th, C['hand'])

def gale_far(p, fa=0, ff=0, fh=0, fs=1.0, part=3):
    """part 1: upper arm, behind the body; 2: forearm and hand, in front of the claw; 3: both"""
    with piv(p,200,-530,fa):
        if part & 1: p.shape("M 170,-560 L 270,-560 L 360,-470 L 330,-420 L 250,-450 L 180,-480 Z", C['storm_s'])
        if not part & 2: return
        with piv(p,290,-490,ff,sx=fs):
            p.shape("M 262,-520 L 330,-540 L 430,-480 L 440,-420 L 372,-400 L 290,-440 Z", C['sail_s'])
            with p.push(424,-446,.86,rot=-16+fh): slab(p)

def gale_plate(p, flap=0):
    with piv(p,170,-600,-flap*7):
        p.shape("M 120,-636 L 220,-716 L 350,-712 L 420,-636 L 372,-630 L 384,-576 L 318,-594 L 280,-548 L 220,-596 Z", C['sail'], "M 190,-606 L 300,-636 L 430,-630 L 390,-540 L 220,-540 Z", C['sail_s'])
        p.line("M 350,-712 L 316,-664", .8)

def gale_near(p, na=0, nf=0, nh=0, ns=1.0):
    with piv(p,-250,-560,na):
        p.shape("M -300,-600 L -160,-570 L -180,-470 L -236,-370 L -330,-350 L -372,-430 Z", C['storm'], "M -310,-610 L -270,-590 L -320,-450 L -300,-340 L -400,-360 Z", C['storm_s'])
        with piv(p,-310,-410,nf,sx=ns):
            fore="M -392,-430 L -270,-420 L -214,-352 L -214,-268 L -284,-226 L -362,-276 Z"
            p.shape(fore, C['sail'], "M -410,-440 L -346,-426 L -318,-326 L -262,-222 L -320,-216 L -390,-300 Z", C['sail_s'])
            for q in ("M -355,-306 L -222,-340","M -340,-286 L -216,-318","M -324,-264 L -214,-294"): p.line(q, 2.0, c=C['rope'], taper=.9)
            with p.push(-250,-262,1.18,rot=30+nh): slab(p)

def gale(p, eye=1.0, brow=0.0, patch=1.0, px=0, py=0, prot=0, na=0, nf=0, nh=0, fa=0, ff=0, fh=0, head=(0,0,0), flap=0.0, mouth=0, arms=True, near=True, far=True):
    """na/nf/nh: near upper arm, forearm, hand in degrees; fa/ff/fh: far arm; head: dx,dy,rot; flap: -1..1 cloth"""
    # tip stands in the boot; boot is drawn by its own function so it can squeak on its own
    # ---- streamers behind
    with piv(p,-140,-460,flap*14,sx=1+.08*flap):
        p.shape("M -150,-520 L -300,-470 L -420,-500 L -520,-440 L -400,-440 L -330,-410 L -430,-360 L -290,-380 L -130,-420 Z", C['sail_s'])
        p.line("M -160,-470 L -300,-440 L -400,-468", .7); p.line("M -140,-440 L -290,-400", .6)
    # ---- far arm
    if arms and far: gale_far(p, fa, ff, fh)
    # ---- body
    body="M 2,-74 L -34,-130 L -26,-136 L -78,-210 L -62,-232 L -150,-350 L -214,-470 L -236,-560 L -120,-640 L 60,-650 L 200,-610 L 238,-540 L 190,-440 L 104,-316 L 112,-290 L 58,-214 L 66,-190 L 30,-128 L 34,-108 Z"
    p.shape(body, C['storm'], "M 0,-30 L -60,-150 L -110,-250 L -260,-500 L -250,-600 L -150,-600 L -120,-470 L -50,-330 L -20,-200 L 6,-110 Z", C['storm_s'])
    if not p.sil:
        # the twist: cut bands that wrap the point
        for q in ("M -44,-250 L 40,-236 L 116,-300 L 110,-262 L 50,-216 L -30,-226 Z","M -40,-140 L 20,-128 L 62,-178 L 56,-150 L 26,-112 L -24,-118 Z","M -120,-352 L 20,-322 L 164,-418 L 140,-370 L 30,-296 L -86,-316 Z"):
            p.fill(q, C['storm_l'], clip=body)
        for q in ("M -44,-250 L 40,-236 L 116,-300","M -40,-140 L 20,-128 L 62,-178","M -120,-352 L 20,-322 L 164,-418"): p.line(q, .9, clip=body)
        p.line(body)
    # ---- the coat, wrong way round: chest plates
    p.shape("M -40,-600 L 130,-612 L 218,-566 L 196,-470 L 96,-372 L 40,-420 L -20,-520 Z", C['sail'], "M -60,-620 L 0,-600 L 20,-500 L 110,-360 L 60,-360 L -40,-520 Z", C['sail_s'])
    if patch>0:
        with p.push(128+px,-486+py,patch,rot=prot): face(p, eye, brow, mouth)
    p.shape("M -60,-606 L -26,-520 L 32,-412 L -30,-440 L -120,-520 L -190,-570 Z", C['sail'], "M -200,-580 L -110,-530 L -30,-450 L 40,-400 L -40,-420 L -200,-540 Z", C['sail_s'])
    # ---- near arm
    if arms and near: gale_near(p, na, nf, nh)
    # ---- shoulder plates, torn
    with piv(p,-90,-600,flap*7):
        p.shape("M -40,-626 L -150,-716 L -330,-752 L -470,-690 L -418,-664 L -458,-606 L -384,-606 L -392,-536 L -306,-566 L -258,-520 L -210,-570 L -90,-576 Z", C['sail'],
                "M -480,-690 L -360,-668 L -270,-616 L -170,-600 L -60,-600 L -80,-500 L -480,-500 Z", C['sail_s'])
        grommet(p, -372, -706, 9)
        p.line("M -330,-752 L -300,-700 L -250,-670", .8)
    gale_plate(p, flap)
    # ---- the hood is empty: only wind holds it up, the night shows through
    with p.push(24+head[0],-652+head[1],.84*(head[3] if len(head)>3 else 1),.84,rot=head[2]):
        p.fill("M -36,-30 L 20,14 L 100,4 L 134,-40 L 118,20 L 20,40 L -64,20 Z", C['red_s'])
        ho="M -112,-20 L -150,-84 L -236,-112 L -292,-104 L -276,-150 L -306,-186 L -226,-200 L -120,-232 L -20,-234 L 92,-186 L 150,-108 L 160,-40 L 118,14 L 20,34 L -64,18 Z"
        hi="M -24,-158 L -54,-100 L -34,-24 L 26,6 L 94,-4 L 134,-42 L 124,-100 L 66,-150 Z"      # other way round: a hole
        ring=ho+" "+hi
        p.fill(ring, C['red']); 
        if not p.sil: p.fill("M -330,-140 L -200,-150 L -110,-90 L -76,0 L 20,26 L 20,64 L -180,30 Z", C['red_s'], clip=ring)
        # the lining, seen on the far inside
        p.fill("M -24,-158 L -54,-100 L -34,-24 L 26,6 L 6,-40 L -8,-96 L 12,-146 L 66,-150 Z", C['inner'])
        p.line(ho); p.line(hi)
        p.line("M -210,-172 L -110,-196 L -10,-200", .8); p.line("M -98,-40 L -108,-100", .7)
        if not p.sil:       # the wind in it
            f=flap*10
            for q in (f"M 6,-60 Q 50,{-96+f} 96,{-70-f} Q 124,{-56-f} 150,{-76+f}", f"M 10,-34 Q 54,{-52-f} 100,{-34+f}", f"M 22,-104 Q 60,{-128+f} 100,{-108-f}"): p.line(q, 1.6, c=C['wind_l'], taper=.1)

def face(p, eye=1.0, brow=0.0, mouth=0):
    """the red flag patch acts: stitches are brows, the torn edge is the mouth. brow -1 worried .. 1 angry"""
    o="M -86,-98 L 84,-104 L 98,-10 L 88,72 L 58,60 L 40,82 L 10,64 L -14,86 L -42,66 L -66,82 L -92,58 L -98,-20 Z"
    p.shape(o, C['red'], "M -110,-110 L -62,-100 L -70,0 L -52,90 L -110,90 Z", C['red_s'], w=.9)
    if p.sil: return
    b=brow*16; h=26*max(eye,.05)
    if eye>.12:
        p.fill(f"M -62,{-30-h*.55-b*.2} L -10,{-30-h*.30+b*.5} L -14,{-30+h*.6} L -52,{-30+h*.7} Z", p.ink_col); p.fill(f"M 18,{-30-h*.30+b*.5} L 70,{-30-h*.55-b*.2} L 62,{-30+h*.7} L 24,{-30+h*.6} Z", p.ink_col)
        p.fill(f"M -40,{-30-h*.30+b*.3} L -20,{-30-h*.2+b*.4} L -22,{-30+h*.42} L -38,{-30+h*.45} Z", C['wind_l']); p.fill(f"M 38,{-30-h*.2+b*.3} L 58,{-30-h*.32+b*.1} L 54,{-30+h*.45} L 40,{-30+h*.42} Z", C['wind_l'])
    elif eye<0:       # squeezed shut with the effort
        p.line("M -64,-44 L -18,-24 L -62,-10", 1.7, corner=60); p.line("M 72,-44 L 26,-24 L 70,-10", 1.7, corner=60)
    else:
        p.line("M -62,-28 L -10,-24", 1.5); p.line("M 18,-24 L 68,-28", 1.5)
    # brows: two rows of stitches
    for i in range(4):
        x=-66+i*18; y=-62-b*(1-i/1.5)*.8; p.line(f"M {x},{y-11} L {x+5},{y+9}", 1.15, taper=.8)
        x=18+i*18; y=-62-b*(i/1.5-1)*.8; p.line(f"M {x+5},{y-11} L {x},{y+9}", 1.15, taper=.8)
    p.line(f"M -72,{-62-b*.8} L -4,{-62+b*.8}", 1.0); p.line(f"M 14,{-62+b*.8} L 82,{-62-b*.8}", 1.0)
    for a,b_,c,d in ((-94,-60,-78,-58),(-100,-10,-84,-12),(82,-60,100,-64),(88,0,106,2)): p.line(f"M {a},{b_} L {c},{d}", .8, taper=.8)
    if mouth==0: p.line("M -46,28 L -24,20 L -4,30 L 18,20 L 40,30 L 58,22", 1.4, corner=70)
    elif mouth==1: p.line("M -34,30 L -8,38 L 22,34 L 54,10", 1.6, corner=60); p.line("M 48,4 L 60,14", 1.0)
    elif mouth==4: p.fill("M 22,20 L 38,16 L 48,28 L 42,44 L 26,44 L 18,32 Z", p.ink_col); p.line("M 2,22 L 8,40", .9); p.line("M 62,12 L 60,34", .9)          # as little as he can
    elif mouth==2:
        m="M -58,14 L -30,20 L -8,10 L 18,20 L 42,10 L 66,18 L 58,46 L 36,38 L 12,50 L -12,38 L -34,50 L -54,40 Z"; p.fill(m, C['storm_s']); p.line(m,.9); p.line("M -54,30 L 62,30",1.0,c=C['wind_l'])
    else:
        m="M -44,8 L -20,16 L 6,6 L 30,16 L 52,8 L 50,48 L 26,66 L -16,66 L -40,46 Z"; p.fill(m, C['storm_s']); p.line(m,1.0)

def boot(p, k=1.0):
    if k!=1.0:
        with p.push(0,0,k): return boot(p)
    b="M -34,-62 L -32,-14 L -40,0 L 36,0 Q 48,-4 42,-18 L 16,-30 L 18,-64 Z"
    p.shape(b, C['boot'], "M -44,-70 L -16,-70 L -14,-22 L -24,4 L -44,4 Z", C['boot_s'])
    p.line("M -34,-51 L 17,-53", .7); p.line("M -37,-8 L 41,-8", .7)

# ------------------------------------------------------------------ the Dredger
def barnacle(p, x, y, r, rot=0):
    with p.push(x,y,r/20,rot=rot):
        p.shape("M -20,8 L -12,-14 L 0,-20 L 12,-14 L 20,8 L 0,14 Z", C['barn'], "M -24,-4 L -4,-4 L -2,20 L -24,20 Z", C['barn_s'], w=.7)
        p.fill("M -8,-12 L 0,-17 L 9,-12 L 4,-6 L -5,-6 Z", p.ink_col)

def leg(p, a, k, f, c, cs, w=1.0):
    """three-point steel leg: hip a, knee k, foot f"""
    (ax,ay),(kx,ky),(fx,fy)=a,k,f
    import math
    def beam(x0,y0,x1,y1,w0,w1):
        d=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/d,(x1-x0)/d
        return f"M {x0+nx*w0},{y0+ny*w0} L {x1+nx*w1},{y1+ny*w1} L {x1-nx*w1},{y1-ny*w1} L {x0-nx*w0},{y0-ny*w0} Z"
    p.shape(beam(ax,ay,kx,ky,26*w,20*w), c)
    p.shape(beam(kx,ky,fx,fy,24*w,5*w), cs)
    r=30*w; p.shape(f"M {kx-r},{ky} L {kx-r*.4},{ky-r} L {kx+r*.6},{ky-r*.8} L {kx+r},{ky+r*.2} L {kx+r*.2},{ky+r} L {kx-r*.7},{ky+r*.7} Z", c)
    p.fill(f"M {kx-6*w},{ky} L {kx},{ky-6*w} L {kx+6*w},{ky} L {kx},{ky+6*w} Z", p.ink_col)

def chain(p, pts, r=9):
    for i,(x,y,a) in enumerate(pts):
        with p.push(x,y,r/9,rot=a):
            if i%2==0:
                p.shape("M -15,-5 L -9,-9 L 9,-9 L 15,-5 L 15,5 L 9,9 L -9,9 L -15,5 Z", C['iron_l'], w=.7); p.fill("M -8,-3 L 8,-3 L 8,3 L -8,3 Z", p.ink_col)
            else: p.shape("M -13,-3.5 L 13,-3.5 L 13,3.5 L -13,3.5 Z", C['iron_l'], w=.6)

def bucket(p, open_=30):
    """the big claw: a clamshell dredging bucket. Hinge at 0,0, mouth to the right"""
    for s_,rot in ((1,open_),(-1,-open_)):
        with p.push(0,0,1,s_,rot=rot*1.0):
            q="M -30,-6 L 10,-96 L 120,-150 L 250,-132 L 316,-62 L 330,-2 L 296,-22 L 280,4 L 246,-22 L 226,4 L 192,-22 L 170,4 L 136,-20 L 60,-6 Z"
            sh="M 60,-6 L 100,-60 L 220,-70 L 340,-20 L 330,20 L 60,20 Z" if s_>0 else "M -40,-10 L 16,-100 L 120,-156 L 200,-150 L 110,-100 L 60,0 Z"
            p.shape(q, C['must'], sh, C['must_s'])
            if not p.sil:
                p.fill("M 126,-150 L 164,-145 L 176,-22 L 140,-22 Z", p.ink_col, clip=q); p.fill("M 206,-142 L 238,-136 L 262,-22 L 230,-22 Z", p.ink_col, clip=q)
                p.line("M 26,-92 L 60,-20", .8)
    p.shape("M -46,-30 L -10,-50 L 34,-34 L 48,4 L 30,40 L -10,50 L -46,30 Z", C['iron'], "M -50,0 L 60,4 L 40,60 L -50,60 Z", C['iron_s'])
    p.fill("M -14,0 L 0,-14 L 14,0 L 0,14 Z", C['must_l'])

def dredger_arm(p, open_=28, claw=(330,-560,-14)):
    """drawn on its own when a hand has to go around the rim"""
    x,y,r=claw
    p.shape(f"M -10,-400 L 60,-470 L 150,-560 L 190,-516 L 120,-420 L 40,-350 Z", C['iron'], "M -20,-390 L 60,-400 L 170,-520 L 200,-500 L 40,-330 Z", C['iron_s'])
    p.line(f"M 170,-540 L {x},{y}", 9.5*LW(p), taper=1); p.line(f"M 170,-540 L {x},{y}", 7.0*LW(p), c=C['iron_l'], taper=1)
    p.shape("M 130,-560 L 178,-590 L 214,-556 L 204,-506 L 160,-496 L 128,-520 Z", C['must'], "M 120,-530 L 220,-540 L 210,-480 L 130,-480 Z", C['must_s'])
    with p.push(x,y,1.12,rot=r): bucket(p, open_)

def LW(p):
    """rods and ropes grow with the picture, outlines don't"""
    M=p.m[-1]; return math.sqrt(abs(M[0,0]*M[1,1]-M[0,1]*M[1,0]))/.86

def dredger(p, open_=28, claw=(330,-560,-14), lampdir=8, guard=0, legs=0, arm=True, lid=0):
    # ---- far legs, black
    leg(p,(-60,-250),(60,-430),(150,-20),C['iron_s'],C['iron_s'],.9)
    leg(p,(120,-250),(270,-380),(330,-10),C['iron_s'],C['iron_s'],.9)
    leg(p,(-220,-260),(-300,-440),(-250,-20),C['iron_s'],C['iron_s'],.9)
    # ---- neck: a crane boom that bends forward, lamp at the end
    boom="M -170,-420 L -150,-690 L -60,-840 L 60,-900 L 80,-852 L -14,-806 L -86,-672 L -96,-420 Z"
    p.shape(boom, C['must_s'])
    if not p.sil:
        z=[(-166,-450),(-100,-500),(-160,-560),(-92,-610),(-148,-690),(-64,-716),(-104,-766),(-14,-806),(-10,-866),(70,-856)]
        for (x0,y0),(x1,y1) in zip(z[:-1],z[1:]): p.line(f"M {x0},{y0} L {x1},{y1}", 1.5, taper=.8)
    with p.push(84,-872,1,rot=lampdir):
        p.shape("M -40,-34 L 10,-64 L 70,-74 L 92,70 L 20,62 L -36,30 Z", C['iron'], "M -44,0 L 90,20 L 96,80 L -44,80 Z", C['iron_s'])
        p.shape("M 70,-74 L 128,-88 L 152,-2 L 142,82 L 92,70 Q 74,0 70,-74 Z", C['lamp'])
        if not p.sil:
            p.fill("M 112,-30 L 136,-34 L 140,24 L 118,28 Z", p.ink_col)
        p.shape("M 56,-90 L 134,-110 L 158,-44 L 72,-26 Z", C['iron'])       # the lid
        p.shape("M 84,54 L 150,52 L 142,92 L 88,82 Z", C['iron_s'], w=.8)
        p.shape("M -6,-60 L -2,-88 L 26,-92 L 32,-66 Z", C['iron_s'], w=.8)
    # ---- far claw, small and quick, held high like a guard
    with piv(p,150,-440,guard):
        p.shape("M 120,-420 L 160,-560 L 250,-640 L 276,-606 L 212,-540 L 180,-400 Z", C['iron_s'])
        with p.push(268,-636,.50,rot=-58): bucket(p, 22)
    # ---- the shell: a wheelhouse grown over
    sh="M -330,-250 L -350,-380 L -270,-500 L -90,-540 L 90,-520 L 230,-440 L 300,-330 L 280,-250 L 200,-210 L -240,-190 Z"
    p.shape(sh, C['must'], "M -360,-300 L -120,-290 L 140,-320 L 310,-360 L 310,-180 L -360,-180 Z", C['must_s'])
    if not p.sil:
        for q in ("M -238,-452 L -206,-470 L -190,-356 L -226,-354 Z","M 40,-524 L 52,-520 L 84,-366 L 74,-364 Z","M -96,-538 L -86,-539 L -62,-352 L -74,-352 Z"): p.fill(q, C['must_s'], clip=sh)
        p.line("M -342,-352 L -100,-344 L 130,-364 L 268,-392", 1.0)
        p.line(sh)
        for x in (-310,-250,-190,-130,-70,-10,50,110,170,225): p.fill(f"M {x-5},{-328-abs(x+40)*.03} L {x},{-334-abs(x+40)*.03} L {x+5},{-328-abs(x+40)*.03} L {x},{-322-abs(x+40)*.03} Z", p.ink_col)
    # mouth: a torn hatch with bucket teeth
    m="M 96,-300 L 292,-342 L 300,-322 L 262,-214 L 170,-176 L 100,-206 Z"
    p.shape(m, C['iron_s'])
    p.shape("M 96,-300 L 292,-342 L 284,-318 L 266,-296 L 250,-324 L 228,-286 L 210,-314 L 184,-274 L 168,-304 L 140,-264 L 126,-296 L 106,-268 Z", C['must_l'], w=.8)
    p.shape("M 100,-206 L 122,-236 L 138,-196 L 164,-222 L 178,-184 L 206,-222 L 218,-190 L 246,-234 L 262,-214 L 170,-160 Z", C['must_l'], w=.8)
    for x,y,r in ((-250,-430,26),(-206,-462,18),(-276,-392,16),(180,-440,20),(212,-414,14),(-20,-246,18),(14,-232,13)): barnacle(p,x,y,r)
    # weed and chain
    for q in ("M -300,-240 L -316,-150 L -300,-110 L -288,-170 L -276,-96 L -258,-160 L -240,-220 Z","M -120,-206 L -128,-130 L -110,-150 L -98,-84 L -84,-150 L -60,-206 Z"): p.shape(q, C['iron_s'], w=.8)
    # ---- near legs
    leg(p,(-230,-250),(-420,-400),(-470,0),C['iron'],C['iron_s'],1.1)
    leg(p,(-110,-220),(-200,-336),(-240,20),C['iron'],C['iron_s'],1.1)
    leg(p,(20,-220),(0,-330),(-40,20),C['iron'],C['iron_s'],1.1)
    if arm: dredger_arm(p, open_, claw)

