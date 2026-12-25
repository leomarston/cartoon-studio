"""The storyboard of "The Bell": one picture per beat, no text. python3 board.py [numbers] -> ../../work/ep2/NN.jpg and all.jpg"""
import sys, os, math, random, numpy as np, skia, cv2
from math import sin, cos, pi
from ink import *
import cast, harbour as hb, bell, town, keys, mappic, deck as DK, sleep, duet
from cast import C, piv
from town import ring_
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','..','work','ep2'); W,H=1920,1080

def new(camx=0,zoom=1.,front=False,camy=0):
    p=Pen(W,H,'#17343c'); p.lw=4; hb.back(p.c,camx=camx,camy=camy,zoom=zoom); return p
def at(p,x,y,s=1.,flip=1,rot=0): return p.push(x,y,s*flip,s,rot)
def dash_(p,L,w=2.4,a=.8,c=None): p.line(L,w,c=c or C['wind_l'],taper=.5,a=a)
def speed(p,x,y,n=4,l=150,dy=34): [dash_(p,f"M {x-l-20*i%50},{y+i*dy} L {x},{y+i*dy-3}") for i in range(n)]
def gust(p,x0,y0,x1,y1,n=6,sp=70,w=4.):
    for i in range(n): o=(i-(n-1)/2)*sp; k=.35+.5*abs(sin(i*2.1)); dash_(p,f"M {x0+40*i%90},{y0+o*.3} Q {(x0+x1)/2},{(y0+y1)/2+o*.9-60} {x1-60*k},{y1+o} Q {x1+70},{y1+o+26} {x1+34},{y1+o-26}",w*(.6+k),.85)
def star(p,x,y,r,n=9,c=None,c2=None,k=.5,rot=.2):
    L=' '.join(f"{'M' if i==0 else 'L'} {x+cos(rot+i*pi/n)*(r if i%2==0 else r*k)},{y+sin(rot+i*pi/n)*(r if i%2==0 else r*k)}" for i in range(2*n))+' Z'; p.shape(L,c or C['lamp']); 
def man(p):
    """somebody who carries a sack home every evening"""
    p.shape("M -40,-130 L -46,0 L -10,0 L -4,-120 Z",'#3b3a3f'); p.shape("M 10,-130 L 26,-60 L 20,0 L 58,0 L 60,-70 L 46,-140 Z",'#4a484d')
    p.shape("M -70,-330 L -60,-120 L 64,-116 L 70,-320 L 30,-360 L -36,-360 Z",'#5d6a62',"M -80,-340 L -30,-340 L -24,-110 L -80,-110 Z",'#434e49')
    p.shape("M -30,-352 L -34,-420 L 0,-444 L 40,-424 L 38,-356 Z",C['skin'],"M -40,-352 L -12,-352 L -14,-440 L -40,-440 Z",C['skin_s']); p.shape("M -52,-414 L 58,-420 L 40,-462 L -30,-466 Z",'#3b3a3f'); p.shape("M 4,-384 L 46,-386 L 40,-356 L 10,-350 Z",'#8a8577',w=.8)
    p.shape("M -160,-420 L -60,-450 L -20,-380 L -46,-250 L -140,-220 L -196,-310 Z",'#8a7350',"M -200,-420 L -140,-420 L -130,-220 L -200,-220 Z",'#665339'); p.shape("M -60,-330 L -90,-400 L -64,-412 L -20,-320 Z",'#5d6a62',w=.9)
def ladder(p,x0,y0,x1,y1,n=16,g=34):
    d=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/d*g/2,(x1-x0)/d*g/2
    for sg in(-1,1): p.line(f"M {x0+nx*sg},{y0+ny*sg} L {x1+nx*sg},{y1+ny*sg}",4.6,taper=1); p.line(f"M {x0+nx*sg},{y0+ny*sg} L {x1+nx*sg},{y1+ny*sg}",2.8,c='#a5824f',taper=1)
    for i in range(1,n): u=i/n; X,Y=x0+(x1-x0)*u,y0+(y1-y0)*u; p.line(f"M {X+nx},{Y+ny} L {X-nx},{Y-ny}",2.8,taper=1)
