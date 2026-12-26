"""platz.py: the yard where they keep the cars. Everything's a flat wall hung in space, dull, and hardly any of it"""
from leute import *
import random
R0=random.Random(3)
BOX=[(-620,-900,520,240,'#3b2a28',0),(-60,-1240,560,240,'#29332f',0),(560,-980,520,240,'#2c333c',0),(-640,-920,500,240,'#2a2f33',242),(600,-1000,420,240,'#3a2b26',242),(-900,-300,240,240,'#2b322e',0),(860,-240,240,240,'#33292a',0),(-820,420,300,240,'#2a2f33',0),(800,460,300,240,'#3b2a28',0),(-150,900,620,240,'#29332f',0)]
def h2(c): c=c.lstrip('#');return np.array([int(c[i:i+2],16) for i in(0,2,4)],float)
def hexa(a): return '#%02x%02x%02x'%tuple(int(min(255,max(0,v))) for v in a)
def projiziere(cam,P):
    """a flat piece in space, cut off where it'd be behind the lens"""
    P=np.asarray(P,float);z=(P-cam.p)@cam.f;Q=[];n=len(P)
    for i in range(n):
        a,b,za,zb=P[i],P[(i+1)%n],z[i],z[(i+1)%n]
        if za>8: Q.append(a)
        if (za>8)!=(zb>8): Q.append(a+(b-a)*(8-za)/(zb-za))
    if len(Q)<3: return None
    return cam.pr(np.array(Q))[0]
def platz(cam,licht=1.):
    im=np.zeros((H,W,4),np.uint8);im[...,3]=255;info=skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType);sf=skia.Surface.MakeRasterDirect(info,im,W*4);c=sf.getCanvas();hy=cam.pr(cam.p+V(cam.f[0],0,cam.f[2])*9000)[0][1];c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[skia.Point(0,float(hy)-900),skia.Point(0,float(hy))],colors=[col('#0d1016'),col('#3a3d3a')])))
    def fl(P,cl,a=255):
        q=projiziere(cam,P)
        if q is not None: c.drawPath(path(q),skia.Paint(Color=col(cl,a),AntiAlias=True))
    fl([(-6000,0,-6000),(6000,0,-6000),(6000,0,6000),(-6000,0,6000)],'#25272a')
    r=random.Random(5)
    def fleck(x,z,a,b,cl,al=255,n=18): fl([(x+math.cos(t)*a*(1+.12*math.sin(3*t+x)),.0,z+math.sin(t)*b*(1+.12*math.cos(2*t+z))) for t in np.linspace(0,6.283,n+1)[:-1]],cl,al)
    fleck(-40,-160,760,560,'#343532');fleck(-20,-140,520,360,'#40403a')
    for i in range(26): x,z=r.uniform(-900,900),r.uniform(-1100,700);fleck(x,z,r.uniform(20,90),r.uniform(8,30),r.choice(('#1b1d20','#2e302f')),200,10)
    for x in(-300,300): fl([(x-5,0,-1100),(x+5,0,-1100),(x+5,0,700),(x-5,0,700)],'#55543f',150)
    T=[]
    for x,z,w,d,cl,y in BOX:
        hh=236;b=h2(cl);F=[((x-w/2,z+d/2),(x+w/2,z+d/2),1.12,(0,1)),((x-w/2,z-d/2),(x+w/2,z-d/2),.45,(0,-1)),((x-w/2,z-d/2),(x-w/2,z+d/2),.62,(-1,0)),((x+w/2,z-d/2),(x+w/2,z+d/2),.80,(1,0))]
        for a,e,k,nn in F:
            m=V((a[0]+e[0])/2,y+hh/2,(a[1]+e[1])/2)
            if (cam.p-m)@V(nn[0],0,nn[1])<=0: continue
            T.append((float(np.linalg.norm(m-cam.p)),y,a,e,hh,b*k*licht))
        if cam.p[1]>y+hh: T.append((9e5,y,(x-w/2,z-d/2),(x+w/2,z+d/2),None,b*.9))
    for _,y,a,e,hh,b in sorted(T,key=lambda t:(-t[0])):
        if hh is None: fl([(a[0],y+236,a[1]),(e[0],y+236,a[1]),(e[0],y+236,e[1]),(a[0],y+236,e[1])],hexa(b));continue
        A,E_=V(a[0],0,a[1]),V(e[0],0,e[1]);p=lambda u,v:tuple(A+(E_-A)*u+V(0,y+v*hh,0));L=float(np.linalg.norm(E_-A));fl([p(0,0),p(1,0),p(1,1),p(0,1)],hexa(b));n=int(L/26)
        for i in range(1,n): u=i/n;fl([p(u,.07),p(u+.30/n,.07),p(u+.30/n,.93),p(u,.93)],hexa(b*.74))
        fl([p(0,0),p(1,0),p(1,.05),p(0,.05)],hexa(b*.6));fl([p(0,.95),p(1,.95),p(1,1),p(0,1)],hexa(b*1.22));[fl([p(u,0),p(u+w,0),p(u+w,1),p(u,1)],hexa(b*.6)) for u,w in((0,.018),(.982,.018))];rr=random.Random(int(a[0])+y);[fl([p(u,.93),p(u+.012,.93),p(u+.006,.93-q)],hexa(b*.62+V(14,2,-4))) for u,q in((rr.uniform(.05,.95),rr.uniform(.1,.5)) for _ in range(7))]
        fl([p(0,0),p(1,0),tuple(A+(E_-A)+V(0,.2,0)+nz(V(0,0,1))*0),tuple(A+V(0,.2,0))],'#101216')
    # one lamp on a pole
    q,_,z=cam.pr(V(-430,560,-620))
    if z>10: p0,p1=cam.pr(V(-430,0,-620))[0],q;c.drawLine(float(p0[0]),float(p0[1]),float(p1[0]),float(p1[1]),skia.Paint(AntiAlias=True,Color=col('#0c0e12'),StrokeWidth=float(max(2,9*cam.F/z))));s=float(cam.F/z);c.drawRect(skia.Rect.MakeXYWH(float(q[0])-26*s,float(q[1])-9*s,60*s,18*s),skia.Paint(Color=col('#0c0e12')));c.drawRect(skia.Rect.MakeXYWH(float(q[0])-20*s,float(q[1])+3*s,48*s,8*s),skia.Paint(Color=col('#efe2ae')))
    del c,sf;return im[...,:3].copy()
if __name__=='__main__': cv2.imwrite('/tmp/platz.jpg',np.vstack([cv2.resize(platz(k),(960,540),interpolation=3) for k in(Cam((95,70,260),(-10,120,-200),42,roll=-4),Cam((-330,60,-330),(0,110,-60),42))])[...,::-1])
