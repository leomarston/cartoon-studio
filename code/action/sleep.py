"""Key picture for "The Bell", 1:40: the Dredger asleep in the scrapyard. The clapper hangs round its neck like a cowbell.
Out of the shut eye comes one small claw and polishes it. python3 sleep.py out.png [frame]"""
import sys, math, numpy as np, skia
from math import sin, cos, pi
from ink import *
import cast, harbour as hb, keys, bell
from cast import C
from town import ring_

def clapper(p, a=0.):
    """iron rod with a pear at the end, copper, the only copper thing in the film. hangs from (0,0)"""
    with p.push(0,0,1,rot=a):
        p.line("M 0,-8 A" if 0 else "M 0,0 L 0,150", 13, taper=1); p.line("M 0,0 L 0,150", 9.5, c=C['iron_l'], taper=1); p.line("M -4,6 L -4,146", 2.4, c='#a9bcb0', taper=1)
        q="M -8,-14 Q -30,-40 -8,-56 Q 12,-64 22,-46"; p.line(q,8,taper=1); p.line(q,4.6,c=C["cop"],taper=1)      # half a ring. The other half still hangs on the hook in the bell
        p.shape("M -14,-16 L 14,-16 L 20,0 L 12,18 L -12,18 L -20,0 Z", C['iron'], w=.9); p.fill("M -6,-4 L 6,-4 L 6,6 L -6,6 Z", p.ink_col)
        q="M -14,138 L 14,138 L 40,190 L 50,232 L 34,272 L 0,286 L -34,272 L -50,232 L -40,190 Z"
        p.shape(q, C['cop'], "M -60,130 L -8,130 L -16,200 L -6,290 L -60,290 Z", C['cop_s']); p.fill("M 14,196 L 26,204 L 32,238 L 20,240 Z", C['cop_l'], clip=q); p.line("M -44,214 L 45,210", .9)

def rag(p, u):
    """a red spotted rag, crumpled"""
    p.shape(f"M -34,-10 L -10,-28 L 22,-22 L 40,-4 L 30,20 L 38,46 L 14,34 L -6,{52+6*u} L -16,26 L -44,30 L -30,10 Z", C['red'], "M -50,10 L 44,4 L 44,60 L -50,60 Z", C.get('red_s','#8c2a26'))
    for x,y in((-8,-10),(16,2),(-14,14),(10,24)): p.fill(f"M {x-4},{y} L {x},{y-4} L {x+4},{y} L {x},{y+4} Z", C['sail'])

def asleep(p, t=0.):
    """breathes: the shell lifts, the head hangs, the clapper swings a little and hits the leg"""
    b=.5-.5*cos(t*2*pi/72.); 
    with p.push(0,0,1,1-.02*b): 
        cast.dredger(p, open_=6, claw=(420,-150,74), lampdir=58+3*b, guard=72, arm=True)
    # the head hangs forward now: a lid of iron over the lamp, one slit left
    with p.push(84,-872*(1-.02*b),1,rot=58+3*b):
        p.shape("M 62,-94 L 134,-112 L 168,-40 L 164,60 L 146,94 L 88,82 Q 70,0 62,-94 Z", C['iron'], "M 60,0 L 180,-6 L 170,100 L 60,100 Z", C['iron_s'])
        p.line("M 146,-70 L 158,0 L 146,66", 1.6); [p.fill(f"M {x-5},{y} L {x},{y-5} L {x+5},{y} L {x},{y+5} Z", p.ink_col) for x,y in((92,-72),(90,58),(120,-84),(118,70))]