def crawl(p,dog=False):
    """Wick on all fours, nose to the planks, looks right"""
    p.shape("M -150,-20 L -120,-70 L -70,-60 L -60,-10 L -110,0 L -160,0 Z",C['boot2'],w=.9); p.shape("M -170,-6 L -176,-34 L -140,-40 L -104,-4 Z",C['boot'],w=.9)
    p.shape("M -140,-60 L -150,-130 L -90,-190 L 10,-180 L 60,-130 L 40,-80 L -40,-70 L -100,-40 Z",C['sail'],"M -160,-60 L -100,-76 L 0,-90 L 60,-96 L 40,-60 L -100,-30 Z",C['sail_s']); p.shape("M -110,-60 L -60,-120 L -10,-110 L -30,-70 L -80,-40 Z",C['red'],w=.8)
    p.shape("M 10,-140 L 60,-130 L 62,-60 L 74,0 L 34,0 L 22,-60 Z",C['sail'],w=.9); p.shape("M 34,-6 L 72,-8 L 92,6 L 40,8 Z",C['skin'],w=.8)
    p.shape("M 30,-190 L 70,-200 L 90,-150 L 60,-120 L 24,-140 Z",C['red'],"M 20,-190 L 50,-190 L 50,-120 L 20,-120 Z",C['red_s'])
    with p.push(96,-34,.88,rot=38): p.push(0,250); cast.head(p,dx=2,brow=-6,mood=0); p.pop()
def dogat(p,x,y,s,f,flip=1,**k):
    with at(p,x,y,s,flip): f(p,**k)
def headbig(p,X,Y,S,lampdir=8,lid=0.,crab_=False):
    """the machine from close: only its head matters. lid 0 open .. 1 shut"""
    with p.push(X,Y,-S,S): cast.dredger(p,open_=8,claw=(330,-560,-14),lampdir=lampdir,arm=False)
    with p.push(X,Y,-S,S):
        with p.push(84,-872,1,rot=lampdir):
            if lid>0: y=-100+190*lid; p.shape(f"M 60,-96 L 134,-112 L 160,-46 L {158-10*lid},{y} L {80-6*lid},{y+10} Z",C['iron'],f"M 60,-60 L 170,-70 L 170,{y+20} L 60,{y+20} Z",C['iron_s']); p.line(f"M 78,{y+4} L 156,{y-6}",1.6)
def sea(p,y=640,moon=True):
    p.fill(f"M 0,{y} L {W},{y-6} L {W},{H} L 0,{H} Z",hb.B['water']); hb.dry(p,(0,y+8,W,H-20),hb.B['water_l'],120,-1,(60,380),(2,9),.5,3)
def gull(p,step=0):
    p.shape("M -40,-34 L -10,-54 L 34,-46 L 60,-30 L 20,-16 L -20,-14 Z",C['sail'],"M -40,-30 L 60,-30 L 20,-8 L -20,-8 Z",C['sail_s']); p.shape("M -44,-40 L -58,-62 L -44,-82 L -22,-76 L -18,-52 Z",C['sail'],w=.9); p.shape("M -56,-66 L -84,-58 L -54,-54 Z",C['must'],w=.8); p.fill("M -46,-70 L -40,-72 L -39,-65 L -45,-64 Z",p.ink_col); [p.line(f"M {x},-14 L {x-2+step},0 L {x-14+step},2",1.6,c=C['must']) for x in(0,16)]

# ------------------------------------------------------------------ the beats
def b01():                                                       # every evening the same way
    p=new(300); hb.shadow(p,1500,1010,170); hb.shadow(p,800,1000,150)
    dogat(p,1190,1022,.9,bell.duck); ladder(p,-200,742,2300,862,34,40)
    with at(p,1600,1006,.95,-1,4): man(p)
    with at(p,800,985,.86,1,7): cast.wick(p,mood=0,brow=6,arm=-40)
    speed(p,600,760,5)
    for i,(x,y) in enumerate(((860,470),(920,430),(985,455),(1045,405))): ring_(p,x,y,9,1,0,2*pi,3.,.95)                      # four notes
    return p
def tower_(p,x,y,s,sw=0.,clap=False): 
    with at(p,x,y,s): bell.tower(p,sw,clap=clap)
def b02():                                                       # he rings with all his weight
    p=new(700); tower_(p,1000,1010,1.05,24)
    with at(p,1224,850,.62,-1,-16): cast.wick(p,mood=2,brow=8,arm=-120)
    dogat(p,640,1010,.72,bell.sit)
    for i in range(3): dash_(p,f"M {800-40*i},{470+60*i} Q {760-40*i},{560+50*i} {800-40*i},{650+40*i}",3.)
    return p
