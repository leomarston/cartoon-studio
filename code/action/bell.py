"""New cast and places for "The Bell": the dog (six poses), the tower close up. python3 bell.py out.png"""
import sys, random
from cast import *; import harbour as hb
D=dict(c='#6f7f78', s='#4c5a56', l='#a9b3a4', nose='#1b1f24', scarf=C['red'], scarf_s=C['red_s'])
def dhead(p,eye=1.,look=0,ear=0.,mouth=0,brow=0):
    """long wedge with a beard, one ear up, one ear broken. Neck at 0,0, looks right"""
    with piv(p,-26,-54,-ear*26): p.shape("M -44,-50 L -70,-112 L -44,-132 L -14,-66 Z",D['s'])                       # far ear, up
    if mouth: p.shape("M 24,-16 L 108,-14 L 96,16 L 40,20 Z",C['storm_s']); p.fill("M 44,-2 L 92,0 L 84,14 L 50,16 Z",C['red'])
    h="M -52,-20 L -56,-62 L -30,-86 L 14,-88 L 44,-66 L 122,-50 L 142,-34 L 136,-14 L 96,-6 L 100,14 L 80,4 L 74,24 L 58,8 L 44,28 L 34,10 L -6,18 L -36,8 Z" if not mouth else "M -52,-20 L -56,-62 L -30,-86 L 14,-88 L 44,-66 L 122,-56 L 142,-42 L 136,-24 L 96,-14 L 40,-10 L 30,14 L -6,18 L -36,8 Z"
    p.shape(h,D['c'],"M -60,-24 L -20,-12 L 40,-14 L 140,-20 L 140,40 L -60,40 Z",D['s'])
    if mouth: p.shape("M 34,18 L 88,14 L 94,28 L 78,24 L 72,42 L 58,28 L 46,44 L 36,28 Z",D['c'],w=.9)
    p.shape("M 116,-56 L 140,-56 L 152,-42 L 142,-28 L 122,-36 Z",D['nose'],w=.8)
    p.shape("M -4,-80 L 0,-96 L 16,-90 L 30,-98 L 38,-86 L 58,-84 L 48,-72 L 54,-62 L 34,-66 L 12,-70 Z",D['l'],w=.9)                       # eyebrows like a sea captain
    if eye>.15:
        e="M 14,-68 L 42,-66 L 42,-46 L 30,-40 L 16,-46 Z"; p.fill(e,C['white']); p.fill(f"M {24+look*7},-66 L {36+look*7},-64 L {36+look*7},-48 L {28+look*7},-44 L {23+look*7},-50 Z",p.ink_col,clip=e); p.line(f"M 10,{-70-brow*8} L 46,{-66+brow*6}",1.5,taper=.5)
        if eye<.8: p.fill(f"M 8,-74 L 48,-72 L 48,{-46-22*eye} L 8,{-48-22*eye} Z",D['s'],clip=e); p.line(f"M 13,{-48-22*eye} L 43,{-46-22*eye}",1.2)
    else: p.line("M 10,-56 L 27,-47 L 45,-56",1.5,corner=70)
    with piv(p,-30,-72,ear*40): p.shape("M -46,-60 L -58,-104 L -30,-120 L 6,-104 L -4,-82 L -22,-92 L -16,-66 Z",D['c'],"M -60,-60 L -40,-90 L -26,-112 L -60,-120 Z",D['s'])          # near ear, broken over
    p.line("M 60,-44 L 74,-38",.7); p.line("M 58,-34 L 72,-30",.7)
def scarf(p,a=0.):
    p.shape("M -44,-14 L 6,-6 L 30,-14 L 34,8 L 2,24 L -44,14 Z",D['scarf'],"M -50,4 L 40,6 L 30,30 L -50,30 Z",D['scarf_s'])
    with piv(p,-30,4,a): p.shape("M -40,2 L -18,8 L -34,58 L -50,48 L -62,60 Z",D['scarf'],w=.9)