def picture(t=20.):
    p=Pen(1920,1080,'#17343c'); p.lw=4
    for k,s_,im in hb.layers():
        if k!='front': p.c.drawImage(im,-220,-60,skia.SamplingOptions(skia.FilterMode.kLinear))
    X,Y,S=1230,1000,1.02; b=.5-.5*cos(t*2*pi/72.); ding=max(0,sin(t*2*pi/72.))
    # scrap behind: anchor, a stack of tyres, a bent crane hook
    with p.push(1700,880,1.1,rot=-14):
        p.line("M 0,-330 L 0,-20",15,taper=1); p.line("M 0,-330 L 0,-20",11,c=C['iron_s'],taper=1); p.shape("M -150,-120 L -120,-60 L -40,-14 L 0,-6 L 40,-14 L 120,-60 L 150,-120 L 168,-60 L 120,16 L 40,54 L 0,62 L -40,54 L -120,16 L -168,-60 Z",C['iron_s']); p.shape("M -80,-300 L 80,-300 L 80,-276 L -80,-276 Z",C['iron_s'])
    for i in range(3): p.shape(f"M {150+i*8},{930-i*58} L {190+i*8},{896-i*58} L {330+i*8},{894-i*58} L {372+i*8},{928-i*58} L {330+i*8},{960-i*58} L {190+i*8},{962-i*58} Z",'#1f3a40',f"M {140+i*8},{932-i*58} L {380+i*8},{930-i*58} L {380+i*8},{980-i*58} L {140+i*8},{980-i*58} Z",'#16292f')
    hb.shadow(p,X,Y,560,60)
    with p.push(X,Y,-S,S): asleep(p,t)
    # chain round the neck, and the clapper hangs from it in the air, where everybody can see it
    a=5*sin(t*2*pi/72.*2+.6); kx,ky=X+26,Y-742
    L=[(X+104,Y-856),(X+92,Y-826),(X+72,Y-798),(X+50,Y-772),(kx+4,ky-6)]
    cast.chain(p,[(x,y,math.degrees(math.atan2(L[min(m+1,len(L)-1)][1]-L[max(m-1,0)][1],L[min(m+1,len(L)-1)][0]-L[max(m-1,0)][0]))) for m,(x,y) in enumerate(L)],10)
    cast.chain(p,[(X+122,Y-846,28)],10)
    with p.push(kx,ky,.74): clapper(p,a)
    # and the small claw comes out of the slit and polishes
    bx,by=kx-math.sin(math.radians(a))*170,ky+168; hx,hy=X-122,Y-722; r=7*sin(t*1.1); cx,cy=bx-50+r,by+4*cos(t*1.1)
    q=f"M {hx},{hy} L {hx-34},{hy+70} L {hx+4},{hy+164} L {cx-40},{cy+4}"
    p.line(q,7.,taper=1); p.line(q,4.8,c=C['must_s'],taper=1); [p.shape(f"M {x-11},{y-9} L {x+9},{y-12} L {x+12},{y+8} L {x-8},{y+11} Z",C['must'],w=.8) for x,y in((hx-34,hy+70),(hx+4,hy+164))]
    with p.push(cx+16,cy,.80,rot=10*sin(t*1.1)): rag(p,sin(t*1.1))
    with p.push(cx-42,cy+2,.25,rot=4): cast.bucket(p,14)
    for i in range(3): [ring_(p,bx,by,74+30*i+26*ding,1,a0,a0+1.0,1.8,.9*(1-i*.28)) for a0 in(-.5,)]
    # two who can't believe it
    hb.shadow(p,420,1006,150,20); hb.shadow(p,250,1020,150,18)
    with p.push(214,1016,.86): bell.sit(p,head=-14,eye=1.,look=6)
    with p.push(470,1024,.74): cast.wick(p,arm=17,mood=0,brow=-9,tilt=-4)
    for i in range(6): x=60+i*46; p.line(f"M {x},{1046-6*(i%2)} L {x+26},{1044-6*(i%2)}",1.2,a=.6)
    return p
if __name__=='__main__': picture(float(sys.argv[2]) if len(sys.argv)>2 else 20.).save(sys.argv[1] if len(sys.argv)>1 else 'sleep.png')
