"""stift.py: a pencil and flat paint. Every drawing is points set by hand: (x,y) runs through softly, (x,y,1) is a corner.
No model, no lights. Shadow is a shape somebody puts there."""
import numpy as np,skia,math,cv2,random
W,H=1920,1080
def col(c,a=255): c=c.lstrip('#');return skia.Color(int(c[0:2],16),int(c[2:4],16),int(c[4:6],16),int(a))
def seg(P,closed):
    """points -> skia path. soft points get a tangent from their neighbours, corners don't"""
    P=[(float(p[0]),float(p[1]),len(p)>2 and p[2]) for p in P];n=len(P);p=skia.Path();p.moveTo(P[0][0],P[0][1]);N=n if closed else n-1
    def tan(i):
        x,y,c=P[i]
        if c or (not closed and i in(0,n-1)): return None
        a,b=P[(i-1)%n],P[(i+1)%n];dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy)+1e-9;return dx/L,dy/L
    T=[tan(i) for i in range(n)]
    for i in range(N):
        a,b=P[i],P[(i+1)%n];L=math.hypot(b[0]-a[0],b[1]-a[1])*.36;t0,t1=T[i],T[(i+1)%n]
        if t0 is None and t1 is None: p.lineTo(b[0],b[1]);continue
        c0=(a[0]+t0[0]*L,a[1]+t0[1]*L) if t0 else (a[0]+(b[0]-a[0])*.3,a[1]+(b[1]-a[1])*.3);c1=(b[0]-t1[0]*L,b[1]-t1[1]*L) if t1 else (b[0]-(b[0]-a[0])*.3,b[1]-(b[1]-a[1])*.3);p.cubicTo(*c0,*c1,b[0],b[1])
    if closed: p.close()
    return p
class Blatt:
    """one sheet. M: move/scale/turn everything that follows (push/pop)"""
    def __init__(s,ss=1,lw=4.2,ink='#17101a'):
        s.a=np.zeros((H*ss,W*ss,4),np.uint8);s.sf=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W*ss,H*ss,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),s.a,W*ss*4);s.c=s.sf.getCanvas();s.c.scale(ss,ss);s.lw=lw;s.ink=ink;s.k=1.;s.wp=[]
    # bending: a function on points, told in the coordinates that hold right now. Everything drawn until entbiege() goes through it
    def _m(s): m=s.c.getTotalMatrix();return np.array([[m.getScaleX(),m.getSkewX(),m.getTranslateX()],[m.getSkewY(),m.getScaleY(),m.getTranslateY()],[0,0,1.]])
    def biege(s,fn): s.wp.append((fn,s._m()))
    def entbiege(s): s.wp.pop()
    def w_(s,P,fein=0):
        if not s.wp: return P
        n=len(P);Q=[]
        for i,p in enumerate(P):
            Q.append(p)
            if fein and (i<n-1 or fein==2):
                q=P[(i+1)%n];d=math.hypot(q[0]-p[0],q[1]-p[1])
                if d>150 and len(p)>2 and p[2] and len(q)>2 and q[2]:
                    k=min(4,int(d//110));Q+=[(p[0]+(q[0]-p[0])*j/(k+1.),p[1]+(q[1]-p[1])*j/(k+1.)) for j in range(1,k+1)]
        C=s._m();X=np.array([[q[0],q[1],1.] for q in Q]).T
        for fn,M in s.wp[::-1]: A=np.linalg.inv(M)@C;Y=A@X;Z=fn(Y[:2].T.copy());Y[:2]=Z.T;X=np.linalg.inv(A)@Y
        return [(X[0,i],X[1,i],*Q[i][2:]) for i in range(len(Q))]
    def push(s,x=0,y=0,k=1.,r=0.,px=0,py=0,sx=1.,sy=1.): s.c.save();s.c.translate(x+px,y+py);s.c.rotate(r);s.c.scale(k*sx,k*sy);s.c.translate(-px,-py);s._k=getattr(s,'_k',[])+[s.k];s.k*=k
    def pop(s): s.c.restore();s.k=s._k.pop()
    def fill(s,P,c,line=1.,sh=(),a=255,ink=None):
        """a shape, what lies on it (clipped to it), then its line"""
        p=seg(s.w_(P,2),True) if not isinstance(P,skia.Path) else P;s.c.drawPath(p,skia.Paint(Color=col(c,a),AntiAlias=True))
        if sh:
            s.c.save();s.c.clipPath(p,skia.ClipOp.kIntersect,True)
            for q,cc in sh: s.c.drawPath(seg(s.w_(q,2),True),skia.Paint(Color=col(cc),AntiAlias=True))
            s.c.restore()
        if line: s.c.drawPath(p,skia.Paint(Color=col(ink or s.ink),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=s.lw*line/s.k,StrokeJoin=skia.Paint.kMiter_Join,StrokeMiter=3))
        return p
    def line(s,P,w=1.,c=None,ends=(.25,.25)):
        """an open line that thins out at the ends. ends: how thick it starts and stops"""
        p=seg(s.w_(P),False);m=skia.PathMeasure(p,False);L=m.getLength();n=max(6,int(L/5));q=[]
        if L<1e-3: return
        for i in range(n+1): pos,t=m.getPosTan(L*i/n);q.append((pos.x(),pos.y(),t.x(),t.y()))
        q=np.array(q);e=np.linspace(0,1,n+1);u=np.minimum(1,np.minimum(ends[0]+(1-ends[0])*e/.25,ends[1]+(1-ends[1])*(1-e)/.25))*s.lw*w/s.k/2;A=q[:,:2]+np.stack([-q[:,3],q[:,2]],1)*u[:,None];B=(q[:,:2]-np.stack([-q[:,3],q[:,2]],1)*u[:,None])[::-1];pp=skia.Path();pp.addPoly([skia.Point(float(x),float(y)) for x,y in np.vstack([A,B])],True);pp.setFillType(skia.PathFillType.kWinding);s.c.drawPath(pp,skia.Paint(Color=col(c or s.ink),AntiAlias=True))
    def oval(s,x,y,rx,ry,c,line=0,rot=0,ink=None):
        if s.wp: r_=math.radians(rot);s.fill([(x+math.cos(t)*rx*math.cos(r_)-math.sin(t)*ry*math.sin(r_),y+math.cos(t)*rx*math.sin(r_)+math.sin(t)*ry*math.cos(r_)) for t in np.linspace(0,6.283,13)[:-1]],c,line,ink=ink);return
        s.c.save();s.c.rotate(rot,x,y);r=skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry);s.c.drawOval(r,skia.Paint(Color=col(c),AntiAlias=True))
        if line: s.c.drawOval(r,skia.Paint(Color=col(ink or s.ink),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=s.lw*line/s.k))
        s.c.restore()
    def clip(s,P): s.c.save();s.c.clipPath(seg(s.w_(P,2),True),skia.ClipOp.kIntersect,True)
    def end(s): s.c.restore()
def auf(bg,a):
    """cel on background"""
    al=a[...,3:4].astype(np.uint16);return np.minimum(255,a[...,:3].astype(np.uint16)+(bg.astype(np.uint16)*(255-al)+127)//255).astype(np.uint8)
def misch(A,B,u):
    """from one drawing to the next: same names, same number of points"""
    if isinstance(A,dict): return {k:misch(A[k],B[k],u) if k in B else A[k] for k in A}
    if isinstance(A,(list,tuple)): return type(A)(misch(a,b,u) for a,b in zip(A,B))
    if isinstance(A,(int,float)) and isinstance(B,(int,float)): return A+(B-A)*u
    return A if u<.5 else B
