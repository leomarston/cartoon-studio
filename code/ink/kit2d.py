"""2D drawing kit: hand-shaped curves, painted fills, ink lines, print and film textures."""
import skia,numpy as np,cv2,math,random,os
from math import sin,cos,pi,hypot,atan2
HERE=os.path.dirname(os.path.abspath(__file__));F32=np.float32
def rgb(h): h=h.lstrip('#');return tuple(int(h[i:i+2],16) for i in(0,2,4))
def mixc(a,b,t): a,b=(rgb(x) if isinstance(x,str) else x for x in(a,b));return tuple(int(round(x+(y-x)*t)) for x,y in zip(a,b))
def paint(c,a=1.,**k):
    if isinstance(c,str): c=rgb(c)
    return skia.Paint(AntiAlias=True,Color=skia.Color(int(c[0]),int(c[1]),int(c[2]),int(round(a*255))),**k)
# ------------------------------------------------------------------ paths
def curve(pts,closed=True,k=.5,path=None):
    """smooth curve through points; give a point as (x,y,0) for a hard corner"""
    n=len(pts);P=[(float(p[0]),float(p[1])) for p in pts];hard=[len(p)>2 and p[2]==0 for p in pts];pa=path or skia.Path();pa.moveTo(*P[0]);m=n if closed else n-1;cub=pa.cubicTo;sq=math.sqrt
    for i in range(m):
        j=(i+1)%n;px,py=P[i];qx,qy=P[j];dx,dy=qx-px,qy-py;d=sq(dx*dx+dy*dy)*1.15
        if not closed and i==0: tx,ty=P[1][0]-P[0][0],P[1][1]-P[0][1]                                  # leaving point i
        elif hard[i]: tx,ty=dx,dy
        else: a=P[(i-1)%n];tx,ty=(qx-a[0])*k,(qy-a[1])*k
        if not closed and j==n-1: ux,uy=P[-1][0]-P[-2][0],P[-1][1]-P[-2][1]                              # arriving at point j
        elif hard[j]: a=P[(j-1)%n];ux,uy=qx-a[0],qy-a[1]
        else: a,b=P[(j-1)%n],P[(j+1)%n];ux,uy=(b[0]-a[0])*k,(b[1]-a[1])*k
        L=sq(tx*tx+ty*ty)
        if not(L<1e-6 or L<=d): e=d/L;tx*=e;ty*=e
        L=sq(ux*ux+uy*uy)
        if not(L<1e-6 or L<=d): e=d/L;ux*=e;uy*=e
        e=.30 if hard[i] else .36;g=.30 if hard[j] else .36;cub(px+tx*e,py+ty*e,qx-ux*g,qy-uy*g,qx,qy)
    if closed: pa.close()
    return pa
def poly(pts,r=0,closed=True):
    """polygon with rounded corners; per-corner radius as third value"""
    n=len(pts);pa=skia.Path();sq=math.sqrt
    for i in range(n):
        q=pts[i];px,py=float(q[0]),float(q[1]);rr=q[2] if len(q)>2 else r
        if (not closed and i in(0,n-1)) or rr<=0: (pa.moveTo if i==0 else pa.lineTo)(px,py);continue
        a,b=pts[i-1],pts[(i+1)%n];ax,ay,bx,by=float(a[0])-px,float(a[1])-py,float(b[0])-px,float(b[1])-py;la,lb=sq(ax*ax+ay*ay),sq(bx*bx+by*by);q=min(rr,la*.49,lb*.49);la,lb=la or math.nan,lb or math.nan;(pa.moveTo if i==0 else pa.lineTo)(px+ax/la*q,py+ay/la*q);pa.quadTo(px,py,px+bx/lb*q,py+by/lb*q)
    if closed: pa.close()
    return pa
def circle(x,y,r,ry=None): p=skia.Path();ry=ry or r;p.addOval(skia.Rect(x-r,y-ry,x+r,y+ry));return p
def rect(x,y,w,h,r=0): p=skia.Path();p.addRoundRect(skia.Rect(x,y,x+w,y+h),r,r);return p
def tf(p,sx=1,sy=None,rot=0,dx=0,dy=0,ox=0,oy=0,skx=0):
    m=skia.Matrix();m.setIdentity();m.postTranslate(-ox,-oy);m.postScale(sx,sx if sy is None else sy)
    if skx: m.postSkew(skx,0)
    m.postRotate(math.degrees(rot));m.postTranslate(ox+dx,oy+dy);q=skia.Path();p.transform(m,q);return q
