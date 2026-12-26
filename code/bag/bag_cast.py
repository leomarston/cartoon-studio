"""bag_cast.py: Hold My Bag. Timo, who only wanted to wait for the bus. An aunt who has to go. A bag that has everything in it.
(0,0) is the ground between the feet. python3 bag_cast.py -> /tmp/bag.jpg"""
from wob import *
import toon
toon.HA.update(zwei=((0.,0.,1.),.26,(-.5,.9)))
WHI='#FFFBF0'
def M(w=18.,o=0.,c=.5,x=0.,t=0.,sh=0.): return dict(w=float(w),o=float(o),c=float(c),x=float(x),t=float(t),sh=float(sh))
def mouth(W,mx,my,m,lip=None,tong='#FF7E8E'):
    w,o,cv=m['w'],m['o'],m['c']
    if m['sh']: W.ln([(mx-w+w*2*j/8.,my+(5 if j%2 else -5)) for j in range(9)],W.lw*.8)
    elif o<.06: W.ln([(mx-w,my-cv*9),(mx-w*.45,my+cv*3),(mx+w*.45,my+cv*3),(mx+w,my-cv*9)],W.lw*.9,smooth=True)
    else:
        h=36*o;p=blob([(mx-w,my-cv*8),(mx-w*.4,my-5-cv*3),(mx+w*.4,my-5-cv*3),(mx+w,my-cv*8),(mx+w*.8,my+h*.7),(mx,my+h),(mx-w*.8,my+h*.7)]);W.gr([(p,'#6A1236')],[(ell(mx,my+h+5,w*.7,h*.46),tong)]+([(rrect(mx-14,my-20,28,26,4),WHI)] if m['t'] else []),lw=W.lw*.8,dev=1.)
def eye(c,W,x,y,a,b,px,py,L,ang,lidc,pr=1.,low=0.,r=8.):
    if L>=.95: W.ln([(x-a*.85,y+2),(x,y+9),(x+a*.85,y+2)],W.lw*.85,smooth=True);return
    p=W.w(ell(x,y,a,b),1.);F(c,p,WHI);c.save();c.clipPath(p,True);u,v=x+px*(a-r*.8),y+py*(b-r*.8);F(c,ell(u,v,r*pr,r*1.12*pr),INK);F(c,ell(u+r*.3,v-r*.4,r*.28,r*.28),WHI)
    if L>.02 or ang: yy=y-b+2*b*L;F(c,poly([(x-60,y-90),(x+60,y-90),(x+60,yy-ang*18),(x-60,yy+ang*18)]),lidc);W.rd(poly([(x-60,yy+ang*18),(x+60,yy-ang*18)],False),W.lw*.75)
    if low: F(c,poly([(x-60,y+90),(x+60,y+90),(x+60,y+b-low*b),(x-60,y+b-low*b)]),lidc)
    c.restore();W.rd(p,W.lw*.8)
