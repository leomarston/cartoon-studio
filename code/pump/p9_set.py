"""p9_set.py: the pump at the edge of nowhere. Painted wet, no lines; what can be touched has one. python3 p9_set.py -> /tmp/p9_set.jpg"""
from p9_cast import *
GR=860.
def brush(a,amt=.02,seed=1):
    r=np.random.RandomState(seed);h,w=a.shape[:2];n=cv2.GaussianBlur(r.randn(h//4+1,w//4+1).astype(np.float32),(0,0),9,sigmaY=3.)+.4*cv2.GaussianBlur(r.randn(h//4+1,w//4+1).astype(np.float32),(0,0),2.4);n/=n.std();n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);g=r.randn(h,w).astype(np.float32)*.35;k=np.clip((1+amt*(n*.7+g))*128,0,255).astype(np.uint8);return cv2.multiply(a,cv2.merge([k]*3),scale=1/128.)
def bitmap(f,x0,y0,w,h,s=1.,amt=.028,seed=1,al=False):
    S=skia.Surface(int(w*s),int(h*s));c=S.getCanvas();c.clear(0);c.scale(s,s);c.translate(-x0,-y0);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);b=brush(a[...,:3],amt,seed);return np.dstack([np.minimum(b,a[...,3:]),a[...,3]]) if al else b
R4=lambda c,x,y,w,h,cl,a=1.:F(c,rrect(x,y,w,h,0),cl,a)
def grad(c,x,y,w,h,L): c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0,y),(0,y+h)],colors=[col(k) for _,k in L],positions=[p for p,_ in L]),Dither=True))
def wash(c,x,y,rx,ry,cl,a,n=7,seed=1): R=random.Random(seed);[F(c,blob([polar((x+R.uniform(-.12,.12)*rx,y),k*2*pi/10,1.) if 0 else (x+rx*(.75+.4*R.random())*cos(k*2*pi/10),y+ry*(.75+.4*R.random())*sin(k*2*pi/10)) for k in range(10)]),cl,a/n*1.6) for _ in range(n)]
def sky(c,x0=-900,x1=2900,y0=-1500):
    grad(c,x0,y0,x1-x0,GR-y0,[(0,'#121B45'),(.45,'#1E2F6A'),(.70,'#44468E'),(.86,'#8E5596'),(.95,'#D8748C'),(1,'#F2A287')]);[wash(c,x,y,rx,ry,cl,.5,7,i) for i,(x,y,rx,ry,cl) in enumerate(((200,520,560,70,'#A85F9A'),(1500,430,700,60,'#7C5AA0'),(2300,600,500,60,'#D87F98'),(900,640,620,46,'#E88E92'),(-300,240,560,70,'#384A92'),(1900,120,620,70,'#2C3F86')))]
    R=random.Random(5);[F(c,ell(x,y,r,r),('#FFF6DC','#CFE4FF')[k>.6],.95 if y<300 else .6) for x,y,r,k in [(R.uniform(x0,x1),R.uniform(y0,560),R.uniform(1.4,3.8),R.random()) for _ in range(420)]];[ (ln(c,[(x-r,y),(x+r,y)],2.4,'#FFF6DC'),ln(c,[(x,y-r),(x,y+r)],2.4,'#FFF6DC')) for x,y,r in((-420,60,12),(420,-60,10),(1500,-240,13),(2300,180,10),(1240,120,8),(100,-420,12))]
