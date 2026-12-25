"""The same rooms, but the camera may stand anywhere: on the floor, under the ceiling, behind a shoulder.
World: X to the right as in set2, Y up, Z into the wall (wall Z=0, the figures walk at Z=-1400). One unit is one unit of the figures: Fluff is about 345 high.
  cam=Cam((x,y,z),(lookx,looky,lookz),f=1300,roll=0)
  room(c,cam,Z_,snow=False)        wall, skirting, floor, light, furniture
  with stand(c,cam,X,Z): fluff(c,0,0,1.15,w,...)       a figure on the floor, seen from this camera
  blot(c,cam,X,Z,rx,rz)             a shadow on the floor
  monster_under(c,x,y,s,t,...)      the monster's head from below, as somebody small sees it (picture coordinates)
By B."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from night import *;from night import _LT as _LT_
import set2 as S2,dressing as DR
from vrumm2 import EN,ENL,END,GU,GUL,GUD,RU,RUL,LA,CR as CREAM,MO,ell
def _n(v): v=np.asarray(v,float);return v/np.linalg.norm(v)
class Cam:
    def __init__(s,pos,look,f=1300.,roll=0.,cx=960.,cy=540.):
        s.o=np.asarray(pos,float);s.F=f;s.f=_n(np.asarray(look,float)-s.o);s.r=_n(np.cross((0,1,0),s.f));s.u=np.cross(s.f,s.r)
        if roll: a=math.radians(roll);s.r,s.u=s.r*cos(a)+s.u*sin(a),s.u*cos(a)-s.r*sin(a)
        s.rh=_n(np.cross((0,1,0),s.f));s.cx,s.cy=cx,cy
    def p(s,X,Y,Z): d=np.array([X,Y,Z],float)-s.o;w=max(1.,d@s.f);return (s.cx+s.F*(d@s.r)/w,s.cy-s.F*(d@s.u)/w)
    def k(s,X,Y,Z): return s.F/max(1.,(np.array([X,Y,Z],float)-s.o)@s.f)          # how large one unit is there
    def m(s,O,R,V):
        """the matrix that puts a flat drawing (u,v) at O+u*R+v*V"""
        O=np.asarray(O,float)-s.o;R=np.asarray(R,float);V=np.asarray(V,float);q=lambda a:(s.F*(a@s.r)+s.cx*(a@s.f),-s.F*(a@s.u)+s.cy*(a@s.f),a@s.f);a,b,o=q(R),q(V),q(O);M=skia.Matrix();n=o[2] if abs(o[2])>1e-6 else 1.;M.setAll(a[0]/n,b[0]/n,o[0]/n,a[1]/n,b[1]/n,o[1]/n,a[2]/n,b[2]/n,o[2]/n);return M
class plane:
    def __init__(s,c,M,tint=None): s.c,s.M,s.t=c,M,tint
    def __enter__(s): s.c.save();s.t and s.c.saveLayer(None,skia.Paint(ColorFilter=s.t));s.c.concat(s.M);return s.c
    def __exit__(s,*a): s.t and s.c.restore();s.c.restore()
def wallp(cam,O=(0,0,0),R=(1,0,0)): return cam.m(O,R,(0,-1,0))                 # v goes down, as in every drawing here
def floorp(cam): return cam.m((0,0,0),(1,0,0),(0,0,-1))                        # v comes towards us
def stand(c,cam,X,Z,Y=0.,k=.55,tint=None,s=1.,yaw=0.):
    """k: how far a figure leans towards the lens, so that it is not a cardboard"""
    U=_n((1-k)*np.array([0,1.,0])+k*cam.u);R=cam.rh;
    if yaw: R=_n(R*cos(yaw)+np.array([cam.f[0],0,cam.f[2]])*sin(yaw))
    return plane(c,cam.m((X,Y,Z),R*s,-U*s),tint)
def blot(c,cam,X,Z,rx,rz,col='#241318',a=.45,rot=0.):
    with plane(c,floorp(cam)): c.save();c.translate(X,-Z);c.rotate(rot);c.drawPath(topath(np.array([(rx*cos(t),rz*sin(t)) for t in np.linspace(0,2*pi,40,endpoint=False)])),fillp(col,a));c.restore()
TN=_LT_('#7E88B4','#0A0A16')
def room(c,cam,z=WARM,snow=False,x0=-1500.,x1=14000.,z0=-3400.,things=(('lamp',160,-260,1.1),('pot',2420,-340,1.),('sofa',3150,-280,1.05)),lights=((1020,1920),(-500,60)),H=2600.,rad=True,rug=True,left=None):
    c.drawColor(C(mix(z.wall2,z.deep,.55)));q=z;night=int(z.fl[1:3],16)<int('70',16);tint=TN if night else None;P=lambda w=3.:Pen(c,w)
    def wall(xa,xb,side=False):
        c.drawRect(skia.Rect(xa,-H*2.5,xb,0),fillp(q.wall))
        for k in range(int(xa//170),int(xb//170)+1):
            X=k*170.
            if k%2==0: c.drawRect(skia.Rect(max(xa,X),-H*2.5,min(xb,X+170),0),fillp(q.wall2,.55));[c.drawRect(skia.Rect(X+o,-H*2.5,X+o+4.,0),fillp(q.motif,.55)) for o in(6,158)]
            for j in range(1,18): c.save();yy=-j*320.+(160 if k%2 else 0);c.translate(X,yy);c.scale(2.1,2.1);DR.wallpaper(c,q,0,81.,0,k) if yy<-260 else None;c.restore()
        for y_,a_ in((-800,.07),(-1100,.08),(-1500,.10),(-2100,.16)): c.drawPath(topath(np.array([(xa,-H*2.5),(xb,-H*2.5),(xb,y_-60),(xa,y_+60)])),fillp(q.deep,a_))
        c.drawRect(skia.Rect(xa,-206,xb,0),fillp(q.base));c.drawRect(skia.Rect(xa,-206,xb,-180),fillp(mix(q.base,'#FFFFFF',.14)));[c.drawRect(skia.Rect(xa,y,xb,y+h),fillp(q.line if h>6 else q.deep,.85 if h>6 else .5)) for y,h in((-211,7),(-160,6),(-46,6))]
    with plane(c,wallp(cam)):
        wall(x0,x1)
        for a0,a1 in lights:
            w=a1-a0
            for a,b in((0,.46),(.54,1.)):
                for y0,y1 in((-3000,-1780),(-1690,-590)): sl=.42;c.drawPath(topath(np.array([(a0+w*a-sl*y0,y0),(a0+w*b-sl*y0,y0),(a0+w*b-sl*y1,y1),(a0+w*a-sl*y1,y1)])),fillp(q.lit,.92))
        if rad:
            for i in range(9): X=560+i*62;c.drawPath(topath(cr([(X,-1150),(X+26,-1168),(X+52,-1150),(X+52,-190),(X+26,-172),(X,-190)],True,5)),fillp(('#8E9296','#A9ACAE')[i%2] if not night else ('#4B4A66','#59597A')[i%2]));P().stroke(cr([(X,-1150),(X+26,-1168),(X+52,-1150),(X+52,-190),(X+26,-172),(X,-190)],True,5),5.,True,col=q.line)
    if left is not None:                                         # the wall at the end of the room
        with plane(c,cam.m((left,0,0),(0,0,-1),(0,-1,0))): wall(0,-z0)
    with plane(c,floorp(cam)):
        c.drawRect(skia.Rect(x0,0,x1,-z0),fillp(q.fl));bw=205.
        for k in range(int(x0//bw),int(x1//bw)+1):
            h=hs(k,3.3);c.drawRect(skia.Rect(k*bw,0,k*bw+bw+1,-z0),fillp(q.fl if h<.4 else q.fl2 if h<.72 else q.fl3))
        if not snow or 1:
            for a0,a1 in lights:
                for a,b in((0,.46),(.54,1.)): xl,xr=a0+(a1-a0)*a,a0+(a1-a0)*b;c.drawPath(topath(np.array([(xl-60,150),(xr-60,150),(xr-520,2300),(xl-520,2300)])),fillp(q.flit,.95))
        for k in range(int(x0//bw),int(x1//bw)+1):
            c.drawRect(skia.Rect(k*bw-3.2,0,k*bw+3.2,-z0),fillp(q.gap,.9))
            for m in range(4):
                y=200+hs(k,m,1.7)*(-z0-300)
                if hs(k,m,9.)<.65: c.drawRect(skia.Rect(k*bw,y-3,k*bw+bw,y+3),fillp(q.gap,.85));[c.drawCircle(k*bw+o,y+e,5,fillp(q.gap,.8)) for o in(28,bw-28) for e in(-26,26)]
                yy=120+hs(k,m,4.1)*(-z0-400);xx=k*bw+bw*(.25+.5*hs(k,m,6.));c.drawPath(ribbon([(xx,yy),(xx+9,yy+90),(xx,yy+210)],[.6,6.,.6],3),fillp(q.gap,.45))
        c.drawRect(skia.Rect(x0,-6,x1,44),fillp(q.deep,.5));c.drawRect(skia.Rect(x0,-5,x1,5),fillp(q.line))
        if rug:
            cols=['#7A3F42','#94704A','#5F6552','#A08258','#6E3A40','#8A6A48']
            if night: cols=['#%02X%02X%02X'%tuple(int(int(h[i:i+2],16)*m+a_) for i,m,a_ in((1,.46,10),(3,.50,10),(5,.70,24))) for h in cols]
            E=lambda k:np.array([(4060+760*k*cos(t),1330+520*k*sin(t)) for t in np.linspace(0,2*pi,56,endpoint=False)])
            c.drawPath(topath(E(1.03)+np.array([16,24])),fillp(q.deep,.4))
            for i,h in enumerate(cols): c.drawPath(topath(E(1-i*.155)),fillp(mix(q.fl,h,.72)))
            P().stroke(E(1.),6.,True,col=q.line,a=.7)
    if snow: drifts(c,cam)
    for k,X,Z,sc in sorted(things,key=lambda v:-v[2]):
        im,ix,iy=S2.sprite(k,z);snow or blot(c,cam,X+(im.width()/2+ix)*sc,Z-30,im.width()*sc*.5,70,q.deep,.5)
        with plane(c,cam.m((X,0 if not snow else 40,Z),(sc,0,0),(0,-sc,0)),tint): c.drawImage(im,ix,iy,S2.SO,None)
def drifts(c,cam,rows=(-160,-420,-700,-980,-1250,-1540,-1850,-2200),amp=70.,k=1.,near=60.,wave=130.):
    """the night's snow of lint, in rows from the wall to the lens"""
    with plane(c,floorp(cam)): c.drawRect(skia.Rect(-3000,0,16000,9000),fillp(SNC))
    fh=_n(np.array([cam.f[0],0,cam.f[2]]))
    if fh[2]<.8 and cam.o[1]<600:                                                 # looking along the room: rows across the view, fixed to the floor
        st=430.;o_=cam.o@fh;k0=int(math.ceil((o_+170)/st))
        for kk in range(k0+9,k0-1,-1):
            q=kk*st-o_;hw=q*1.0+500;ss=np.linspace(-hw,hw,100);X=cam.o[0]+fh[0]*q+cam.rh[0]*ss;Z=cam.o[2]+fh[2]*q+cam.rh[2]*ss;h=amp*k*(.62+.38*np.sin(ss*.0031+kk*1.7)+.30*np.sin(ss*.0083+kk*2.9)+.16*np.sin(ss*.019+kk*3.3));ok=Z<-12
            if ok.sum()<4: continue
            T=np.array([cam.p(x,y,z) for x,y,z in zip(X[ok],h[ok],Z[ok])]);dn=np.array([-cam.r[1],cam.u[1]]);dn=dn/np.hypot(*dn);S=topath(np.vstack([T,(T+dn*2400)[::-1]]));c.drawPath(S,fillp(mix(SNC,SNL,.10+.22*((kk*2)%3))));c.save();c.clipPath(S,doAntiAlias=True);d=13*cam.F/max(260.,q);c.drawPath(topath(np.vstack([T,(T+dn*d+np.array([-6,0]))[::-1]])),fillp(SNL));c.restore();Pen(c,3.6).stroke(T,3.8,False,col=NIGHT.line)
        return
    if fh[2]<.3:                                                 # the same from high up: soft edges, no lines across everything
        st=300.;o_=cam.o@fh
        for kk in range(int(math.ceil((o_+500)/st)),int((o_+500)/st)+18):
            q=kk*st-o_;ss=np.linspace(-q*.9-400,q*.9+400,110);b=q+90*np.sin(ss*.0026+kk*2.3)+46*np.sin(ss*.0063+kk);X=cam.o[0]+fh[0]*b+cam.rh[0]*ss;Z=cam.o[2]+fh[2]*b+cam.rh[2]*ss;ok=(Z<-14)&(X>-1490)
            if ok.sum()<30: continue
            T=np.array([cam.p(x,0,z) for x,z in zip(X[ok],Z[ok])]);n_=len(T);d=20*cam.F/q
            for a,b_ in((.02+.10*hs(kk,3),.34+.10*hs(kk,4)),(.46+.06*hs(kk,5),.66+.12*hs(kk,6)),(.76,.97)):
                S_=T[int(n_*a):int(n_*b_)]
                if len(S_)>8: w_=np.sin(np.linspace(0,pi,len(S_)))[:,None]*np.array([[-.1,1.]])*d;c.drawPath(topath(np.vstack([S_,(S_+w_)[::-1]])),fillp(SNL,.9));c.drawPath(topath(np.vstack([S_,(S_-w_*.7)[::-1]])),fillp(SND,.30));Pen(c,3.).stroke(S_,3.,False,(.3,.3),col=SND)
        return
    for i,Z in enumerate(rows):
        dep=(np.array([cam.o[0],0,Z])-cam.o)@cam.f
        if dep<near: continue
        hw=1300*dep/cam.F+900;xc=cam.o[0]+cam.f[0]/max(.2,cam.f[2])*(Z-cam.o[2]) if cam.f[2]>.2 else cam.o[0];xs=np.linspace(xc-hw,xc+hw,110);h=amp*k*(.62+.38*np.sin(xs*.0031+i*1.7)+.30*np.sin(xs*.0083+i*2.9)+.16*np.sin(xs*.019+i*3.3));hi=min(1.,max(0.,(cam.o[1]-300)/700.));zz=Z+wave*hi*(np.sin(xs*.0024+i*2.3)+.5*np.sin(xs*.0061+i));w_=(np.c_[xs,h,zz]-cam.o)@cam.f;ok=w_>near
        if ok.sum()<4: continue
        T=np.array([cam.p(x,y,q_) for x,y,q_ in zip(xs[ok],h[ok],zz[ok])]);dn=np.array([-cam.r[1],cam.u[1]]);dn=dn/np.hypot(*dn);S=topath(np.vstack([T,(T+dn*2400)[::-1]]));c.drawPath(S,fillp(mix(SNC,SNL,.10+.22*((i*2)%3))));c.save();c.clipPath(S,doAntiAlias=True);d=13*cam.F/max(260.,dep);c.drawPath(topath(np.vstack([T,(T+dn*d+np.array([-6,0]))[::-1]])),fillp(SNL))
        for m in range(26):                                     # crumbs and hairs, so that one sees what it is
            x_,z_=xc-hw+2*hw*hs(m,i,1),Z-20-260*hs(m,i,2);q=np.array([x_,0,z_])-cam.o
            if q@cam.f>near*2: a,b=cam.p(x_,0,z_);r=(9+16*hs(m,i,3))*cam.k(x_,0,z_);Pen(c,2.6).stroke(cr([(a-r,b+r*.1),(a-r*.2,b-r*.4),(a+r*.7,b-r*.1),(a+r,b+r*.3)],False,5),max(1.6,min(4.,r*.12)),False,(.3,.5),col=SND,a=.8)
        c.restore();n_=len(T)
        if hi<.3: Pen(c,3.6).stroke(T,3.8,False,col=NIGHT.line)
        else: [Pen(c,3.4).stroke(T[int(n_*a):int(n_*b)],3.4,False,(.3,.3),col=SND) for a,b in((.08+.1*hs(i,3),.30+.1*hs(i,4)),(.46+.06*hs(i,5),.60+.12*hs(i,6)),(.76,.9)) if int(n_*b)-int(n_*a)>4]     # from high up a drift is a soft edge, not a line