def b03():                                                       # and listens: that's what he does it for
    p=new(1500,1.); sea(p,610)
    with p.push(1450,628,.55): mappic.ship(p,0,0,1.,full=0,lean=0)
    p.shape("M -20,860 L 900,820 L 960,1100 L -20,1100 Z",'#878c80',"M -20,1000 L 950,980 L 960,1100 L -20,1100 Z",'#5b635d')
    with at(p,560,852,1.5): cast.wick(p,mood=0,shut=True,brow=-6,farm=-70)
    dogat(p,250,862,1.0,bell.listen)
    p.line("M 1300,520 Q 1180,480 1060,540",1.8,c=C['wind_l'],a=.35); return p
def b04():                                                       # nothing hangs in it
    p=Pen(W,H,'#0b1418'); p.lw=4.4
    E=lambda rx,ry,cx=960,cy=470,n=30:' '.join(f"{'M' if i==0 else 'L'} {cx+rx*cos(i*2*pi/n)},{cy+ry*sin(i*2*pi/n)}" for i in range(n))+' Z'
    p.shape(E(1050,760),C['must'],w=1.4); p.shape(E(940,660),C['must_s']); p.shape(E(760,520,950,450),'#5b4817'); p.shape(E(520,350,945,420),'#3a2e12'); p.shape(E(250,170,942,400),'#1b1609')
    p.line("M 940,210 L 944,366 Q 1000,436 1026,348",13,taper=1); p.line("M 940,210 L 944,366 Q 1000,436 1026,348",9,c=C['iron_l'],taper=1)
    q="M 972,398 Q 936,470 984,500 Q 1022,512 1050,482"; p.line(q,17,taper=1); p.line(q,11,c=C['cop'],taper=1)     # half a copper ring is left on it
    with at(p,960,1500,1.9): cast.wick(p,mood=1,brow=-9,dy=-9)
    return p
def bigbell(p,x,y,s,rot=0,rim=True):
    with p.push(x,y,s,rot=rot):
        b="M -150,-330 L -132,-372 L -112,-470 L -96,-590 L -58,-652 L 0,-670 L 60,-654 L 98,-592 L 116,-470 L 138,-372 L 158,-330 Z"; p.push(0,330)
        p.shape(b,C['must'],"M -170,-320 L -140,-470 L -120,-600 L -50,-670 L -40,-560 L -66,-420 L -76,-320 Z",C['must_s']); [p.line(f"M {-w},{q} Q 0,{q+22} {w+6},{q}",.9) for q,w in((-404,126),(-424,122),(-600,92))]; p.shape("M 16,-560 L 58,-556 L 62,-500 L 40,-488 L 16,-504 Z",C['must_s'],w=.7); p.pop()
def b05():                                                       # then he takes his own head. A very small bonk
    p=new(1300); p.shape("M 380,900 L 1560,886 L 1640,1100 L 300,1100 Z",'#878c80',"M 300,1000 L 1620,990 L 1640,1100 L 300,1100 Z",'#5b635d'); [p.shape(f"M {x},-20 L {x+56},-20 L {x+52},900 L {x+2},900 Z",'#5b4636',f"M {x},-20 L {x+20},-20 L {x+20},900 L {x},900 Z",'#3f2f25') for x in(440,1430)]
    with at(p,960,900,1.32): cast.wick(p,mood=2)
    bigbell(p,975,592,1.9,-7); star(p,1240,420,46,6); [ring_(p,1210,430,80,1,-.6,.5,2.4,.7)]
    dogat(p,520,1040,.9,bell.sit,head=-10); return p
def mp(state,g=None,after=None):
    p=mappic.draw(state,g); after and after(p); return p
def b06(): return mp(0)
def b07():                                                       # a trail. Two noses on it
    p=new(1900,1.25,camy=60)
    p.fill("M -20,960 L 700,905 L 1200,896 L 1940,930 L 1940,985 L 1180,948 L 720,958 L -20,1030 Z",hb.B['ground_d'],.8); [p.fill(f"M {x},{y} L {x+22},{y-14} L {x+34},{y+2} L {x+12},{y+12} Z",'#1c3c40') for i in range(15) for x,y in((40+i*128,900+(18 if i%2 else -26)-.02*i*128*(i<7)),(80+i*128,1012-(20 if i%2 else 0)))]
    with at(p,640,985,1.35): crawl(p)
    dogat(p,1240,985,1.3,bell.sniff,-1); [dash_(p,f"M 940,{800-i*34} L {940+(i-1)*36},{750-i*34}",3.) for i in range(3)]
    return p
