"""THE LONG WAY HOME: who lives under the bridge"""
from bsb import *
STN,STND,STNL='#7f9a8c','#56746e','#a4bca4'; MOS,MOSD='#5f9a5a','#417a50'; TW=tin_((.72,.84,.98))
def bushes(s,L,k=1.,c=MOS,cd=MOSD,seed=1):
    r=random.Random(seed)
    for x,y,q in L: O=[(x+math.cos(a)*q*r.uniform(.86,1.12)*k,y+math.sin(a)*q*r.uniform(.8,1.05)*k) for a in np.linspace(0,6.283,12)[:-1]]; s.shape(O,c,8); s.inside(O).__enter__(); s.shape([(x-2*q,y+q*.1),(x+2*q,y+.2*q),(x+2*q,y+2*q),(x-2*q,y+2*q)],cd,0); s.c.restore(); [s.line([(x+q*a,y+q*b),(x+q*(a+.14),y+q*(b-.12)),(x+q*(a+.28),y+q*b)],5,1,1,c='#2f5a40') for a,b in((-.5,-.3),(.1,-.45),(.2,.2))]
def cracks(s,L,w=6): [s.line(p,w,1,1,c='#3c5450') for p in L]
def trface(s,x,y,k=1.,r=0.,e=(0,0),up=.25,br=0.,m='flat',mo_=0.,sn=0.,es=1.,lo=.1,ear=0.,pr=1.,chk=0.,i=0):
    """0,0 is between the eyes. he's about 1500 wide"""
    with lwk(s,k*1.25),s.at(x,y,r,k):
        for sg in(-1,1): s.shape([(sg*560,-60),(sg*700,-170+20*ear),(sg*830,-110+20*ear),(sg*820,60),(sg*690,170),(sg*560,150)],STN,10); s.line([(sg*640,-70),(sg*740,-90),(sg*750,20),(sg*680,80)],7,1,1)
        O=[(-600,-140),(-560,-420),(-340,-600),(0,-650),(340,-600),(560,-420),(600,-140),(660,160),(640,460),(480,720),(0,800),(-480,720),(-640,460),(-660,160)]; s.shape(O,STN,0)
        with s.inside(O): 
            s.shape([(-900,-900,1),(-300,-900,1),(-420,-200),(-380,300),(-200,900,1),(-900,900,1)],STND,0); s.shape([(200,-660),(520,-460),(600,-100),(520,-160),(420,-420),(200,-580)],STNL,0)
            cracks(s,[[(430,-300),(470,-230),(440,-170),(500,-110)],[(-520,60),(-460,110),(-490,170)],[(560,260),(510,310),(540,370)],[(-300,-540),(-250,-470),(-280,-420)]]); [s.ell(a,b,q,q*.8,STND,0) for a,b,q in((470,120,16),(500,170,10),(430,190,12),(-500,320,14),(-450,350,10))]
        s.shape(O,None,12)
        # cheeks, mouth
        MY=470+sn*-10
        if m=='flat': s.line([(-260,MY),(-60,MY+24),(180,MY+10),(280,MY-20)],12,1,1)
        if m=='smile': s.line([(-320,MY-50),(-160,MY+50),(60,MY+84),(260,MY+40),(360,MY-70)],12,1,1); [s.line([(sg*350+(-10 if sg<0 else 20),MY-90),(sg*372+(-10 if sg<0 else 20),MY-50)],9,1,1) for sg in(-1,1)]
        if m=='sad': s.line([(-240,MY+60),(-60,MY),(120,MY),(280,MY+70)],12,1,1)
        if m=='o': s.ell(0,MY+40,90+50*mo_,70+120*mo_,'#3a2430',12)
        if m in('open','yawn'):
            Q=[(-330,MY-40),(-120,MY-70-60*mo_),(120,MY-70-60*mo_),(330,MY-40),(300,MY+60+240*mo_),(0,MY+110+320*mo_),(-300,MY+60+240*mo_)]; s.shape(Q,'#3a2430',12)
            with s.inside(Q): s.shape([(-260,MY+130+240*mo_),(0,MY+60+160*mo_),(260,MY+130+240*mo_),(260,MY+700,1),(-260,MY+700,1)],'#a85a6a',9)
        if m!='o': s.shape([(-150,MY-6+20*0),(-140,MY-86),(-70,MY-90),(-64,MY+4)],'#f4ecd0',9) if m not in('open','yawn') else (s.shape([(-160,MY-66-50*mo_,1),(-60,MY-72-58*mo_,1),(-76,MY+20-50*mo_),(-146,MY+24-50*mo_)],'#f4ecd0',9),s.shape([(60,MY-72-58*mo_,1),(150,MY-66-50*mo_,1),(136,MY+16-50*mo_),(76,MY+12-50*mo_)],'#f4ecd0',9))
        # nose: that's most of it
        N=[(-120,-40),(-190,150),(-250,260-10*sn),(-190,370),(0,390-14*sn),(190,370),(250,260-10*sn),(190,150),(120,-40),(0,-90)]; s.shape(N,STNL,0)
        with s.inside(N): s.shape([(-400,-200,1),(-110,-200,1),(-150,120),(-60,460,1),(-400,460,1)],STN,0)
        s.shape(N,None,11,ink=[(1,8)]); [s.ell(sg*96,318,38+8*sn,24+10*sn,'#3a2430',8) for sg in(-1,1)]
        for sg in(-1,1): eye9(s,sg*250,-60,96,96*es,e[0],e[1],up,lo,-sg*(br*1.4),24*pr,STN,11,'#fff4b8',iris='#c8783a')
        for sg in(-1,1): X,Y=sg*250,-196-br*1.2*0-6*abs(br)*.3; w_=br*1.5; s.shape([(X-150,Y+20+w_*-sg*-1),(X-120,Y-40-w_*sg*-1*.4),(X-40,Y-70),(X+50,Y-66),(X+130,Y-36-w_*sg*.4),(X+150,Y+24-w_*sg),(X+90,Y+10),(X+30,Y+34),(X-30,Y+8),(X-90,Y+36)],MOS,10)
        bushes(s,[(-420,-520,96),(-250,-620,110),(-60,-668,100),(150,-660,116),(330,-590,100),(470,-470,80)],1.,seed=4); s.line([(-150,-700),(-160,-840),(-150,-900)],22,0,1); s.line([(-150,-700),(-160,-840),(-150,-900)],11,0,1,c='#6a5040'); bushes(s,[(-150,-930,92),(-90,-880,60),(-220,-880,58)],1.,'#4f8a5a','#376a4a',7); chk and [s.ell(sg*430,250,90,56,'#d08a7a',0) for sg in(-1,1)]