def lens(c,fr,z=WARM,a=.55): S2.vignette(c,z,a)
# ------------------------------------------------------------------ the monster, as seen by somebody who is as high as its wheel
def lamp_(P,x,y,r,op,look,pup,on=1.,la=0.,w=None):
    """a lamp that looks down over the edge"""
    w=w or P.w;P.shape(ell(x,y,r*1.13,None,24),GUL,w);X=P.shape(ell(x,y,r,None,24),LA if on>.5 else '#77717E',w*.9)
    def ins():
        if on<=.5: P.line([(x-r*.5,y-r*.1),(x-r*.1,y-r*.55)],w*1.2,(.3,.3),GUL);return
        P.fill([(x-r*1.1,y+r*.40),(x,y+r*.60),(x+r*1.1,y+r*.34),(x+r*1.1,y+r*1.2),(x-r*1.1,y+r*1.2)],'#D9AE3E');pr=r*.30*pup;px,py=x+look[0]*(r-pr),y+look[1]*(r-pr*1.3);P.fill(ell(px,py,pr*.9,pr*1.3,16),INK);P.fill(ell(px+pr*.25,py-pr*.55,pr*.22,pr*.3,8),'#FBF7EE')
        if op>.01: yy=y-r+2*r*op;L=[(x-r*1.6,y-r*1.8,0),(x+r*1.6,y-r*1.8,0),(x+r*1.6,yy+la*r,0),(x,yy-r*.05),(x-r*1.6,yy-la*r,0)];P.fill(L,END);P.line([L[4][:2],L[3],L[2][:2]],w*1.2,(0,0))
    P.clip(X,ins)