def b08(): return sleep.picture(20.)
def b09():                                                       # on its nose, one foot in the air. The eye
    p=new(500,1.1); headbig(p,1180,2290,2.05,lampdir=2,lid=.52)
    with at(p,880,330,.86,1,-3): cast.wick(p,mood=2,brow=9,dy=8,farm=-60)
    p.shape("M 962,262 L 982,256 L 984,286 L 966,290 Z",hb.B['moon'],w=.7) if 0 else None
    dogat(p,250,1040,1.05,bell.paws); return p
def b10():                                                       # he pulls the hood shut. The patch lands upside down
    p=new(200); hb.shadow(p,900,1000,420)
    with at(p,900,1000,1.02): cast.boot(p,1.4); cast.gale(p,prot=180,eye=1.,mouth=2,na=-30,nf=-50,fa=-30,ff=-30,flap=.9)
    for i in range(4): L=' '.join(f"{'M' if j==0 else 'L'} {900+(430+60*i)*cos(a)},{560+(400+30*i)*.9*sin(a)}" for j,a in enumerate(np.linspace(-2.9+i*1.6,-1.9+i*1.6,12))); dash_(p,L,5.-.6*i)
    dogat(p,1560,1010,1.05,bell.bark,-1); return p
def b11():                                                       # much too strong
    p=new(500); hb.shadow(p,430,1000,380)
    gust(p,640,430,1330,470,9,86,6.)
    with p.push(1560,820,-.72,.72,rot=-64): cast.dredger(p,open_=44,claw=(300,-900,-70),lampdir=-30,guard=60)
    with at(p,430,1000,.98): cast.boot(p,1.4); cast.gale(p,brow=1,mouth=3,na=20,nf=-30,fa=-10,flap=-.9,head=(16,0,8))
    for x,y,r in((1180,900,20),(1290,260,-40),(1740,280,60)): 
        with p.push(x,y,1.1,rot=r): p.shape("M -60,-40 L 50,-46 L 56,40 L -54,46 Z",'#6a5138',"M -64,0 L 60,0 L 60,50 L -64,50 Z",'#453425')
    return p
def b12(): return mp(1,1.)
def b13():                                                       # the pride goes out of it, stitch by stitch
    p=new(1200,1.); sea(p,560); 
    with p.push(1760,574,1.25): p.fill("M -84,14 L -60,0 L 66,-2 L 92,12 L 40,24 L -50,26 Z",hb.B['water_l'],.7); p.shape("M -80,10 L -40,-34 L -22,-28 L -4,-196 L 18,-44 L 34,-90 L 92,10 Z",'#0f2027')
    with p.push(1380,574,1.0): mappic.ship(p,0,0,1.,full=1,lean=9)
    p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(0,0,1010,H)); p.fill('M 0,0 L 1020,0 L 1020,1090 L 0,1090 Z',C['storm']); p.fill('M 0,0 L 260,0 L 420,1090 L 0,1090 Z',C['storm_s'])
    with p.push(520,560,4.3): cast.face(p,eye=1.1,brow=-1,mouth=0)
    p.c.restore(); p.fill('M 1004,0 L 1020,0 L 1020,1080 L 1004,1080 Z',p.ink_col)
    return p
def b14():                                                       # he mustn't blow. So he swells
    p=new(100); hb.shadow(p,760,1000,560)
    with p.push(1620,1000,-.86,.86): cast.dredger(p,open_=10,claw=(560,-420,4),lampdir=14)
    with at(p,700,1000,1.0): cast.boot(p,1.4)
    with p.push(700,1000,1.62,1.08): cast.gale(p,eye=-1,brow=-.2,mouth=2,near=False,far=False,flap=.4)
    with p.push(700,1000,1.12): p.push(-50,-60); cast.gale_near(p,na=30,nf=40); p.pop()
    star(p,1130,470,110,9); star(p,1130,470,58,7,C['red']); return p
def b15():                                                       # as little as he can. Far away a kettle sings
    v=[.7,1.]+[0.]*10; q=town.town(6.,v).rgb(); a=np.ascontiguousarray(q)[0:760,0:1351]; return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
