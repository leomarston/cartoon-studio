"""chase.py: the second test, the opposite of the first. Fourteen seconds, three cuts, nobody stands still. python3 chase.py A:0,20,40 B:10 ... -> stills, or 'all' -> mp4"""
from share import *
from mote import *
import halls,subprocess
if not os.path.exists(T+'strip.png'): cv2.imwrite(T+'strip.png',halls.strip());cv2.imwrite(T+'end.png',halls.end())
ST=cv2.imread(T+'strip.png');EN2=cv2.imread(T+'end.png');GYC=912;KQ=1.38
SW=ST.shape[1];ST2=np.hstack([ST,ST[:,:1920]]);STB=ST2.copy();STB[:690]=cv2.blur(ST2[:690],(27,1));STB[690:]=cv2.blur(ST2[690:],(61,1))
kf=lambda f,*P:float(np.interp(f,[p[0] for p in P],[p[1] for p in P]))
def kv(f,P):
    """keys (frame, value) with a soft arrival"""
    for (a,x),(b,y) in zip(P,P[1:]):
        if a<=f<b: u=(f-a)/(b-a);return x+(y-x)*(1-(1-u)**2)
    return P[0][1] if f<P[0][0] else P[-1][1]
WARMM=np.array([[.92,0,0,6],[0,1.36,0,24],[0,0,1.58,48]],np.float32)
def ov(o,a,col): return cv2.add(cv2.multiply(o,cv2.bitwise_not(cv2.merge([a]*3)),scale=1/255.),col)
def soft_mask(P,s): S=skia.Surface(W//4,H//4);c=S.getCanvas();c.clear(0);c.scale(.25,.25);[c.drawPath(topath(np.array(p,float)),skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)) for p in P];return cv2.resize(cv2.GaussianBlur(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,3].copy(),(0,0),s/4.),(W,H),interpolation=cv2.INTER_LINEAR)
def glow(out,L,k=1.):
    g=np.zeros((H//4,W//4,3),np.uint8);[cv2.circle(g,(int(x/4),int(y/4)),int(r/4),(80,170,220),-1) for x,y,r in L if -400<x<2300 and -300<y<1400];return cv2.add(out,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(g,(0,0),18),(W,H),interpolation=cv2.INTER_LINEAR),alpha=k))
def shaken(o,x,y): return cv2.warpAffine(o,np.float32([[1,0,x],[0,1,y]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def cook(c,x,y,r,rt,w=4.):
    I=Ink(c,w,None,3);n=16;O=cr([(x+(r+(2.6 if i%2 else -2.6))*cos(i*pi/n)*.95,y+(r+(2.6 if i%2 else -2.6))*sin(i*pi/n)) for i in range(2*n)],True,3);p=topath(O)
    for a_,d_,q_ in((-.62,.92,.44),(0.,.74,.50),(.62,.92,.44),(0.,1.25,.62)): b=skia.Path();b.addCircle(x+cos(rt+a_)*r*d_,y+sin(rt+a_)*r*d_,r*q_);p=skia.Op(p,b,skia.kDifference_PathOp)
    ln=skia.Paint(AntiAlias=True,Color=C(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join);sd=shift(p,r*.22,-2);c.drawPath(sd,fillp('#B06A2E'));c.drawPath(sd,ln);c.drawPath(p,fillp('#E9A94F'));c.save();c.clipPath(p,doAntiAlias=True);q=skia.Op(p,shift(p,-r*.16,-r*.18),skia.kDifference_PathOp);c.drawPath(q,fillp('#CC8438'))
    for k in range(6): a_=k*pi/3+rt+.52;cos(a_-rt)<.35 and I.flat(np.array(ell(x+r*.52*cos(a_),y+r*.55*sin(a_),r*.11,r*.12,12)),'#9A5722')
    c.restore();c.drawPath(p,ln)
# ------------------------------------------------------------------ how he runs
FT=[(0,138,8,-.60),(.14,60,0,0.),(.32,-74,6,.70),(.45,-168,62,1.60),(.60,-120,122,2.0),(.76,40,118,.55),(.89,150,66,-.45),(1.,138,8,-.60)]
def fo(u): u%=1.;return [float(np.interp(u,[k[0] for k in FT],[k[j] for k in FT])) for j in(1,2,3)]
def run(u,yaw,arms='pump',**k):
    a=fo(u);b=fo(u+.5);w=2*pi*u;b2=cos(2*w-.5);p=dict(yaw=yaw,hip=(0,108+20*b2,-10),lf=.62,bf=.24,st=1.16-.09*b2,hp=.62,hr=.05*sin(w),tw=.16*sin(w),look=(.35,0),mouth=('scream',.42+.10*b2,.74),br=((.6,-.4),(.6,-.4)),pup=.75,eye=1.08,earL=E_(.12,1.05+.18*b2,.45,.1),earR=E_(.16,.92-.18*b2,.55,.12),footL=((17,a[1],a[0]),.05,a[2]),footR=((-17,b[1],b[0]),-.05,b[2]),shadow=0)
    if arms=='pump': s=sin(w);p.update(handL=((70,104-2*s,60-126*s),'fist',(-.1,.55-.75*s,.8-.6*abs(s)),0),handR=((-70,104+2*s,60+126*s),'fist',(.1,.55+.75*s,.8-.6*abs(s)),0),elL=(.6,-1,-.5),elR=(-.6,-1,-.5))
    if arms=='up': s=sin(w*2);p.update(handL=((104+14*s,226-10*s,20),'open',(.5+.3*s,.8,.1),0),handR=((-104+14*s,226+10*s,20),'open',(-.5+.3*s,.8,.1),0),elL=(1,-.3,0),elR=(-1,-.3,0))
    p.update(k);return full(p)
FF=[(0,150,20,-.75),(.14,70,0,0.),(.32,-60,10,.7),(.45,-150,70,1.6),(.60,-90,110,1.7),(.74,70,120,-.2),(.88,170,96,-1.0),(1.,150,20,-.75)]
def runf(u,yaw,arms='pump',**k):
    ff=lambda v:[float(np.interp(v%1.,[q[0] for q in FF],[q[j] for q in FF])) for j in(1,2,3)]
    a=ff(u);b=ff(u+.5);w=2*pi*u;s=sin(w);co=cos(w+.5);b2=cos(2*w-.5);p=run(u,yaw,arms if arms=='up' else 'none')
    p.update(hip=(26*co,112+24*b2,-10),st=1.18-.13*b2,tw=.38*s,hr=.16*co,lb=0.,footL=((40+8*co,a[1],a[0]),.12,a[2]),footR=((-40+8*co,b[1],b[0]),-.12,b[2]),earL=E_(.30-.20*co,.35+.35*b2,.35,.15),earR=E_(.30+.20*co,.35+.35*b2,.35,.15))
    if arms=='pump': p.update(handL=((102-26*max(0,-s),112-52*s,40-130*s),'fist',(-.25,.5,.7),0),handR=((-102+26*max(0,s),112+52*s,40+130*s),'fist',(.25,.5,.7),0),elL=(1,-.7,-.4),elR=(-1,-.7,-.4))
    p.pop('lb');p.update(k);return p
EM=lambda sp=0.,bk=.1,bb=.2,bo=.15,l=1.:dict(sp=sp,bk=bk,bb=bb,bo=bo,l=l)
def rider(p,back=False,u=0.,**k):
    """where the small one sits: on the cap, a drawing late"""
    q,G=solve(p);t=G['hc']+G['H']@V(0,92,-4);yw=q['yaw'];m=dict(pos=tuple(t-V(0,16,0)),yaw=yw,hip=(0,46,0),lf=.10 if not back else -.10,hole=(1.25,1.25),sq=1.+.06*sin(4*pi*u),handL=((20,46,52),'u'),handR=((-20,46,52),'u'),footL=((22,2,22),.3,-.5),footR=((-22,2,22),-.3,-.5),ear=EM(.05,.9 if not back else -.95,.5 if not back else -.6,.1),shadow=0);m.update(k);return m
def seat(c,vw,p,m,w=4.4,bis=True,rot_=-1.57):
    draw(c,vw,p,w)
    if m is None: return
    m=dict(m);bw=m.pop('bw',None);bh=m.pop('bh','both');q={**M0,**m};B=RY(q['yaw'])
    if bw is None: h=B@V(0,48,54)
    else:
        h=np.asarray(bw,float);sd=B@V(1,0,0)
        for sg,n in((1,'handL'),(-1,'handR')):
            if bh in('both',n[-1]): m[n]=(tuple(B.T@(h+sd*sg*(26 if bh=='both' else 8)-V(0,14,0))),'u')
    x,y,z=vw(h+np.asarray(q['pos'],float));front=z>vw(np.asarray(q['pos'],float)+V(0,46,0))[2]-6
    if bis and not front: cook(c,x,y,34*vw.s,rot_)
    drawm(c,vw,m,w*.92)
    if bis and front: cook(c,x,y+4,34*vw.s,rot_)
# ------------------------------------------------------------------ the small one has an opinion
def moteA(f):
    dr=(f//2)%2;tap=((34,18 if dr else 58,30),'u')
    if f<10: return dict(yaw=.62,bw=(40,44,34),hole=(1.,1.),ear=EM(.05,.8,.4,.1))
    if f<14: return dict(yaw=-.75,sq=1.14,hole=(1.45,1.45),bw=(58,46,12),ear=EM(0,0,0,0,1.12))
    if f<44: return dict(yaw=-.80,sq=.96 if dr else 1.06,lf=.06,hole=(1.3,1.3),bw=(60,48,10),bh='L',handR=((-36,10 if dr else 52,34),'u'),ear=EM(-.2,-.4,-.4,.1,1.05))   # faster, faster
    if f<48: return dict(yaw=-.70,sq=.74 if f<46 else 1.22,hole=(1.5,1.5),bw=(20,104 if f<46 else 128,0),ear=EM(-.5,-.9,-.4,.2))
    if f<52: return dict(yaw=-.70,sq=1.06,hole=(1.2,1.2),bw=(30,110,0),ear=EM(-.3,-.6,-.4,.2))
    if f<62: return dict(yaw=-.85,lf=.16,sq=.98,hole=(.45,.45),bw=(62,44,6),bh='L',handR=((-50,100 if dr else 70,22),'u'),ear=EM(.1,.9,.4,.1))                                    # not yours
    if f<66: return dict(yaw=-.70,sq=.70 if f<64 else 1.26,hole=(1.5,1.5),bw=(24,100 if f<64 else 132,0),ear=EM(-.5,-.9,-.4,.2))
    return dict(yaw=-.65,sq=1.05,hole=(1.25,1.25),bw=(44,60,30),ear=EM(-.4,-.9,-.4,.2))
def moteB(f,b):
    dr=(f//2)%2
    if f<14: return dict(yaw=.10,bw=(56,46,22),bh='L',handR=((-44,26,24),'u'),hole=(1.,1.),ear=EM(.1*b,.2,.2,.1))
    if f<24: return dict(yaw=2.35,bw=(50,48,-6),hole=(1.3,1.3),ear=EM(.1*b,.1,.1,.1))
    if f<30: return dict(yaw=.25,sq=.72 if f<26 else 1.24,hole=(1.5,1.5),bw=(0,104 if f<26 else 132,6),ear=EM(0,0,0,0,1.15))
    if f<40: return dict(yaw=.10,sq=.95 if dr else 1.06,hole=(1.25,1.25),bw=(56,46,22),bh='L',handR=((-30,4 if dr else 52,46),'u'),ear=EM(.1*b,-.2,-.2,.1))                         # faster
    if f<58: return dict(yaw=-.10,sq=1.16 if f<44 else 1.06,hole=(1.5,1.5),bw=(56,46,22),bh='L',handR=((-58+14*dr,112,20),'u'),ear=EM(.05,-.05,-.05,0,1.15))                        # there! there!
    return dict(yaw=0,sq=.8,hole=(.4,.4),bw=(0,44,52),ear=EM(.3,-.4,-.3,.1))
def moteC(d2):
    if d2<14: dr=(d2//2)%2;return dict(yaw=.80,lf=.16,hole=(1.35,1.35),bw=(-54,44,24),bh='R',handL=((40,66+8*dr,62),'u'),ear=EM(.1,.9,.4,.1))
    if d2<17: return dict(yaw=.80,sq=.72,hole=(.4,.4),bw=(20,46,48),ear=EM(.1,1.1,.4,.1))
    return dict(yaw=.55,sq=1.16 if d2<22 else 1.06,smile=1.,bw=(4,122,10),ear=EM(.1,.8,.3,.1))
def dashes(c,L,w=9,col='#FFF3D6',a=.85): [Ink(c,w,None,2).stroke(np.array([(x0,y0),((x0+x1)/2,(y0+y1)/2),(x1,y1)],float),w,False,(.35,.5),col,a) for x0,y0,x1,y1 in L]
def dust(c,x,y,u,s=1.,sd=0):
    I=Ink(c,4.,None,5+sd);r=34*s*(.55+.9*u)*(1-.8*max(0,u-.5)/.5)
    R=random.Random(sd*7+3);nb=R.choice((4,5,5,6));fl=R.uniform(.42,.66);sp=R.uniform(-1.6,1.6)*u
    if r>4: O=smooth(blob([(x+r*R.uniform(.62,.95)*cos(t+sd*1.7+sp),y-30*u*s+r*fl*sin(t+sd*1.7+sp),r*R.uniform(.40,.78)) for t in np.linspace(0,2*pi,nb,endpoint=False)]+[(x,y-30*u*s,r*.5)],6),1.2);I.flat(O,'#CFC3E2');c.save();c.clipPath(topath(O),doAntiAlias=True);I.shade(O,'#A99CC9',(-r*.2,-r*.25));c.restore();I.go(O,3.4)
# ================================================================== A: past us
AN=84
def crocA(f):
    x=kv(f,[(18,-820),(30,110),(38,190),(44,400),(52,270),(58,300),(62,520),(70,380),(75,560),(84,1800)]);J=kf(f,(18,.35),(30,.55),(38,1.05),(43,1.12),(44,.0),(48,.0),(56,.9),(61,1.15),(62,.0),(66,.05),(72,.7),(84,1.15));ex=kf(f,(36,0),(42,-40),(44,74),(50,0),(58,-44),(62,88),(68,0));b=sin(f*.95)
    return dict(pos=(0,0,0),yaw=1.12,head=(0,148+9*b+(26 if J>.8 else 0),122+ex),hp=(.30 if J>.8 else .02)-.05*b,hr=.05*b,jaw=J,sq=.90 if f in(44,45,62,63) else 1.,lu=(.20,.20),la=(.9,.9),pup=.7,look=(.1,-.1),bag=1.10+.10*b,bsw=(0.,-.9),shadow=0),x
def fluA(f):
    d=f//2;u=d/6.;x=kv(f,[(0,-330),(14,930),(40,900),(46,1070),(60,980),(66,1240),(70,1290),(80,2450)]);hop=kf(f,(42,0),(45,74),(48,60),(53,0),(60,0),(63,128),(67,100),(72,0))
    k={}
    if 44<=f<56: k=dict(hwt=.85,hw=(-.35,.10,.10),mouth=('scream',1.,1.),pup=.42,eye=1.2,look=(-.5,.1))
    elif 62<=f<72: k=dict(hwt=.5,hw=(.1,.2,.0),mouth=('scream',1.1,1.),pup=.4,eye=1.22,footL=((20,74,60),.1,-.3),footR=((-20,96,20),-.1,.4),st=1.26,lf=.30)
    p=run(u,1.18,'up' if 44<=f<74 else 'pump',**k);h=list(p['hip']);p['pos']=(0,hop,0);return p,x,hop
def A(f):
    d2=f//2*2;o=int((400+64*f)%SW);bg=STB[:,o:o+1920];cp,cx=crocA(d2);p,fx,hop=fluA(d2);VF=View(fx,GYC,1.18,.10);VK=View(cx,GYC+6,1.18*KQ,.10);H_=RY(cp['yaw'])@V(*cp['head']);lx,ly=VK(H_+V(20,100,30))[:2];on=1.
    out=cv2.transform(bg,mat(.60,.56,.56));bm=soft_mask([[(lx-20,ly-30),(2300,ly-520),(2300,1500),(lx+60,ly+420),(lx-20,ly+60)]],34);lit=cv2.merge([bm]*3)
    fgc,fga=layer(lambda c:(None if f<4 else None,seat(c,VF,p,rider(p,u=d2/12.,**moteA(d2)))));crc,cra=layer(lambda c:drawc(c,VK,cp,4.6))
    sa=cv2.GaussianBlur(layer(lambda c:(c.drawOval(skia.Rect.MakeXYWH(fx-120,GYC-16,250,34),fillp('#000000')),c.drawOval(skia.Rect.MakeXYWH(cx-150,GYC-10,560,44),fillp('#000000'))))[1],(0,0),3.)
    cs=cv2.max(cv2.GaussianBlur(cv2.remap(fga,CMX,CMY,cv2.INTER_LINEAR),(0,0),2.6),sa);L_=cv2.transform(bg,WARMM);out=mixm(out,mixm(L_,cv2.transform(L_,mat(.50,.40,.36)),cv2.merge([cs]*3)),lit);out=cv2.multiply(out,cv2.merge([cv2.bitwise_not(cv2.convertScaleAbs(sa,alpha=.30))]*3),scale=1/255.)
    out=ov(out,cra,cv2.transform(crc,mat(.86,.86,.86)));out=ov(out,fga,mixm(cv2.transform(fgc,mat(.86,.74,.74)),cv2.transform(fgc,mat(.97,1.0,1.06)),lit))
    def fx_(c):
        for i in range(4): u=((d2//2+i*2)%8)/8.;dust(c,fx-70-(f%2)*20-330*u-i*8,GYC-4,u,.75,i) if hop<20 else None;dust(c,cx-120-380*u,GYC,u,1.05,i+3)
        if f in(44,45,46,47,62,63,64,65):
            n=VK(H_+RY(cp['yaw'])@V(0,-10,110))[:2];dashes(c,[(n[0]+60+20*(f%2),n[1]-150,n[0]+120,n[1]-60),(n[0]+80,n[1]+10,n[0]+170,n[1]+16),(n[0]+60,n[1]+160,n[0]+116,n[1]+80)],14-3*(f%4))
        R=random.Random(d2);dashes(c,[(x,y,x-R.uniform(160,420),y) for x,y in((R.uniform(0,2100),R.uniform(90,1040)) for _ in range(7))],5,a=.35)
    ec,ea=layer(fx_);out=ov(out,ea,ec);q=[VK(H_+RY(cp['yaw'])@V(s*46,98,16))[:2] for s in(-1,1)];out=glow(out,[(a[0],a[1],52) for a in q],.8)
    # something dark, very near, goes by: that's how one knows how fast it is
    s=(f*190+700)%7600-500
    if -400<s<2300: m=soft_mask([[(s,-60),(s+130,-60),(s+110,1140),(s+20,1140)]],40);out=mixm(out,np.full_like(out,(30,20,16)),cv2.merge([m]*3))
    if f in(44,45,62,63): out=shaken(out,0,(9,-6)[f%2])
    return out
# ================================================================== B: towards us
BN=74
TX=halls.Paint(1920,5);TXm=((1+(TX.f(13,420,60,4)-.5)*.34)*(1-.45*np.clip(((TX.X-960)/1200)**2+((TX.Y-520)/800)**2-.2,0,1))*128).astype(np.uint8);TXm=cv2.merge([TXm]*3)
FL,HC,VPX,VPY,HWI=900.,330.,960.,420.,470.
pq=lambda x,y,z:(VPX+x*FL/z,VPY+(HC-y)*FL/z)
def corr(f,v=64.):
    """the same hall, seen from in front of everybody who runs through it"""
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(C('#12202A'));Z0,Z1=170.,7000.;q=lambda P,col:c.drawPath(topath(np.array(P,float)),fillp(col));CE=760
    q([pq(-HWI,0,Z0),pq(HWI,0,Z0),pq(HWI,0,Z1),pq(-HWI,0,Z1)],'#4A3D53');q([pq(-HWI,CE,Z0),pq(HWI,CE,Z0),pq(HWI,CE,Z1),pq(-HWI,CE,Z1)],'#1B303B')
    for s in(-1,1): q([pq(s*HWI,0,Z0),pq(s*HWI,CE,Z0),pq(s*HWI,CE,Z1),pq(s*HWI,0,Z1)],('#2B4B57','#31545F')[s>0])
    o=f*v
    for n in range(24,-3,-1):
        z=n*260.+o%260.;a,b=max(Z0,z),max(Z0,z+110)
        if b>a+1:
            for s in(-1,1): q([pq(s*HWI,0,a),pq(s*HWI,CE,a),pq(s*HWI,CE,b),pq(s*HWI,0,b)],('#264551','#2B4C58')[s>0])
        z=n*230.+o%230.
        if z>Z0: q([pq(-HWI,0,z),pq(HWI,0,z),pq(HWI,0,z+7),pq(-HWI,0,z+7)],'#2C2438')
    for s in(-1,1): q([pq(s*HWI,0,Z0),pq(s*HWI,58,Z0),pq(s*HWI,58,Z1),pq(s*HWI,0,Z1)],'#4F7274')
    RW=215;q([pq(-RW,1,Z0),pq(RW,1,Z0),pq(RW,1,Z1),pq(-RW,1,Z1)],'#80363F');[q([pq(s*(RW-18),1,Z0),pq(s*(RW-34),1,Z0),pq(s*(RW-34),1,Z1),pq(s*(RW-18),1,Z1)],'#B98A4A') for s in(-1,1)]
    for n in range(24,-3,-1):
        z=n*300.+o%300.
        if z>Z0+130: q([pq(-104,2,z),pq(0,2,z-110),pq(104,2,z),pq(0,2,z+110)],'#B5524A');q([pq(-50,2,z),pq(0,2,z-54),pq(50,2,z),pq(0,2,z+54)],'#C79A52')
    for n in range(9,-2,-1):
        for s,d0 in((-1,0.),(1,480.)):
            z=n*960.+(o+d0)%960.;a,b=max(Z0,z),max(Z0,z+300)
            if b>a+1: q([pq(s*HWI,0,max(Z0,a-26)),pq(s*HWI,560,max(Z0,a-26)),pq(s*HWI,560,b+26),pq(s*HWI,0,b+26)],'#3E5A60');q([pq(s*HWI,0,a),pq(s*HWI,534,a),pq(s*HWI,534,b),pq(s*HWI,0,b)],'#5B3F3E');[q([pq(s*HWI,y,max(Z0,z+x)),pq(s*HWI,y+190,max(Z0,z+x)),pq(s*HWI,y+190,max(Z0,z+x+100)),pq(s*HWI,y,max(Z0,z+x+100))],'#46302F') for x in(36,164) for y in(50,290)]
    a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy();far=soft_mask([[(700,250),(1220,250),(1220,640),(700,640)]],150);a=mixm(a,np.full_like(a,(40,28,18)),cv2.merge([far]*3));return cv2.multiply(cv2.GaussianBlur(a,(0,0),1.3),TXm,scale=1/128.)
def B(f):
    d=f//2;d2=d*2;u=d/6.;bg=corr(f,64. if f<56 else max(0,64-7*(f-56)));bg=cv2.transform(bg,mat(.80,.84,.92))
    s=kf(d2,(0,2.15),(20,2.95),(24,3.25),(34,2.6),(54,2.95),(74,2.85));J=kf(d2,(0,.70),(10,.95),(20,1.05),(22,1.05),(24,0.),(28,0.),(36,.8),(50,.95),(54,.95),(58,.40),(62,.18));hd=kf(d2,(0,150),(20,176),(24,112),(30,140),(74,156));b=sin(d2*.8);oh=d2>=54
    cp=dict(yaw=.02*b,head=(6*b,hd+5*b,140 if not oh else 100),hp=(.16 if J>.5 else -.02)+(.18 if oh else 0),hr=.04*b if not oh else 0.,jaw=J,sq=.88 if 24<=d2<27 else 1.12 if oh else 1.,lu=(.16,.16) if not oh else (0,0),la=(.9,.9) if not oh else (-.4,-.4),pup=.75 if not oh else .30,look=(0,-.25) if not oh else (0,-.05),stalk=(0,0) if not oh else (.55,.55),ls=(1,1) if not oh else (1.12,1.12),bag=1.1,shadow=0)
    VK=View(960+10*b,940+ (0 if not oh else 0),s*.86,.05);crc,cra=layer(lambda c:drawc(c,VK,cp,4.4));H_=V(*cp['head'])
    jump=kv(d2,[(56,0),(58,-40),(60,240),(64,900),(68,1500)]);sF=kf(d2,(0,1.32),(20,1.40),(24,1.70),(32,1.46),(48,1.5),(56,1.5),(60,1.8),(66,2.3));k={}
    if 22<=d2<34: k=dict(mouth=('scream',1.05,1.05),pup=.36,eye=1.24,st=.94 if d2<26 else 1.22,hip=(0,70 if d2<26 else 118,10),earL=E_(.3,-.6 if d2<26 else .2,-.7 if d2<26 else .2,.2),earR=E_(.3,-.7 if d2<26 else .3,-.7 if d2<26 else .2,.2))
    elif 46<=d2<56: k=dict(mouth=('o',1.2,1.1),pup=.32,eye=1.26,look=(0,.05),st=1.26,br=((1.,-.2),(1.,-.2)),earL=E_(.12,-.1,-.1,0,1.1),earR=E_(.12,-.1,-.1,0,1.1))
    elif d2>=56: k=dict(mouth=('scream',1.1,1.),pup=.36,eye=1.2,st=.78 if d2<59 else 1.42,hip=(0,64,0) if d2<59 else (0,110,0),lf=.1,footL=((34,20,-30),.3,1.),footR=((-34,30,-40),-.3,1.1),handL=((92,280,30),'open',(.3,.9,.1),0),handR=((-92,280,30),'open',(-.3,.9,.1),0))
    fxv=960+46*sin(2*pi*u*.5);p=runf(u,.10*sin(2*pi*u),'up' if d2>=22 else 'pump',**k);p['look']=k.get('look',(0,.0));p['lf']=k.get('lf',.30);p['hp']=.28;VF=View(fxv,960-jump,sF,.16,persp=.0011)
    fgc,fga=layer(lambda c:seat(c,VF,p,rider(p,u=u,**moteB(d2,b)),4.6)) if jump<1450 else (None,None)
    sa=cv2.GaussianBlur(layer(lambda c:(c.drawOval(skia.Rect.MakeXYWH(560,900,800,110),fillp('#000000')),c.drawOval(skia.Rect.MakeXYWH(fxv-170,935,340,56),fillp('#000000')) if jump<300 else None))[1],(0,0),6.);out=cv2.multiply(bg,cv2.merge([cv2.bitwise_not(cv2.convertScaleAbs(sa,alpha=.55))]*3),scale=1/255.)
    lp=[VK(H_+rot((1,0,0),-cp['hp'])@V(sg*46,98+26*cp['stalk'][0],18))[:2] for sg in(-1,1)];bm=soft_mask([[(x-30,y),(x+30,y),(x+(x-960)*2.2+420,1400),(x+(x-960)*2.2-420,1400)] for x,y in lp],60);out=cv2.add(out,cv2.multiply(np.full_like(out,(16,46,66)),cv2.merge([bm]*3),scale=1/255.))
    out=ov(out,cra,cv2.transform(crc,mat(.90,.90,.92)))
    if fga is not None: out=ov(out,fga,cv2.transform(fgc,mat(.98,.98,1.03)))
    def fx_(c):
        for i in range(5): z=((d+i*2)%9)/9.;[dust(c,960+sg*(150+430*z),930-40*(1-z)+90*z,z,1.4,i) for sg in(-1,1)]
        if 24<=f<28: dashes(c,[(960+cos(a)*430,560+sin(a)*300,960+cos(a)*700,560+sin(a)*470) for a in np.linspace(.2,2*pi+.2,13)[:-1]],16-3*(f-24))
        if oh: [dust(c,960+sg*(330+40*i),950-26*i,((d+i*3)%8)/8.,1.8,i) for i in range(4) for sg in(-1,1)]
        R=random.Random(d2);dashes(c,[(960+cos(a)*r,430+sin(a)*r*.6,960+cos(a)*(r+260),430+sin(a)*(r+260)*.6) for a,r in((R.uniform(0,2*pi),R.uniform(620,980)) for _ in range(9))],6,a=.4) if f<58 else None
    ec,ea=layer(fx_);out=ov(out,ea,ec);out=glow(out,[(x,y,60) for x,y in lp],.45)
    return shaken(out,0,(14,-9,5,-3)[f-24]) if 24<=f<28 else out
# ================================================================== C: the end of the hall
CN=58;BKC=['#C4574A','#4E8F86','#D9A441','#6A63A8','#B8743C','#7E9A58']
def book(c,x,y,w,h,a,col,k=4.4,op=0):
    I=Ink(c,k,None,4);R=lambda u,v:(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a));dk=mix(col,'#1D1426',.38)
    X=[R(-w/2,-h/2),R(w/2,-h/2),R(w/2,h/2),R(-w/2,h/2)];Y=cr([(*q,0) for q in X],True,4);I.flat(Y,col);I.flat(np.array([R(-w/2,h*.08),R(w/2,h*.08),R(w/2,h/2),R(-w/2,h/2)]),dk);I.flat(np.array([R(-w*.44,-h*.22),R(w/2+1,-h*.22),R(w/2+1,h*.24),R(-w*.44,h*.24)]),'#EFE3C8');[I.go(np.array([R(-w*.42,v),R(w*.49,v)]),k*.45,False,(.1,.1),'#A8987C') for v in(-h*.06,h*.09)];I.go(np.array(Y),k)
PILE=[(1010,898,330,44,0.,0),(1040,856,280,40,.02,1),(1064,816,240,40,-.02,2)]
FLY=[(1,-4,-24,.16),(2,6,-30,-.22),(3,13,-22,.30),(4,-9,-18,-.18),(5,19,-27,.24),(0,3,-15,-.12),(3,24,-14,.2),(2,-15,-12,-.26),(1,15,-34,.14)]
def Cc(f):
    d=f//2;d2=d*2;HIT=34;ft=f-HIT;out=cv2.transform(EN2,mat(.62,.58,.58));cx=kv(d2,[(6,-700),(14,260),(24,640),(HIT,890),(CN,905)]);skid=14<=d2<HIT;hit=d2>=HIT
    cp=dict(yaw=1.15,head=(0,168 if skid else 116,84 if skid else (96 if hit else 130)),hp=.34 if skid else -.10 if hit else .1,jaw=.55 if skid else 0. if hit else .9,sq=1.14 if skid else .74 if ft in(0,1,2,3) else .96,lu=(0,0) if skid else (1,1) if hit else (.20,.20),la=(-.3,-.3) if skid or hit else (.9,.9),pup=.32 if skid else .7,stalk=(.5,.5) if skid else (0,0),bsw=(0,1.0) if skid else (0,.6 if ft<6 else 0),bag=1.15,shadow=0);VK=View(cx,GYC+6,1.18*KQ,.10);H_=RY(cp['yaw'])@V(*cp['head']);lx,ly=VK(H_+V(20,100,30))[:2]
    # he: along the rug, up the books, and off
    if d2<10: x=-120+92*d2;p=run(d/6.,1.18,'pump');y=0;r=dict()
    elif d2<14: x=800+44*(d2-10);p=run(d/6.,1.18,'pump',lf=.30,hp=.4);y=52*(d2-9)/2.
    elif d2<17: x=1010;y=140;p=full(dict(yaw=1.18,hip=(0,58,-6),lf=.55,bf=.35,st=.72,hp=.6,lu=(.5,.5),mouth=('grit',1.,1.),br=((-.3,.6),(-.3,.6)),handL=((60,60,-70),'fist',(0,-.4,-1),0),handR=((-60,60,-70),'fist',(0,-.4,-1),0),footL=((18,0,14),.1,0),footR=((-18,0,-8),-.1,0),earL=E_(.12,1.2,.3,.1),earR=E_(.16,1.1,.3,.1),shadow=0))
    else:
        u=d2-17;x=1010+(30*min(u,7)+5*max(0,u-7));y=150+(300*(1-(1-min(1,u/11.))**2))+26*max(0,u-13);p=full(P('dive',pos=(0,0,0),yaw=1.02,lf=.92 if u<9 else 1.12,st=1.50 if u<4 else 1.36,mouth=('scream',.95,1.),pup=.55,eye=1.18,handL=((40,132,206),'open',(.1,-.12,1),0),handR=((-104,236,-64),'open',(-.3,.8,-.5),0),elL=(.2,-1,0),elR=(-1,-.4,0),footL=((26,96,-196),.05,2.0),footR=((-30,20,-70),-.05,1.5),earL=E_(.12,1.15-.05*u,-.1,.1,1.1),earR=E_(.14,1.3-.05*u,-.1,.1,1.1),shadow=0))
    VF=View(x,GYC-y,1.14,.10);show=d2<44
    fgc,fga=layer(lambda c:seat(c,VF,p,rider(p,u=d/6.,**moteC(d2)),bis=True)) if show else (None,None)
    def props(c):
        if not hit: [book(c,bx_,by,w,h,a,BKC[k]) for bx_,by,w,h,a,k in PILE]
    prc,pra=layer(props);crc,cra=layer(lambda c:drawc(c,VK,cp,4.6))
    bm=soft_mask([[(lx-20,ly-30),(2300,ly-620),(2300,1500),(lx+60,ly+420),(lx-20,ly+60)]],34) if not hit else np.zeros((H,W),np.uint8);lit=cv2.merge([bm]*3);sa=cv2.GaussianBlur(layer(lambda c:(c.drawOval(skia.Rect.MakeXYWH(840,900,360,34),fillp('#000000')) if not hit else None,c.drawOval(skia.Rect.MakeXYWH(cx-150,GYC-10,520,44),fillp('#000000'))))[1],(0,0),3.)
    al=pra if fga is None else cv2.max(fga,pra);cs=cv2.max(cv2.GaussianBlur(cv2.remap(al,CMX,CMY,cv2.INTER_LINEAR),(0,0),2.6),sa);L_=cv2.transform(EN2,WARMM);out=mixm(out,mixm(L_,cv2.transform(L_,mat(.50,.40,.36)),cv2.merge([cs]*3)),lit);out=cv2.multiply(out,cv2.merge([cv2.bitwise_not(cv2.convertScaleAbs(sa,alpha=.30))]*3),scale=1/255.);two=lambda col:mixm(cv2.transform(col,mat(.86,.76,.76)),cv2.transform(col,mat(.97,1.0,1.06)),lit)
    if fga is not None and d2<14: out=ov(ov(out,pra,two(prc)),fga,two(fgc))
    else: out=ov(out,pra,two(prc));out=out if fga is None else ov(out,fga,two(fgc))
    out=ov(out,cra,cv2.transform(crc,mat(.88,.88,.88)))
    def fx_(c):
        if skid: [dust(c,cx+120-60*i-10*(d%3),GYC+4,((d+i*2)%7)/7.,1.5,i) for i in range(5)]
        if hit:
            if ft<6: dashes(c,[(1180+cos(a)*150,780+sin(a)*120,1180+cos(a)*430,780+sin(a)*350) for a in np.linspace(.1,2*pi+.1,14)[:-1]],18-2.6*ft)
            for i,(k,vx,vy,w) in enumerate(FLY): x_=1080+vx*ft*1.35;y_=800+vy*ft*1.25+1.55*ft*ft*.62;y_<1000 and book(c,x_,y_,(150,190,120,170)[i%4],(38,44,34)[i%3],w*ft,BKC[k])
            R=random.Random(3)
            for i in range(17): a=R.uniform(-pi,0);r=(60+34*ft)*R.uniform(.5,1.);dust(c,1120+cos(a)*r*1.35,930+sin(a)*r*.75,.30+.02*(ft%4),2.2+.16*ft,i)
        if 14<=d2<20: dashes(c,[(980-30*i,900-10*i,1000+4*i,790-20*i) for i in range(3)],9)
    ec,ea=layer(fx_);out=ov(out,ea,ec)
    if not hit: out=glow(out,[(*VK(H_+RY(cp['yaw'])@V(s*46,108,16))[:2],52) for s in(-1,1)],.8)
    return shaken(out,(26,-18,12,-8,5,-3)[ft],(18,-14,9,-6,4,-2)[ft]) if 0<=ft<6 else out
# ================================================================== D: at us, and then the bill
DN=150;BD=cv2.GaussianBlur(cv2.resize(EN2[150:930,560:1920+0][:,:1360],(1920,1101),interpolation=cv2.INTER_CUBIC)[10:1090],(0,0),7);VD=lambda y,s=2.55,x=1120:View(x,y,s,.06)
bust=dict(yaw=.0,look=(0,0),mouth=('smile',.9,1.),shadow=0)
KD=play([(P(bust,st=.74,hip=(0,60,0),lu=(1,1),mouth=('grit',.9,1.),earL=E_(.7,.6,.4,.4),earR=E_(.6,.7,.5,.4),handL=((96,70,60),'flat',(.6,-.2,.6),0),handR=((-96,70,60),'flat',(-.6,-.2,.6),0)),'cut',2),
 (P(bust,st=1.16,look=(0,.3),mouth=('open',.8,.9),pup=.8,handL=((110,150,40),'open',(.6,.7,.2),0),handR=((-110,150,40),'open',(-.6,.7,.2),0)),'pop',1),
 (P(bust,yaw=-.40,hw=(-1.08,.06,-.08),hwt=1.,tw=-.3,st=1.10,lf=.10,bf=-.05,pup=.62,eye=1.12,look=(-.75,-.05),mouth=('line',-.25,.8),br=((.7,-.3),(.7,-.3)),earL=E_(.12,-.15,-.10,.0,1.05),earR=E_(.16,-.05,-.05,.1,1.05),handL=((70,150,84),'open',(.1,.8,.6),0),handR=((-92,66,30),'relax',(-.1,-1,.1),0)),'whip',5),
 (P('proud',pos=(0,0,0),yaw=.14,shadow=0,hp=-.02,lf=-.16,bf=-.16),'whip',6),
 (P(bust,yaw=.05,look=(0,-.2),pup=1.15,mouth=('smile',.9,1.),br=((.45,-.2),(.45,-.2)),handL=((58,150,96),'open',(.3,.5,.8),0),handR=((-58,150,96),'open',(-.3,.5,.8),0),elL=(1,-.6,0),elR=(-1,-.6,0)),'snap',3),
 (P(bust,yaw=.05,hp=.34,look=(0,.95),pup=1.,mouth=('line',-.1,.7),br=((.7,-.2),(.7,-.2)),handL=((78,132,80),'open',(.4,.4,.8),0),handR=((-78,132,80),'open',(-.4,.4,.8),0),elL=(1,-.6,0),elR=(-1,-.6,0)),'drop',4),
 (P(bust,yaw=.0,look=(0,.0),lu=(.50,.50),pup=.9,mouth=('line',-.45,1.),br=((-.05,0),(-.05,0)),earL=E_(.75,.2,.3,.9),earR=E_(.85,.3,.3,.9),handL=((92,60,30),'relax',(.1,-1,.1),0),handR=((-92,60,30),'relax',(-.1,-1,.1),0)),'soft',9),
 (P(bust,st=1.24,lu=(0,0),pup=.40,eye=1.2,look=(0,.0),mouth=('grit',.8,.9),br=((.9,-.1),(.9,-.1)),earL=E_(.06,-.05,-.05,.0,1.1),earR=E_(.06,-.05,-.05,.0,1.1),handL=((92,70,30),'fist',(.1,-1,.1),0),handR=((-92,70,30),'fist',(-.1,-1,.1),0)),'pop',2),
 (P(bust,st=1.24,lu=(0,0),pup=.40,eye=1.2,look=(-.95,.05),mouth=('grit',.8,.9),br=((.9,-.1),(.9,-.1)),earL=E_(.06,-.05,-.05,.0,1.1),earR=E_(.06,-.05,-.05,.0,1.1),handL=((92,70,30),'fist',(.1,-1,.1),0),handR=((-92,70,30),'fist',(-.1,-1,.1),0)),[.5,1.],12)])
KD=follow(KD);D0F=20;LAMP=D0F+2*(2+7+1+5+5+5+6+5+3+4+4+6+9)-2;DN=LAMP+38
def pilebg(on):
    def g(c):
        R=random.Random(8);L=[(700+R.uniform(-1,1)*300,690-R.uniform(0,150),R.uniform(150,230),R.uniform(36,50),R.uniform(-.5,.5),i%6) for i in range(17)]
        [book(c,x,y+40,w,h,a,BKC[k],4.) for x,y,w,h,a,k in sorted(L,key=lambda q:q[1])]
        cp=dict(yaw=.55,head=(0,96,100),hp=.06,lu=(.0,.0) if on else (1,1),la=(1.,1.),pup=.55,on=1. if on else .2,look=(.1,-.1),grin=0.,bag=.6,shadow=0,jaw=0.);drawc(c,View(640,790,1.12,.06),cp,4.);[book(c,x,y,w,h,a,BKC[k],4.) for x,y,w,h,a,k in((560,766,250,46,.08,3),(800,772,240,44,-.10,0),(690,806,300,48,.03,1),(720,520,200,40,-.24,2))]
    return layer(g)
PB={}
def D(f):
    d=f//2;d2=d*2;on=f>=LAMP;cx=0
    if on not in PB: PB[on]=pilebg(on)
    base=cv2.transform(BD,mat(.66,.62,.62));pc,pa=PB[on];pc2=cv2.GaussianBlur(pc,(0,0),2.2);pa2=cv2.GaussianBlur(pa,(0,0),2.2);out=ov(base,pa2,cv2.transform(pc2,mat(.62,.58,.58) if not on else mat(.80,.80,.82)))
    if on: out=glow(cv2.convertScaleAbs(out,alpha=1.12),[(690,570,80),(812,590,64)],1.5);R=soft_mask([[(700,580),(2300,60),(2300,1300),(700,640)]],70);out=cv2.add(out,cv2.multiply(np.full_like(out,(16,56,86)),cv2.merge([R]*3),scale=1/255.))
    def dusty(c):
        R=random.Random(6)
        for i in range(20): u=min(1.,f/46.+R.uniform(0,.16));x=700+R.uniform(-1,1)*(420+500*u);y=760-R.uniform(0,1)*(330+120*u);u<.98 and dust(c,x,y,.35+.62*u,4.4*(1.1-.3*u),i)
    if f<46: ec,ea=layer(dusty);out=ov(out,ea,cv2.transform(ec,mat(.80,.74,.76)))
    if d2<14:                                                    # out of the cloud, at us
        s=(.42,.60,.88,1.3,2.0,3.2,5.4)[d];y=(560,520,490,500,560,700,960)[d];p=full(dict(yaw=.10,hip=(0,40,-40),lf=1.18,bf=.12,st=1.30,hp=1.02,look=(0,-.1),pup=.6,eye=1.15,mouth=('scream',1.1,1.1),br=((.8,-.2),(.8,-.2)),handL=((84,52,196),'open',(.30,.55,.5),0),handR=((-84,46,206),'open',(-.30,.55,.5),0),elL=(1,-.5,0),elR=(-1,-.5,0),footL=((40,96,-176),.2,1.9),footR=((-40,84,-182),-.2,1.8),earL=E_(.35,.9,.5,.3),earR=E_(.35,1.0,.5,.3),ordL='back',ordR='back',shadow=0));VF=View(960+(0,8,14,10,-10,-40,-90)[d],y,s,.10,persp=.0027);fgc,fga=layer(lambda c:seat(c,VF,p,rider(p,back=False,lf=.2),4.6/max(1.,s**.35)))
        out=ov(out,fga,cv2.transform(fgc,mat(.95,.94,.98)))
        R=random.Random(d2);ec,ea=layer(lambda c:dashes(c,[(960+cos(a)*r,520+sin(a)*r*.6,960+cos(a)*(r+330),520+sin(a)*(r+330)*.6) for a,r in((R.uniform(0,2*pi),R.uniform(520,900)) for _ in range(14))],9,a=.6));out=ov(out,ea,ec)
    elif d2>=D0F:
        i=min(len(KD)-1,(d2-D0F)//2);p=KD[i];rise=(330,90,-26,0)[min(3,i)];t=i*1.;eat=d2>=D0F+58;late=i<3
        m=rider(p,back=False,u=0);my=(-520,-300,-120,0,0)[min(4,max(0,i-1))] if i<6 else 0;m['pos']=tuple(np.asarray(m['pos'])-V(0,my/2.55,0) if i>=1 else V(0,2000,0));m['ear']=EM(.12,.1,.2,.2);m['hole']=(1.,1.);m['yaw']=(p['hw'][0]*p['hwt']+p['yaw']*(1-p['hwt']) if p.get('hwt') and p.get('hw') else p['yaw']) if not eat else .0
        if 5<=i<8: m['sq']=(.62,1.16,.96)[i-5]
        if eat:
            q=(i//2)%2;m.update(sq=.93 if q else 1.05,ls=.07 if q else -.07,smile=1. if i%16>5 else 0.,handL=((24,40,48),'u'),handR=((-24,40,48),'u'))
            if on: m.update(hole=(1.4,1.4),smile=0.,sq=1.14,ls=0.,ear=EM(0,0,0,0,1.15))
        VF=VD(1420+rise);bis=not eat;fgc,fga=layer(lambda c:seat(c,VF,p,m,5.2,bis=bis));tn=mat(.92,.86,.88) if not on else mat(.84,.82,.88);out=ov(out,fga,cv2.transform(fgc,tn))
        if on:                                                   # the light comes from behind: a rim
            e=cv2.subtract(fga,cv2.warpAffine(fga,np.float32([[1,0,13],[0,1,5]]),(W,H)));out=ov(out,e,cv2.multiply(np.full_like(out,(120,214,255)),cv2.merge([e]*3),scale=1/255.))
        if eat and not on:
            h=VF(V(*m['pos'])+V(0,40,50))
            def cr_(c):
                I=Ink(c,3.4,None,5)
                for z in range(6): u=((i+z*2)%8)/8.;x=h[0]+(z-2.5)*26+(z%2)*10;y=h[1]+30+330*u*u;I.flat(np.array(ell(x,y,8,6.5,8)),'#E9A94F');I.go(np.array(cr(ell(x,y,8,6.5,8),True,2)),2.8)
            ec,ea=layer(cr_);out=ov(out,ea,ec)
    if 14<=f<22: out=shaken(out,0,(20,-14,9,-5,20,-12,6,-3)[f-14])
    return out if f<DN-8 else out*0
SH=dict(A=(A,AN),B=(B,BN),C=(Cc,CN),D=(D,DN))
if __name__=='__main__':
    print('frames',AN+BN+CN+DN,(AN+BN+CN+DN)/24,'s lamp',LAMP,'KD',len(KD)*2+D0F)
    if sys.argv[1]=='all':
        for k in (sys.argv[2:] or 'ABCD'):
            fn,n=SH[k];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p',T+f'chase_{k}.mp4'],stdin=subprocess.PIPE)
            for f in range(n): p.stdin.write(np.ascontiguousarray(fn(f)).tobytes())
            p.stdin.close();p.wait();print(k,n,flush=True)
    else:
        R_=[]
        for a in sys.argv[1:]:
            k,l=a.split(':')
            for f in l.split(','): im=cv2.resize(np.ascontiguousarray(SH[k][0](int(f))),(800,450),interpolation=cv2.INTER_AREA);cv2.putText(im,k+f,(8,24),0,.7,(255,255,255),2,16);R_.append(im)
        while len(R_)%3: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/ch.jpg',np.vstack([np.hstack(R_[j:j+3]) for j in range(0,len(R_),3)]),[1,88])