def finger(s,pts,w,c=STN,nail=1):
    s.limb(pts,w,c,10,join=1.02); (x0,y0),(x1,y1)=pts[-2][:2],pts[-1][:2]; d=math.hypot(x1-x0,y1-y0)+1e-6; ux,uy=(x1-x0)/d,(y1-y0)/d; W_=(w if np.isscalar(w) else w[-1])/2; s.shape([(x1-uy*W_,y1+ux*W_),(x1+ux*W_*.9-uy*W_*.5,y1+uy*W_*.9+ux*W_*.5),(x1+ux*W_*1.05,y1+uy*W_*1.05),(x1+ux*W_*.9+uy*W_*.5,y1+uy*W_*.9-ux*W_*.5),(x1+uy*W_,y1-ux*W_)],c,10,ink=[(0,4)])
def palm(s,x,y,k=1.,flip=1,curl=0.,tap=0.,i=0,arm=1,r=0.):
    """a hand lying on its back. the fingers point to the left, tips at about -760. curl 0..1. 0,0 is the middle of the palm"""
    with lwk(s,k*1.2),s.at(x,y,r,k*flip,k):
        if arm: s.limb([(200,70),(520,110),(900,220),(1500,420)],[230,250,290,330],STND,11)
        for q in range(4): # little finger is nearest to us
            L_=(520,610,600,480)[3-q]; oy=-86+q*52; t=tap*(q==0 or q==3)*.0; a=-.10-curl*(1.0+.12*q)+(tap*.5 if q==3 else 0); x0,y0=-150,oy; x1,y1=x0-math.cos(a*.6)*L_*.5,y0+math.sin(a*.6)*L_*.5; b=a*1.9; x2,y2=x1-math.cos(b)*L_*.5,y1+math.sin(b)*L_*.5; finger(s,[(x0,y0),((x0+x1)/2,(y0+y1)/2),(x1,y1),((x1+x2)/2,(y1+y2)/2),(x2,y2)],[104,100,98,92,82],(STND,STN,STN,STNL)[q]); s.line([(x1-8,y1-38),(x1+6,y1),(x1-4,y1+38)],6,1,1)
        P=[(-190,-110),(60,-120),(270,-60),(330,60),(260,170),(40,190),(-180,140),(-230,20)]; s.shape(P,STN,0)
        with s.inside(P): s.shape([(-300,70),(0,96),(400,60),(400,300,1),(-300,300,1)],STND,0); cracks(s,[[(-160,-30),(-40,10),(60,-10)],[(-120,60),(0,50),(120,90)]],7)
        s.shape(P,None,11); finger(s,[(200,-40),(150,-150),(60,-230-70*curl),(-40+60*curl,-270-120*curl)],[110,104,96,84],STNL); bushes(s,[(300,150,56),(360,110,40)],1.,seed=9)
