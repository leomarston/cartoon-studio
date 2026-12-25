"""Wick, Gale, the Dredger. Ground is y=0, up is negative, everyone looks right."""
from ink import *

C = dict(sail='#d9cdb0', sail_s='#a3967f', band='#c98f2b', band_s='#946621', skin='#c98d68', skin_s='#9d674c', hair='#231f2b',
         boot='#2f5a58', boot_s='#1f3f42', white='#ece9dc', inner='#5d5142', sock='#b9b7aa', sockb='#7a4638', rope='#8a7350',
         storm='#26343f', storm_s='#18222b', storm_l='#3b5361', wind='#8fb8b8', wind_l='#c8dcd6',
         rust='#a9502c', rust_s='#74331f', rust_l='#c8743c', iron='#3a3f45', iron_s='#25292f', lamp='#f0d9a0')

def grommet(p, x, y, r=5):
    p.fill(f"M {x-r},{y} L {x},{y-r} L {x+r},{y} L {x},{y+r} Z", p.ink_col)

def wick(p):
    # ---- legs
    p.shape("M -34,-80 L -40,-36 L -22,-34 L -16,-80 Z", C['skin'])
    p.shape("M 34,-80 L 42,-30 L 57,-32 L 52,-80 Z", C['skin'])
    sock="M 39,-44 L 42,-14 Q 42,-2 54,0 L 88,0 Q 98,-4 92,-14 L 62,-24 L 58,-46 Z"
    p.shape(sock, C['sock'])
    if not p.sil:
        p.fill("M 36,-37 L 62,-39 L 62,-31 L 38,-29 Z", C['sockb'], clip=sock)
        p.fill("M 70,-26 L 100,-14 L 98,4 L 82,4 Z", C['sockb'], clip=sock); p.line(sock)
    boot="M -58,-62 L -56,-14 L -64,0 L 12,0 Q 24,-4 18,-18 L -8,-30 L -6,-64 Z"
    p.shape(boot, C['boot'], "M -66,-70 L -40,-70 L -38,-22 L -48,4 L -70,4 Z", C['boot_s'])
    p.line("M -58,-51 L -7,-53", .7); p.line("M -61,-8 L 17,-8", .7)
    # ---- far sleeve, too long, the cuff hangs open
    p.shape("M 22,-226 L 70,-190 L 124,-112 L 148,-84 L 108,-62 L 70,-112 L 30,-160 Z", C['sail_s'])
    p.shape("M 148,-84 L 108,-62 L 116,-50 L 154,-74 Z", C['inner'], w=.8)
    # ---- coat: one big triangle of sailcloth
    coat="M -30,-246 L 26,-248 L 62,-176 L 112,-58 L 84,-66 L 60,-46 L 22,-62 L -10,-40 L -44,-60 L -86,-36 L -132,-52 L -78,-160 Z"
    p.shape(coat, C['sail'], "M -34,-250 L -18,-250 L -46,-160 L -66,-30 L -150,-30 L -110,-160 Z", C['sail_s'])
    if not p.sil:
        p.fill("M -112,-116 L 98,-98 L 110,-70 L -124,-84 Z", C['band'], clip=coat)
        p.fill("M -140,-120 L -53,-112 L -58,-78 L -140,-84 Z", C['band_s'], clip=coat)
        p.line(coat)
    p.line("M 18,-240 L 34,-160 L 26,-60", .9)
    p.line("M 32,-150 L 58,-122", .6); p.line("M -12,-42 L 0,-112", .8); p.line("M 60,-48 L 56,-92", .6); p.line("M -50,-62 L -40,-104",.6)
    # patch with stitches
    p.shape("M 44,-196 L 58,-170 L 44,-158 L 36,-180 Z", C['band'], w=.6)
    for x,y in ((8,-200),(16,-156)): grommet(p, x, y)
    # ---- hood: the peak of the sail, hanging back
    p.shape("M -24,-244 L -78,-250 L -134,-300 L -150,-342 L -100,-326 L -44,-292 L 4,-262 L 36,-252 L 28,-230 L -4,-226 Z", C['sail'],
            "M -160,-340 L -120,-286 L -74,-252 L -10,-238 L 36,-240 L 20,-216 L -80,-230 L -160,-290 Z", C['sail_s'])
    grommet(p, -134, -326, 4.5)
    p.line("M -138,-322 Q -160,-300 -152,-268 Q -148,-250 -158,-236", 1.5, c=C['rope'], taper=.8)
    # ---- near sleeve
    slv="M -48,-232 L -10,-216 L -26,-160 L -40,-88 L -112,-84 L -104,-156 L -76,-212 Z"
    p.shape(slv, C['sail'], "M -80,-232 L -58,-222 L -84,-156 L -92,-76 L -124,-76 L -116,-170 Z", C['sail_s'])
    p.shape("M -40,-88 L -112,-84 L -108,-68 L -46,-72 Z", C['inner'], w=.8)
    p.line("M -28,-170 L -58,-156", .7); p.line("M -33,-136 L -56,-128", .6)
    head(p)