def union(*ps): r=ps[0]
def pop(a,b,op='union'): return skia.Op(a,b,{'union':skia.kUnion_PathOp,'diff':skia.kDifference_PathOp,'and':skia.kIntersect_PathOp}[op])
def ribbon(pts,w,smooth=6,cap=True):
    """variable-width brush stroke; w is a width per point"""
    P=[(float(p[0]),float(p[1])) for p in pts];n=len(P);W=[float(x) for x in w] if hasattr(w,'__len__') else [float(w)]*n;sq=math.sqrt
    if smooth>1 and n>2:
        Q=[];V=[];K=_crw(smooth)
        for i in range(n-1):
            (ax,ay),(bx,by),(cx,cy),(dx,dy)=P[max(0,i-1)],P[i],P[i+1],P[min(n-1,i+2)];wa,wb=W[i],W[i+1]-W[i]
            ux,uy,vx,vy,zx,zy=-ax+cx,-ay+cy,2*ax-5*bx+4*cx-dx,2*ay-5*by+4*cy-dy,-ax+3*bx-3*cx+dx,-ay+3*by-3*cy+dy
            for t,t3 in K: Q.append((.5*((2*bx)+ux*t+vx*t*t+zx*t3),.5*((2*by)+uy*t+vy*t*t+zy*t3)));V.append(wa+wb*t)
        Q.append(P[-1]);V.append(W[-1]);P,W=Q,V;n=len(P)
    if n<2: raise ValueError('ribbon needs two points or more')
    L,R=[],[];e0=e1=None
    for i in range(n):
        x,y=P[i]
        if i==0: tx,ty=P[1][0]-x,P[1][1]-y
        elif i==n-1: a=P[i-1];tx,ty=x-a[0],y-a[1]
        else: a,b=P[i-1],P[i+1];tx,ty=(b[0]-a[0])/2.,(b[1]-a[1])/2.
        l=sq(tx*tx+ty*ty)+1e-9;tx/=l;ty/=l;h=W[i];nx,ny=-ty*h/2,tx*h/2;L.append((x+nx,y+ny));R.append((x-nx,y-ny))
        if i==0: e0=(tx,ty)
    e1=(tx,ty);pa=skia.Path();pa.moveTo(*L[0]);ln=pa.lineTo
    for q in L[1:]: ln(*q)
    if cap and W[-1]>1: h=W[-1];(tx,ty),(x,y)=e1,P[-1];pa.quadTo(L[-1][0]+tx*h*.5,L[-1][1]+ty*h*.5,x+tx*h/2,y+ty*h/2);pa.quadTo(R[-1][0]+tx*h*.5,R[-1][1]+ty*h*.5,*R[-1])
    for q in reversed(R): ln(*q)
    if cap and W[0]>1: h=W[0];(tx,ty),(x,y)=e0,P[0];pa.quadTo(R[0][0]-tx*h*.5,R[0][1]-ty*h*.5,x-tx*h/2,y-ty*h/2);pa.quadTo(L[0][0]-tx*h*.5,L[0][1]-ty*h*.5,*L[0])
    pa.close();pa.setFillType(skia.PathFillType.kWinding);return pa
_crk={}
def _crw(m):
    if m not in _crk: _crk[m]=[(j/m,(j/m)**3) for j in range(m)]
    return _crk[m]
def limb(a,b,c,w0,w1,w2): return ribbon([a,((a[0]+b[0])/2,(a[1]+b[1])/2),b,((c[0]+b[0])/2,(c[1]+b[1])/2),c],[w0,(w0+w1)/2,w1,(w1+w2)/2,w2])
_fonts={}
def font(name,size):
    if name not in _fonts: _fonts[name]=skia.Typeface.MakeFromFile(name if '/' in name else f'{HERE}/fonts/{name}.ttf')
    return skia.Font(_fonts[name],size)
def text(s,name,size,x=0,y=0,track=0,sep=False):
    """text as one path, or a list of letter paths with sep=True"""
    f=font(name,size);gl=f.textToGlyphs(s);ad=f.getWidths(gl);o=[];X=x
    for g,a in zip(gl,ad):
        p=f.getPath(g)
        if p: o.append(tf(p,dx=X,dy=y))
        else: o.append(skia.Path())
        X+=a+track
    if sep: return o
    r=skia.Path();[r.addPath(p) for p in o];return r
def bounds(p): b=p.computeTightBounds();return b.left(),b.top(),b.right(),b.bottom()
# ------------------------------------------------------------------ rasters
class Lay:
    """an RGBA layer; draw with .c (skia canvas), read with .a() (float premultiplied off, 0..1)"""
    def __init__(s,w,h): s.w,s.h=w,h;s.s=skia.Surface(w,h);s.c=s.s.getCanvas()
    def f(s,p,c,a=1.,**k): s.c.drawPath(p,paint(c,a,**k));return s
    def st(s,p,c,w,a=1.,cap='round'): s.c.drawPath(p,paint(c,a,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap if cap=='round' else skia.Paint.kButt_Cap,StrokeJoin=skia.Paint.kRound_Join));return s
    def a(s): return s.s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType,)
    def grad(s,p,c0,c1,x0,y0,x1,y1,a0=1.,a1=1.):
        q=lambda c,a:skia.Color(*(rgb(c) if isinstance(c,str) else c),int(a*255));s.c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[q(c0,a0),q(c1,a1)])));return s
def over(dst,lay,op=1.):
    """dst float HxWx3 0..1, lay uint8 RGBA unpremultiplied"""
    A=lay[...,3:4].astype(F32)/255.*op;return dst*(1-A)+lay[...,:3].astype(F32)/255.*A