def tail(p,x,y,a=0.):
    with p.push(x,y,1,rot=a): p.shape("M 14,-14 L -40,-44 L -84,-96 L -92,-78 L -108,-84 L -98,-58 L -112,-54 L -74,-18 L 4,18 Z",D['c'],"M -120,-60 L -60,-40 L 10,4 L 0,30 L -80,0 Z",D['s'])
def dleg(p,x0,y0,xk,yk,x,y,far=False,w=17):
    c=D['s'] if far else D['c']; p.shape(f"M {x0-w},{y0} L {xk-w*.75},{yk} L {x-w*.6},{y-12} L {x-w*.6},{y} L {x+w*1.5},{y} L {x+w*1.4},{y-12} L {x+w*.6},{y-16} L {xk+w*.75},{yk} L {x0+w},{y0} Z",c)
    p.line(f"M {x+w*.5},{y} L {x+w*.5},{y-8}",.7)
BODY="M -120,-152 L -84,-172 L -34,-150 L 14,-138 L 54,-146 L 98,-180 L 122,-140 L 112,-96 L 84,-78 L 70,-60 L 52,-80 L 20,-88 L -4,-62 L -28,-78 L -70,-80 L -112,-92 L -136,-120 Z"
def body(p,q=BODY): p.shape(q,D['c'],"M -140,-126 L -60,-112 L 40,-110 L 130,-120 L 120,-50 L -130,-50 Z",D['s'])
def stand(p,t=0): tail(p,-118,-134,10*math.sin(t)); dleg(p,-78,-104,-96,-54,-70,0,True); dleg(p,88,-104,92,-54,96,0,True); body(p); dleg(p,-104,-108,-124,-56,-100,2); dleg(p,62,-100,64,-52,66,2); p.push(112,-168); scarf(p); dhead(p); p.pop()
def duck(p): 
    tail(p,-124,-46,-30); dleg(p,-60,-40,-20,-20,-50,0,True); body(p,"M -130,-62 L -60,-78 L 40,-72 L 110,-70 L 130,-40 L 110,-10 L 60,-4 L 20,-10 L -20,-2 L -70,-8 L -120,-6 L -146,-30 Z"); p.shape("M 60,-22 L 150,-24 L 176,-14 L 176,2 L 60,4 Z",D['c']); p.shape("M -110,-40 L -60,-50 L -30,-20 L -40,2 L -120,2 Z",D['c'])
    p.push(120,-36,1,rot=6); scarf(p,40); dhead(p,eye=.05,ear=1.7); p.pop()
def sniff(p): tail(p,-116,-150,24); dleg(p,-74,-116,-92,-58,-66,0,True); dleg(p,84,-84,104,-44,96,0,True); body(p,"M -126,-174 L -92,-192 L -40,-160 L 12,-130 L 62,-124 L 104,-132 L 124,-100 L 108,-66 L 84,-54 L 66,-40 L 46,-60 L 14,-76 L -8,-66 L -30,-86 L -74,-92 L -116,-104 L -140,-136 Z"); dleg(p,-104,-114,-126,-58,-100,2); dleg(p,58,-80,70,-42,60,2); p.push(116,-96,1,rot=42); scarf(p,-30); dhead(p,eye=.45,look=.4,ear=.4); p.pop()
def sit(p,head=0,t=0,**k): 
    tail(p,-86,-14,-46+16*math.sin(t)); dleg(p,52,-100,58,-54,64,0,True); body(p,"M -40,-176 L 20,-206 L 66,-190 L 80,-140 L 70,-90 L 50,-60 L 20,-30 L -6,-10 L -70,-4 L -104,-20 L -108,-66 L -84,-124 Z"); p.shape("M -96,-60 L -50,-84 L -8,-54 L 6,-16 L 44,-14 L 46,2 L -84,2 L -108,-22 Z",D['c'],"M -110,-30 L 50,-20 L 50,10 L -110,10 Z",D['s']); dleg(p,38,-110,36,-56,40,2); p.push(36,-196,1,rot=head); scarf(p); dhead(p,**k); p.pop()
