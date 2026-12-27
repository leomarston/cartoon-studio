"""THE LONG WAY HOME: who's on the bus"""
from bb import *
RED,REDD,REDL='#d8392f','#a3262f','#f0604a'; GLD,GLDD,GLDL='#f0b43a','#c07a26','#ffe08a'; SK9,SKD9='#eeb48c','#cf8a68'; NAV,NAVD='#2f3f78','#222c5a'; WHT='#fffaf0'; BLKH='#2a1d2c'
def eye9(s,x,y,rx,ry,px=0.,py=0.,up=0.,lo=0.,tl=0.,pr=8.,lid=SK9,w=6.5,c=WHT,iris=None):
    """a white, a dot. up, lo: lids 0..1. tl: tilt of the upper one"""
    if up>=.93: s.line([(x-rx,y+ry*.1),(x-rx*.4,y+ry*.42),(x+rx*.4,y+ry*.42),(x+rx,y+ry*.1)],w*1.15,1,1); return
    Q=el9(x,y,rx,ry,29); s.shape(Q,c,0)
    with s.inside(Q):
        X,Y=x+px*(rx-pr*.8),y+py*(ry-pr*.8); iris and s.ell(X,Y,pr*1.7,pr*1.7,iris,0); s.ell(X,Y,pr,pr*1.1,INK,0); s.ell(X+pr*.34,Y-pr*.4,pr*.3,pr*.3,WHT,0)
        if up>0 or tl: yy=y-ry+2*ry*up; s.flat([(x-rx-6,y-ry-20,1),(x+rx+6,y-ry-20,1),(x+rx+6,yy+tl,1),(x-rx-6,yy-tl,1)],lid); s.line([(x-rx-4,yy-tl),(x+rx+4,yy+tl)],w,0,0)
        if lo>0: yy=y+ry-2*ry*lo; s.flat([(x-rx-6,y+ry+20,1),(x+rx+6,y+ry+20,1),(x+rx+6,yy,1),(x,yy-5),(x-rx-6,yy,1)],lid); s.line([(x-rx-4,yy),(x,yy-5),(x+rx+4,yy)],w*.8,0,0)
    s.shape(Q,None,w)
def mth(s,m,x,y,k=1.,o=1.,c='#5c1c2e',w=6.5):
    """a mouth. o: how far open"""
    with s.at(x,y,0,k):
        L=dict(flat=[(-20,0),(0,2),(20,0)],smile=[(-26,-6),(0,8),(26,-6)],sad=[(-22,8),(0,-5),(22,8)],smirk=[(-20,4),(4,5),(26,-9)],wob=[(-28,2),(-16,-5),(-4,4),(8,-5),(20,4),(30,-2)],tight=[(-10,0),(10,0)])
        if m in L: s.line(L[m],w,1,1); return
        if m=='o': s.ell(0,2,9+5*o,8+12*o,c,w); return
        if m=='pout': s.line([(-14,4),(0,-4),(14,4)],w); s.line([(-6,14),(6,14)],w*.7); return
        if m=='yell':
            Q=[(-34,-12),(0,-18),(34,-12),(38,10+20*o),(18,26+34*o),(-18,26+34*o),(-38,10+20*o)]; s.shape(Q,c,0)
            with s.inside(Q): s.shape([(-50,-30,1),(50,-30,1),(46,0),(0,-4),(-46,0)],WHT,0); s.ell(0,34+34*o,28,20,'#e2607a',0)
            s.shape(Q,None,w); return
        if m=='grit': Q=[(-32,-12),(0,-15),(32,-12),(34,10),(0,15),(-34,10)]; s.shape(Q,WHT,w); s.line([(-32,0),(32,0)],w*.6,0,0); [s.line([(q,-14),(q,14)],w*.6,0,0) for q in(-16,0,16)]; return
        if m=='grin': Q=[(-34,-12,1),(0,-4),(34,-12,1),(24,16),(0,24),(-24,16)]; s.shape(Q,WHT,w); s.line([(-28,4),(0,11),(28,4)],w*.6,0,0); return
def star9(s,x,y,r,c=WHT,w=5,a0=-1.571): s.shape([(x+math.cos(a0+j*.6283)*r*(1 if j%2==0 else .48),y+math.sin(a0+j*.6283)*r*(1 if j%2==0 else .48),1) for j in range(10)],c,w)
# ------------------------------------------------------------------ the horn
def bellf(s,x,y,r,rx=1.,rot=0.,inside=None,glint=0.):
    """looking into it. rx: how much of it one sees"""
    with s.at(x,y,rot):
        E=lambda q,dx=0.:el9(dx,0,r*q*rx,r*q,41); s.shape(E(1.),GLD,8.5)
        with s.inside(E(1.)): s.shape([(-2*r,-2*r,1),(-.25*r*rx,-2*r,1),(-.62*r*rx,-.1*r),(-.2*r*rx,2*r,1),(-2*r,2*r,1)],GLDL,0)
        s.shape(E(.86),None,4.5,c=(0xc0,0x7a,0x26)); s.shape(E(.66,-.03*r*rx),GLDD,0); s.shape(E(.50,-.05*r*rx),'#8a4a22',0); s.shape(E(.32,-.07*r*rx),'#3c1c26',0); inside and inside(s,r)
        s.shape(E(1.),None,8.5); s.line([(math.cos(a)*r*.92*rx,math.sin(a)*r*.92) for a in np.linspace(3.5+glint,4.3+glint,7)],7,1,1,c='#fff8dc')
