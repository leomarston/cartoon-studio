"""Key picture for "The Bell", 4:40: two giants on crates make very small music. He blows over a bottle, the machine plucks its own neck.
The dog beats time between them, always beside the beat. python3 duet.py out.png [frame]"""
import sys, math, numpy as np, skia
from math import sin, cos, pi
from ink import *
import cast, harbour as hb, bell, town
from cast import C
from town import ring_

def crate(p, w, h, c='#6a5138', cs='#453425', seed=0):
    """standing on (0,0), a little crooked"""
    q=f"M {-w/2},0 L {-w/2+6},{-h} L {w/2-4},{-h-8} L {w/2},-6 Z"; p.shape(q,c,f"M {-w/2-10},10 L {-w*.18},10 L {-w*.16},{-h-20} L {-w/2-10},{-h-20} Z",cs)
    for i in range(1,4): y=-h*i/4; p.line(f"M {-w/2+4},{y} L {w/2-4},{y-5}",1.1,clip=q)
    p.shape(f"M {-w/2},0 L {-w/2+6},{-h} L {-w/2+36},{-h-1} L {-w/2+30},-1 Z",c,w=.8); p.shape(f"M {w/2-34},-5 L {w/2-36},{-h-7} L {w/2-4},{-h-8} L {w/2},-6 Z",c,w=.8)
    p.shape(f"M {-w/2-10},{-h+4} L {-w/2-4},{-h-22} L {w/2+6},{-h-30} L {w/2+10},{-h-4} Z",c,w=.9)
    for x in(-w/2+16,w/2-20): [p.fill(f"M {x-3},{y} L {x},{y-3} L {x+3},{y} L {x},{y+3} Z",p.ink_col) for y in(-h-10,-18)]

def wind_(p, L, w=2.6, a=1.): p.line(L,w,c=C['wind_l'],taper=.5,a=a)