def bark(p): tail(p,-118,-142,36); dleg(p,-78,-104,-104,-52,-92,0,True); dleg(p,88,-110,112,-60,126,-6,True); body(p); dleg(p,-104,-108,-134,-54,-122,2); dleg(p,62,-100,86,-54,98,2); p.push(108,-172,1,rot=-24); scarf(p,24); dhead(p,mouth=1,ear=-.9,brow=1); p.pop()
def listen(p): sit(p,head=-34,eye=.05,ear=-1.2)
def curled(p,breath=0.):
    """asleep in a ring, nose on the tail"""
    b=breath*5; body(p,f"M -132,-30 L -124,-82 L -84,{-116-b} L -40,{-112-b} L 6,{-136-b} L 62,{-124-b} L 108,{-88-b} L 134,-46 L 130,-10 L 100,0 L -96,0 Z"); p.line(f"M -44,-54 Q 20,{-104-b} 88,-52",1.1); p.line(f"M 40,{-120-b} L 52,-96",.8); p.line(f"M 74,{-108-b} L 82,-86",.8)
    p.shape("M 86,-34 L 132,-20 L 118,4 L 20,12 L -70,10 L -118,2 L -96,-8 L -122,-18 L -88,-22 L 10,-20 Z",D['c'],"M 140,-6 L 20,0 L -120,-4 L -120,14 L 140,14 Z",D['s'])
    p.push(20,-26,-1,1,rot=-6); scarf(p,60); dhead(p,eye=0.,ear=1.2); p.pop()
def paws(p,peek=1.):
    """flat on the floor, both paws over the eyes. And one eye looks out"""
    tail(p,-124,-46,-46); dleg(p,-60,-40,-20,-20,-50,0,True); body(p,"M -130,-62 L -92,-104 L -40,-84 L 40,-60 L 110,-50 L 130,-34 L 110,-8 L 60,-2 L 20,-8 L -20,0 L -70,-4 L -120,-2 L -146,-26 Z"); p.shape("M -124,-60 L -80,-88 L -30,-40 L -40,2 L -120,2 L -140,-24 Z",D['c'],"M -140,-20 L -30,-24 L -30,6 L -140,6 Z",D['s'])
    p.push(108,-26,1,rot=9); scarf(p,60); dhead(p,eye=1.*peek,look=.7,ear=1.9,brow=-1.4)
    p.shape("M -20,30 L 6,-30 L 14,-76 L 34,-90 L 52,-78 L 44,-60 L 34,-20 L 24,34 Z",D['c'],"M -20,30 L 6,-30 L 14,-80 L 24,-84 L 14,34 Z",D['s']); [p.line(f"M {24+i*9},-86 L {26+i*8},-74",.8) for i in range(2)]; p.pop()