def b16(): return town.town(8.,None)
def b17():                                                       # the claw forgets to come down
    p=new(0); hb.shadow(p,560,1010,360); hb.shadow(p,1500,1000,760)
    with p.push(1560,1000,-.90,.90): cast.dredger(p,open_=36,claw=(1010,-1000,84),lampdir=16)
    with p.push(1560,1000,-.90,.90):
        with p.push(84,-872,1,rot=16): p.shape("M 58,-94 L 134,-112 L 158,-46 L 154,4 L 78,14 Z",C['iron'],"M 60,-50 L 170,-60 L 170,20 L 60,20 Z",C['iron_s'])
    with at(p,560,1010,.80): cast.boot(p,1.4); cast.gale(p,eye=.05,brow=-.6,mouth=1,na=20,nf=-10,fa=-10,flap=.1,head=(-4,4,-6))
    dash_(p,"M 640,480 Q 700,450 760,490 Q 830,530 900,480",3.4); [ring_(p,900+i*70,430-24*i,10,1,0,2*pi,3.,.9) for i in range(4)]; return p
def b18():                                                       # somebody lives in there
    p=new(500,1.1); headbig(p,1330,2050,1.95,lampdir=-6,lid=0)
    p.shape("M 850,240 L 1090,170 L 1150,420 L 1120,560 L 900,530 Z",'#14181b') if 0 else None
    with p.push(880,470,1.5,rot=-4): keys.crab(p,up=1.,snap=.2,anger=.0,look=-2)
    dash_(p,"M 120,760 Q 260,700 400,760",3.4); [ring_(p,250+i*90,620-40*i,12,1,0,2*pi,3.4,.9) for i in range(4)]; return p
def b19(): return duet.picture(10.)
def b20(): return mp(2)
def b21():                                                       # wood on stone, softly
    p=Pen(W,H,'#17343c'); p.lw=4.4; hb.back(p.c,camx=1500,only=('sky',)); sea(p,760)
    p.fill("M 0,0 L 1920,0 L 1920,760 L 0,770 Z",'#86aeb0',.30)
    p.shape("M -20,1090 L -20,330 L 90,250 L 190,330 L 300,200 L 430,420 L 560,560 L 700,900 L 760,1090 Z",'#0f2027',"M -20,1090 L -20,640 L 200,560 L 420,760 L 560,1090 Z",'#0a161b')
    p.shape("M 1960,470 L 520,548 L 505,566 L 524,584 L 1960,640 Z",'#7a5e48',"M 1960,560 L 510,568 L 524,590 L 1960,660 Z",'#3d2c22'); [p.line(f"M {x},{540-(x-600)*.04} L {x+10},{596+(x-600)*.03}",3.,c=C['rope'],taper=.9) for x in(760,790,1240,1270)]
    p.line("M 1000,560 L 1960,130",2.6,taper=1); p.line("M 700,560 L 1960,60",2.2,taper=1); p.shape("M 1960,-20 L 1180,-20 L 1330,330 L 1960,470 Z",C['sail'],"M 1960,250 L 1330,250 L 1400,350 L 1960,480 Z",C['sail_s'])
    with p.push(760,536,1.25): gull(p,6)
    star(p,505,562,26,6); return p
def b22():                                                       # one note stays in the air. All three understand
    p=Pen(W,H,'#0b1418'); p.lw=4.4
    p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(0,0,W,350)); p.fill("M 0,0 L 1920,0 L 1920,350 L 0,350 Z",C['storm_s']); 
    with p.push(960,206,2.9): cast.face(p,eye=1.25,brow=-1,mouth=0)
    p.c.restore(); p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(0,370,W,710)); p.fill("M 0,360 L 1920,360 L 1920,720 L 0,720 Z",'#2a4a50'); headbig(p,1330,3150,2.9,lampdir=0,lid=0); p.c.restore()
    p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(0,730,W,H)); p.fill("M 0,720 L 1920,720 L 1920,1090 L 0,1090 Z",hb.B['ground'])
    with p.push(820,1030,3.1): bell.dhead(p,eye=1.2,ear=-1.1,look=6)
    p.c.restore(); return p
def b23():                                                       # he gives it, and doesn't let go. Nobody pulls
    p=new(300,1.4); 
    with p.push(560,820,3.3,rot=-10): cast.slab(p)
    with p.push(960,690,1.5,rot=68): sleep.clapper(p,0)
    with p.push(1390,1010,2.3): keys.crab(p,up=1.,snap=.1,anger=.35,look=-2)
    return p