def tube9(s,pts,w=40,lw=8,join=0):
    s.limb(pts,w,GLD,lw,join=join and 1.01); q,_,_=curve(pts,False,6); t=np.gradient(q,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-6; nr=np.stack([-t[:,1],t[:,0]],1); sg=np.sign(nr[:,1:2]); sg[sg==0]=1
    a=(q-nr*sg*np.mean(w)*.24)[2:-2]; len(a)>4 and s.line([tuple(p) for p in a[::max(1,len(a)//9)]],np.mean(w)*.16,1,1,c='#fff0b4')
    b=(q+nr*sg*np.mean(w)*.27)[2:-2]; len(b)>4 and s.line([tuple(p) for p in b[::max(1,len(b)//9)]],np.mean(w)*.18,1,1,c=(0xc0,0x7a,0x26))
# ------------------------------------------------------------------ the boy
BQ=dict(tx=.35,r=0.,hr=0.,hy=0.,hx=0.,e=(0.,0.),up=.0,upf=None,lo=0.,br=(0.,0.),m='flat',mo=1.,puff=0.,hat=(0.,0.,0.),bell=1.,br_=0.,bx=1.,al=None,ar=None,feet=((-40,0),(40,0)),dy=0.,horn=1,ts=0.,blow=0,es=1.,pr=8.,in_=None,blush=1,ring=0,nohat=0,glint=0.,hatk=1.)
def shako(s,x,y,r=0.,tx=0.,ts=0.,k=1.,front=1):
    """x,y: middle of the brim line"""
    with s.at(x,y,r,k):
        s.shape([(tx*8-13,-112),(tx*8-22+ts*.5,-146),(tx*8-15+ts,-186),(tx*8+ts*1.3,-200),(tx*8+17+ts,-184),(tx*8+22+ts*.5,-146),(tx*8+13,-112)],WHT,7); s.line([(tx*8-4+ts*.4,-140),(tx*8+ts*.9,-172)],4.5,1,1,c='#c9c2d8')
        B=[(-88,0),(-82,-60),(-74,-116),(0,-126),(74,-116),(82,-60),(88,0),(0,14)]; s.shape(B,RED,0)
        with s.inside(B): s.shape([(-120,30,1),(-120,-150,1),(-52,-150,1),(-58,-60),(-62,30,1)],REDD,0); s.shape([(-100,-128,1),(0,-136),(100,-128,1),(100,-98,1),(0,-106),(-100,-98,1)],GLD,0); s.shape([(-110,-18),(0,-4),(110,-18),(110,30,1),(-110,30,1)],GLD,0); s.line([(-110,-18),(0,-4),(110,-18)],4.5,0,0); s.line([(-100,-98),(0,-106),(100,-98)],4.5,0,0)
        s.shape(B,None,8); star9(s,tx*34,-56,30,GLD,6); [s.ell(q*84+tx*4,-4,10,10,GLD,5.5) for q in(-1,1)]
        if front: s.shape([(-84+tx*10,0),(0+tx*14,16),(84+tx*10,0),(66+tx*22,34),(0+tx*30,44),(-66+tx*22,34)],BLKH,7); s.line([(-46+tx*24,20),(0+tx*26,28)],5,1,1,c='#7a6a90')
def boy(s,x,y,k=.6,flip=1,q=None,**kw):
    """feet at x,y. looking right a little, or as much as tx says"""
    p={**BQ,**(q or {}),**kw}; tx=p['tx']; w=8.
    with lwk(s,k),s.at(x,y,0,k*flip,k):
        dy=p['dy']; hip=-92+dy; F_=p['feet']
        with s.at(0,hip,p['r']):
            if p['horn']: # what's behind him
                tube9(s,[(70,-112),(128,-74),(136,-6),(84,48),(-6,60),(-84,44),(-124,16),(-126,-8)],42,w); 
                nk=[(80,-116),(112,-170),(108,-250),(70+30*p['bx'],-330)]; tube9(s,nk,[42,48,60,86],w); bellf(s,30+34*tx+p['br_']*2,-352,162*p['bell'],p['bx'],p['br_'],p['in_'],p['glint'])
        for j,((fx,fy),hx) in enumerate(zip(F_,(-30,30))): # trousers somebody else will grow into
            A=(hx+math.sin(math.radians(-p['r']))*0,hip+6); m_=((A[0]+fx)/2+6*tx,(A[1]+fy)/2); s.limb([A,m_,(fx,fy-22)],[56,56,66],NAV,w,join=0,end=1); [s.line([(fx-29,fy-30-q_*13),(fx-4,fy-23-q_*13),(fx+27,fy-32-q_*13)],5,1,1,c=(0x16,0x1b,0x40)) for q_ in(0,1)]; s.line([lp2(A,m_,.2),m_,(fx+0,fy-46)],7,0,0,c='#f4ead2')
            s.shape([(fx-28,fy-22),(fx-30,fy+2),(fx+20+16*tx,fy+5),(fx+34+20*tx,fy-4),(fx+24+18*tx,fy-24),(fx,fy-32)],BLKH,w); s.line([(fx+4+14*tx,fy-20),(fx+20+16*tx,fy-14)],5,1,1,c='#8a7a9c')
        with s.at(0,hip,p['r']):
            for side in(('l',-1),): _barm(s,p,side,0,w) if p.get('al_back') else None
            J=[(-60,-124),(-70,-60),(-78,14),(-30,24),(30,24),(78,14),(70,-60),(60,-124),(0,-136)]; s.shape(J,RED,0)
            with s.inside(J):
                s.shape([(-100,-140,1),(-34,-140,1),(-46,-60),(-52,40,1),(-100,40,1)],REDD,0)
                for q_ in range(3): yy=-96+q_*34; s.shape([(-46+tx*18,yy-6),(tx*20,yy),(46+tx*18,yy-6),(46+tx*18,yy+7),(tx*20,yy+13),(-46+tx*18,yy+7)],GLD,4.5); s.ell(-46+tx*18,yy,8,8,GLDL,4.5); s.ell(46+tx*18,yy,8,8,GLDL,4.5)
                s.shape([(-90,4,1),(0,14),(90,4,1),(90,34,1),(-90,34,1)],GLD,0); s.line([(-90,4),(0,14),(90,4)],4.5,0,0)
            s.shape(J,None,w)
            if p['horn']: # and what's in front of him
                tube9(s,[(-127,2),(-104,-34),(-44,-42),(18,-62),(62,-98),(86,-130)],42,w,join=1.); 
                for q_ in range(3): X,Y=-60+q_*22,-58-q_*6+3*(q_==0); s.shape([(X-8,Y+4,1),(X-8,Y-14,1),(X+8,Y-14,1),(X+8,Y+4,1)],GLDL,5.5); s.ell(X,Y-18,8,5,WHT,5)
            _barm(s,p,('l',-1),0,w); _barm(s,p,('r',1),0,w)
            for sg in(-1,1): # epaulettes
                X=sg*62; s.shape([(X-30,-122),(X-22,-136),(X+22,-136),(X+30,-122),(X+24,-112),(X-24,-112)],GLD,6.5); [s.line([(X+a_,-112),(X+a_*1.1,-98)],6,0,1,c='#f0b43a') for a_ in(-20,-10,0,10,20)]
            s.shape([(-40,-126),(-36,-146),(36,-146),(40,-126),(0,-116)],GLD,w*.8)
            with s.at(p['hx'],-138+p['hy'],p['hr']): _bhead(s,p,w)
def _barm(s,p,side,back,w):
    n,sg=side; a=p['a'+n]
    if a is None: a=((sg*92,-6),'open',90 if sg>0 else 90,sg)
    H_,kind,an=a[0],a[1],a[2]; f=a[3] if len(a)>3 else 1; A=(sg*58,-108); b=a[4] if len(a)>4 else (1 if sg<0 else -1); hnd(s,H_[0],H_[1],an,kind,f,WHT,.46); e=limb2(s,A,H_,60,b,[46,44,44,50,58],RED,w,1.02); d=np.array(H_)-np.array(e); d=d/(np.linalg.norm(d)+1e-6); n_=np.array([-d[1],d[0]]); c=np.array(H_); s.shape([tuple(c+n_*33+d*8),tuple(c-n_*33+d*8),tuple(c-n_*32-d*12),tuple(c+n_*32-d*12)],GLD,6)
def _bhead(s,p,w):
    tx=p['tx']; pf=p['puff']; X=tx*20; hatdx,hatdy,hatr=p['hat']
    for sg in(-1,1): # ears, and hair that wouldn't go under the hat
        ex=sg*(96-6*abs(tx))-tx*16; s.shape([(ex-15,-86),(ex+sg*4,-98),(ex+15,-84),(ex+10,-62),(ex-8,-60)],SK9,w*.9); s.line([(ex+sg*-2,-84),(ex+sg*4,-74)],4.5,1,1)
    F_=[(-88,-118),(-97-6*pf,-72),(-86-24*pf,-26),(-46-8*pf,2),(0,8),(46+8*pf,2),(86+24*pf,-26),(97+6*pf,-72),(88,-118),(0,-140)]; s.shape(F_,SK9,0)
    with s.inside(F_):
        s.shape([(-130,-160,1),(-64+X,-160,1),(-76+X,-80),(-52+X,-20),(0,14),(-130,30,1)],SKD9,0); p['blush'] and [s.ell(X*1.6+sg*62,-34,20,12,'#e8836a',0) for sg in(-1,1)]
        if p['ring']: s.ell(X*1.8+6,-22,30,27,None,6,c=(0xc8,0x4a,0x40))
    s.shape(F_,None,w)
    for sg in(-1,1): s.shape([(sg*92-X*.4,-122,1),(sg*100-X*.5,-92,1),(sg*84-X*.3,-100,1),(sg*80,-78,1),(sg*66,-104,1),(sg*60,-124,1)],BLKH,0)
    if p['nohat']: s.shape([(-96,-86,1),(-112,-140),(-70,-176),(-84,-196,1),(-40,-186),(-10,-206,1),(4,-184),(48,-196,1),(50,-178),(100,-150),(100,-84,1),(74,-112,1),(48,-100,1),(30,-122,1),(0,-104,1),(-26,-122,1),(-50,-100,1),(-70,-116,1)],BLKH,w*.9)
    else: s.shape([(-70,-124,1),(-52+X,-94,1),(-34+X,-114,1),(-8+X,-92,1),(12+X,-114,1),(40+X,-96,1),(62,-124,1)],BLKH,0)
    es=p['es']; (px,py)=p['e']; uf=p['up'] if p['upf'] is None else p['upf']; ew=26-3*abs(tx)
    for sg,u in((-1,p['up']),(1,uf)): eye9(s,X*1.5+sg*(ew+3),-64,ew*(.92 if sg*tx>0 else 1.)*(.5+.5*es),30*es,px,py,u,p['lo'],0,p['pr'],SK9,6.5)
    d,an=p['br']
    for sg in(-1,1): xx=X*1.5+sg*31; s.line([(xx-20,-104-d-sg*an*-1*.5),(xx,-111-d),(xx+20,-104-d-sg*an*.5)],9.5,1,1,c=(0x2a,0x1d,0x2c))
    s.shape([(X*2.1-13,-40),(X*2.1-8,-54),(X*2.1+10,-54),(X*2.1+15,-40),(X*2.1,-31)],'#e08e68',6)
    if p['blow']: # the mouthpiece
        tube9(s,[(118,-10),(104,18),(70,20),(X*1.7+14,-10)],[22,18,16,20],6); s.shape(el9(X*1.7+4,-14,20,17),GLDL,6.5)
    else: mth(s,p['m'],X*1.6,-14,1.,p['mo'])
    if not p['nohat']: shako(s,hatdx,-116+hatdy,hatr,tx,p['ts'],p['hatk'])

# ------------------------------------------------------------------ the boy from behind
def boyb(s,x,y,k=.6,flip=1,q=None,**kw):
    p={**BQ,**(q or {}),**kw}; w=8.; tx=p['tx']
    with lwk(s,k),s.at(x,y,0,k*flip,k):
        hip=-92+p['dy']
        if p['horn']:
            with s.at(0,hip,p['r']): tube9(s,[(108,-10),(134,14),(112,50),(20,62),(-70,54),(-120,16),(-112,-30)],42,w)
        for (fx,fy),hx in zip(p['feet'],(-30,30)): s.shape([(fx-26,fy-24),(fx-30,fy+2),(fx+30,fy+2),(fx+26,fy-24)],BLKH,w); s.limb([(hx,hip+6),((hx+fx)/2,(hip+fy)/2),(fx,fy-20)],[56,56,66],NAV,w,end=1)
        with s.at(0,hip,p['r']):
            J=[(-60,-124),(-70,-60),(-78,14),(-30,24),(30,24),(78,14),(70,-60),(60,-124),(0,-136)]; s.shape(J,RED,0)
            with s.inside(J): s.shape([(34,-140,1),(100,-140,1),(100,40,1),(52,40,1),(46,-60)],REDD,0); s.shape([(-90,4,1),(0,14),(90,4,1),(90,34,1),(-90,34,1)],GLD,0); s.line([(-90,4),(0,14),(90,4)],4.5,0,0); s.line([(0,-130),(2,8)],5,0,0,c=(0x7a,0x1a,0x28))
            s.shape(J,None,w); _barm(s,p,('l',-1),0,w); _barm(s,p,('r',1),0,w)
            for sg in(-1,1): X=sg*62; s.shape([(X-30,-122),(X-22,-136),(X+22,-136),(X+30,-122),(X+24,-112),(X-24,-112)],GLD,6.5); [s.line([(X+a_,-112),(X+a_*1.1,-98)],6,0,1,c='#f0b43a') for a_ in(-20,-10,0,10,20)]
            with s.at(p['hx'],-138+p['hy'],p['hr']):
                for sg in(-1,1): ex=sg*96; s.shape([(ex-15,-86),(ex+sg*4,-98),(ex+15,-84),(ex+10,-62),(ex-8,-60)],SK9,w*.9)
                s.shape([(-88,-118),(-97,-72),(-86,-26),(-46,2),(0,8),(46,2),(86,-26),(97,-72),(88,-118)],SKD9,w); s.shape([(-92,-130,1),(-98,-60),(-72,-20,1),(-52,-44,1),(-30,-10,1),(-4,-40,1),(24,-8,1),(46,-42,1),(74,-20,1),(98,-60),(92,-130,1)],BLKH,w*.8); not p['nohat'] and shako(s,p['hat'][0],-116+p['hat'][1],p['hat'][2],tx,p['ts'],p['hatk'],front=0)
            if p['horn']: # from behind, a golden ear trumpet for the whole street
                tube9(s,[(-84,-130),(-60,-96),(0,-62),(70,-36),(112,-8),(124,4)],42,w,join=1.); s.c.drawCircle(124,6,17,s._paint(GLD)); tube9(s,[(-86,-112),(-116,-160),(-108,-240),(-70,-320)],[42,50,64,96],w); E=el9(-34,-352,162*p['bell'],162*p['bell'],41); s.shape(E,GLDD,0)
                with s.inside(E): s.ell(-40,-346,120,120,GLD,0); s.ell(-50,-338,70,70,GLDL,0)
                s.shape(E,None,8.5)
# ------------------------------------------------------------------ the conductor
CT,CTD,CTL='#34366a','#24244e','#4f549a'; PNK,PNKD='#f0a090','#cf7570'; BK,BKD='#e8b85a','#b8803c'; LEG='#9a94a8'
SQ_=dict(r=0.,nk=None,h=(150,-560),ha=0.,op=0.,e=(.2,.1),up=.35,lo=0.,br=0.,al=None,ar=None,feet=((-46,0),(50,0)),dy=0.,sac=0.,cap=1,sw=0.,tx=1.,hold=None,front=None,gl=0.)
def beak(s,op=0.,w=8.,hold=None):
    """what tickets are afraid of. along +x, the hinge at 0,0"""
    with s.at(0,0,op*.72): 
        L=[(-34,14,1),(40,22),(130,24),(250,12),(296,0,1),(200,2),(60,0),(-20,-4)]; s.shape(L,BKD,w)
    hold and hold(s)
    with s.at(0,0,-op*.28): U=[(-46,-34),(10,-50),(110,-40),(220,-16),(302,8,1),(262,12),(120,14),(-20,16),(-52,4)]; s.shape(U,BK,0); 
    with s.at(0,0,-op*.28):
        with s.inside(U): s.shape([(-60,-2,1),(100,2),(310,2,1),(310,30,1),(-60,30,1)],BKD,0); s.shape([(0,-44),(110,-34),(200,-14),(110,-24),(10,-32)],'#fbe0a0',0)
        s.shape(U,None,w); s.line([(26,-22),(48,-20)],6,1,1); s.shape([(278,-2,1),(302,8,1),(290,22,1)],'#8a8a9a',5.5)
def shead(s,p,w=8.):
    """the middle of the head is 0,0. it looks along +x"""
    hold=p['hold']; H1=[(-58,-10),(-50,-52),(-8,-72),(38,-58),(56,-20),(50,24),(10,44),(-36,36)]; s.shape(H1,PNK,0)
    with s.inside(H1): s.shape([(-80,-90,1),(-30,-90,1),(-36,-20),(-10,60,1),(-80,60,1)],PNKD,0); [s.ell(a_,b_,4,4,PNKD,0) for a_,b_ in((-6,22),(12,30),(-14,6))]
    s.shape(H1,None,w); [s.line([(-50+q*7,20+q*8),(-74+q*4,30+q*12)],4,0,1) for q in(0,1,2)]
    with s.at(48,2): beak(s,p['op'],w,hold)
    eye9(s,20,-22,23,24,p['e'][0],p['e'][1],p['up'],p['lo'],p['br']*.8,7.5,PNK,6.5)
    s.line([(-8,-54+p['br']*-.4),(20,-60-abs(p['br'])*.2),(48,-48+p['br']*.9)],9,1,1)
    if p['cap']:
        with s.at(-6,-56,-6): 
            K=[(-60,6),(-66,-30),(-20,-62),(40,-56),(62,-26),(56,4),(0,-6)]; s.shape(K,CT,0)
            with s.inside(K): s.shape([(-80,-6),(0,-20),(80,-6),(80,20,1),(-80,20,1)],GLD,0); s.line([(-80,-6),(0,-20),(80,-6)],4.5,0,0)
            s.shape(K,None,w); s.shape([(30,-6),(64,-8),(100,8),(92,18),(56,10),(28,8)],BLKH,w*.9); s.shape([(26,-46),(44,-48),(48,-28),(36,-18),(24,-26)],GLDL,5.5)
def wing(s,A,H_,b,w,kind='open',a=0.,f=1,hold=None):
    """a sleeve with three feathers for fingers"""
    d=math.hypot(H_[0]-A[0],H_[1]-A[1]); hold and hold(s,H_)
    with s.at(H_[0],H_[1],a,1,f):
        if kind=='open': [s.shape([(-6,-8+q*8),(30,-14+q*14),(66-abs(q)*8,-20+q*24),(60-abs(q)*8,-6+q*22),(24,2+q*10),(-6,6+q*6)],'#5a5f7a',6.5) for q in(-1,1,0)]
        if kind=='point': [s.shape([(-6,2+q*8),(20,6+q*10),(26,14+q*10),(4,16+q*8)],'#5a5f7a',6.5) for q in(0,1)]; s.shape([(-6,-12),(30,-14),(84,-10),(92,-3),(80,4),(24,6),(-6,6)],'#5a5f7a',6.5)
        if kind=='fist': [s.shape([(-6,-14+q*9),(20,-18+q*10),(32,-10+q*10),(22,0+q*9),(-4,2+q*8)],'#5a5f7a',6.5) for q in(0,1,2)]
        if kind=='flat': [s.shape([(-6,-4+q*5),(34,-6+q*5),(76-q*8,-4+q*7),(72-q*8,4+q*7),(24,6+q*4),(-6,6+q*3)],'#5a5f7a',6.5) for q in(2,1,0)]; s.shape([(4,-2),(14,-24),(26,-22),(24,-2)],'#5a5f7a',6)
    e=limb2(s,A,H_,max(96,d*.52),b,[60,56,54,56,60],CT,w,1.03); dv=np.array(H_)-np.array(e); dv=dv/(np.linalg.norm(dv)+1e-6); n_=np.array([-dv[1],dv[0]]); c=np.array(H_); s.shape([tuple(c+n_*34+dv*6),tuple(c-n_*34+dv*6),tuple(c-n_*33-dv*14),tuple(c+n_*33-dv*14)],GLD,6)
def nck9(HD,a,P0=(20,-146)):
    """out of the ruff, up, and then into the back of the head from behind"""
    c,q=math.cos(math.radians(a)),math.sin(math.radians(a)); P3=(HD[0]-34*c-24*q,HD[1]-34*q+24*c); D=math.hypot(P3[0]-P0[0],P3[1]-P0[1]); P1=(P0[0]+.30*D,P0[1]-.34*D-20); P2=(P3[0]-.42*D*c-.10*D*q,P3[1]-.42*D*q+.24*D*c); f=lambda t:tuple((1-t)**3*P0[i]+3*t*(1-t)**2*P1[i]+3*t*t*(1-t)*P2[i]+t**3*P3[i] for i in(0,1)); return [f(t) for t in(0,.2,.42,.62,.82,1.)]
def stk(s,x,y,k=.6,flip=1,q=None,**kw):
    """the conductor, from the side. h: where his head is, measured from his feet"""
    p={**SQ_,**(q or {}),**kw}; w=8.; B0=(0,-290+p['dy']); c0,s0_=math.cos(math.radians(-p['r'])),math.sin(math.radians(-p['r']))
    for a_ in('al','ar'): # hands, like the head, are measured from the feet
        if p[a_]: hx_,hy_=p[a_][0][0]-B0[0],p[a_][0][1]-B0[1]; p[a_]=((hx_*c0-hy_*s0_,hx_*s0_+hy_*c0),*p[a_][1:])
    with lwk(s,k),s.at(x,y,0,k*flip,k):
        
        for j,((fx,fy),hx) in enumerate(zip(p['feet'],(-26,22))): # legs like umbrellas
            A=(hx,B0[1]+70); kn=ik(*A,fx,fy-20,max(118,.505*math.hypot(fx-A[0],fy-20-A[1])),1); s.limb([A,lp2(A,kn,.5),kn],[24,20,24],LEG,w*.9); s.limb([kn,lp2(kn,(fx,fy-20),.5),(fx,fy-12)],[24,18,20],LEG,w*.9); s.ell(kn[0],kn[1],15,15,LEG,w*.8)
            s.shape([(fx-24,fy-30),(fx-28,fy+2),(fx+44,fy+5),(fx+86,fy+1),(fx+70,fy-16),(fx+22,fy-36)],BLKH,w); s.shape([(fx-24,fy-34),(fx-22,fy-14),(fx+24,fy-18),(fx+20,fy-40)],WHT,w*.8); [s.ell(fx+13,fy-32+q_*9,2.6,2.6,INK,0) for q_ in(0,1)]
        with s.at(B0[0],B0[1],p['r']):
            sw=p['sw']; hx,hy=p['h']; hx,hy=hx-B0[0],hy-B0[1]; c_,s_=math.cos(math.radians(-p['r'])),math.sin(math.radians(-p['r'])); HD=(hx*c_-hy*s_,hx*s_+hy*c_)
            p['al'] and wing(s,(6,-128),p['al'][0],p['al'][3] if len(p['al'])>3 else -1,w,p['al'][1],p['al'][2],p['al'][4] if len(p['al'])>4 else 1,p['al'][5] if len(p['al'])>5 else None)
            Q=[(20,-176),(-50,-176),(-104,-120),(-112,-30),(-104,70),(-128+sw,196),(-70+sw,176),(-40+sw*.6,204),(0+sw*.4,150),(44+sw*.5,196),(74+sw*.3,178),(72,60),(84,-40),(72,-130)]; s.shape(Q,CT,0)
            with s.inside(Q): s.shape([(-160,-200,1),(-66,-200,1),(-72,-60),(-60,80),(-70+sw,240,1),(-160,240,1)],CTD,0); s.line([(40,-150),(56,-60),(40,60),(34+sw*.4,190)],6,0,0); [s.ell(62-abs(q_-1)*3,-96+q_*52,9,9,GLD,5.5) for q_ in range(4)]; s.shape([(-120,28),(0,44),(100,24),(100,46),(0,66),(-120,50)],BLKH,5.5)
            s.shape(Q,None,w)
            # the bag with the tickets
            s.shape(rr(-34,46,40,112,10),'#a8623a',w*.9); s.shape([(-34,50),(3,86),(40,50),(38,46),(-32,46)],'#c4804c',w*.7); s.ell(3,84,6,6,GLDL,5); s.line([(-30,50),(-86,-120)],9,0,0,c='#a8623a')
            # neck: as long as he likes
            N=p['nk'] or nck9(HD,p['ha']-p['r']); s.limb(N,[74,62,50,44,42,46],PNK,w,join=0); s.line([(a-12,b+6) for a,b in N[1:-1]],10,1,1,c='#cf7570')
            sa=p['sac']; X,Y=N[2]; s.shape([(X+4,Y-34),(X+30,Y-20),(X+40+22*sa,Y+30+30*sa),(X+18+8*sa,Y+66+46*sa),(X-8-8*sa,Y+34+30*sa),(X-6,Y-10)],'#e87a74',w*.9); s.line([(X+20,Y+10),(X+24+8*sa,Y+36+26*sa)],5,1,1,c='#fac0b0')
            s.shape([(-46,-160),(-60,-190),(-24,-186),(-14,-214),(18,-190),(44,-208),(56,-180),(92,-178),(82,-150),(96,-126),(60,-128),(40,-106),(18,-128),(-10,-116),(-24,-138),(-54,-132)],WHT,w*.9)
            with s.at(HD[0],HD[1],p['ha']-p['r']): shead(s,p,w)
            p['ar'] and wing(s,(-24,-120),p['ar'][0],p['ar'][3] if len(p['ar'])>3 else 1,w,p['ar'][1],p['ar'][2],p['ar'][4] if len(p['ar'])>4 else 1,p['ar'][5] if len(p['ar'])>5 else None)
def sfront(s,x,y,k=1.,e=(0,.5),up=.4,op=0.,br=0.,r=0.,sac=0.,tilt=0.):
    """his face, from where the ticket is"""
    w=8.
    with lwk(s,k),s.at(x,y,r,k):
        s.limb([(0,420),(-8,240),(0,90)],[120,92,88],PNK,w); s.shape([(-34,120),(34,120),(52+18*sac,220+30*sac),(0,280+60*sac),(-52-18*sac,220+30*sac)],'#e87a74',w)
        s.shape([(-150,460),(-170,380),(-110,390),(-90,340),(-40,372),(0,336),(40,372),(90,340),(110,390),(170,380),(150,460),(0,500)],WHT,w)
        H1=[(-86,20),(-90,-40),(-60,-96),(0,-112),(60,-96),(90,-40),(86,20),(50,64),(-50,64)]; s.shape(H1,PNK,0)
        with s.inside(H1): s.shape([(-120,-120,1),(-52,-120,1),(-60,0),(-30,80,1),(-120,80,1)],PNKD,0)
        s.shape(H1,None,w)
        if op>0: s.shape([(-54,40),(-40,190+op*2.),(0,262+op*2.6),(40,190+op*2.),(54,40)],BKD,w); s.shape([(-34,60),(-22,170+op*1.6),(0,214+op*2.),(22,170+op*1.6),(34,60)],'#8a3040',0)
        U=[(-64,-18),(-30,-44),(30,-44),(64,-18),(56,70),(30,180),(0,262,1),(-30,180),(-56,70)]; s.shape(U,BK,0)
        with s.inside(U): s.shape([(-90,-60,1),(-16,-60,1),(-10,80),(0,280,1),(-90,280,1)],BKD,0); s.line([(4,-30),(8,100),(2,230)],10,1,1,c='#fbe0a0')
        s.shape(U,None,w); [s.line([(sg*24,34),(sg*20,54)],6,1,1) for sg in(-1,1)]; s.shape([(-9,232,1),(0,266,1),(9,232,1),(0,238)],'#8a8a9a',5.5)
        for sg in(-1,1): eye9(s,sg*44,-40,33,34,e[0],e[1],up,0,-sg*(br*.6+tilt)*1.,9,PNK,7); s.line([(sg*82,-84-br*.2),(sg*46,-92+br*.3),(sg*12,-76+br*.8)],11,1,1)
        K=[(-92,-78),(-104,-130),(-60,-176),(0,-188),(60,-176),(104,-130),(92,-78),(0,-96)]; s.shape(K,CT,0)
        with s.inside(K): s.shape([(-120,-100),(0,-120),(120,-100),(120,-60,1),(-120,-60,1)],GLD,0); s.line([(-120,-100),(0,-120),(120,-100)],5,0,0); s.shape([(-130,-200,1),(-54,-200,1),(-66,-60,1),(-130,-60,1)],CTD,0)
        s.shape(K,None,w); s.shape([(-88,-84),(0,-102),(88,-84),(70,-60),(0,-72),(-70,-60)],BLKH,w); s.shape([(-20,-166),(20,-166),(24,-136),(0,-120),(-24,-136)],GLDL,6)
# ------------------------------------------------------------------ the driver
FUR,FURD,FURL='#5a4668','#3f304e','#7a6488'; PAW,PAWD='#f2a8a0','#d47c7c'; WST,WSTD='#2f7a72','#1f5a58'
def paw(s,x,y,a=0.,k=1.,f=1,grip=0.):
    """a shovel. grip: round something"""
    with lwk(s,k),s.at(x,y,a,k,k*f):
        for q in range(4): u=-26+q*17; L=62-abs(q-1.4)*8-26*grip; s.shape([(20,u-9),(L,u-10),(L+20,u-3+6*grip),(L+2,u+7),(20,u+9)],'#fff2dc',5.5)
        s.shape([(-34,-26),(0,-40),(44,-38),(52-16*grip,-24),(50-16*grip,-8),(54-16*grip,8),(48-16*grip,24),(38,34),(0,38),(-34,26)],PAW,7.5); [s.line([(20,-19+q*17),(44-14*grip,-19+q*17)],5,1,1,c='#c8686c') for q in range(3)]; s.shape([(-8,-34),(4,-62),(22,-58),(20,-32)],PAW,7,ink=[(0,3)])
def mhead(s,w=8.,e=(0,0),m='flat',tx=0.,cap=1,capr=0.,gl_=1,br=0.,sn=0.,up=0.,wet=0.,mo_=1.,spin=0.):
    """0,0 is where the neck would be. tx: where he's looking. sn: the nose sniffs"""
    X=tx*46; Q=[(-104,-10),(-112,-80),(-78,-146),(0,-166),(78,-146),(112,-80),(104,-10),(60,22),(-60,22)]; s.shape(Q,FUR,0)
    with s.inside(Q): s.shape([(-140,-180,1),(-52,-180,1),(-66,-60),(-40,40,1),(-140,40,1)],FURD,0); [s.line([(a,b),(a+5,b+13)],5,1,1,c='#7a6488') for a,b in((66,-120),(82,-92),(48,-140),(86,-40),(70,-14))]
    s.shape(Q,None,w)
    mz=[(-46+X,-62),(-30+X*1.3,-88),(30+X*1.3,-88),(46+X,-62),(54+X,-20),(30+X,6),(-30+X,6),(-54+X,-20)]; s.shape(mz,'#d8b8b0',w*.9)
    if m=='o': s.ell(X*1.1,-6,13,12*mo_,'#5c1c2e',6)
    else: mth(s,m,X*1.1,-8,.9,mo_)
    m in('smile','grin','flat') and s.shape([(X-11,-8,1),(X+11,-8,1),(X+10,9),(X-10,9)],WHT,5) and None
    [s.line([(X+sg*30,-34+q*10),(X+sg*(84+4*q),-44+q*18)],3.6,0,1) for sg in(-1,1) for q in(0,1,2)]
    if gl_: # with these he can see that there's something
        for sg in(-1,1): x=X*.8+sg*47; s.shape(el9(x,-88,43,43),'#dff0f0',8.5); [s.ell(x,-88,r_,r_,None,3.4,c=(0x9a,0xbc,0xc4)) for r_ in(31,20)]; up<.9 and s.ell(x+e[0]*16,-88+e[1]*16,5.5,6,INK,0); up>=.9 and s.line([(x-12,-86),(x,-80),(x+12,-86)],6); s.line([(x-26,-104),(x-12,-116)],7,1,1,c='#fffaf0')
        s.line([(X*.8-6,-94),(X*.8+6,-94)],8,0,0)
    else: [(s.ell(X*.8+sg*40,-88,4.5,5,INK,0) if up<.9 else s.line([(X*.8+sg*40-10,-88),(X*.8+sg*40+10,-88)],5)) for sg in(-1,1)]
    for sg in(-1,1): x=X*.8+sg*47; s.line([(x-24,-142-br-sg*0),(x,-149-br),(x+24,-142-br)],10,1,1,c='#2a1d2c')
    ny=-70-5*sn; N=[(X*1.5+math.cos(a)*(25+3*sn if j%2==0 else 17),ny+math.sin(a)*(21+4*sn if j%2==0 else 15)) for j,a in enumerate(np.linspace(-1.57,4.71,15)[:-1])]; s.shape(N,PAW,6.5); [s.ell(X*1.5+sg*7,ny+2,3.4,4.4,'#7a3040',0) for sg in(-1,1)]
    if cap:
        with s.at(X*.3,-146,capr):
            K=[(-84,8),(-96,-34),(-40,-66),(40,-66),(96,-34),(84,8),(0,-8)]; s.shape(K,CT,0)
            with s.inside(K): s.shape([(-120,-12),(0,-28),(120,-12),(120,30,1),(-120,30,1)],GLD,0); s.line([(-120,-12),(0,-28),(120,-12)],4.5,0,0); s.shape([(-130,-90,1),(-46,-90,1),(-54,30,1),(-130,30,1)],CTD,0)
            s.shape(K,None,w); s.shape([(-80+X*.4,4),(X*.5,-12),(80+X*.4,4),(60+X*.6,24),(X*.6,14),(-60+X*.6,24)],BLKH,w*.9); s.shape([(X*.5-15,-56),(X*.5+15,-56),(X*.5+18,-34),(X*.5,-22),(X*.5-18,-34)],GLDL,5.5)
def mol(s,x,y,k=.6,flip=1,al=None,ar=None,r=0.,hr=0.,hy=0.,hx=0.,feet=((-42,0),(42,0)),dy=0.,sq=1.,legs=1,**h):
    """the driver, standing (not often)"""
    w=8.
    with lwk(s,k),s.at(x,y,0,k*flip,k):
        legs and [s.shape([(fx-34,fy-22),(fx-40,fy+3),(fx+40,fy+3),(fx+34,fy-22),(fx,fy-34)],PAW,w) for fx,fy in feet]
        with s.at(0,-10+dy,r,1,sq):
            B=[(-70,-222),(-128,-150),(-146,-50),(-110,4),(0,14),(110,4),(146,-50),(128,-150),(70,-222),(0,-236)]; s.shape(B,FUR,0)
            with s.inside(B): s.shape([(-180,-250,1),(-72,-250,1),(-104,-100),(-70,30,1),(-180,30,1)],FURD,0); V_=[(-60,-230,1),(-96,-120),(-104,-26,1),(0,-6),(104,-26,1),(96,-120),(60,-230,1),(0,-150,1)]; s.shape(V_,WST,7); s.shape([(-60,-236,1),(0,-150,1),(60,-236,1)],WHT,7); [s.ell(0,-118+q*36,7,7,GLDL,5) for q in range(3)]; s.shape([(-16,-214),(16,-214),(12,-196),(24,-150),(0,-128,1),(-24,-150),(-12,-196)],GLD,6.5)
            s.shape(B,None,w)
            for sg,a in((-1,al),(1,ar)):
                a=a or ((sg*150,-60),90,1.); A=(sg*112,-164); H_=a[0]; paw(s,H_[0],H_[1],a[1],.86,sg if len(a)<5 else a[4],a[3] if len(a)>3 else 0.); e=limb2(s,A,H_,88,-sg if len(a)<6 else a[5],[62,62,58,52,50],FUR,w,1.02); dv=np.array(H_)-np.array(e); dv=dv/(np.linalg.norm(dv)+1e-6); n_=np.array([-dv[1],dv[0]]); c=np.array(H_); s.shape([tuple(c+n_*32-dv*2),tuple(c-n_*32-dv*2),tuple(c-n_*31-dv*22),tuple(c+n_*31-dv*22)],WHT,6)
            with s.at(hx,-216+hy,hr): mhead(s,w,**h)