def land(c,x0=-900,x1=2900):
    F(c,blob([(x0,GR-70,0),(-600,GR-90),(-520,GR-250,0),(-300,GR-262,0),(-240,GR-160),(-100,GR-60),(200,GR-46),(520,GR-60),(600,GR-60),(x1,GR-60,0),(x1,GR+20,0),(x0,GR+20,0)]),'#6A4A86');F(c,blob([(1700,GR-30,0),(1780,GR-150),(1830,GR-330,0),(2140,GR-344,0),(2190,GR-190),(2320,GR-60),(2600,GR-40),(x1,GR-30,0),(x1,GR+20,0),(1700,GR+20,0)]),'#7A4C86');F(c,blob([(1830,GR-330,0),(2140,GR-344,0),(2150,GR-310),(1990,GR-300),(1836,GR-300)]),'#B0688E')
    grad(c,x0,GR-34,x1-x0,1000,[(0,'#A8667E'),(.12,'#8A5578'),(.5,'#5A4070'),(1,'#3A2C58')]);[wash(c,x,y,rx,ry,cl,.4,6,20+i) for i,(x,y,rx,ry,cl) in enumerate(((-300,GR+90,500,40,'#6A4676'),(1900,GR+60,600,34,'#B8748A'),(500,GR+260,800,60,'#48366A'),(2300,GR+210,600,50,'#6A4676')))]
    F(c,poly([(x0,GR+120),(x1,GR+120),(x1,GR+330),(x0,GR+330)]),'#3E3A62');[F(c,poly([(x,GR+214),(x+130,GR+214),(x+110,GR+230),(x-20,GR+230)]),'#E8C88A',.9) for x in range(-900,2900,290)]
    for x,s in((-560,.8),(2360,1.),(2620,.7),(-760,.6)): F(c,tube([(x,GR+20),(x,GR-150*s)],[20*s,20*s]),'#3A5A5E');F(c,tube([(x,GR-50*s),(x-58*s,GR-60*s),(x-62*s,GR-120*s)],[15*s]*3),'#3A5A5E');F(c,tube([(x,GR-80*s),(x+56*s,GR-90*s),(x+58*s,GR-160*s)],[14*s]*3),'#3A5A5E');F(c,tube([(x-7*s,GR),(x-7*s,GR-150*s)],[4*s,4*s]),'#5E8A7E')
# where things are: the shop left, pumps in the middle, the sign right
SX,SY=1500.,250.;SR_=92.     # the lamp on top of the sign: its middle
def shop(c):
    G=G_(c,4.);R4(c,-420,GR-400,760,410,'#7FB8A8');F(c,poly([(120,GR-400),(340,GR-400),(340,GR+10),(200,GR+10)]),'#5E9690',.7);R4(c,-420,GR-60,760,70,'#D8705E');eg(c,rrect(-420,GR-400,760,410,0),4.);ln(c,[(-420,GR-60),(340,GR-60)],3.4)
    G.group([(rrect(-460,GR-440,840,56,6),'#F2E3C2')],[(rrect(-460,GR-406,840,30,0),'#D0B48E')]);G.group([(rrect(-460,GR-452,840,20,6),'#D8705E')])
    W_=rrect(-360,GR-310,360,190,4);F(c,W_,'#FFD98A');inside(c,W_,lambda:(R4(c,-360,GR-180,360,8,'#A86A4A'),[(F(c,rrect(-340+i*34,GR-224+(i%3)*4,22,44-(i%3)*4,3),('#D8503F','#4A7FA8','#F2C24A','#7AA860')[i%4])) for i in range(10)],F(c,poly([(-360,GR-310),(-220,GR-310),(-300,GR-120),(-360,GR-120)]),'#FFFFFF',.25)));eg(c,W_,4.);ln(c,[(-180,GR-310),(-180,GR-120)],4.)
    D_=rrect(90,GR-320,150,322,3);F(c,D_,'#E8A93C');eg(c,D_,4.);w=rrect(110,GR-300,110,130,3);F(c,w,'#FFE6A8');eg(c,w,3.4);F(c,ell(222,GR-150,7,7),'#F6F0DC');eg(c,ell(222,GR-150,7,7),3.)
def canopy(c):
    G=G_(c,4.);[G.group([(rrect(x,GR-470,30,484,0),'#EDE3D2')],[(rrect(x+17,GR-470,20,484,0),'#BFAEA6')]) for x in(520,1130)];G.group([(rrect(430,GR-560,820,96,10),'#F2E3C2')],[(rrect(430,GR-500,820,40,0),'#CDB28E')]);G.group([(rrect(430,GR-534,820,26,0),'#D8705E')],lw=2.6);G.group([(rrect(560,GR-8,560,26,8),'#CFC3BC')],[(rrect(560,GR+8,560,20,0),'#A2939A')])
    for x in(690,960):
        G.group([(rrect(x-44,GR-236,88,232,12),'#D8503F')],[(rrect(x+16,GR-236,40,232,0),'#A83A3C')]);G.group([(rrect(x-30,GR-216,60,50,5),'#F6F0DC')],lw=3.);ln(c,[(x-20,GR-198),(x+20,GR-198)],3.4,'#6A5A6A');ln(c,[(x-20,GR-184),(x+8,GR-184)],3.4,'#6A5A6A');G.group([(ell(x,GR-262,30,30),'#F2E3C2')],[(ell(x+10,GR-254,24,26),'#CDB28E')]);badge(c,x,GR-262);crv(c,[(x+44,GR-150),(x+84,GR-120),(x+80,GR-40),(x+50,GR-60),(x+48,GR-110)],7);crv(c,[(x+44,GR-150),(x+84,GR-120),(x+80,GR-40),(x+50,GR-60),(x+48,GR-110)],2.6,'#5A5068')