def b24():                                                       # get in, says the claw. He looks at his hands
    p=new(700); hb.shadow(p,1000,1010,900)
    with p.push(1560,990,-.86,.86): cast.dredger(p,arm=False,lampdir=20)
    p.line('M 1440,600 L 1230,640 L 1090,900',12,taper=1); p.line('M 1440,600 L 1230,640 L 1090,900',8.6,c=C['iron_l'],taper=1); p.shape('M 1196,612 L 1262,606 L 1270,668 L 1204,676 Z',C['must'])
    with p.push(1090,930,-1.45,1.45,rot=10): cast.bucket(p,30)
    with at(p,420,985,.90): cast.boot(p,1.4); cast.gale(p,eye=1.,brow=-1,mouth=0,na=30,nf=-60,nh=-30,fa=30,ff=70,fh=20,head=(0,14,10))
    return p
def b25():                                                       # the throw
    p=new(1000); 
    with at(p,1500,1010,.9): keys.twister(p,120.,.8,4)
    with p.push(1500,640,.62,rot=-20): cast.dredger(p,open_=30,claw=(-420,-700,200),lampdir=-30,guard=50)
    tower_(p,250,820,.34); p.fill("M 0,820 L 520,800 L 560,850 L 0,880 Z",'#5b635d')
    dash_(p,"M 1240,300 Q 900,120 560,330",7.); dash_(p,"M 1200,340 Q 900,180 590,360",4.); 
    with p.push(560,340,.62,rot=112): sleep.clapper(p,0)
    star(p,470,420,30,6); return p
def b26():                                                       # and the biggest sound in the world pushes the fog out of the picture
    def f(p):
        for i in range(9):
            r=110+i*150; L=' '.join(f"{'M' if j==0 else 'L'} {520+r*1.25*cos(a)},{560+r*.62*sin(a)}" for j,a in enumerate(np.linspace(0,2*pi,41))); p.line(L,7-.5*i,c=C['lamp'],taper=1,a=.95-.08*i)
        star(p,520,520,86,10)
    old=mappic.fog; mappic.fog=lambda p,edge,seed: old(p,-60+0*edge,seed) if False else None
    try: p=mappic.draw(2); f(p)
    finally: mappic.fog=old
    return p
def boyawake(p):
    DK_=DK._o(p,awake=1)
    p.shape("M 90,-130 L 170,-150 L 250,-90 L 300,-20 L 262,0 L 200,-60 L 150,-40 L 120,0 L 86,-4 L 100,-70 Z",'#4d6b72',"M 90,-130 L 130,-140 L 150,-30 L 90,0 Z",'#344a50'); p.shape("M 296,-26 L 330,-34 L 338,-4 L 270,6 Z",'#3b2c26',w=.9); p.shape("M 80,-8 L 124,-10 L 150,8 L 78,10 Z",'#3b2c26',w=.9)
    p.shape("M 0,-300 L 70,-330 L 150,-270 L 184,-150 L 100,-110 L 40,-190 Z",C['sail'],"M 0,-300 L 40,-300 L 110,-110 L 40,-150 Z",C['sail_s']); [p.line(f"M {16+i*22},{-262+i*38} L {126+i*16},{-300+i*44}",3.2,c=C['red'],taper=.9) for i in range(4)]
    with p.push(10,-338,1.05,rot=-10):
        p.shape("M -46,-10 L -56,-54 L -26,-86 L 22,-86 L 50,-52 L 44,-8 L 10,12 L -24,10 Z",'#a8744f',"M -60,-10 L -20,-6 L 40,-14 L 40,20 L -60,20 Z",'#7c5238')
        for x in(-34,-4): p.shape(f"M {x-11},-46 L {x+11},-48 L {x+12},-20 L {x-10},-18 Z",C['white'],w=.8); p.fill(f"M {x-8},-38 L {x},-39 L {x},-26 L {x-7},-25 Z",p.ink_col)
        p.shape("M -40,-6 L -14,-10 L -12,6 L -34,8 Z",C['storm_s'],w=.8); p.shape("M -60,-52 L -40,-92 L -4,-112 L 40,-96 L 64,-50 L 58,-10 L 40,-44 L 14,-60 L -16,-56 L -40,-62 Z",'#5b2f22'); p.shape("M 4,-108 L 40,-146 L 58,-126 L 34,-98 Z",'#5b2f22',w=.9)
    for q,h in(("M 20,-296 L 60,-270 L -20,-200 L -110,-190 L -112,-222 L -40,-240 Z",(-124,-206)),("M 66,-316 L 100,-290 L 60,-330 L -30,-372 L -46,-350 Z",(-52,-364))): p.shape(q,C['sail'],w=1.); p.shape(f"M {h[0]-16},{h[1]-12} L {h[0]+14},{h[1]-16} L {h[0]+18},{h[1]+14} L {h[0]-12},{h[1]+18} Z",'#a8744f',w=.9)