def to_img(a,ct=None): return skia.Image.fromarray(a.copy(order='C') if a.dtype==np.uint8 else (np.clip(a,0,1)*255).astype(np.uint8),colorType=skia.kRGBA_8888_ColorType)
_nc={}
def noise(w,h,sc,seed=0,oct=3,ax=1.,ang=0.):
    """smooth noise 0..1; ax stretches it along angle ang (brush grain)"""
    key=(w,h,sc,seed,oct,ax,ang)
    if key in _nc: return _nc[key]
    r=np.random.RandomState(seed);o=np.zeros((h,w),F32);amp=1.;tot=0
    for k in range(oct):
        s=max(1.2,sc/2**k);D=int(hypot(w,h))+8;gx,gy=int(D/(s*ax))+4,int(D/s)+4;g=r.rand(gy,gx).astype(F32);big=cv2.resize(g,(D,D),interpolation=cv2.INTER_CUBIC)
        if ang: M=cv2.getRotationMatrix2D((D/2,D/2),math.degrees(ang),1);big=cv2.warpAffine(big,M,(D,D),borderMode=cv2.BORDER_REFLECT)
        y0,x0=(D-h)//2,(D-w)//2;o+=big[y0:y0+h,x0:x0+w]*amp;tot+=amp;amp*=.5
    o/=tot;lo,hi=np.percentile(o[::7,::7],[1,99]);o=np.clip((o-lo)/(hi-lo+1e-6),0,1);_nc[key]=o
    if len(_nc)>60: _nc.pop(next(iter(_nc)))
    return o
def warp(a,amp,sc,seed=0):
    """nudge edges so nothing is ruler-straight"""
    h,w=a.shape[:2];dx=(noise(w,h,sc,seed,2)-.5)*2*amp;dy=(noise(w,h,sc,seed+1,2)-.5)*2*amp;yy,xx=np.mgrid[0:h,0:w].astype(F32);return cv2.remap(a,(xx+dx).astype(F32),(yy+dy).astype(F32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def gouache(lay,seed=0,ang=.0,grain=.10,edge=.10,rough=2.2,dry=.0,sc=26,ax=9):
    """turn a flat RGBA layer into opaque painted color: brush grain, pigment at the edge, a hand-cut outline"""
    a=lay.a() if isinstance(lay,Lay) else lay;h,w=a.shape[:2]
    if rough: a=warp(a,rough,34,seed+5);a=warp(a,rough*.45,7,seed+9)
    A=a[...,3].astype(F32)/255.;C=a[...,:3].astype(F32);b=noise(w,h,sc,seed,3,ax,ang)-.5;b2=noise(w,h,5,seed+3,2,ax*1.6,ang)-.5;m=1+grain*(b*1.25+b2*.75)
    if edge:
        e=cv2.GaussianBlur(A,(0,0),7);m*=1-edge*np.clip((1-e)*2.0,0,1)*(A>.5)
    C=C*m[...,None]
    if dry: d=noise(w,h,7,seed+7,2,ax*2.2,ang);e=cv2.GaussianBlur(A,(0,0),16);A=A*np.clip((e*1.35-(d)*dry*1.6)*6+.6,0,1)
    return np.dstack([np.clip(C,0,255),A*255]).astype(np.uint8)
def paper(img,amt=.05,seed=1,fib=.03):
    h,w=img.shape[:2];r=np.random.RandomState(seed);g=r.randn(h,w).astype(F32);g=g*.6+cv2.GaussianBlur(g,(0,0),1.1)*1.6;n=noise(w,h,90,seed+2,4)-.5;return np.clip(img*(1+amt*g*.35+fib*n*2)[...,None],0,1)
def halftone(mask,cell=9,ang=.4):
    """grayscale 0..1 to round dots"""
    h,w=mask.shape;yy,xx=np.mgrid[0:h,0:w].astype(F32);u=(xx*cos(ang)+yy*sin(ang))/cell;v=(-xx*sin(ang)+yy*cos(ang))/cell;d=np.hypot(u-np.round(u),v-np.round(v));r=np.sqrt(np.clip(mask,0,1)/pi)*1.08;return np.clip((r-d)*cell*.9+.5,0,1)
def blur(a,s): return cv2.GaussianBlur(a,(0,0),s)
def save(p,img): cv2.imwrite(p,(np.clip(img,0,1)*255+.5).astype(np.uint8)[...,::-1] if img.dtype!=np.uint8 else img[...,::-1])
def solid(w,h,c): c=rgb(c) if isinstance(c,str) else c;return np.full((h,w,3),np.array(c,F32)/255.,F32)
def vgrad(w,h,stops):
    y=np.linspace(0,1,h);cs=np.array([rgb(c) for _,c in stops],float)/255.;ps=[p for p,_ in stops];g=np.stack([np.interp(y,ps,cs[:,k]) for k in range(3)],-1).astype(F32);return np.repeat(g[:,None,:],w,1)