def hose(c,Q,W_,w=5.4):
    """the neck, in picture coordinates: thick where it is near. Draw it before the motor, and the head over it"""
    P=Pen(c,w);Y=cr(Q,False,10);n=len(Y);Wd=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(W_)),W_)*.5;d=np.gradient(Y,axis=0);l=np.hypot(d[:,0],d[:,1])+1e-9;N=np.c_[d[:,1]/l,-d[:,0]/l];A,B=Y+N*Wd[:,None],Y-N*Wd[:,None];c.drawPath(topath(np.vstack([A,B[::-1]])),fillp(RU));P.stroke(A,w,False);P.stroke(B,w,False);g=0.
    for i in range(1,n-1):
        g+=l[i]
        if g>max(26.,Wd[i]*.42): g=0.;m=Y[i]+d[i]/l[i]*Wd[i]*.34;P.stroke(cr([tuple(A[i]),tuple(m),tuple(B[i])],False),w*.9,False,(.08,.08),RUL)
def monster_under(c,x,y,s,t,op=0.,lid=(.05,.05),la=(0.,0.),look=((0.,.6),(0.,.6)),pup=1.,lamp=1.,snarl=0.,rot=0.,w=5.4,neck_=None,breath=0.,grin=0.):
    """the head from below and in front: chin first, then teeth, then the nose, and last the lamps over the edge. op = how far the jaw hangs"""
    neck_ is not None and hose(c,*neck_,w);c.save()
    c.translate(x,y);c.rotate(math.degrees(rot));c.scale(s,s);P=Pen(c,w/s,None,3);J=170*op;b=8*breath
    # lamps, behind the edge of the forehead
    for i,(ex,ey,r) in enumerate(((-168,-330,112),(150,-322,100))): P.shape([(ex-r*.42,ey+r*.7),(ex+r*.42,ey+r*.7),(ex+r*.62,ey+r*1.7),(ex-r*.62,ey+r*1.7)],GU);lamp_(P,ex,ey,r,lid[i],look[i],pup,lamp,la[i])
    # the dark between the jaws
    P.shape([(-452,20,0),(-400,-70),(-230,-150),(0,-176),(230,-150),(400,-70),(452,20,0),(430,120+J),(240,60+J),(0,40+J),(-240,60+J),(-430,120+J)],MO)
    if op>.15:                                                   # the brush, far up
        X=[(-190,70+J*.7),(-150,-30+J*.35),(0,-56+J*.3),(150,-30+J*.35),(190,70+J*.7)];T=P.shape(X,'#A5323F',P.w*.9);P.clip(T,lambda:[P.stroke(np.array([(-240+i*52+(t*2.)%52,90+J),(-210+i*52+(t*2.)%52,-70)]),7./s if s>1 else 7.,False,(.1,.1),col='#E9D7A6') for i in range(10)])
    arch=lambda u,h,k=1.:(u*430*k,-150*(1-abs(u)**2.2)+18*abs(u)+h)                     # u -1..1 along the mouth
    for i in range(11):                                          # upper teeth
        u=-.88+i*.176;X,Y=arch(u,-6);hh=(66+18*(i%2))*(1-.35*u*u)*(.78+.22*max(snarl,op));P.shape([(X-24,Y-14,0),(X+24,Y-14,0),(X+15,Y+hh*.7),(X+2,Y+hh,0),(X-13,Y+hh*.7)],CREAM,P.w*.85)
    # lower jaw: from here one sees its underside
    top=[arch(u,56+J-30*abs(u)) for u in(-.92,-.6,-.3,0,.3,.6,.92)]
    for i in range(10): u=-.80+i*.178;X,Y=arch(u,64+J-30*abs(u));hh=(48+16*((i+1)%2))*(1-.3*u*u);P.shape([(X-21,Y+10,0),(X+21,Y+10,0),(X+13,Y-hh*.7),(X,Y-hh,0),(X-13,Y-hh*.7)],CREAM,P.w*.85)
    JW=[(-446,34)]+top+[(446,34),(466,120+J*.6),(408,238+J*.9+b),(250,318+J+b),(0,344+J+b),(-250,318+J+b),(-408,238+J*.9+b),(-466,120+J*.6)];X=P.shape(JW,RU);light2(c,X,'#1B1822',RUL,.55,.6,(-26,-34),(0,12));P.stroke(X,None,True)
    for h,k in((62,.80),(128,.60),(196,.36)): P.line([(-430*k,60+J*.8+h*.9),(-250*k,20+J+h*1.02),(0,0+J+h*1.05),(250*k,20+J+h*1.02),(430*k,60+J*.8+h*.9)],P.w*1.1,(.12,.12),RUL)
    # the nose: forehead and upper lip in one arch
    O=[(-486,26,0),(-500,-70),(-430,-206),(-250,-292),(0,-318),(250,-292),(430,-206),(500,-70),(486,26,0)];I=[arch(u,-8) for u in(.98,.66,.33,0,-.33,-.66,-.98)];H=P.shape(O+I,EN);light2(c,H,END,ENL,.45,.7,(22,-20),(0,9));lip=[arch(u,-46) for u in(-1.06,-.8,-.5,-.2,.2,.5,.8,1.06)];P.clip(H,lambda:P.fill([(-560,10)]+lip+[(560,10),(560,120,0),(-560,120,0)],END));P.stroke(H,None,True);P.stroke(cr(lip,False),P.w*.85,False,(.05,.05))
    for sd in(-1,1):
        P.line([(sd*34,-236),(sd*58,-250),(sd*80,-236)],P.w*1.3,(.2,.2));[P.line([(sd*(150+i*46),-262+i*16-8*snarl),(sd*(186+i*46),-268+i*22-14*snarl),(sd*(214+i*46),-246+i*26)],P.w*.95,(.4,.4)) for i in range(3)]
        P.shape(ell(sd*478,34,34),GUL);P.line([(sd*478-15,22),(sd*478+15,46)],P.w*1.1,(0,0))
    c.restore()
