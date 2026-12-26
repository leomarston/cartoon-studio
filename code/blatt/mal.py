"""mal.py: painted backgrounds. No ink. Flat shapes gone over with a wide brush, so the paint shows"""
from stift import *
_N={}
def rausch(s,seed): 
    k=(s,seed)
    if k not in _N: r=np.random.default_rng(seed);n=cv2.resize(r.normal(0,1,(max(2,H//s),max(2,W//s))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);_N[k]=n/n.std()
    return _N[k]
class Bild:
    def __init__(s,oben,unten,hor=H,seed=1):
        g=np.linspace(0,1,H)[:,None]**.9;a,b=[np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32) for c in(oben,unten)];s.b=np.zeros((H,W,4),np.uint8);s.b[...,3]=255;s.b[...,:3]=np.repeat((a*(1-g)+b*g)[:,None,:],W,1).astype(np.uint8);s.r=random.Random(seed);s.sf=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),s.b,W*4);s.c=s.sf.getCanvas()
    def f(s,P,c,strich=0,wink=0,var=10,n=None,rand=2.5,closed=True):
        """a painted shape. strich: brush width, wink: direction, var: how much the colour wanders"""
        P=[(p[0]+s.r.uniform(-rand,rand),p[1]+s.r.uniform(-rand,rand),*p[2:]) for p in P];p=seg(P,True);s.c.drawPath(p,skia.Paint(Color=col(c),AntiAlias=True))
        if strich:
            bb=p.getBounds();x0,y0,x1,y1=max(-50,bb.left()),max(-50,bb.top()),min(W+50,bb.right()),min(H+50,bb.bottom());A=max(1,(x1-x0)*(y1-y0));n=n or int(min(900,A/(strich*strich*5)));s.c.save();s.c.clipPath(p,skia.ClipOp.kIntersect,True);c0=[int(c[i:i+2],16) for i in(1,3,5)]
            for _ in range(n):
                x,y=s.r.uniform(x0,x1),s.r.uniform(y0,y1);L=strich*s.r.uniform(3,9);a=math.radians(wink+s.r.uniform(-9,9));k=s.r.gauss(0,1)*var;q=[int(max(0,min(255,v+k+s.r.uniform(-3,3)))) for v in c0];s.c.drawLine(x-math.cos(a)*L,y-math.sin(a)*L,x+math.cos(a)*L,y+math.sin(a)*L,skia.Paint(Color=skia.Color(*q,s.r.randint(40,110)),AntiAlias=True,StrokeWidth=strich*s.r.uniform(.5,1.4),StrokeCap=skia.Paint.kButt_Cap))
            s.c.restore()
    def fertig(s,korn=3.,weich=1.1):
        s.sf.flushAndSubmit() if hasattr(s.sf,'flushAndSubmit') else None;b=s.b[...,:3].astype(np.float32);b=cv2.GaussianBlur(b,(0,0),weich);n=rausch(3,1)*.6+rausch(24,2)*.9+rausch(140,3)*1.3;return np.clip(b+n[...,None]*korn,0,255).astype(np.uint8)
def wrack(B,x,y,w,c,r,flach=1.):
    """a dead car from the side, w wide, standing on y"""
    h=w*.30*flach;k=lambda u,v:(x+u*w,y-v*h);d=lambda c,q:'#%02x%02x%02x'%tuple(max(0,min(255,int(int(c[i:i+2],16)*q))) for i in(1,3,5));s=1 if r.random()<.5 else -1;K=lambda P:[(x+(p[0]*s+(1-s)/2)*w,y-p[1]*h,*p[2:]) for p in P]
    B.f(K([(.02,.20,1),(.0,.50),(.06,.56,1),(.26,.62,1),(.36,1.0-r.uniform(0,.2),1),(.66,.98-r.uniform(0,.2),1),(.80,.62,1),(.98,.54,1),(1.,.24,1),(.9,.16,1)]),c,w*.03,0,9);B.f(K([(.30,.62,1),(.38,.90,1),(.50,.90,1),(.50,.62,1)]),d(c,.38));B.f(K([(.53,.62,1),(.53,.90,1),(.64,.88,1),(.74,.62,1)]),d(c,.38));B.f(K([(.02,.34,1),(1.,.34,1),(.98,.18,1),(.03,.18,1)]),d(c,.72),w*.02)
    for u in(.2,.8): B.f([(x+(u*s+(1-s)/2)*w+math.cos(a)*h*.24,y-h*.2+math.sin(a)*h*.24) for a in np.linspace(0,6.283,10)[:-1]],d(c,.30))
    B.f(K([(.40,.52,1),(.62,.52,1),(.61,.44,1),(.41,.44,1)]),d(c,1.12))
def hof(seed=4,hor=690,k=1.,dx=0):
    """the yard, late afternoon. k: how near"""
    B=Bild('#7fb7b4','#f0dfae',seed=seed);r=random.Random(seed)
    for x,y,w,h in((240,210,520,70),(1250,150,700,84),(1700,320,460,54),(760,380,400,40)): x+=dx*.2;B.f([(x-w/2,y),(x-w*.3,y-h*.7),(x-w*.05,y-h*.5),(x+w*.12,y-h),(x+w*.36,y-h*.4),(x+w/2,y),(x+w*.2,y+h*.22),(x-w*.2,y+h*.2)],'#dfe6cf',16,0,7)
    B.f([(-20,hor-150,1),(180,hor-190),(420,hor-160),(700,hor-210),(1000,hor-170),(1300,hor-220),(1640,hor-180),(1960,hor-210,1),(1960,hor+20,1),(-20,hor+20,1)],'#8fb0a4',22,0,6)
    for x0 in range(-3,14):
        x=x0*150*k+dx*.5;n=r.choice((2,3,3,4));y=hor+6
        for i in range(n): w=r.uniform(190,230)*k;wrack(B,x+r.uniform(-14,14),y,w,r.choice(('#7e8f94','#8d7f86','#a08072','#6f8a8a','#93906f')),r,r.uniform(.7,1.));y-=w*.30*r.uniform(.62,.80)
    B.f([(-20,hor-6,1),(1940,hor-10,1),(1940,1100,1),(-20,1100,1)],'#c9a067',26,0,8)
    B.f([(-20,hor-8,1),(1940,hor-12,1),(1940,hor+34),(1200,hor+22),(600,hor+40),(-20,hor+26,1)],'#8f6f58',18,0,8)
    for _ in range(9): x,y=r.uniform(0,1900),r.uniform(hor+80,1060);w=r.uniform(160,460);B.f([(x+math.cos(q)*w/2*(1+.10*math.sin(3*q)),y+math.sin(q)*w*.035*(1+.2*math.cos(2*q))) for q in np.linspace(0,6.283,14)[:-1]],r.choice(('#be945c','#d1a970')),10,0,5)
    return B.fertig()
if __name__=='__main__': cv2.imwrite('/tmp/bg.jpg',hof()[...,::-1])