def tower(p,swing=0.,wick_=True,clap=False):
    """the bell stand from the front, a little from below"""
    st="M -300,40 L -258,-250 L 262,-262 L 320,40 Z"; p.shape(st,'#878c80',"M -310,50 L -264,-260 L -110,-256 L -130,50 Z",'#5b635d')
    r=random.Random(3)
    for y in (-206,-146,-84,-20):
        for i in range(5):
            x=-262+i*118+r.uniform(-30,20); p.shape(f"M {x},{y} L {x+r.uniform(70,96)},{y-4} L {x+r.uniform(74,98)},{y+40} L {x+4},{y+44} Z",r.choice(('#7c8277','#91968a','#6d746b')),w=.7) if r.random()<.62 else None
    p.line(st); p.shape("M -286,-250 L 292,-264 L 300,-292 L -294,-278 Z",'#a0a496',w=1.1)
    for x,w in ((-236,34),(212,34)): p.shape(f"M {x},-284 L {x+w},-285 L {x+w-4},-720 L {x+4},-720 Z",'#5b4636',f"M {x},-284 L {x+w*.4},-284 L {x+w*.4},-720 L {x},-720 Z",'#3f2f25'); p.line(f"M {x+w*.6},-300 L {x+w*.55},-460",.6); p.line(f"M {x+w*.7},-540 L {x+w*.6},-700",.6)
    p.shape("M -262,-690 L 270,-700 L 272,-742 L -264,-732 Z",'#6b5341',"M -270,-710 L 280,-716 L 280,-690 L -270,-680 Z",'#4a392d')
    p.shape("M -340,-726 L -30,-930 L 34,-934 L 346,-738 L 300,-722 L -300,-712 Z",C['red'],"M -350,-720 L -30,-940 L -40,-700 Z",C['red_s'])
    for i in range(-3,4): p.line(f"M {i*12},-926 L {i*88},-722",.8)
    for x,y in ((-190,-770),(-70,-800),(90,-780),(200,-752),(20,-856)): p.line(f"M {x-26},{y} L {x+22},{y-2}",.8)
    # rope, over the wheel and down
    with piv(p,0,-700,swing):
        p.shape("M -40,-716 L 40,-718 L 34,-676 L -34,-674 Z",'#4a392d')
        b="M -150,-330 L -132,-372 L -112,-470 L -96,-590 L -58,-652 L 0,-670 L 60,-654 L 98,-592 L 116,-470 L 138,-372 L 158,-330 Z"
        if clap:                                                 # it hangs where it belongs, and it swings later than the bell
            import sleep
            with p.push(4,-440,.86,rot=-1.5*swing): sleep.clapper(p,0)
        p.shape("M -150,-330 L 158,-330 L 130,-306 L 0,-298 L -124,-306 Z",C['front'] if 'front' in C else '#0b1418'); p.shape(b,C['must'],"M -170,-320 L -140,-470 L -120,-600 L -50,-670 L -40,-560 L -66,-420 L -76,-320 Z",C['must_s'])
        for y,w in ((-404,126),(-424,122),(-600,92)): p.line(f"M {-w},{y} Q 0,{y+22} {w+6},{y}",.9)
        p.shape("M 16,-560 L 58,-556 L 62,-500 L 40,-488 L 16,-504 Z",C['must_s'],w=.7)
        # the hook where the clapper should be
        if not clap: p.line("M 4,-312 L 6,-262 Q 30,-240 34,-268",2.6,c=C['iron_l'],taper=.8)
    p.line("M 176,-716 Q 196,-500 186,-300 Q 182,-180 206,-60 Q 212,-10 190,24",2.6,c=C['rope'],taper=.9)
    p.shape("M 178,10 L 206,4 L 212,44 L 190,58 L 172,40 Z",C['red'],w=.9)
if __name__=='__main__':
    p=Pen(1920,1080,'#54777c'); p.lw=4
    for i,(n,f) in enumerate((('stand',stand),('duck',duck),('sniff',sniff),('bark',bark),('sit',sit),('listen',listen))):
        with p.push(170+350*(i%3),440+480*(i//3),.86): f(p)
    g=p
    p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(1080,0,1920,1080)); p.c.translate(1080,0); p.c.scale(.62,.62)
    for k,s_,im in hb.layers():
        if k in('sky','far','ground'): p.c.drawImage(im,-1500*s_ if k!='ground' else -1200,260 if k!='sky' else 0,skia.SamplingOptions(skia.FilterMode.kLinear))
    p.c.restore()
    with p.push(1500,960,.94): tower(p,swing=7)
    with p.push(1672,1006,.40): wick(p,mood=1,shut=True,tilt=-14,arm=24)
    with p.push(1400,1012,.44): listen(p)
    p.save(sys.argv[1] if len(sys.argv)>1 else 'bell.png')