def signpost(c,lamp=None,t=0):
    """lamp: None nothing in it, else (kind, on)"""
    G=G_(c,4.);G.group([(rrect(SX-17,SY+100,34,GR-SY-86,0),'#EDE3D2')],[(rrect(SX+3,SY+100,20,GR-SY-86,0),'#BFAEA6')]);G.group([(rrect(SX-60,GR-10,120,26,6),'#CFC3BC')])
    p=blob([(SX-150,SY+150,0),(SX+150,SY+150,0),(SX+176,SY+232),(SX+150,SY+318,0),(SX-150,SY+318,0),(SX-176,SY+232)]);G.group([(p,'#D8705E')],[(blob([(SX+60,SY+140,0),(SX+90,SY+330,0),(SX+200,SY+330,0),(SX+200,SY+140,0)]),'#A84E54')]);q=blob([(SX,SY+166,0),(SX+38,SY+244),(SX,SY+300),(SX-38,SY+244)]);F(c,q,'#F6F0DC');eg(c,q,4.);crv(c,[(SX-18,SY+256),(SX-10,SY+276),(SX+4,SY+282)],5,'#E8A93C');G.group([(rrect(SX-34,SY+92,68,40,6),'#A9A3B0')],[(rrect(SX-40,SY+100+i*12,80,4,0),'#77718A') for i in range(3)])
def globe(c,on=1.,a=0.,r=SR_):
    """the milk glass lamp that belongs there"""
    moonb_ph=None;G=G_(c,4.);on>.05 and [F(c,ell(SX,SY,r*k,r*k),'#FFF3C0',.13*on) for k in(1.35,1.8,2.4)];M_=ell(SX,SY,r,r);F(c,M_,mixc('#8E90AC','#FFF6D4',on));inside(c,M_,lambda:F(c,ell(SX+22,SY+24,r,r),mixc('#7C7E9E','#F6E2A6',on)));inside(c,M_,lambda:F(c,ell(SX-8,SY-10,r*.86,r*.86),mixc('#8E90AC','#FFF6D4',on)));crv(c,[(SX-r*.62,SY-r*.2),(SX-r*.46,SY-r*.52),(SX-r*.2,SY-r*.68)],8,'#FFFFFF',.8);eg(c,M_,4.)
def night(a,k=1.,f=(.86,.62,.60)): return cv2.merge([cv2.multiply(a[...,i],1-(1-f[i])*k) for i in range(3)])
def chair(c,x,y,f=1,cl='#4A7FA8'):
    c.save();c.translate(x,y);c.scale(f,1);G=G_(c,3.6);[ln(c,P,9) or ln(c,P,3.6,'#D9D3DE') for P in([(-46,0),(40,-92)],[(46,0),(-52,-96)],[(-52,-96),(-84,-196)])];G.group([(blob([(-88,-196,0),(-76,-200,0),(-46,-100),(44,-98,0),(42,-88,0),(-50,-84),(-62,-100)]),cl)],[(tube([(-70,-150),(-58,-154)],[4,4]),'#F6F0DC')]);c.restore()
if __name__=='__main__':
    B=bitmap(lambda c:(sky(c),land(c)),-900,-1500,3800,2900,.75)
    def shot(f,k,cx,cy,kk=1.):
        M=np.float32([[k/.75,0,960-(cx+900)*k],[0,k/.75,540-(cy+1500)*k]]);o=cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR);S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);ia=255-a[...,3];return cv2.add(cv2.multiply(o,cv2.merge([ia]*3),scale=1/255.),a[...,:3])
    def all_(c): shop(c);canopy(c);signpost(c);globe(c)
    def cast_(c): all_(c);chair(c,1210,GR+60);chair(c,1420,GR+60,1,'#D8705E');kid(c,'lank',dict(at=(1700,GR+60)));kid(c,'tub',dict(at=(1880,GR+60)));boss(c,1050,GR+70)
    O=[shot(all_,.62,900,500),shot(cast_,1.,1500,640),shot(cast_,1.6,1640,680),shot(lambda c:moonb(c,960,-1100,120),.9,960,-1000)]
    cv2.imwrite('/tmp/p9_set.jpg',np.vstack([np.hstack([cv2.resize(q,(1200,675),interpolation=cv2.INTER_AREA) for q in O[i:i+2]]) for i in(0,2)]),[1,90])