E1="M -4,-346 L 34,-338 L 34,-314 Q 26,-298 12,-300 Q -4,-304 -6,-326 Z"
E2="M 50,-338 L 69,-345 L 71,-328 Q 68,-306 58,-304 Q 48,-308 48,-322 Z"

def head(p, dx=0, brow=0, mouth=0):
    p.fill("M -14,-262 L 22,-262 L 22,-236 L -10,-236 Z", C['skin_s'])
    p.shape("M -46,-332 Q -78,-348 -76,-318 Q -72,-294 -46,-298 Z", C['skin'], "M -64,-326 L -50,-326 L -50,-304 Z", C['skin_s'], w=.9)
    face="M -52,-392 L -54,-316 L -38,-274 L 4,-250 L 34,-248 L 62,-266 Q 82,-280 78,-300 L 66,-322 L 72,-348 L 62,-398 Z"
    p.shape(face, C['skin'], "M -60,-330 L -44,-322 L -28,-280 L 12,-256 L 40,-254 L 30,-236 L -60,-260 Z", C['skin_s'])
    for e in (E1, E2): p.fill(e, C['white'])
    p.fill(f"M {13+dx},-342 L {28+dx},-339 L {28+dx},-316 L {20+dx},-309 L {12+dx},-317 Z", p.ink_col, clip=E1)
    p.fill(f"M {57+dx},-342 L {67+dx},-345 L {67+dx},-320 L {62+dx},-313 L {56+dx},-320 Z", p.ink_col, clip=E2)
    p.line("M -8,-346 L 36,-336", 1.5, taper=.5); p.line("M 48,-337 L 71,-345", 1.4, taper=.5)
    p.line("M 2,-301 Q 12,-296 24,-300", .6)
    # nose is a wedge that breaks the line of the eyes
    p.fill("M 42,-326 L 60,-302 L 42,-296 Z", C['skin']); p.line("M 44,-326 L 61,-302 L 42,-296", 1.0)
    if mouth==0:
        p.line("M 14,-276 Q 34,-268 56,-282", 1.1); p.line("M 58,-287 L 53,-277", .7)
    p.line("M 28,-262 L 40,-263", .6)
    for x,y in ((6,-290),(17,-286),(-3,-296)): p.fill(f"M {x},{y} L {x+4},{y-1} L {x+5},{y+3} L {x+1},{y+4} Z", C['skin_s'])
    p.fill(f"M -10,{-364-brow} L 36,{-352+brow} L 36,{-343+brow} L -8,{-353-brow} Z", C['hair']); p.fill(f"M 48,{-351+brow} L 72,{-362-brow} L 73,{-353-brow} L 50,{-343+brow} Z", C['hair'])
    # hair: wet and heavy; one lock hangs over the near eye and across the cheek
    p.shape("M -56,-318 L -74,-352 L -70,-392 L -46,-424 L -6,-438 L 34,-434 L 62,-418 L 82,-388 L 92,-352 L 78,-366 L 66,-384 L 62,-364 L 44,-392 "
            "L 22,-398 L 12,-372 L 8,-338 L 14,-300 L 2,-282 L -12,-316 L -16,-352 L -26,-372 L -34,-346 L -42,-316 L -50,-340 Z", C['hair'])
    p.shape("M -52,-414 L -84,-432 L -96,-458 L -66,-446 L -26,-434 Z", C['hair'], w=.9)
    p.line("M -36,-404 Q -14,-420 18,-416", .7, c='#544c66'); p.line("M -48,-384 Q -34,-404 -14,-406", .6, c='#544c66'); p.line("M 0,-388 Q -4,-350 4,-306", .6, c='#544c66')