# ------------------------------------------------------------------ Timo
SK,SKD='#F6B08A','#E88F70';HAIR,HAIRD='#E8472E','#BE2F2A';TEE,DUN,DUND='#FFD84A','#3F7FDB','#2D5FB4'
K0=dict(at=(0.,0.),s=1.,face=1,b=(0.,0.),h=(0.,0.),tilt=0.,yaw=.4,sq=1.,px=.3,py=0.,pr=1.,lid=0.,ang=0.,brow=0.,low=0.,m=M(),hl=(-52.,-56.),hr=(52.,-56.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,fl=(-20.,0.,0.),fr=(20.,0.,0.),kn=None,tong=0.,ham=0.,p=(0.,0.),cheek=0.,arms=1,legs=1,tuft=0.)
def timo(c,q,t=0,lw=7.,hand=None,front=None):
    q={**K0,**q};c.save();c.translate(*map(float,q['at']));c.scale(q['face']*q['s'],q['s']);W=Wob(c,t+3,lw/q['s']**.35);bx,by=q['b'];px_,py_=q['p'];H0=(px_+bx*.4,-72.+py_);C=(bx+px_,-132.+by+py_);out={}
    def leg(k):
        f=q['fl'] if k<0 else q['fr'];a=(H0[0]+k*13,H0[1]);an=(f[0]+13*sin(f[2]),f[1]-13*cos(f[2]))
        if q['kn'] is None: m=lp(a,an,.5);m=(m[0]+(4 if f[1]>-6 else 12),m[1])
        else: m,an,_=ik(a,an,40.,40.,q['kn'],1.5)
        W.gr([(one([a,m,an],[11,9,8]),SK)],[(one([lp(m,an,.45),an],[14,14]),WHI),(one([lp(m,an,.62),lp(m,an,.74)],[14,14]),'#E8472E')]);W.gr([(move(blob([(-14,-20,0),(-17,-6),(-14,0,0),(26,0,0),(33,-8),(24,-18),(6,-22,0)]),f[0],f[1],f[2]),'#6A3FA8')],[(move(rrect(-20,-6,60,8,0),f[0],f[1],f[2]),WHI)]);W.gr([(one([a,lp(a,m,.62)],[15,15]),DUN)],[(one([add(a,(6,4)),add(lp(a,m,.62),(6,4))],[8,8]),DUND)])
    if q['legs']: leg(-1);leg(1)
    S={-1:(C[0]-25,C[1]-12),1:(C[0]+25,C[1]-12)}
    def arm(k):
        h,kd,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if k<0 else (q['hr'],q['kr'],q['ar'],q['br'])
        if h is None: return
        e,w,_=ik(S[k],h,40.,40.,bd,1.7);a=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[k]=(w,a);W.gr([(p,SK) for p in handp(w,a,kd,.74,-k)]+[(one([S[k],e,w],[10,9,8]),SK)],dev=1.);W.gr([(one([S[k],lp(S[k],e,.62)],[13,15]),TEE)],dev=1.)
    q['arms'] and arm(-1)
    W.gr([(blob([(C[0]-26,C[1]-24),(C[0]-34,C[1]+16),(H0[0]-34,H0[1]+6),(H0[0]+34,H0[1]+6),(C[0]+34,C[1]+16),(C[0]+26,C[1]-24)]),TEE)],[(rrect(C[0]-60,C[1]+8,120,120,0),DUN),(rrect(C[0]-17,C[1]-14,34,40,4),DUN),(one([(C[0]-20,C[1]-34),(C[0]-13,C[1]-4)],[6,6]),DUN),(one([(C[0]+20,C[1]-34),(C[0]+13,C[1]-4)],[6,6]),DUN),(rrect(C[0]+14,C[1]+8,70,120,0),DUND)]);[F(c,ell(C[0]+k*12,C[1]-6,4,4),'#FFD84A') for k in(-1,1)]
    front and front(c,out,C)
    hx,hy=C[0]+q['h'][0],C[1]-84+q['h'][1];c.save();c.translate(hx,hy+50);c.rotate(q['tilt']*57.3);c.scale(1/q['sq']**.5,q['sq']);c.translate(0,-50);X=q['yaw']*26;W2=Wob(c,t+3,W.lw)
    [W2.gr([(ell(k*78-X*.5,10,15*(1-.45*max(0,k*q['yaw'])),19),SK)],[(ell(k*80-X*.5,12,7,10),SKD)]) for k in(-1,1)]
    hd=blob([(-72,-46),(0,-62),(72,-46),(80,10),(64,56),(0,66),(-64,56),(-80,10)]);W2.gr([(hd,SK)],[(blob([(44+X,-90,0),(66+X,0),(30,80,0),(120,80,0),(120,-90,0)]),SKD)])
    q['cheek'] and [F(c,ell(X+k*48,28,13,8),'#FF6A6A',.55*q['cheek']) for k in(-1,1)]
    for i,k in enumerate((-1,1)): L=q['lid'] if not isinstance(q['lid'],(tuple,list)) else q['lid'][i];eye(c,W2,X+k*22*(1-.08*abs(q['yaw'])),-6,22*(1-.13*max(0,k*q['yaw'])),27,q['px'],q['py'],L,q['ang']*k,SKD,q['pr'],q['low'])
    [W2.ln([(X+k*22-15,-44-(q['brow'][i] if isinstance(q['brow'],(tuple,list)) else q['brow'])*11+k*q['ang']*9),(X+k*22+15,-44-(q['brow'][i] if isinstance(q['brow'],(tuple,list)) else q['brow'])*11-k*q['ang']*9)],lw*1.25,HAIRD) for i,k in enumerate((-1,1))]
    W2.gr([(ell(X*1.4+3,17,10,8),SKD)],lw=lw*.6,dev=.6);m=q['m'];mouth(W2,X*1.2+m['x']*10,38,dict(m,t=1.))
    q['tong'] and W2.gr([(blob([(X*1.2+4,36,0),(X*1.2+22,36,0),(X*1.2+24,50),(X*1.2+13,58),(X*1.2+3,50)]),'#FF7E8E')],lw=lw*.6,dev=.6)
    tu=q['tuft'];w_=5*sin(t*.22)+tu*22;W2.gr([(blob([(-80,-14,0),(-84,-52),(-50,-86),(0,-90),(30+w_*.5,-122),(74+w_,-132,0),(56+w_*.4,-104),(70,-78),(84,-46),(78,-14,0),(60,-40),(20+X*.4,-46),(-20+X*.4,-34),(-52,-42)]),HAIR)],[(blob([(40,-150,0),(50,-80),(62,-20,0),(130,-20,0),(130,-150,0)]),HAIRD)]);c.restore()
    q['arms'] and arm(1);hand and hand(c,out);c.restore();return out
# ------------------------------------------------------------------ the aunt
CO,COD,CSP='#2FAE97','#1F8A7C','#FF6FA0';OH,OHD='#9A55D0','#7638AC';OS,OSD='#FFD0B0','#F0A98C'
def olga(c,q,t=0,lw=7.,hand=None):
    """in a hurry, usually"""
    q={**dict(at=(0.,0.),s=1.,face=1,b=(0.,0.),h=(0.,0.),tilt=0.,yaw=.5,px=.3,py=0.,pr=1.,lid=.2,ang=0.,brow=.3,m=M(20,0,.6),hl=(-120.,-190.),hr=(120.,-190.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,fl=(-26.,0.,0.),fr=(26.,0.,0.),sway=0.,up=1.,sq=1.,front=None),**q};c.save();c.translate(*map(float,q['at']));c.scale(q['face']*q['s'],q['s']);W=Wob(c,t+1,lw/q['s']**.35);bx,by=q['b'];out={}
    for k,f in((-1,q['fl']),(1,q['fr'])): a=(bx+k*24,-110+by);an=(f[0]-4,f[1]-22);W.gr([(one([a,(lerp(a[0],an[0],.5)+(4 if f[1]>-6 else 14),lerp(a[1],an[1],.5)),an],[12,10,8]),'#6A3FA8')]);W.gr([(move(blob([(-18,-26,0),(-20,-2,0),(-11,0,0),(-8,-12),(14,0),(36,0,0),(40,-8),(20,-18),(0,-28,0)]),f[0],f[1],f[2]),'#E8364A')])
    S={-1:(bx-58,by-318),1:(bx+58,by-318)}
    def arm(k):
        h,kd,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if k<0 else (q['hr'],q['kr'],q['ar'],q['br'])
        if h is None: return
        e,w,_=ik(S[k],h,88.,84.,bd,1.6);a=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[k]=(w,a);W.gr([(p,OS) for p in handp(w,a,kd,1.,-k)],dev=.8);W.gr([(one([S[k],e,lp(e,w,.9)],[25,25,27]),CO)],[(one([add(e,(4,14)),add(w,(4,16))],[14,16]),COD)]+[(ell(*lp(S[k],e,u),8,7),CSP) for u in(.35,.8)]+[(ell(*lp(e,w,u),8,7),CSP) for u in(.3,.65)]);cu=lp(e,w,.9);d=atan2(w[1]-e[1],w[0]-e[0]);W.gr([(one([add(cu,rot((0,-26),d)),add(cu,rot((0,26),d))],[12,12]),'#FFF0D8')],dev=2.4)
    arm(-1);sw=q['sway']*20;coat=blob([(bx-52,by-346),(bx-74,by-240),(bx-128+sw,by-96),(bx-134+sw,by-74,0),(bx+sw,by-62),(bx+134+sw,by-74,0),(bx+128+sw,by-96),(bx+74,by-240),(bx+52,by-346)]);R=random.Random(3);sp=[(ell(bx+R.uniform(-120,120),by-90-i*17,R.uniform(9,15),R.uniform(8,12),R.uniform(0,2)),CSP) for i in range(15)];W.gr([(coat,CO)],[(blob([(bx+36,by-360,0),(bx+44,by-240),(bx+60+sw,by-60,0),(bx+190,by-60,0),(bx+190,by-360,0)]),COD)]+sp+[(rrect(bx-150+sw,by-92,300,40,0),'#FFF0D8')]);[W.gr([(ell(bx+4,by-250+i*62,9,9),'#FFD84A')],lw=lw*.6,dev=.6) for i in range(3)]
    W.gr([(blob([(bx-62,by-352),(bx-30,by-374),(bx+30,by-374),(bx+62,by-352),(bx+40,by-318),(bx-40,by-318)]),'#FFF0D8')],dev=3.)
    q['front'] and q['front'](c,out)
    hx,hy=bx+q['h'][0],by-430+q['h'][1];c.save();c.translate(hx,hy+60);c.rotate(q['tilt']*57.3);c.scale(1/q['sq']**.5,q['sq']);c.translate(0,-60);W2=Wob(c,t+1,W.lw);X=q['yaw']*30
    W2.gr([(blob([(-86,-14),(-98,-90),(-70,-190),(-20,-262),(34,-262),(76,-190),(98,-90),(86,-14)]),OH)],[(blob([(40,-290,0),(56,-160),(50,20,0),(140,20,0),(140,-290,0)]),OHD)]+[(one([(-100,-60-i*52),(0,-44-i*52),(100,-60-i*52)],[5,7,5]),OHD) for i in range(4)])
    W2.gr([(one([(60,-226),(104,-262)],[6,6]),'#FFD84A')],[(one([(96,-256),(106,-264)],[8,8]),'#F6B08A')],lw=lw*.7,dev=.6);W2.gr([(blob([(-50,-250),(-30,-270),(-6,-268),(6,-250),(-20,-238)]),'#4BB8D8')],lw=lw*.7,dev=.6);W2.gr([(poly([(4,-258),(20,-254),(4,-248)]),'#FFB02E')],lw=lw*.5,dev=.4);F(c,ell(-6,-258,2.6,2.6),INK)
    W2.gr([(blob([(-62,-54),(0,-72),(62,-54),(64,4),(34,62),(6,84),(-30,62),(-62,4)]),OS)],[(blob([(34+X,-90,0),(48+X,0),(10,100,0),(110,100,0),(110,-90,0)]),OSD)]);W2.gr([(blob([(-72,-20,0),(-66,-66),(0,-88),(66,-66),(72,-20,0),(40,-52),(0,-60),(-40,-52)]),OH)],dev=1.6)
    for i,k in enumerate((-1,1)):
        x=X+k*30;eye(c,W2,x,-8,21,20,q['px'],q['py'],q['lid'],q['ang']*k,OSD,q['pr'],r=7.);W2.rd(W2.w(blob([(x-k*27,-26),(x+k*22,-36),(x+k*46,-50,0),(x+k*30,-2),(x,16),(x-k*24,6)]),.8),lw*1.5,'#E8364A');W2.ln([(x-16,-46-q['brow']*14+k*q['ang']*9),(x+18*1,-46-q['brow']*14-k*q['ang']*9)],lw*1.1,OHD)
    W2.gr([(blob([(X*1.3-7,-4),(X*1.3+8,-8),(X*1.3+34,18),(X*1.3+20,30),(X*1.3-6,24)]),OSD)],lw=lw*.7,dev=.8);m=q['m'];mx,my=X*1.05,50.
    if m['o']<.06: W2.gr([(blob([(mx-m['w'],my-m['c']*6,0),(mx-6,my-8+m['c']*2),(mx,my-4+m['c']*2),(mx+6,my-8+m['c']*2),(mx+m['w'],my-m['c']*6,0),(mx,my+9+m['c']*3)]),'#E8364A')],lw=lw*.6,dev=.6)
    else: mouth(W2,mx,my-6,m);W2.rd(W2.w(ell(mx,my+14*m['o'],m['w']*1.05,22*m['o']+4),.8),lw*1.0,'#E8364A') if m['o']>.4 and m['w']<16 else None
    [W2.gr([(ell(k*66-X*.4,26,8,8),'#FFD84A'),(ell(k*66-X*.4,44,11,11),'#FFD84A')],lw=lw*.6,dev=.6) for k in(-1,1)];c.restore();arm(1);hand and hand(c,out);c.restore();return out
# ------------------------------------------------------------------ the bag
BG,BGD,BGL,GOL,GOD='#D13B5E','#A3264C','#F0708A','#FFC93C','#E39A1C';LIN,LIND='#7C4FC4','#5B2A96'
def bag(c,x,y,q={},t=0,lw=7.,inside=None,part='all'):
    """(x,y): the middle of its bottom. o: how far it is open. it breathes"""
    q={**dict(s=1.,o=0.,sq=1.,tilt=0.,hd=1.,look=0.,lx=0.,jump=0.),**q};c.save();c.translate(x,y-q['jump']);c.rotate(q['tilt']*57.3);c.scale(q['s'],q['s']);sq=q['sq'];c.scale(1/sq**.5,sq);W=Wob(c,t+5,lw/q['s']**.4);o=q['o'];top=-138.
    if part in('all','back'):
        hy=top-6-34*o;a=W.wo([(-46,hy),(-50,hy-54*q['hd']),(-20,hy-84*q['hd']),(20,hy-84*q['hd']),(50,hy-54*q['hd']),(46,hy)],1.);W.rd(a,25);W.rd(a,25-2*W.lw,BGD)
        if o>.04: W.gr([(blob([(-108,top+4),(-92,top-52*o),(0,top-70*o),(92,top-52*o),(108,top+4),(0,top+30)]),LIN)],[(blob([(-80,top+8),(-60,top-30*o),(0,top-42*o),(60,top-30*o),(80,top+8),(0,top+30)]),LIND)]);inside and inside(c)
    if part in('all','front'):
        d=30*o;W.gr([(blob([(-104,top+4+d*.2,0),(-128,-86),(-126,-20),(-100,0,0),(100,0,0),(126,-20),(128,-86),(104,top+4+d*.2,0),(56,top+4+d),(0,top+8+d*1.2),(-56,top+4+d)]),BG)],[(blob([(50,top-20,0),(74,-70),(54,20,0),(160,20,0),(160,top-20,0)]),BGD),(blob([(-112,-86),(-100,-112),(-80,-116),(-92,-84),(-100,-60)]),BGL),(rrect(-140,-14,280,20,0),BGD)]);[W.ln([(k*70,top+22+d),(k*78,-60),(k*70,-22)],lw*.6,BGD,smooth=True) for k in(-1,1)]
        p2=W.wo([(-106,top+2+d*.2),(-56,top+2+d),(0,top+6+d*1.2),(56,top+2+d),(106,top+2+d*.2)],.8);W.rd(p2,20);W.rd(p2,20-2*W.lw*.9,GOL)
        cy=top-2+d*1.1;[W.gr([(ell(k*(10+6*o),cy-14+(0 if k>0 else 0),14,14),GOL)],[(ell(k*(10+6*o)+5,cy-9,11,11),GOD)],lw=lw*.8,dev=.7) for k in(-1,1)]
        if q['look']: L=q['look'];[eye(c,W,k*34,-66,19,19*L,q['lx'],0.,0.,0.,BGD) for k in(-1,1)]
    c.restore()
# ------------------------------------------------------------------ what lives in there
GCL=(('#F2A03C','#C9761E'),('#4BB8D8','#2F8FB4'),('#FF7E9E','#D9547A'),('#8FD36B','#62A846'),('#FFF0D8','#D9C4A4'))
def glove(c,x,y,q={},t=0,lw=6.):
    """there was always another one, once. it walks on its fingers"""
    q={**dict(s=1.,face=1,ph=0.,run=1.,cl=0,px=.4,o=0.,up=0.,lol=False,lid=0.,py=0.,b=0.),**q};c.save();c.translate(x,y);c.scale(q['s']*q['face'],q['s']);W=Wob(c,t+q['cl']*2,lw);a,b=GCL[q['cl']%5];by=-46-6*abs(sin(q['ph']))*q['run']-q['up']-q['b']
    L=[]
    for i,xx in enumerate((-34,-12,12,34)):
        p=q['ph']+i*pi*.75;f=(xx+16*sin(p)*q['run'],-16*max(0,cos(p))*q['run']);L.append((one([(xx*.9,by+4),((xx*.9+f[0])/2+4,(by+f[1])/2),(f[0]+3,f[1]-9)],[13,12,10]),a))
    th=(one([(-34,by-14),(-62,by-26-8*sin(q['ph']*2)*q['run']),(-70,by-48)],[12,11,9]),a);cu=lp((20,by-30),(46,by-82),1.);W.gr([th]+L+[(blob([(-46,by+8),(-46,by-34),(-10,by-46),(40,by-40),(48,by),(20,by+16),(-20,by+16)]),a),(one([(18,by-28),(44,by-76)],[27,25]),a)],[(blob([(-60,by+2),(0,by+4),(60,by-6),(60,by+60,0),(-60,by+60,0)]),b)])
    W.gr([(one([(24,by-92),(66,by-74)],[14,14]),'#FFF8E8')],[(one([(x_,by-104+(x_-24)*.42),(x_,by-60+(x_-24)*.42)],[2.4,2.4]),b) for x_ in(28,38,48,58)],dev=2.2)
    for k,(ex,ey) in enumerate(((36,by-66),(58,by-58))): eye(c,W,ex,ey,12,13,q['px'],q['py'],q['lid'],0.,b,r=5.5)
    q['lol'] and lolly(c,88,by-66,.9,-.5,t,1);c.restore()
def lolly(c,x,y,s=1.,a=0.,t=0,bite=0,lw=6.):
    c.save();c.translate(x,y);c.rotate(a*57.3);c.scale(s,s);W=Wob(c,t,lw);W.gr([(rrect(-4.5,-6,9,44,4),'#F2D9A8')],lw=lw*.8,dev=.5);p=rrect(-22,-74,44,76,20)
    if bite: p=skia.Op(p,ell(24,-70,17,17),skia.PathOp.kDifference_PathOp)
    W.gr([(p,'#FF5C7A')],[(rrect(-30,-30,60,40,0),'#FFD84A'),(rrect(6,-90,40,120,0),'#D93A5E',.0) if 0 else (rrect(8,-90,30,60,0),'#D93A5E')],dev=1.);c.restore()
def cow(c,x,y,s=1.,f=1,t=0,px=.3,chew=0.,lid=.3,lw=7.,air=0.):
    c.save();c.translate(x,y);c.scale(s*f,s);W=Wob(c,t+7,lw);sp=air*22;[W.gr([(one([(hx,-90),(hx+sg*sp,-14-sp*.6)],[15,12]),WHI)],[(one([(hx+sg*sp*.8,-22-sp*.5),(hx+sg*sp,-8-sp*.6)],[16,16]),INK)]) for hx,sg in((-84,-1),(-52,-.4),(50,.4),(82,1))];W.ln([(-108,-150),(-134,-130),(-128,-90)],9,smooth=True)
    W.gr([(ell(30,-66,24,18),'#FF9AB5')]);W.gr([(blob([(-112,-100),(-104,-172),(-20,-182),(80,-176),(108,-130),(92,-72),(-90,-66)]),WHI)],[(ell(-50,-150,38,30),INK),(ell(44,-96,34,24),INK),(ell(80,-176,26,22),INK)]);W.gr([(blob([(84,-190),(70,-226),(92,-230),(104,-200)]),'#F2D9A8'),(blob([(136,-196),(150,-232),(168,-222),(154,-190)]),'#F2D9A8')]);W.gr([(blob([(76,-176),(50,-196),(44,-176),(76,-156)]),WHI),(blob([(90,-196),(120,-206),(152,-196),(170,-150),(176,-116),(140,-92),(98,-110),(84,-150)]),WHI)],[(blob([(100,-130),(190,-140,0),(190,-60,0),(90,-60,0)]),'#FF9AB5'),(ell(96,-186,24,24),INK)]);[F(c,ell(x_,-122,5,6),INK) for x_ in(130,156)];[eye(c,W,x_,-164,15,17,px,.1,lid,0.,'#E8D8D0',r=6.) for x_ in(118,146)];W.ln([(118,-104+3*chew),(140,-100+4*chew),(162,-106+3*chew)],lw*.8,smooth=True);c.restore()
def piano(c,x,y,s=1.,a=0.,t=0,lw=7.):
    c.save();c.translate(x,y);c.rotate(a*57.3);c.scale(s,s);W=Wob(c,t+9,lw);[W.gr([(rrect(k*96-10,-40,20,40,3),'#7A3E2E')]) for k in(-1,1)];W.gr([(rrect(-130,-230,260,196,10),'#A85A3C')],[(rrect(40,-240,120,220,0),'#8A4630'),(rrect(-110,-214,220,70,6),'#8A4630')]);W.gr([(rrect(-142,-126,284,34,5),WHI)],[(rrect(-126+i*28,-130,12,24,2),INK) for i in range(10)]);W.gr([(rrect(-146,-96,292,18,5),'#A85A3C')]);W.gr([(rrect(-140,-244,280,18,6),'#C9703C')]);c.restore()
def schirm(c,x,y,s=1.,a=0.,t=0,cl='#4BB8D8',cd='#2F8FB4',lw=7.,o=1.):
    """an umbrella. in here they swim"""
    c.save();c.translate(x,y);c.rotate(a*57.3);c.scale(s,s);W=Wob(c,t,lw);pu=.5+.5*sin(t*.25+x);w=120*(.72+.28*pu)*o;W.ln([(0,-20),(0,120),(10,140),(26,132)],10,'#7A3E2E');W.gr([(blob([(-w,10,0),(-w*.86,-60),(0,-110),(w*.86,-60),(w,10,0),(w*.68,-8),(w*.34,10,0),(0,-10),(-w*.34,10,0),(-w*.68,-8)]),cl)],[(blob([(w*.2,-130,0),(w*.4,-40),(w*.36,30,0),(w*1.3,30,0),(w*1.3,-130,0)]),cd)]);W.gr([(one([(0,-106),(0,-128)],[5,3]),'#FFC93C')],lw=lw*.7);c.restore()
def riesig(c,x,y,a,s,kd,t,lw=9.,cl=SK,cd=SKD,sl=True):
    """the same hand, only bigger. comes down out of the sky. a: where the fingers point"""
    c.save();c.translate(x,y);c.rotate((a-pi/2)*57.3);c.scale(s,s);W=Wob(c,t,lw/s**.55,dev=.5);W.gr([(p,cl) for p in handp((0.,0.),pi/2,kd,1.,1)]+[(one([(0,-900),(0,-300),(0,4)],[26,19,13]),cl)],[(one([(-14,-900),(-10,-300),(-7,0)],[13,9,6]),cd)]);sl and W.gr([(one([(0,-900),(0,-170)],[32,32]),TEE)],[(one([(-18,-900),(-18,-170)],[14,14]),'#F2B83C')]);c.restore()
if __name__=='__main__':
    S=skia.Surface(2600,1500);c=S.getCanvas();F(c,rrect(0,0,2600,1500,0),'#FFD9CF');F(c,rrect(0,600,2600,900,0),'#B79CF0')
    timo(c,dict(at=(200,560),s=1.5),0);timo(c,dict(at=(520,560),s=1.5,yaw=-.3,m=M(20,.8,1.),brow=1.,hl=(-60,-190),hr=(60,-190),kl='offen',kr='offen',bl=-1,br=1,cheek=1.),3);timo(c,dict(at=(840,560),s=1.5,lid=.4,m=M(12,0,-.6),tong=0,hr=(40,-110),kr='griff',ar=-.6,br=1,brow=(.9,.0)),6)
    olga(c,dict(at=(1280,590)),0);olga(c,dict(at=(1700,590),face=-1,ang=.4,m=M(12,.8,0),hr=(110,-440),kr='zeig',ar=-pi/2,br=1),3);bag(c,2060,560,{},0,);bag(c,2360,560,dict(o=1.),3)
    [glove(c,160+i*200,900,dict(cl=i,ph=i*1.1,s=1.3,lol=i==1),i) for i in range(5)];cow(c,1300,960,1.3,1,0);piano(c,1720,960,1.2,0,0);schirm(c,2080,860,1.,.2,0);lolly(c,2300,900,1.6,0,0);lolly(c,2400,900,1.6,0,0,1)
    timo(c,dict(at=(200,1420),s=1.2,p=(0,10),kn=-1,fl=(48,-30,-.4),fr=(70,-26,-.4),m=M(16,0,.8)),2);bag(c,620,1420,dict(look=1.,sq=.9,s=1.4),1);riesig(c,1200,1300,pi/2,3.4,'zeig',0);riesig(c,1600,1300,pi/2,3.4,'griff',0);riesig(c,2050,1300,pi/2,3.4,'offen',0)
    cv2.imwrite('/tmp/bag.jpg',cv2.resize(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],(2080,1200),interpolation=cv2.INTER_AREA),[1,92])