def b27():                                                       # the ship's boy wakes and throws himself at the wheel
    o=DK.cabinboy; DK._o=o; DK.cabinboy=boyawake
    try: p=DK.deck(tilt=9)
    finally: DK.cabinboy=o
    for i in range(3): r=250+44*i; L=' '.join(f"{'M' if j==0 else 'L'} {1548+r*cos(a)},{690+r*sin(a)}" for j,a in enumerate(np.linspace(-2.4,-1.2,9))); dash_(p,L,4.)
    return p
def b28():                                                       # past it, with room for one hand. The gull steps back
    p=Pen(W,H,'#17343c'); p.lw=4.4; hb.back(p.c,camx=1500,only=('sky',)); sea(p,760)
    p.shape("M -20,1090 L -20,330 L 90,250 L 190,330 L 300,200 L 430,420 L 560,560 L 700,900 L 760,1090 Z",'#0f2027',"M -20,1090 L -20,640 L 200,560 L 420,760 L 560,1090 Z",'#0a161b')
    with p.push(140,-20,1,rot=-7):
        p.shape("M 1960,470 L 620,548 L 605,566 L 624,584 L 1960,640 Z",'#7a5e48',"M 1960,560 L 610,568 L 624,590 L 1960,660 Z",'#3d2c22'); [p.line(f"M {x},{540-(x-600)*.04} L {x+10},{596+(x-600)*.03}",3.,c=C['rope'],taper=.9) for x in(860,890,1340,1370)]
        p.line("M 1100,560 L 1960,130",2.6,taper=1); p.line("M 800,560 L 1960,60",2.2,taper=1); p.shape("M 1960,-20 L 1280,-20 L 1430,330 L 1960,470 Z",C['sail'],"M 1960,250 L 1430,250 L 1500,350 L 1960,480 Z",C['sail_s'])
        with p.push(700,538,1.25): gull(p,-10)
    for i in range(3): dash_(p,f"M {620+50*i},{770+36*i} Q {760+50*i},{744+36*i} {900+60*i},{772+36*i}",3.4)
    return p
def b29():                                                       # room for one hand. The captain turns over, and there's his elbow
    o=DK.cabinboy; DK._o=o; DK.cabinboy=boyawake
    try: return DK.deck(elbow=1.,blow=1.,roll=1.,tilt=-2)
    finally: DK.cabinboy=o
def b30():                                                       # the answer
    p=new(1500); sea(p,520); 
    with p.push(1560,560,.8): mappic.ship(p,0,0,1.,full=0,lean=0)
    with p.push(620,1290,1.75): cast.wick(p,mood=0,shut=True,brow=-8)
    p.fill("M -20,860 L 380,838 L 640,866 L 900,838 L 1940,866 L 1940,1100 L -20,1100 Z",hb.B['water']); hb.dry(p,(0,870,W,1070),hb.B['water_l'],70,-1,(80,380),(3,10),.6,5); p.line("M 330,850 Q 480,826 640,858 Q 800,830 930,850",2.6,c=hb.B['water_l'])
    p.shape("M 330,880 L 420,846 L 540,872 L 470,910 Z",C['sail'],w=.9); p.shape("M 760,872 L 880,846 L 960,880 L 850,912 Z",C['red'],w=.9)
    for i in range(4): L=' '.join(f"{'M' if j==0 else 'L'} {1450-0*i+(170+170*i)*cos(a)},{480+(170+170*i)*.8*sin(a)}" for j,a in enumerate(np.linspace(pi-.55,pi+.45,9))); p.line(L,5.-.7*i,c=C['lamp'],taper=.4,a=.95-.12*i)
    with p.push(1180,960,1.25,rot=-80): cast.boot(p,1.5)
    with p.push(1040,930,.9,rot=-20): keys.fish(p,0)
    return p