if __name__=='__main__':
    F=[]
    def go(cam,z,f,snow=False,**k): fr=Frame(z.deep);c=fr.c;room(c,cam,z,snow,**k);f(c,cam);lens(c,fr,z);F.append(np.ascontiguousarray(fr.arr()))
    go(Cam((1500,70,-2300),(1250,760,-600),1050,-5),WARM,lambda c,cam:monster_under(c,760,400,.95,0,neck_=([(340,1160),(430,960),(640,730),(760,490)],[70,110,190,300]),lid=(.2,.2)))
    go(Cam((1300,1500,-700),(1900,0,-1500),1150,4),WARM,lambda c,cam:(blot(c,cam,1900,-1500,130,60),stand(c,cam,1900,-1500).__enter__(),fluff(c,0,0,1.15,5.,-1,seed=1,look=(-.4,-.6),eye=(1.1,1.1)),c.restore()))
    go(Cam((1500,70,-2300),(1250,760,-600),1050,-5),NIGHT,lambda c,cam:None,True)
    go(Cam((600,560,-3200),(700,560,0),1600),WARM,lambda c,cam:(blot(c,cam,900,-1400,150,40),stand(c,cam,900,-1400).__enter__(),fluff(c,0,0,1.15,5.,1,seed=1),c.restore()))
    im=np.vstack([np.hstack([cv2.resize(f,(960,540),interpolation=cv2.INTER_AREA) for f in F[i:i+2]]) for i in(0,2)]);cv2.imwrite('/tmp/stage.jpg',im[...,::-1],[1,90])