def fist9(s,x,y,k=1.,i=0,r=0.,open_=0.,up=1200,back=1,front=1,flip=1):
    """thumb and one finger, from above. whatever he's holding is at 0,0. up: how much arm"""
    with lwk(s,k*1.2),s.at(x,y,r,k*flip,k):
        o=70*open_
        if back: finger(s,[(190,-330),(220,-190),(150+o,-70),(60+o,10)],[120,112,100,84],STND)
        if front:
            s.limb([(120,-420),(190,-700),(260,-up)],[260,280,320],STN,11); H=[(-90,-300),(-60,-460),(80,-540),(250,-500),(320,-360),(260,-240),(60,-210)]; s.shape(H,STN,0)
            with s.inside(H): s.shape([(-200,-600,1),(-10,-600,1),(-30,-400),(20,-150,1),(-200,-150,1)],STND,0)
            s.shape(H,None,11); [finger(s,[(130+q*56,-300),(190+q*50,-220),(190+q*44,-130),(140+q*40,-100)],[92,88,80,70],STN) for q in(2,1)]; finger(s,[(-20,-320),(-130,-220),(-110-o,-90),(-50-o,12)],[116,108,98,84],STNL); bushes(s,[(120,-520,60),(200,-500,50),(40,-500,44)],1.,seed=11)
def hand9(s,x,y,k=1.,r=0.,spread=1.,ring=None,i=0,curl=0.,arm=1):
    """the back of his hand, held up to the light. 0,0: the middle. ring(s): on the third finger, 0,0 is its root and up is up"""
    with lwk(s,k*1.2),s.at(x,y,r,k):
        arm and s.limb([(0,120),(30,420),(120,900),(300,1700)],[300,280,310,360],STN,11)
        for q,(bx,L_,a) in enumerate(((-150,330,-15),(-52,400,-5),(52,380,6),(148,290,17))):
            aa=math.radians(a*spread-90); w=(104,110,106,92)[q]; tx,ty=bx+math.cos(aa)*L_*(1-.5*curl),-120+math.sin(aa)*L_*(1-.5*curl); finger(s,[(bx,-90),lp2((bx,-90),(tx,ty),.5),(tx,ty)],[w,w*.95,w*.82],(STNL,STNL,STN,STN)[q]); s.line([(bx+math.cos(aa)*L_*.52-34,-120+math.sin(aa)*L_*.5),(bx+math.cos(aa)*L_*.52,-128+math.sin(aa)*L_*.5),(bx+math.cos(aa)*L_*.52+34,-120+math.sin(aa)*L_*.5)],6,1,1)
        finger(s,[(-180,120),(-300,30),(-360,-110)],[124,110,90],STNL)
        P=[(-200,-90),(-100,-140),(60,-140),(200,-80),(220,80),(150,230),(-120,240),(-220,110)]; s.shape(P,STN,0)
        with s.inside(P): s.shape([(-300,-200,1),(-110,-200,1),(-130,40),(-60,300,1),(-300,300,1)],STNL,0); cracks(s,[[(60,0),(110,50),(90,110)]],7)
        s.shape(P,None,11,ink=[(3,6),(6,8)]); [s.line([(bx-30,-86),(bx,-104),(bx+30,-86)],8,1,1) for bx in(-150,-52,52,148)]; bushes(s,[(120,190,54),(180,140,40)],1.,seed=13)
        if ring:
            with s.at(52,-190,6*spread): ring(s)
# ------------------------------------------------------------------ the bridge
ROAD=620
def bri(c,sp,moon=(1180,60,.62),t=1.,arches=1):
    G=c.bg('skyn',.05,-160,-160,1.25); c.cut(G,'moon',.08,*moon[:2],moon[2]) if moon else None
    if moon: G=glow(G,*c.p(moon[0]+380*moon[2],moon[1]+380*moon[2],.08),760*moon[2]*1.4,(210,235,220),.30)
    strip(c,G,'cla',.14,sp*.10,250,.9); strip(c,G,'clb',.30,sp*.24+700,560,1.05); strip(c,G,'cla',.42,sp*.36,860,1.2,tint=(.86,.92,.98)); 
    if arches: strip(c,G,'via',1.,sp,ROAD-330)
    return G
def brif(c,sp,cl=1,wall=1):
    def f(G):
        wall and strip(c,G,'viaf',1.06,sp*1.06,ROAD-62,.62); cl and strip(c,G,'clb',1.0,sp*1.0,ROAD+640,1.15); return G
    return g(f)
if __name__=='__main__':
    c=C(1000,600,.8); G=bri(c,0); P_=pic(G,c.L(lambda s:trface(s,1500,360,.62,e=(-.5,.2),br=8),TW),g(lambda G:strip(c,G,'via',1.,0,ROAD-330)),c.L(lambda s:(bus(s,500,ROAD,.5,1,0),palm(s,1330,ROAD-40,.62,curl=.1)),TW),brif(c,0)); P_.png('/tmp/a.png') if hasattr(P_,'png') else cv2.imwrite('/tmp/a.png',cv2.cvtColor(P_.a[:,:,:3],cv2.COLOR_RGB2BGR))
    c=C(1000,600,1.); P2=pic(im3('skyn')[200:1280,300:2220],lambda s:(trface(s,560,560,.72,e=(.4,.2),m='yawn',mo_=.6),fist9(s,1500,760,.72,open_=.3)),); a=[cv2.resize(cv2.cvtColor(q.a[:,:,:3],cv2.COLOR_RGB2BGR),(1280,720),interpolation=cv2.INTER_AREA) for q in(P_,P2)]; cv2.imwrite('/tmp/a.jpg',np.vstack(a))