def kettle_(p):
    p.shape("M -90,0 L -110,-70 L -70,-130 L 70,-134 L 112,-70 L 92,0 Z",C['must'],"M -120,0 L -50,0 L -60,-140 L -120,-140 Z",C['must_s']); p.shape("M 100,-60 L 160,-110 L 176,-96 L 110,-24 Z",C['must'],w=.9); p.line("M -80,-130 Q 0,-220 82,-132",4.); p.shape("M -30,-134 L 30,-136 L 24,-150 L -24,-148 Z",C['must_l'],w=.8); p.line("M -40,-50 L -20,-36 L -34,-20",1.2)
def b31():                                                       # another evening, one more on the rope
    p=new(700); tower_(p,1000,1010,1.05,20,True); dogat(p,830,1024,.9,bell.paws,peek=0.)
    with at(p,1330,1000,.66,-1,8): cast.wick(p,mood=0,brow=4,arm=-120)
    with p.push(1318,470,.86,rot=6): kettle_(p)                                        # it pulls too. The rope takes it up every time
    with p.push(1262,474,.86,rot=4): keys.crab(p,up=1.,snap=-.6,anger=-.4,look=0,tin=False)
    [dash_(p,f"M {1190+60*k},{560+16*k} L {1190+60*k},{640+10*k}",3.) for k in range(4)]
    for i in range(3): L=' '.join(f"{'M' if j==0 else 'L'} {985+(230+70*i)*cos(a)},{560+(230+70*i)*sin(a)}" for j,a in enumerate(np.linspace(pi-.5,pi+.5,9))); p.line(L,5-i,c=C['lamp'],taper=.4,a=.9-.2*i)
    return p
def b32():                                                       # much too late, the fourth note, right
    p=Pen(W,H,'#0e2128'); p.lw=4.4; hb.back(p.c,camx=900,only=('sky',)); p.fill("M 0,0 L 1920,0 L 1920,1080 L 0,1080 Z",'#142a31')
    p.fill("M 640,120 L 1280,110 L 1286,560 L 644,566 Z",'#4d7373'); p.fill([(np.array([[1060+86*cos(a),260+86*sin(a)] for a in np.linspace(0,2*pi,20)]),True)],hb.B['moon']); sw=p.lw; p.line("M 640,120 L 1280,110 L 1286,560 L 644,566 Z",3.); p.line("M 960,114 L 964,562",3.); p.line("M 642,340 L 1284,334",2.4)
    with p.push(560,880,1.15): p.push(0,120); cast.wick(p,mood=0,brow=-10,dy=-6); p.pop()
    p.shape("M 180,1090 L 200,820 L 420,770 L 760,780 L 900,860 L 930,1090 Z",'#5d8488',"M 180,1090 L 200,900 L 420,860 L 520,1090 Z",'#3f6266'); p.shape("M 210,820 L 260,720 L 420,730 L 400,800 Z",C['sail_s'],w=.9)
    with p.push(1390,900,1.15): keys.crab(p,up=1.,snap=0.,anger=-.2,look=-6)
    with p.push(1560,900,1.15): kettle_(p)
    p.shape("M 1130,1090 L 1150,910 L 1420,880 L 1740,900 L 1770,1090 Z",C['red'],"M 1130,1090 L 1150,980 L 1500,960 L 1500,1090 Z",C['red_s'])
    dogat(p,1010,1060,.8,bell.duck); [ring_(p,960,330,90+70*i,1,0,2*pi,4.-i,.8-.2*i) for i in range(3)]; return p
def name(n): return n if isinstance(n,str) else f'{n:02d}'
if __name__=='__main__':
    import more                                                  # the second round: new beats have letters, and some old ones are drawn again
    os.makedirs(OUT,exist_ok=True); want=[a.zfill(2) for a in sys.argv[1:]] or [name(n) for n in more.ORDER]
    for n in want:
        q=(more.__dict__.get('b'+n) or globals()['b'+n])(); a=q if isinstance(q,np.ndarray) else np.ascontiguousarray(q.rgb()); cv2.imwrite(os.path.join(OUT,n+'.jpg'),cv2.resize(a[...,::-1],(1280,720),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88]); print(n,end=' ',flush=True)
    F=[cv2.resize(cv2.imread(os.path.join(OUT,name(n)+'.jpg')),(480,270),interpolation=cv2.INTER_AREA) for n in more.ORDER if os.path.exists(os.path.join(OUT,name(n)+'.jpg'))]
    while len(F)%6: F.append(F[0]*0)
    cv2.imwrite(os.path.join(OUT,'all.jpg'),np.vstack([np.hstack(F[i:i+6]) for i in range(0,len(F),6)]),[cv2.IMWRITE_JPEG_QUALITY,88])