def picture(t=10.):
    p=Pen(1920,1080,'#17343c'); p.lw=4; sm=skia.SamplingOptions(skia.FilterMode.kLinear)
    for k,s_,im in hb.layers():
        if k!='front': p.c.drawImage(im,-330,-60,sm)
    b=t*2*pi/48.; sw=sin(b); pl=max(0.,cos(b*2))                 # breath, swaying, the pluck
    # the light of a ship's lamp on a barrel, warm, the only one far and wide
    lx,ly=1010,1000; p.fill(f"M {lx-560},1000 L {lx-250},930 L {lx+260},926 L {lx+600},990 L {lx+420},1070 L {lx-420},1074 Z",C['lamp'],.20); p.fill(f"M {lx-300},1004 L {lx-120},958 L {lx+140},956 L {lx+320},1000 L {lx+200},1046 L {lx-210},1048 Z",C['lamp'],.22)
    # ---- the machine on two crates, legs drawn in
    X,Y=1420,1010
    hb.shadow(p,X-20,Y,640,50)
    for lf in((-300,-250,-330,-500,-356,-6),(290,-250,340,-470,372,-2)):
        with p.push(X,Y,-.80,.80): cast.leg(p,(lf[0]*.8,lf[1]-90),(lf[2]*1.25,lf[3]-10),(lf[4]*1.35,lf[5]+6),C['iron_s'],C['iron_s'],.9)
    with p.push(X-140,Y-6,1.02): crate(p,270,196)
    with p.push(X+170,Y-8,1.0): crate(p,290,190,'#5d4a39','#3b2f28')
    with p.push(X,Y-104,-.80,.80-.008*sw):
        with p.push(0,196,1): pass
        # its neck is a harp now: strings of rope wire between boom and shell
        cast_leg=cast.leg; cast.leg=lambda *a,**k:None           # the long legs are folded away
        try: cast.dredger(p,open_=10,claw=(300,-760,184),lampdir=26+5*sw,guard=24,arm=False)
        finally: cast.leg=cast_leg
        for i,(x0,y0,x1,y1) in enumerate(((-86,-676,-40,-540),(-62,-724,0,-534),(-34,-774,40,-528),(2,-816,84,-520),(40,-842,130,-500))):
            d=(8*sin(t*2.6+i)*pl) if i==2 else 0; p.line(f"M {x0},{y0} L {(x0+x1)/2+d},{(y0+y1)/2} L {x1},{y1}",1.5,c=C['wind_l'],taper=1)
            for x,y in((x0,y0),(x1,y1)): p.fill(f"M {x-6},{y} L {x},{y-6} L {x+6},{y} L {x},{y+6} Z",C['must_l'])
        # eyelid: half shut, it is listening to itself
        with p.push(84,-872,1,rot=26+5*sw): p.shape("M 56,-92 L 134,-112 L 156,-48 L 150,-6 L 78,8 Z",C['iron'],w=.9); p.line("M 80,2 L 148,-10",1.4)
        # short folded legs over the edge of the crates
        for x,k in((-230,1.),(-70,.9),(130,1.)): cast.leg(p,(x,-230),(x-66*k,-316),(x-90*k,-30),C['iron'],C['iron_s'],.95)
        cx,cy=70-10*pl,-656+6*pl
        p.shape("M 150,-400 L 236,-470 L 330,-560 L 366,-520 L 292,-420 L 200,-350 Z",C['iron'],"M 140,-390 L 230,-400 L 350,-520 L 380,-500 L 210,-330 Z",C['iron_s'])
        p.line(f"M 340,-540 L {cx+92},{cy}",9.5*cast.LW(p),taper=1); p.line(f"M 340,-540 L {cx+92},{cy}",7*cast.LW(p),c=C['iron_l'],taper=1)
        p.shape("M 306,-566 L 352,-590 L 386,-556 L 376,-508 L 334,-498 L 304,-524 Z",C['must'],w=.9)
        with p.push(cx+92,cy,.36,rot=186): cast.bucket(p,16+14*pl)
    [ring_(p,X+18,Y-104-660*.80,58+24*pl,2,a0,a0+.9,1.7,.8*pl+.12) for a0 in(-2.1,-1.0)]
    # ---- he, on one crate, his point hangs over the edge with the boot on it
    GX,GY=500,1000; hb.shadow(p,GX,GY,470,46)
    with p.push(GX+10,GY-150-4*sw,.80): cast.gale(p,eye=.25,brow=-.4,mouth=1,near=False,na=14,nf=-6,fa=-34,ff=-46,fh=-14,flap=.18*sw,head=(6,4,5+1.5*sw))
    with p.push(GX+4,GY,1.06): crate(p,300,190,'#6f553a','#48372a')
    p.shape(f"M {GX-40},{GY-222} L {GX+66},{GY-226} L {GX+92},{GY-150} L {GX+72},{GY-92} L {GX+44},{GY-96} L {GX+34},{GY-160} Z",C['storm'],f"M {GX-50},{GY-230} L {GX+4},{GY-228} L {GX+52},{GY-140} L {GX+50},{GY-86} L {GX+20},{GY-86} Z",C['storm_s']); p.fill(f"M {GX+36},{GY-150} L {GX+88},{GY-164} L {GX+90},{GY-146} L {GX+38},{GY-130} Z",C['storm_l'])
    with p.push(GX+52,GY-24+3*abs(sin(b*2)),.92,rot=4*sin(b*2)): cast.boot(p,1.2)
    with p.push(GX+10,GY-150-4*sw,.80): cast.gale_near(p,na=10,nf=-18,nh=4); cast.gale_plate(p,.1*sw)
    # the bottle, in two fingers, in front of the hood
    bx,by=GX+262,GY-690-3*sw
    with p.push(bx,by+96,1.02,rot=8): town.bottle(p,132,.55,1.,t,1)
    wind_(p,f"M {GX+132},{by-34} Q {GX+190},{by-58} {bx-6},{by-40} Q {bx+40},{by-26} {bx+92},{by-62}",3.0); wind_(p,f"M {GX+150},{by-14} Q {GX+206},{by-34} {bx+4},{by-34}",2.2)
    [ring_(p,bx+16,by-46,46+10*sw,3,-.9,.5,1.7,.9) for _ in(0,)]
    # ---- in the middle: the dog beats time. Beside the beat
    hb.shadow(p,960,1012,190,22)
    with p.push(960,1012,1.0): bell.sit(p,head=-18+4*sin(b+1.1),eye=.05,t=t*.55,ear=-.6)
    ta=t*.55; [p.line(f"M {960-150-16*i},{1012-34-20*i} L {960-186-20*i},{1012-46-24*i}",1.6,c=C['wind_l'],a=.8) for i in range(2)]
    # lamp on a little barrel
    with p.push(1130,1024,.78):
        p.shape("M -46,0 L -58,-46 L -46,-96 L 46,-98 L 58,-48 L 46,-2 Z",'#6a5138',"M -64,4 L -18,4 L -24,-100 L -64,-100 Z",'#453425'); p.line("M -54,-28 L 54,-30",2.2); p.line("M -54,-70 L 54,-72",2.2)
        p.shape("M -24,-98 L -28,-150 L 0,-172 L 28,-152 L 24,-98 Z",C['lamp'],w=.9); p.shape("M -32,-148 L 0,-180 L 32,-150 L 24,-142 L -24,-140 Z",C['iron'],w=.9); p.shape("M -30,-96 L 30,-97 L 28,-108 L -28,-107 Z",C['iron'],w=.8); p.line("M -14,-178 Q 0,-206 14,-178",1.6); p.fill("M -8,-108 L 0,-140 L 8,-108 Z",'#fff3c8')
    return p
if __name__=='__main__': picture(float(sys.argv[2]) if len(sys.argv)>2 else 10.).save(sys.argv[1] if len(sys.argv)>1 else 'duet.png')
