"""hr1b.py: through the pictures, and what was in the armour. Loaded by hr1.py"""
from hr1 import *
import hr1 as A_
LW_,LH=1240,900;LX,LY=620,820        # the sheet a figure is painted on, and where its feet are
def sheet_(f,w=LW_,h=LH,ox=LX,oy=LY):
    S=skia.Surface(w,h);c=S.getCanvas();c.clear(0);c.translate(ox,oy);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType).copy()
_R=np.random.RandomState(5)
def cells(w,h,n,seed):
    r=np.random.RandomState(seed);z=np.full((h//2,w//2),255,np.uint8);P_=np.stack([r.randint(0,w//2,n),r.randint(0,h//2,n)],1);z[P_[:,1],P_[:,0]]=0;_,l=cv2.distanceTransformWithLabels(z,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);return cv2.resize(l.astype(np.float32),(w,h),interpolation=cv2.INTER_NEAREST).astype(np.int32)
def once(f):
    m={}
    def g(*a):
        if a not in m: m[a]=f(*a)
        return m[a]
    return g
@once
def facets(k):
    l=cells(LW_,LH,130,20+k);n=l.max()+1;r=np.random.RandomState(40+k);dx=r.uniform(-30,30,n).astype(np.float32);dy=r.uniform(-26,26,n).astype(np.float32);tn=r.choice((168,205,235,255),n).astype(np.uint8);gy,gx=np.mgrid[0:LH,0:LW_].astype(np.float32);e=cv2.morphologyEx(l.astype(np.float32),cv2.MORPH_GRADIENT,np.ones((3,3)))>0
    return gx+dx[l],gy+dy[l],cv2.merge([tn[l]]*3),e
def lum(a): return cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY)
def premul(b,al): return np.dstack([cv2.multiply(b,cv2.merge([al]*3),scale=1/255.),al])
def lutc(P):
    """a scale of colours, dark to light"""
    L=np.zeros((256,1,3),np.uint8)
    for i in range(256):
        for v,cl in P:
            if i>=v: L[i,0]=[int(cl[j:j+2],16) for j in(5,3,1)]
    return L
def grad(a,P): return cv2.applyColorMap(lum(a),lutc(P))
@once
def crack(w,h,n,seed): l=cells(w,h,n,seed);return (cv2.morphologyEx(l.astype(np.float32),cv2.MORPH_GRADIENT,np.ones((3,3)))>0)
def s_med(a,t):
    b=np.minimum((a[...,:3]//36).astype(np.int16)*36+18,250).astype(np.uint8);b=np.minimum(b,a[...,3:]).astype(np.uint8);w=cv2.multiply(b,np.full_like(b,(168,226,250)),scale=1/255.);return np.dstack([w,a[...,3]])
def s_cub(a,t):
    X,Y,T,e=facets((t//5)%4);b=cv2.remap(a,X,Y,cv2.INTER_LINEAR);g=grad(b,((0,'#2A2028'),(40,'#5C4A52'),(80,'#7C5F4C'),(120,'#A9936F'),(165,'#C9B48A'),(210,'#EADCBC')));g=cv2.addWeighted(cv2.multiply(g,T,scale=1/255.),.62,cv2.multiply(b[...,:3],T,scale=1/255.),.45,0);al=b[...,3];g[e&(al>60)]=(38,28,42);return np.dstack([np.minimum(g,b[...,3:]),al])
@once
def dotmap(w,h,q,seed):
    r=np.random.RandomState(seed);cw,ch=w//q,h//q;I=np.zeros((h,w),np.float32);A=np.zeros((h,w),np.uint8)
    for j in range(ch):
        for i in range(cw):
            x,y=(i+.5+(.25 if j%2 else -.25))*q+r.uniform(-.12,.12)*q,(j+.5)*q+r.uniform(-.12,.12)*q;R=q*r.uniform(.46,.56);cv2.circle(I,(int(x),int(y)),int(R+1.5),float(j*cw+i),-1);cv2.circle(A,(int(x*8),int(y*8)),int(R*8),255,-1,cv2.LINE_AA,3)
    return I.astype(np.int32),A,cw,ch,r.randint(-26,27,(cw*ch,3))
def dots(a,q,seed=1,under=None):
    h,w=a.shape[:2];I,A,cw,ch,J=dotmap(w,h,q,seed);m=cv2.resize(a[:ch*q,:cw*q],(cw,ch),interpolation=cv2.INTER_AREA).reshape(-1,a.shape[2]).astype(np.int32)
    if a.shape[2]==4:
        ok=m[:,3]>96;al=np.maximum(m[:,3:],1);cl=np.clip(m[:,:3]*255//al+J,0,255);cl=np.where(ok[:,None],cl,0).astype(np.uint8);M_=np.where(ok[I],A,0).astype(np.uint8);return premul(cl[I],M_)
    cl=np.clip(m+J,0,255).astype(np.uint8)[I];u=np.full_like(a,under);k=cv2.merge([A]*3);return cv2.add(cv2.multiply(cl,k,scale=1/255.),cv2.multiply(u,255-k,scale=1/255.))
def s_dot(a,t):
    d=dots(a,8,1+(t//4)%2);b=a.copy();e=cv2.multiply(b,np.full_like(b,115),scale=1/255.);ia=255-d[...,3];return cv2.add(cv2.multiply(e,cv2.merge([ia]*4),scale=1/255.),d)
def s_wave(a,t):
    g=grad(a,((0,'#1E3158'),(44,'#24497C'),(78,'#5C8CB4'),(120,'#8FB4CC'),(172,'#F0E2C2')));b=a[...,:3].astype(np.int16);r=(b[...,2]-b[...,1]>70)&(b[...,2]>120);g[r]=(74,86,206);return np.dstack([np.minimum(g,a[...,3:]),a[...,3]])
@once
def halft(w,h):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);q=13.;u=(x+y)/q*pi*.707*1.;v=(x-y)/q*pi*.707;return ((np.sin(u)*np.sin(v)+1)*127).astype(np.uint8)
def s_pop(a,t,P=None):
    h,w=a.shape[:2];al=a[...,3];b=a[...,:3]
    if P: g=grad(a,P)
    else: hsv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV);hsv[...,1]=cv2.multiply(hsv[...,1],1.7);hsv[...,2]=cv2.multiply(hsv[...,2],1.25);g=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    l=lum(a);m=((l>70)&(l<200)&(halft(w,h)>168));g[m]=(g[m]*.62).astype(np.uint8);K=np.ones((3,3),np.uint8);o1=cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)));o2=cv2.dilate(o1,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));out=np.dstack([o2,o2,o2,o2]);ia=255-o1;out=cv2.add(cv2.multiply(out,cv2.merge([ia]*4),scale=1/255.),np.dstack([np.zeros((h,w,3),np.uint8),o1]));ia=255-al;return cv2.add(cv2.multiply(out,cv2.merge([ia]*4),scale=1/255.),np.dstack([np.minimum(g,a[...,3:]),al]))
GP=np.array([[int(c_[j:j+2],16) for j in(5,3,1)] for c_ in('#D8402F','#F2C832','#2B4FA0','#F4F0E4','#17131C','#F4F0E4','#D8402F','#F2C832','#2B4FA0')],np.int32);GK=np.array([[int(c_[j:j+2],16) for j in(5,3,1)] for c_ in('#B8474A','#E2A84A','#3C4FA0','#C2EADF','#1E1433','#FFFDF2','#D8505A','#EE8A3C','#9A7FC8')],np.int32)
def s_grid(a,t,q=20,rm=15):
    h,w=a.shape[:2];ch,cw=h//q,w//q;m=cv2.resize(a[:ch*q,:cw*q],(cw,ch),interpolation=cv2.INTER_AREA).astype(np.int32);al=m[...,3]>110;c_=m[...,:3]*255//np.maximum(m[...,3:],1);i=np.argmin(((c_[:,:,None]-GK[None,None])**2).sum(3),2);u=np.where(al,i,-1);g=GP[i].astype(np.uint8);o=np.zeros((h,w,4),np.uint8);big=cv2.resize(np.dstack([g,np.full((ch,cw),255,np.uint8)])*al[...,None].astype(np.uint8),(cw*q,ch*q),interpolation=cv2.INTER_NEAREST);o[:ch*q,:cw*q]=big;U=cv2.resize(u.astype(np.float32),(cw*q,ch*q),interpolation=cv2.INTER_NEAREST);e=cv2.morphologyEx(U,cv2.MORPH_GRADIENT,np.ones((7,7)))>0;o[:ch*q,:cw*q][e]=(28,19,23,255);sil=o[...,3];rim=cv2.subtract(cv2.dilate(sil,np.ones((rm,rm),np.uint8)),sil);o[rim>0]=(28,19,23,255);return o
@once
def wob(k,w,h): r=np.random.RandomState(70+k);n=lambda:cv2.resize(cv2.GaussianBlur(r.randn(h//20+2,w//20+2).astype(np.float32),(0,0),1.2),(w,h),interpolation=cv2.INTER_CUBIC)*16;gy,gx=np.mgrid[0:h,0:w].astype(np.float32);return gx+n(),gy+n()
@once
def hatch(k,w,h): r=np.random.RandomState(90+k);n=r.randn(h+w,w).astype(np.float32)[:h];n=cv2.warpAffine(cv2.GaussianBlur(r.randn(h//3,w//3).astype(np.float32),(0,0),14,sigmaY=.8),cv2.getRotationMatrix2D((w/6.,h/6.),38,3.4)+np.float32([[0,0,w/3.],[0,0,h/3.]]),(w,h),borderMode=cv2.BORDER_REFLECT);n/=n.std();g=r.randn(h,w).astype(np.float32)*.45;return np.clip(205+70*(n+g),60,255).astype(np.uint8)
def s_cray(a,t):
    h,w=a.shape[:2];X,Y=wob((t//3)%4,w,h);b=cv2.remap(a,X,Y,cv2.INTER_LINEAR);hh=hatch((t//3)%4,w,h);d=lum(b)<62;m=np.where(d&(b[...,3]>120),np.maximum(hh,215),hh).astype(np.uint8);r=cv2.multiply(b,cv2.merge([m]*4),scale=1/255.);un=cv2.multiply(b[...,3],.86);un4=cv2.merge([cv2.multiply(un,v/255.) for v in(232,244,250)]+[un]);ia=255-r[...,3];return cv2.add(cv2.multiply(un4,cv2.merge([ia]*4),scale=1/255.),r)
STY=[s_med,s_cub,s_dot,s_wave,s_pop,s_grid,s_cray]
def paperbg():
    def flat(c):
        F(c,blob([(-40,700,0),(400,650),(900,690),(1640,650,0),(1640,940,0),(-40,940,0)]),'#5FB04A');F(c,ell(1380,170,110,110),'#F7C62E');[ln(c,[polar((1380,170),i*pi/6,140),polar((1380,170),i*pi/6,210)],16,'#F7C62E') for i in range(12)];R4(c,190,380,330,310,'#D8503F');F(c,poly([(150,390),(355,220),(560,390)]),'#7A4A9A');R4(c,310,540,90,150,'#7A4A34');R4(c,220,430,80,80,'#8FD0F0');R4(c,410,430,80,80,'#8FD0F0')
        for x,cl in((680,'#E0509A'),(1180,'#F08A2E'),(1300,'#E0509A')): ln(c,[(x,740),(x,640)],12,'#3E8A3A');[F(c,ell(x+30*cos(i*1.05),630+30*sin(i*1.05),20,20),cl) for i in range(6)];F(c,ell(x,630,16,16),'#F7C62E')
        [F(c,ell(x+dx,y+dy,60,44),'#8FC4EE') for x,y in((760,170),(1080,280)) for dx,dy in((-50,0),(0,-26),(50,0))]
    S=skia.Surface(1600,900);c=S.getCanvas();c.clear(0);flat(c);a=s_cray(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType).copy(),0);o=np.full((900,1600,3),(232,244,250),np.uint8);return over_(o,a)
GAL=1960
@once
def pict(i):
    if i==6: return paperbg()
    if i==4:
        o=np.zeros((900,1600,3),np.uint8);return bitmap(lambda c:pop(c,0),0,0,1600,900,1.,.012,3)
    a=bitmap(ARTS[i] if i<4 else grid,0,0,1600,900,1.,.03,i+1)
    if i==0: m=crack(1600,900,900,3);a[m]=cv2.addWeighted(a,.8,np.zeros_like(a),0,0)[m];a=cv2.multiply(a,np.full_like(a,(225,244,255)),scale=1/255.)
    if i==2: a=dots(a,13,7,(84,92,150))
    return a
@once
def seg(i,lit):
    """a piece of the wall, 1960 wide, with picture i (or none) on it; the picture's corner at (0,90)"""
    def f(c):
        R4(c,-400,-10,2800,1200,WLa);damask(c,-400,2400,0,1100)
        if i>=0:
            if i==6: c.save();R4(c,10,104,1600,900,'#1C1030',.35);R4(c,0,90,1600,900,'#FAF4E8');c.restore();[(F(c,ell(x,y,17,17),'#D8503F'),F(c,ell(x-5,y-5,6,6),'#FFB0A0')) for x,y in((30,122),(1570,122))]
            else: frame_(c,0,90,1600,900,None,44)
    a=bitmap(f,-180,0,GAL,1080,1.,.025,30+i)
    if not lit: a=night(a)
    if i>=0 and i!=6: a[90:990,180:1780]=pict(i)
    if i==6: a[90:990,180:1780]=pict(i);[(cv2.circle(a,(180+x,y),17,(63,80,216),-1,cv2.LINE_AA),cv2.circle(a,(175+x,y-5),6,(160,176,255),-1,cv2.LINE_AA)) for x,y in((30,122),(1570,122))]
    return a
FXK=[(L,-1330.),(P1,-150.)]+[(p,GAL*(i+1)-150.) for i,p in enumerate((P2,P3,P4,P5,P6,P7))]+[(TR,GAL*6+980.),(M,GAL*6+1200.)]
def fxat(t): 
    for (a,x0),(b,x1) in zip(FXK,FXK[1:]):
        if t<b: return lerp(x0,x1,(t-a)/float(b-a))
    return FXK[-1][1]
SCRX=1010
def starfish(c,x,y,r=26.,a=.3): p=blob([polar((x,y),a+i*pi/5,r*(1.25 if i%2==0 else .52)) for i in range(10)]);eg(c,p,7);F(c,p,'#F2803C');[F(c,ell(*polar((x,y),a+i*2*pi/5,r*.5),3,3),'#FFD08A') for i in range(5)];[F(c,ell(x+s_*6,y-2,4.4,5),'#FFFDF2') or F(c,ell(x+s_*6+1,y-1,2.2,2.6),IH) for s_ in(-1,1)]
def helmxy(q): H_=(q.get('h',(0,0))[0],-430+q.get('h',(0,0))[1]);return H_
def armour(c,q,t,lw=5.,star=True,parts=None):
    """with what the sea left on it"""
    knight(c,q,lw,t,parts=parts)
    if star and parts is None: h=helmxy(q);a=q.get('tilt',0.);p=add(h,rot((-20*1.,-52),a));starfish(c,q['at'][0]+p[0]*q.get('face',1),q['at'][1]+p[1])
MEY=((-24,-10,6.5),(-6,-12,7),(14,-9,6),(32,-12,6.5),(4,-2,5))
def gallery(t):
    fx=fxat(t);cx=int(fx-SCRX);o=np.zeros((H,W,3),np.uint8);ol=np.zeros((H,W,3),np.uint8);i0=(cx+180)//GAL
    for i in(i0,i0+1):
        j=i if 0<=i<=6 else -1;x0=i*GAL-180-cx;a,b=max(0,x0),min(W,x0+GAL)
        if a<b: o[:,a:b]=seg(j,0)[:,a-x0:b-x0];ol[:,a:b]=seg(j,1)[:,a-x0:b-x0]
    i=int((fx+300)//GAL);i=max(0,min(6,i));rx=fx-i*GAL;px0=i*GAL-cx            # the picture he is in, where he is in it
    if i==3 or (i0<=3<=i0+1):
        S=skia.Surface(1600,900);c=S.getCanvas();wave(c,t//2*2);w=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];X=3*GAL-cx;a,b=max(0,X),min(W,X+1600)
        if a<b: o[90:990,a:b]=ol[90:990,a:b]=w[:,a-X:b-X]
    if i==4:
        cl=int(clamp((rx+150)/1900.)*4);v=pop4(cl);X=px0;a,b=max(0,X),min(W,X+1600)
        if a<b: o[90:990,a:b]=v[:,a-X:b-X];ol[90:990,a:b]=v[:,a-X:b-X]
    M_=np.zeros((H,W),np.uint8);cv2.circle(M_,(SCRX-60,560),620,140,-1,cv2.LINE_AA);cv2.circle(M_,(SCRX-60,560),500,255,-1,cv2.LINE_AA);k=cv2.merge([M_]*3);o=cv2.add(cv2.multiply(ol,k,scale=1/255.),cv2.multiply(o,255-k,scale=1/255.))
    # them
    hop=-60*sin(pi*clamp((t-L)/float(P1-L)))*0;y=880;surf=0.;rt=0.
    if i==3 and 0<rx<1600: surf=-150*sin(pi*clamp(rx/1150.))**1.2;rt=Ch((0,-14.,1,'hold'),(P4+14,16.,10,'soft'),(P4+30,0.,8,'soft'))(t)
    y+=surf
    if i==5 and 0<rx<1600: y+=-70*abs(sin(rx/1600.*pi*4))
    tt=t//4*4 if i==0 else (t//2*2 if i in(1,2,4,5) else t//3*3 if i==6 else t)
    def real(c): carry(c,0,0,t,.92)
    def draw(c):
        if i==0: c.rotate(6*(1 if (t//4)%2 else -1));carry(c,0,-16*((t//4)%2),0,.92,halo=True,stiff=True)
        elif i==3:
            c.rotate(rt);carry(c,0,-46,t,.86);G=G_(c,5.);G.group([(blob([(-330,-150,0),(330,-150,0),(430,-196,0),(300,-10),(0,16),(-300,-10),(-390,-176,0)]),'#E8D9B4')],[(blob([(-420,-108,0),(440,-108,0),(300,40,0),(-300,40,0)]),'#8FB4CC'),(tube([(-420,-126),(0,-118),(440,-134)],[4,4,4]),IH)])
        elif i==4: carry(c,0,0,tt,.92,scarf=1.)
        else: carry(c,0,0,tt,.92)
    X=SCRX-LX;Y=int(y)-LY;inn=[max(0,px0),min(W,px0+1600)]
    def put_(a,clipx,cy0=0,cy1=H):
        xa,xb=max(clipx[0],X,0),min(clipx[1],X+LW_,W);ya,yb=max(cy0,Y,0),min(cy1,Y+LH,H)
        if xa<xb and ya<yb: o[ya:yb,xa:xb]=over_(o[ya:yb,xa:xb],a[ya-Y:yb-Y,xa-X:xb-X])
    lo,hi=X+150,X+LW_-150
    if inn[0]<inn[1] and hi>inn[0] and lo<inn[1]:
        a=sheet_(draw);st=STY[i](a,t);put_(st,inn,90,990)
    if inn[0]>lo or inn[1]<hi: a=sheet_(real);(inn[0]>lo) and put_(a,(0,inn[0]));(inn[1]<hi) and inn[1]>0 and put_(a,(inn[1],W))
    # it, on this side of things
    gap=max(math.exp(-((fx-(g*GAL-190))/330.)**2) for g in range(0,7));ku=(t-L)*.52;kx=230+250*gap;stp=abs(sin(ku));wet=t>=P4+24
    if t<P7+24:
        ex=EASE['fall'](clamp((t-P7-12)/12.));kx-=700*ex
        kq=dict(at=(0.,0.),c=(20+26*gap,-8*stp),h=(40+40*gap,-6*stp),tilt=.06+.10*gap,hl=(60+40*sin(ku)*(1-gap)+90*gap,-330-90*gap),hr=(140-40*sin(ku)*(1-gap)+80*gap,-330-120*gap),kl='offen' if gap>.4 else 'faust',kr='offen' if gap>.4 else 'faust',bl=1,br=1,eyes=MEY,plume=.9)
        spl=P4+16<=t<P4+32;
        def kn(c):
            armour(c,kq,t,5.,wet)
            if wet: [F(c,ell(x_+30*sin(x_),-470+((t*17+x_*31)%420),4,9),'#8FB4CC') for x_ in range(-90,110,36)]
        al=sheet_(lambda c:(c.scale(1.5,1.5),kn(c)),1000,1080,420,1080+250-14*int(stp*2));al=night(al,.72);xa=int(kx)-420;a,b=max(0,xa),min(W,xa+1000);o[:,a:b]=over_(o[:,a:b],al[:,a-xa:b-xa])
        if P4+13<=t<P4+32:      # the sea doesn't mind about frames
            u=(t-P4-13)/19.;v=EASE['out'](clamp(u*2.6));f=clamp((u-.42)/.58)
            def sea(c):
                x0=max(60,px0-60);top=lerp(990,180,v)+1000*f*f;W_=blob([(-40,1100,0),(-40,top+180),(120,top+60),(300,top),(470,top+50),(560,top+170),(700,top+330),(820,1100,0)]);eg(c,W_,8,'#1E3158');F(c,W_,'#24497C');inside(c,W_,lambda:[crv(c,[(-40,top+260+j*90),(180,top+150+j*90),(360,top+110+j*90),(560,top+240+j*90),(700,top+420+j*90)],17,'#8FB4CC') for j in range(7)]);R=random.Random(3);[F(c,ell(60+j*46+R.uniform(-20,20),top+20+abs(j-5.5)**1.8*7+R.uniform(-30,20)-90*sin(pi*clamp(u*1.4))*R.random(),q_,q_),'#FBF6E6') for j in range(13) for q_ in(26,15,9)]
            o=over_(o,layer(sea,skia.Matrix()))
    if t>=TR-4:                 # it was only paper
        u=(t-TR+4)/float(M-TR+4);rr=random.Random(2)
        def rip(c):
            P_=[polar((SCRX,560),k*2*pi/26,(90+1500*EASE['fall'](clamp(u*1.05)))*(1 if k%2 else .72+.1*rr.random())) for k in range(26)];p=poly(P_);c.save();c.clipPath(p,True);F(c,rrect(0,0,W,H,0),'#1B1236');c.restore();[F(c,poly([P_[k],add(P_[k],polar((0,0),k*2*pi/26+.4,150*(1+u))),P_[(k+1)%26]]),('#FFFDF6','#E6DCCB')[k%2]) for k in range(0,26,2)]
        o=over_(o,layer(rip,skia.Matrix()))
        o=over_(o,layer(lambda c:(c.translate(SCRX,y-330),c.scale(1+.9*u,1+.9*u),c.translate(0,330),carry(c,0,0,t,.92)),skia.Matrix()))
    if t<L+3: o=cv2.multiply(o,np.full_like(o,int(255*(t-L+1)/3.)),scale=1/255.)
    return o
@once
def pop4(k):
    a=bitmap(lambda c:pop(c,k),0,0,1600,900,1.,.012,3)
    def burst(c): F(c,poly([polar((800,450),i*pi/15,1400 if i%2 else 300) for i in range(30)]),('#FFFFFF','#FFF3A0','#FFF3A0','#FFD0E8')[k%4],.34)
    return over_(a,sheet_(burst,1600,900,0,0))
# ================================================================== back on the floor
PX,PY=-330.,300.
def paper(c,torn=True):
    R4(c,PX+6,PY+8,300,190,'#1C1030',.35);R4(c,PX,PY,300,190,'#FAF4E8');R4(c,PX,PY+140,300,50,'#5FB04A',.7);R4(c,PX+36,PY+78,62,62,'#D8503F',.8);F(c,poly([(PX+28,PY+80),(PX+67,PY+44),(PX+106,PY+80)]),'#7A4A9A',.8);F(c,ell(PX+262,PY+34,20,20),'#F7C62E');[F(c,ell(PX+x,PY+7,5,5),'#D8503F') for x in(8,292)]
    if torn: P_=[polar((PX+176,PY+100),k*2*pi/18,(76 if k%2 else 54)) for k in range(18)];F(c,poly(P_),'#2A1838');[F(c,poly([P_[k],add(P_[k],(6,26)),P_[(k+1)%18]]),'#FFFFFF') for k in range(0,18,2)]
def bits(c,x,y,t,t0,n,pal,seed=1,sp=1.,sq=False):
    u=t-t0;r=random.Random(seed)
    if 0<=u<26:
        for i in range(n):
            a=r.uniform(-2.8,-.3);v=r.uniform(9,24)*sp;X,Y=x+v*cos(a)*u,min(FL+30+r.uniform(-10,40),y+v*sin(a)*u+.95*u*u);z=r.uniform(6,14)*(1 if u<18 else (26-u)/8.);cl=pal[i%len(pal)]
            if sq: p=rrect(X-z,Y-z,2*z,2*z,0);eg(c,p,4);F(c,p,cl)
            else: F(c,ell(X,Y,z*.8,z*.8) if i%2 else poly([polar((X,Y),u*.3+k*2.1,z) for k in range(3)]),cl)
def styled(o,f,x,y,k,cx,cy,fn,t):
    """one of them, still in the manner of"""
    a=fn(sheet_(f,900,900,450,820),t);m=np.float32([[k,0,(x-cx)*k+960-450*k],[0,k,(y-cy)*k+540-820*k]]);return over_(o,cv2.warpAffine(a,m,(W,H),flags=cv2.INTER_AREA))
def crop_facets(): pass
def s_cub9(a,t):
    X,Y,T,e=facets((t//6)%4);X,Y,T,e=X[:900,:900],Y[:900,:900],T[:900,:900],e[:900,:900];b=cv2.remap(a,X,Y,cv2.INTER_LINEAR);g=cv2.multiply(b[...,:3],T,scale=1/255.);g=cv2.addWeighted(g,.75,cv2.multiply(grad(b,((0,'#2A2028'),(60,'#7C5F4C'),(130,'#C9B48A'),(200,'#EADCBC'))),T,scale=1/255.),.3,0);al=b[...,3];g[e&(al>60)]=(38,28,42);return np.dstack([np.minimum(g,b[...,3:]),al])
def heap(t):
    """bits of it stick"""
    cam=(1.28,-60.,590.);k,cx,cy=cam;l=lambda x,y,r:(x,y,r);clean=t>=CLEAN;sh=SHAKE<=t<CLEAN;X0=dict(ghost=-430.,mila=10.,otto=190.,pim=330.)
    dly=dict(ghost=0,mila=2,otto=4,pim=6);yy=FL+34
    def pose(w):
        u=clamp((t-M-dly[w])/9.);x=lerp(PX+170,X0[w],u);y=lerp(PY+190,yy,u*u)-170*sin(pi*u)*(1-u*.3);sq=lerp(1.24,1.,EASE['pop'](clamp((t-M-dly[w]-9)/6.))) if u>=1 else 1.;return x,y,u,sq,lerp(.28,1.,u**.8)
    look=t>=LOOKM and t<SHAKE;hear=t>=MK
    def q_(w):
        u=pose(w)[2];b=dict(px=.6 if look else 0.,brow=.6 if look else (1.2 if u<1 else .3),m=ME(12,.7 if u<1 else .0,-.5 if look or u<1 else -.1))
        if look: b.update({'mila':dict(py=.7,nod=.4,hl=(-60.,-250.),hr=(70.,-250.),kl='offen',kr='offen'),'otto':dict(px=-.8,yaw=-.5),'pim':dict(px=-.7,py=-.7,yaw=-.5,m=ME(14,.7,1.,0,1)),'ghost':dict(px=.7,yaw=.4)}[w])
        if sh: s_=sin(t*2.6+len(w));b.update(lid=(1.,1.),c=(16*s_,0),h=(-26*s_,4),m=ME(12,.0,-.2),brow=0.);w!='ghost' and b.update(tilt=.22*s_)
        if clean and not hear: b.update(m=ME(15,0,.7),lid=(.3,.3),brow=.4)
        if hear: b.update(yaw=-.7,px=-1.,brow=1.,m=ME(9,0,-.3,0))
        if w=='ghost': b.pop('c',0);b.pop('h',0);b.update(lean=.12*sin(t*2.6) if sh else 0.,wind=sin(t*2.6) if sh else 0.)
        return b
    def one(c,w): 
        x,y,u,sq,zs=pose(w);c.save();c.scale(sq*zs,zs/sq);b=q_(w);ghost(c,{'at':(0.,0.),'hl':(-130.,-200.),'hr':(140.,-200.),**b},5.,t) if w=='ghost' else fig(c,w,{'at':(0.,0.),**b},t);c.restore()
    ropeq=t>=ROPE
    o=put('halld',k,cx,cy);o=over_(o,layer(lambda c:(paper(c),[spot(c,pose(w)[0],yy+2,r) for w,r in(('ghost',110),('mila',56),('otto',84),('pim',40))]),mtx(*cam)))
    fn=dict(ghost=s_pop,mila=lambda a,t:s_grid(a,t,15,7),otto=s_cub9,pim=lambda a,t:s_dot(a,t))
    for w in('ghost','mila','otto','pim'):
        x,y,u,sq,zs=pose(w)
        if clean or (sh and (t+len(w))%4<2):
            def f(c,w=w,x=x,y=y):
                c.save();c.translate(x,y);one(c,w);c.restore()
            if w=='otto' and ropeq:
                def f(c,x=x,y=y):
                    v=EASE['soft'](clamp((t-ROPE)/6.));q=dict(at=(x,y),yaw=-.6,px=-1.,brow=-.3,m=ME(10,0,-.2),hr=(lerp(70,96,v),lerp(-150,-270,v)) if t<ROPE+5 else (lerp(96,60,clamp((t-ROPE-5)/4.)),-230.),kr='griff',br=1);oo=fig(c,'otto',q,t)
                    if t>=ROPE+4: h=add((x,y),oo[1][0]);coil(c,h[0],h[1]+26)
            o=over_(o,layer(f,mtx(*cam)))
        else: o=styled(o,lambda c,w=w:one(c,w),x,y,k,cx,cy,fn[w],t)
    def fr_(c):
        bits(c,PX+170,PY+110,t,M,22,('#FFFDF6','#E6DCCB','#5FB04A'),3,1.1);bits(c,X0['ghost'],yy-260,t,SHAKE,30,('#FFFFFF','#EF5AA0','#4FC3E8','#F7D23E'),5);bits(c,X0['mila'],yy-240,t,SHAKE,18,('#D8402F','#F2C832','#2B4FA0','#F4F0E4'),6,.9,True);bits(c,X0['otto'],yy-200,t,SHAKE,24,('#A9936F','#7C5F4C','#4F5A66','#C9B48A'),7);bits(c,X0['pim'],yy-90,t,SHAKE,30,('#F6B48E','#6FA8D0','#8FBF6A','#9A7FC8'),8,.8)
        if hear: [crv(c,[(x,FL-10),(x-16,FL+14),(x,FL+38)],6,'#FFE76A',clamp(1-(((t-MK)%9)/9.))) for x in(-690+((t-MK)%9)*9,-664+((t-MK)%9)*9)]
    o=light(o,lamps([((0-cx)*k+960,(FL-240-cy)*k+540,560*k)]));return over_(o,layer(fr_,mtx(*cam)))
def coil(c,x,y,cl='#E2C48A'): [ (eg(c,ell(x,y+i*7,30,15),13),eg(c,ell(x,y+i*7,30,15),7,cl)) for i in range(4)]
def ropel(c,P,w=8.,cl='#E2C48A'): crv(c,P,w+6);crv(c,P,w,cl)
def trap(t):
    if t<CRASH: cam=(1.05,300.,580.)
    else: cam=(1.05,Ch((0,300.,1,'hold'),(CRASH+2,1880.,STOPR-CRASH-2,'soft'))(t),580.)
    up=EASE['pop'](clamp((t-TRIP+5)/4.));mx_,my_=520.,FL-66;ox_,oy_=120.,FL+176
    u=clamp((t-N)/float(TRIP-N));kx=lerp(-760,392,u);fl,fr,b=stride(kx,320.,80.,34.);v=clamp((t-TRIP)/float(CRASH-TRIP))
    q=dict(at=(kx+230*v,FL+50-22*b-60*sin(pi*v)),fl=fl if t<TRIP else (-60.,-30.,.8),fr=fr if t<TRIP else (10.,-70.,.9),c=(30,-8*b),h=(58,-6*b),tilt=.08,hl=(60+60*sin(kx/50.),-330.) if t<TRIP else (120.,-300.),hr=(150-60*sin(kx/50.),-330.) if t<TRIP else (170.,-350.),kl='offen',kr='offen',bl=1,br=1,plume=1.,eyes=MEY)
    lkm=t>=N+4
    def g(c):
        fig(c,'mila',dict(at=(mx_,my_),face=-1,yaw=.6,px=.9,brow=-.3,m=ME(10,0,-.1),c=(-20*up,6),h=(-26*up,8),hl=(-20.,-150.),hr=(30.,-150.),kl='faust',kr='faust',ang=.4),t) if t<CRASH+22 else None
        if t<CRASH:
            c.save();c.translate(q['at'][0],q['at'][1]);c.rotate(74*v*v);c.translate(-q['at'][0],-q['at'][1]);spot(c,kx+230*v,FL+50,90) if v==0 else None;armour(c,q,t);c.restore()
        else:
            w=t-CRASH;X,Y=700.,FL+50;by=lambda vx,vy,lim=0.:(vx*min(w,16)*(1-min(w,16)/40.),min(lim,vy*w+1.15*w*w));pr={}
            for n,vx,vy,lim,ro in(('ll',-7,-15,0,1.5),('lr',10,-19,4,-1.7),('al',-14,-22,166,2.6),('ar',17,-24,170,-2.4),('body',4,-14,196,1.45)): dx,dy=by(vx,vy,lim);pr[n]=(dx,dy,ro*clamp(.62+.38*w/9.))
            pr['helm']=None;spot(c,X,Y+4,150);knight(c,dict(at=(X,Y),hl=(-90.,-200.),hr=(90.,-200.)),5.,t,parts=pr)
            hx=lerp(760,1890,1-(1-clamp(w/float(STOPR-CRASH-2)))**1.7);hy=FL+42-46-120*max(0,sin(pi*clamp(w/7.)))-44*max(0,sin(pi*clamp((w-7)/6.)))*(w>=7)-14*max(0,sin(pi*clamp((w-13)/4.)))*(w>=13);a=(hx-1890)/52.
            spot(c,hx,FL+44,52);helm(c,hx,hy,a,0.,MEY,t,1.,5.,.6);p=add((hx,hy),rot((-20,-52),a));starfish(c,p[0],p[1],a=.3+a)
        if t<CRASH+22:
            sl=1-up;mhx,mhy=mx_-30,my_-150;ohx,ohy=ox_+96,oy_-140;ropel(c,[(mhx,mhy),((mhx+ohx)/2-0,(mhy+ohy)/2+90*sl+6),(ohx,ohy)] if t<TRIP+3 else [(mhx,mhy),((mhx+ohx)/2+60,(mhy+ohy)/2+60),(ohx,ohy)],8)
            c.save();c.translate(ox_,oy_);c.scale(1.15,1.15);fig(c,'otto',dict(at=(0.,0.),yaw=.2 if t<TRIP-5 else .6,px=-.9 if t<TRIP-7 else .9,brow=-.3 if t<TRIP else 1.,m=ME(10,0,-.1) if t<TRIP else ME(13,.6,.4),c=(-18*up,4),h=(-26*up,6),hl=(54.,-126.),hr=(82.,-120.),kl='faust',kr='faust',bl=1,br=1),t);c.restore()
        CRASH<=t<CRASH+4 and [ln(c,[polar((720,FL),a_,120+30*(t-CRASH)),polar((720,FL),a_,190+44*(t-CRASH))],9,'#FFF6DC') for a_ in(-2.7,-2.2,-1.6,-1.,-.45)]
    lx=300 if t<CRASH else cam[1]+20;return scene('halld',cam,g,[(lx,FL-220,620)],sk=shk(t,((CRASH,16),(CRASH+13,5))))
# ================================================================== ten
HX_=1890.;HY_=FL+42-46.;MS=.62
MORD=[0,1,2,1,0,2,0,1,2,0]
def mslot(i): return 1770.-i*52.,FL+40+(6 if i%2 else -8)
def gang(c,t,look,q=None,x0=2010.,skip=()):
    """at the right of whatever it is, looking"""
    q=q or {};b=dict(face=-1,yaw=.5,px=.8);D_=dict(ghost=(x0+470,FL+20,dict(brow=1.1,m=ME(11,0,-.4),hl=(-130.,-200.),hr=(130.,-190.),py=.4)),mila=(x0+290,FL+8,dict(brow=(.2,.7),m=ME(11,0,-.1),py=.4,hl=(-40.,-216.),hr=(56.,-210.),kl='faust')),otto=(x0+150,FL+26,dict(m=ME(12,.0,-.1),py=.5,brow=.5)),pim=(x0+30,FL+40,dict(m=ME(11,.2,.8,0,1),py=.4,brow=.4)))
    for w in('ghost','mila','otto','pim'):
        if w in skip: continue
        x,y,d=D_[w];d={'at':(x,y),**b,**d,**q.get(w,{})};spot(c,d['at'][0],y+4,dict(ghost=110,mila=52,otto=80,pim=38)[w]);ghost(c,d,5.,t) if w=='ghost' else fig(c,w,d,t)
def helmsc(t):
    cam=(1.42,Ch((0,1960.,1,'hold'),(TEN,1830.,24,'soft'))(t),Ch((0,640.,1,'hold'),(TEN,650.,24,'soft'))(t));kn=O+4<=t<VISO and (t//3)%2;vis=EASE['pop'](clamp((t-VISO)/5.));out=t>=TEN;up_=SAL<=t
    arrive=EASE['out'](clamp((t-O+2)/9.));lq=dict(pim=dict(at=(2010+70*(1-arrive),FL+40),c=(6*arrive,2),h=(14*arrive,6),hr=(46.,-140.) if t<VISO else (34.,-60.),kr='griff',ar=-1.6,br=1,big=1. if t<VISO else 0.),otto=dict(at=(2160+90*(1-arrive),FL+26)),mila=dict(at=(2300+110*(1-arrive),FL+8)),ghost=dict(at=(2480+160*(1-arrive),FL+20),yaw=.6,hl=(-60.,-216.),hr=(70.,-216.),kl='griff',kr='griff',lid=(0,0),m=ME(10,0,-.5)))
    if out: lq['otto'].update(m=ME(13,.6,.2),brow=1.);lq['mila'].update(m=ME(9,.4,0.),brow=(.5,1.2));lq['ghost'].update(brow=.6,m=ME(10,.4,0.))
    if up_: lq['ghost'].update(m=ME(15,0,.8),lid=(.3,.3));lq['mila'].update(m=ME(14,0,.7),brow=.4);lq['otto'].update(m=ME(16,.3,1.,0,1))
    def g(c):
        spot(c,HX_,FL+44,56);gang(c,t,0,lq);helm(c,HX_+(3 if kn else 0),HY_-(5 if kn else 0),0.,vis,MEY if t<VISO else ((-24,-10,6.5),)*(1 if t<TEN+18 else 0),t,1.,5.,.2);starfish(c,HX_-20,HY_-52)
        if out:
            for i in range(10):
                u=(t-TEN-i*1.8)/8.
                if u<0: continue
                u=min(1,u);x1,y1=mslot(9-i);x,y=lerp(HX_-34,x1,u),lerp(HY_+6,y1,u)-90*sin(pi*u);ar=((-36.,-96.),(54.,-100.)) if u>=1 else ((-34.,-84.),(50.,-84.));hd=up_ and u>=1;sm_=(9-i)==0;s_=MS*(.74 if sm_ else 1.);spot(c,x1,y1+2,30*u);mouse(c,x,y,s_,1,t,(.6,-.3),up=1.,arms=ar if (not up_ or (i+t//5)%1==0) and t<SAL+8 else ((0.,-36.),(24.,-38.)),cl=MORD[i],open_=.0)
    return scene('halld',cam,g,[(1980,FL-160,560)])
def eat(t):
    """so that's what it is about"""
    cam=(Ch((0,1.42,1,'hold'),(LINE-4,1.9,10,'soft'),(PNT+3,1.12,12,'soft'),(RUMB,1.3,10,'soft'))(t),Ch((0,1830.,1,'hold'),(LINE-4,1740.,10,'soft'),(PNT+3,1960.,12,'soft'),(RUMB,1980.,10,'soft'))(t),Ch((0,650.,1,'hold'),(LINE-4,745.,10,'soft'),(PNT+3,560.,12,'soft'),(RUMB,640.,10,'soft'))(t))
    if NOSE<=t<SLIP: return hug(t)
    tx,ty=1950.,FL+36;hh=60.;tw=t>=TOWER;fall=t>=SLIP;rm=t>=RUMB
    lq={w:dict(py=-.7,nod=-.4) for w in('ghost','mila','otto','pim')} if t>=PNT+4 and not rm else {w:dict(py=.4) for w in('ghost','mila','otto','pim')}
    for w,dx in(('ghost',210),('mila',210),('otto',200),('pim',200)): lq[w]['at']=({'ghost':2480,'mila':2300,'otto':2160,'pim':2010}[w]+dx*EASE['soft'](clamp((t-PNT)/12.)),{'ghost':FL+20,'mila':FL+8,'otto':FL+26,'pim':FL+40}[w])
    if rm:
        r=sin(t*1.7)*(t<RUMB+12);lq['otto'].update(hl=(-30.,-130.),hr=(34.,-128.),kl='flach',kr='flach',c=(3*r,0),m=ME(12,0,-.7),py=.8,nod=.3,brow=1.);lq['mila'].update(px=.9,brow=(.9,.2),m=ME(10,0,.4,.4));lq['ghost'].update(m=ME(10,0,-.6),brow=1.1);lq['pim'].update(px=.8,m=ME(10,0,-.4))
    def g(c):
        gang(c,t,0,lq)
        for i in range(10):
            n=9-i;x1,y1=mslot(n);s_=MS*(.74 if n==0 else 1.);cl=MORD[i]
            # n: place in the row, 0 = the smallest. In the tower it goes on top
            lv=i;u=EASE['soft'](clamp((t-TOWER-i*2)/7.));X,Y=lerp(x1,tx+5*sin(t*.35+i*.4)*(lv/9.),u),lerp(y1,ty-lv*hh,u)-(120*sin(pi*u) if u<1 else 0);up=1.;arms=None;lk=(.6,-.6);lid=0.
            if n==0 and t<TOWER: arms=((-2.,-40.),(48.,-112.)) if t>=PNT else ((0.,-36.),(24.,-38.));X+=40*EASE['soft'](clamp((t-LINE)/6.))
            elif t<TOWER: arms=((0.,-36.),(24.,-38.));lk=(.6,-.3)
            else: arms=((-34.,-98.),(48.,-98.)) if n else ((-30.,-96.),(52.,-96.))
            if n==0 and NOSE<=t<SLIP: X+=8*sin((t-NOSE)*1.3)*(t<NOSE+8)
            if fall:
                v=clamp((t-SLIP-(9-lv)*.4)/9.);Rn=random.Random(i);xe,ye=tx-150+i*32,FL+44+(8 if i%2 else -6);X,Y=lerp(tx,xe,v),lerp(ty-lv*hh,ye,v*v);up=1. if v<1 or rm else 0.;arms=((-38.,-84.),(54.,-84.)) if v<1 else None;lid=0. if v<1 else 0.;lk=(.0,.4)
                if n==0: lk=(.0,.6)
                if rm: arms=((6.,-34.),(20.,-32.));lk=(.4,.7);X+=1.5*sin(t*1.9+i)
            spot(c,X,(FL+44) if u<.2 or fall else ty+4,26,a=.3) if (lv==0 or u<.2 or fall) else None;mouse(c,X,Y,s_,1,t,lk,up=up,arms=arms,lid=lid,cl=cl,open_=1. if n==0 and TOWER+22<=t<NOSE else 0.)
        if rm and t<RUMB+13: [crv(c,[(x-20,y),(x-10,y-12+2*sin(t)),(x,y),(x+10,y+12),(x+20,y)],5,'#FFE76A') for x,y in((1880,FL-70),(2020,FL-76),(2360,FL-118),(2210,FL-66))]
    return scene('halld',cam,g,[(1980,FL-260,640)],sk=shk(t,((RUMB,5),(RUMB+6,5))))
def heart(c,x,y,r): p=skia.Op(skia.Op(ell(x-r*.55,y,r*.68,r*.68),ell(x+r*.55,y,r*.68,r*.68),skia.PathOp.kUnion_PathOp),poly([(x-r*1.12,y+r*.3),(x+r*1.12,y+r*.3),(x,y+r*1.6)]),skia.PathOp.kUnion_PathOp);eg(c,p,4);F(c,p,'#F0607E')
def hug(t):
    """at last. but it's flat"""
    a=t-NOSE;cam=(4.6,1950.,372.);bl=a<12;tk=14<=a<24;kn=tk and (a//3)%2;sad=a>=24
    def g(c):
        x,y=1922.,452.+4*max(0,a-24);mouse(c,x,y,1.05,1,t,(.8,-.2) if not sad else (-.2,.8),up=1.,happy=1. if bl else 0.,cl=MORD[9],lw=2.6,arms=((-8.,-96.),(64.,-58.)) if bl else ((58.,-56.) if tk and kn else (44.,-50.),) if not sad else ((8.,-34.),(26.,-32.)))
        kn and [ln(c,[polar((x+64,y-62),a_,8),polar((x+64,y-62),a_,17)],2.2,'#FFF6DC') for a_ in(-1.2,-.5,.2)]
        bl and [heart(c,x+16+i*30,y-124-8*i-a*1.6,6.5+2*i) for i in range(2)]
        mouse(c,x-6,y+70,1.05,1,t,(.2,-1.),up=1.,cl=0,lw=2.6)
    return scene('halld',cam,g,[(1960,400,620)])
def cheeser(c,x,y,s=1.,st=0):
    """no longer painted. (x,y): the middle of its foot. st: how much is gone"""
    c.save();c.translate(x,y);c.scale(s,s);G=G_(c,5.);b=poly([(-175,0),(175,0),(175,-162),(-175,-82)]);tp=poly([(-175,-82),(175,-162),(65,-202),(-135,-132)]);O_=skia.Op
    if st:
        bt=skia.Path();C_=((-190,-90,80),(-110,-150,60)) if st==1 else ((-190,-60,130),(-60,-170,110),(60,-215,60),(180,-190,62)) if st==2 else ((-150,-60,170),(20,-140,130),(180,-150,96),(60,-60,60))
        for X,Y,r in C_: bt=O_(bt,ell(X,Y,r,r),skia.PathOp.kUnion_PathOp)
        b=O_(b,bt,skia.PathOp.kDifference_PathOp);tp=O_(tp,bt,skia.PathOp.kDifference_PathOp)
    G.group([(b,'#F2C24A'),(tp,'#FBE08A')],[(ell(X,Y,r,r*.9),'#C98F2E') for X,Y,r in((-95,-42,20),(-5,-82,28),(85,-42,22),(125,-112,16),(-35,-22,12))]);c.restore()
def reach(t):
    """everybody looks at him"""
    cam=(Ch((0,1.5,1,'hold'),(NOD,1.22,12,'soft'))(t),Ch((0,2350.,1,'hold'),(NOD,2060.,14,'soft'))(t),Ch((0,560.,1,'hold'),(NOD,580.,14,'soft'))(t));fl_=EASE['soft'](clamp((t-NOD-2)/10.));me=MEQ2<=t<NOD;ar=EASE['soft'](clamp((t-ARM)/9.));pl=EASE['pop'](clamp((t-PLOP)/7.));tug=ARM+10<=t<PLOP
    gx,gy=lerp(2480,2290,fl_),lerp(FL+20,FL-120,fl_)+6*sin(t*.2);cx_,cy_=1952.,372.;hx,hy=lerp(-130,cx_+44-gx,ar),lerp(-200,cy_+16-gy,ar)
    if tug: hx+=10*sin(t*1.5)
    if t>=PLOP: hx,hy=lerp(cx_+44-gx,-210,pl),lerp(cy_+16-gy,-250,pl)
    q=dict(at=(gx,gy),face=1,yaw=-.3 if not me else .0,px=-.7 if t>=NOD or t<Q+6 else (0. if not me else .2),py=.3 if t<NOD else -.4,brow=.9 if t<NOD else .3,m=ME(10,0,-.4) if t<NOD else ME(11,0,.2) if t<PLOP else ME(17,.6,1.,0,1),hl=(hx,hy) if t>=ARM-2 else ((-20.,-300.) if me else (-130.,-200.)),kl='zeig' if me else ('griff' if t>=ARM else 'ruhe'),bl=1 if t<ARM else -1,hr=(130.,-190.) if t<PLOP else (-120.,-230.),kr='ruhe' if t<PLOP else 'griff',br=1,nod=.5*abs(sin((t-NOD)*.7)) if NOD<=t<ARM else 0.,wind=.3)
    if NOD<=t<NOD+6: q.update(lid=(.6,.6))
    ld=lambda x:dict(px=.95 if x<gx else -.9)
    def g(c):
        lk_=dict(mila=dict(at=(2620.,FL+8),yaw=.6,px=.9,m=ME(13,0,.7),brow=(.9,.3),py=-.2),otto=dict(at=(2740.,FL+26),yaw=.6,px=.9,m=ME(14,.3 if t>=PLOP else 0,.9 if t>=PLOP else .3),brow=.7,py=-.2),pim=dict(at=(2170.,FL+60),face=1,yaw=.6 if t<ARM else -.4,px=.9 if t<ARM else -.3,py=-.8,nod=-.4,m=ME(13,.5,1.,0,1),brow=.6))
        if t<ARM+1: pass
        gang(c,t,0,lk_,skip=('ghost','pim'))
        for i in range(10):
            xe,ye=1950-150+i*32,FL+44+(8 if i%2 else -6);s_=MS*(.74 if i==9 else 1.);mouse(c,xe,ye-(26*abs(sin((t-PLOP)*.5+i)) if t>=PLOP else 0),s_,1,t,(.8,-.8) if t<ARM else (.0,-1.),up=1.,arms=((6.,-34.),(20.,-32.)) if t<PLOP else ((-34.,-98.),(52.,-98.)),cl=MORD[i],open_=.9 if t>=PLOP else 0.)
        if t>=ARM+5:     # there's nothing on that board any more
            hole=t>=PLOP
        if t>=PLOP-1: patch(c)
        if t>=PLOP: w=lerp(.36,1.,pl);px_,py_=lerp(cx_,gx-190,pl),lerp(cy_+60,gy-150,pl);spot(c,2290,FL+44,90)
        else: spot(c,gx,FL+24,110-30*fl_)
        oo=ghost(c,q,5.,t)
        if t>=ARM+6 and t<PLOP+3:
            for k_ in range(2): e=((t-ARM-6+k_*7)%14)/14.;eg(c,ell(cx_+70,cy_+20,26+70*e,(26+70*e)*.8),4,'#F7DD8E',1-e)
        gang(c,t,0,lk_,skip=('ghost','mila','otto'))
        if False:
            c.save();c.clipRect(skia.Rect.MakeXYWH(SX,SY,cx_+76-SX,SH_));G=G_(c,.01);w_=oo[-1][0];h=(gx+w_[0],gy+w_[1]);F(c,ell(h[0]+10,h[1],32,26),'#7FA39A');F(c,ell(h[0]-14,h[1]-6,16,12),'#7FA39A');F(c,ell(h[0]-10,h[1]+12,16,10),'#5E857E');c.restore()
        if t>=PLOP: cheeser(c,px_,py_,w,0);G=G_(c,5.);G.group([(p,GH) for p in handp((px_+lerp(20,120,pl),py_-20),pi,'griff',1.25,1)]);PLOP<=t<PLOP+6 and [ln(c,[polar((cx_,cy_),a_,60+22*(t-PLOP)),polar((cx_,cy_),a_,110+34*(t-PLOP))],7,'#FFF6DC') for a_ in np.arange(0,6.2,.7)]
    return scene('halld',cam,g,[(lerp(2380,2190,fl_),FL-280,lerp(620,780,fl_))])
def patch(c):
    """the board without its cheese"""
    c.save();c.clipRect(skia.Rect.MakeXYWH(SX,SY,SW_,SH_));c.translate(SX,SY);c.scale(SW_/1600.,SH_/900.);c.clipRect(skia.Rect.MakeLTRB(630,330,1060,580));still(c,False);c.restore()
def feast(t):
    st=0 if t<FEAST+4 else 1 if t<FEAST+14 else 2 if t<FEAST+24 else 3;full=t>=FULL;pt=t>=HOLE;cam=(Ch((0,1.36,1,'hold'),(HOLE,1.12,12,'soft'))(t),2050.,Ch((0,700.,1,'hold'),(HOLE,570.,12,'soft'))(t));ch=lambda i:abs(sin(t*.75+i*1.3))
    def g(c):
        patch(c);cx_,cy_=1980.,FL+70
        # Hush behind, the others round it
        fz=lambda i:ME(11+3*sin(t*1.2+i),0,.2,.5*sin(t*1.2+i)) if not full else ME(16,0,.9);lidf=(.0,.0) if not full else (.45,.45)
        spot(c,2450,FL+40,130);ghost(c,dict(at=(2460.,FL+34),face=-1,yaw=.4,px=.6 if not pt else .2,py=.3 if not pt else -.7,m=fz(0),lid=lidf,brow=.3 if not pt else .8,hl=(-60.,-200.),hr=(90.,-210.-60*ch(0)*(not full)),kl='flach',kr='griff'),5.,t)
        spot(c,1610,FL+20,60);fig(c,'mila',dict(at=(1610.,FL+16),yaw=.5,px=.6 if not pt else .5,py=.3 if not pt else -.8,m=fz(1) if t<HOLE else ME(11,0,-.3),lid=lidf if t<HOLE else (0,0),brow=.3 if not pt else 1.,hl=(-34.,-190.),hr=(70.,-250.-30*ch(1)) if not full else ((60.,-190.) if not pt else (100.,-330.)),kr='griff' if not pt else 'zeig',ar=None if not pt else -.7,br=1),t)
        cheeser(c,cx_,cy_,1.05,st) if st<3 or not full else None
        [crumb(c,cx_-120+i*31,cy_+10+(i%3)*9,6,i) for i in range(9) if st>=1]
        spot(c,2265,FL+92,90);fig(c,'otto',dict(at=(2265.,FL+88),face=-1,yaw=.5,px=.6 if not pt else .4,py=.2 if not pt else -.7,fat=.7 if not full else .9,m=fz(2) if t<HOLE else ME(14,0,.3),lid=lidf,hl=(-50.,-130.),hr=(50.,-190.-40*ch(2)) if not full else (30.,-120.),kr='griff' if not full else 'flach',kl='flach'),t)
        id_=t>=IDEA;spot(c,1790,FL+104,40);fig(c,'pim',dict(at=(1790.,FL+100-(16*sin(pi*clamp((t-IDEA)/6.)) if id_ else 0)),yaw=.5 if not id_ else .3,px=.6 if not pt or id_ else .4,py=.2 if not pt else (-.7 if not id_ else .5),m=fz(3) if not pt else (ME(10,0,-.2) if not id_ else ME(16,.6,1.1,0,1)),brow=.3 if not id_ else -.2,hr=(50.,-100.-20*ch(3)) if not full else ((30.,-60.) if not id_ else (44.,-206.)),kr='griff' if not id_ else 'zeig',ar=None if not id_ else -1.5,br=1),t)
        for i in range(10):
            a=i/9.;x=1850+a*330+(8 if i%2 else 0);y=FL+(128 if i%2 else 108)+(0 if not full else 4);f=1 if x<cx_ else -1;s_=MS*(.74 if i==4 else 1.)*1.05;fa=(0.,.35,.7,1.)[st];mouse(c,x,y,s_,f,t,(.6,-.2),fat=fa,up=0. if not full else 1.,lid=0.,happy=1. if full or (t+i*3)%9<4 else 0.,arms=None if not full else ((4.,-34.),(26.,-32.)),cl=MORD[i],open_=0. if full else ch(i))
    return scene('halld',cam,g,[(2060,FL-120,700 if not pt else 800)])
# ================================================================== the morning after
def guard(c,x,y,s_,t,look=0.,sip=0.,lean=0.,stop=False,face=1,back=0.):
    """he has been here for thirty-one years"""
    c.save();c.translate(x,y);c.scale(face,1);G=G_(c,5.);fl,fr,b=stride(s_,150.,20.,30.) if not stop else ((-30.,0.,0.),(30.,0.,0.),0.);sway=0 if stop else 4*sin(2*pi*s_/150.);U_='#3F6C8A';UD='#2C4E6C';L=lambda X,Y:(X+lean*(-Y)*.6,Y-5*b)
    for f,sg in((fl,-1),(fr,1)): h=(sg*34,-150-5*b);G.group([(tube([h,((h[0]+f[0])/2+8,(h[1]+f[1])/2),(f[0],f[1]-14)],[24,20,17]),'#2E3A5E')]);G.group([(move(blob([(-20,-16,0),(-22,0,0),(40,0,0),(36,-14),(12,-24,0)]),f[0],f[1],f[2]),'#3A2436')])
    back_=lambda:None
    G.group([(tube([L(-64,-318),L(-92,-240),L(-76,-170)],[19,17,15]),U_)]);G.group([(p,'#E0A98A') for p in handp(L(-74,-164),1.6,'ruhe',1.1,1)])
    body=blob([L(-60,-344),L(0,-356),L(60,-344),L(84,-250),L(96,-170),L(0,-138),L(-92,-170),L(-82,-250)]);G.group([(body,U_)],[(blob([L(34,-370)+(0,),L(50,-250),L(44,-120)+(0,),L(160,-120)+(0,),L(160,-370)+(0,)]),UD),(tube([L(0,-350),L(4,-140)],[1.8,1.8]),IH)]+[(ell(*L(-10,-300+i*44),5,5),GD) for i in range(4)]);G.group([(blob([L(30,-300)+(0,),L(62,-300)+(0,),L(60,-276),L(46,-264)+(0,),L(32,-276)]),GD)],lw=3.4)
    H_=L(8+sway*.4,-420);hd=blob([(H_[0]-50,H_[1]-30),(H_[0],H_[1]-56),(H_[0]+50,H_[1]-30),(H_[0]+58,H_[1]+24),(H_[0]+20,H_[1]+62),(H_[0]-20,H_[1]+62),(H_[0]-56,H_[1]+24)]);G.group([(hd,'#E8B494')],[(ell(H_[0]+56,H_[1]+40,40,70),'#CF9478',.7)]);cx=H_[0]+16
    for sg in(-1,1): F(c,ell(cx+sg*17,H_[1]-8,15,16),'#FFFDF2');eg(c,ell(cx+sg*17,H_[1]-8,15,16),3.4);F(c,ell(cx+sg*17+6*cos(look*1.5)*.9,H_[1]-8+7*(-look),5.6,6.4),IH);crv(c,[(cx+sg*17-16,H_[1]-13-5*max(0,look)),(cx+sg*17,H_[1]-19-5*max(0,look)),(cx+sg*17+16,H_[1]-13-5*max(0,look))],5);crv(c,[(cx+sg*36,H_[1]-26-7*max(0,look)),(cx+sg*8,H_[1]-34-10*max(0,look))],8,'#8A8496')
    G.group([(blob([(cx-62,H_[1]+26),(cx-30,H_[1]+18),(cx,H_[1]+26),(cx+30,H_[1]+18),(cx+62,H_[1]+26),(cx+50,H_[1]+46),(cx+20,H_[1]+42),(cx,H_[1]+36),(cx-20,H_[1]+42),(cx-50,H_[1]+46)]),'#8A8496')],[(blob([(cx-64,H_[1]+38),(cx,H_[1]+32),(cx+64,H_[1]+38),(cx+40,H_[1]+60),(cx-40,H_[1]+60)]),'#6A6478')]);G.group([(ell(cx,H_[1]+14,14,12),'#D88A72')])
    G.group([(blob([(H_[0]-58,H_[1]-34,0),(H_[0]-66,H_[1]-84),(H_[0],H_[1]-104),(H_[0]+70,H_[1]-84),(H_[0]+60,H_[1]-34,0),(H_[0],H_[1]-46)]),UD)],[(blob([(H_[0]-70,H_[1]-54),(H_[0],H_[1]-66),(H_[0]+70,H_[1]-54),(H_[0]+66,H_[1]-30),(H_[0],H_[1]-42),(H_[0]-66,H_[1]-30)]),'#1E3550')]);G.group([(blob([(H_[0]-20,H_[1]-42,0),(H_[0]+60,H_[1]-40,0),(H_[0]+86,H_[1]-24),(H_[0]+30,H_[1]-30)]),'#1E3550')]);G.group([(ell(H_[0]+16,H_[1]-74,9,9),GD)],lw=3.)
    h=(lerp(96,cx+44-8,sip)+lean*150,lerp(-236,H_[1]+58,sip)-5*b);S=L(62,-316);e,w,_=ik(S,h,92,80,1,1.4);mug=(w[0]+16,w[1]-20);G.group([(tube([(mug[0]+18,mug[1]-10),(mug[0]+36,mug[1]),(mug[0]+18,mug[1]+14)],[5,5,5]),'#F3E6CC')]);G.group([(rrect(mug[0]-20,mug[1]-24,42,48,6),'#F3E6CC')],[(rrect(mug[0]-20,mug[1]-4,60,9,0),'#D8503F')]);G.group([(tube([S,e,w],[19,17,15]),U_)]);G.group([(p,'#E0A98A') for p in handp(w,-.4,'griff',1.1,1)])
    if sip<.5: [crv(c,[(mug[0]-6+i*12,mug[1]-32),(mug[0]-12+i*12+5*sin(t*.2+i),mug[1]-50),(mug[0]-4+i*12,mug[1]-68)],4,'#FFFFFF',.55) for i in range(2)]
    c.restore()
def full(c,wink=0.):
    c.save();c.clipRect(skia.Rect.MakeXYWH(SX,SY,SW_,SH_));c.translate(SX,SY);c.scale(SW_/1600.,SH_/900.);c.clipRect(skia.Rect.MakeLTRB(600,250,1100,590));still(c,False,10,wink);c.restore()
def sunny(c):
    for x in(330,2560): archwin(c,x,60,190,430,1);F(c,poly([(x+30,FL-96),(x+190,FL-96),(x+20,FL+300),(x-260,FL+300)]),'#FFF0B8',.75)
def morning(t):
    cl=GLEAN<=t<GOFF;s_=max(0,min(t,GSEE)-T_G)*15.+max(0,t-GOFF-2)*15.;x=1080.+s_ if t<GOFF+2 else 1080.+15.*(GSEE-T_G)+(t-GOFF-2)*15.
    if t<GLEAN or t>=GOFF:
        cam=(1.05,1720.,560.);lk=EASE['pop'](clamp((t-GSEE)/5.)) if t<GOFF else 0.
        def g(c): full(c);sunny(c);armour(c,KN0,t);spot(c,x,FL+44,100);guard(c,x,FL+40,s_,t,look=.9*lk,stop=GSEE<=t<GOFF+2,lean=.0,sip=0. if t<GOFF+4 else EASE['soft'](clamp((t-GOFF-4)/8.)))
        return scene('halld',cam,g)
    cam=(Ch((0,2.35,1,'hold'),(WINK-7,3.7,7,'soft'),(WINK+8,2.35,6,'soft'))(t),1965.,Ch((0,400.,1,'hold'),(WINK-7,372.,7,'soft'),(WINK+8,400.,6,'soft'))(t));u=EASE['soft'](clamp((t-GLEAN)/9.));bk=EASE['soft'](clamp((t-WINK-6)/5.));ww=WINK<=t<WINK+6
    def g(c): 
        full(c,1. if ww else 0.)
        if ww: hx,hy=SX+(860+34)*.35,SY+(406-52)*.3667;[ln(c,[polar((hx+4,hy),a_,18),polar((hx+4,hy),a_,28)],2.6,'#FFF6DC') for a_ in(-2.4,-1.8,-1.2)]
        c.save();c.translate(lerp(1540,1700,u)-24*bk,985);c.rotate(8*u-6*bk);guard(c,0,0,0,t,look=.7+.5*bk-.4*u,stop=True);c.restore()
    return scene('halld',cam,g)
def dawn(a,k=1.):
    g=np.zeros((H,W,3),np.uint8);y=np.linspace(0,1,H)[:,None];col_=np.dstack([lerp(70,120,y)*np.ones((H,W)),lerp(40,130,y)*np.ones((H,W)),lerp(60,215,y)*np.ones((H,W))]).astype(np.uint8);return cv2.addWeighted(cv2.add(a,cv2.multiply(col_,(.42,.42,.42,0)) if False else cv2.addWeighted(col_,.46*k,g,0,0)),1.,g,0,0)
WXN,WYN=1460.,410.
def window(c,q,t,k=1.):
    p=blob([(WXN-46,520,0),(WXN-46,360),(WXN,300),(WXN+46,360),(WXN+46,520,0)]);F(c,p,'#4A3A6A');c.save();c.clipPath(p,True);c.save();c.translate(WXN-13,594);c.scale(.46,.46);armour(c,dict(at=(0.,0.),**q),t,5.);c.restore();c.restore();ln(c,[(WXN,300),(WXN,520)],3.4,'#8A80AA');ln(c,[(WXN-46,466),(WXN+46,466)],3.4,'#8A80AA')
def ride(t):
    if V<=t<STOPW:
        cam=(4.2,WXN,408.);w=t>=WAVE2;vs=EASE['pop'](clamp((t-VISU)/5.));sw=sin((t-WAVE2)*.55) if w else 0.
        def g(c): window(c,dict(hr=(100.+15*sw,-400.) if t>=WAVE2-4 else (108.,-190.),kr='offen' if w else 'ruhe',ar=-pi/2+.25*sw if w else None,br=1,vis=vs,tilt=.12*sin(t*.2) if vs<=0 else -.05,eyes=()),t)
        return dawn(scene('front',cam,g),.8)
    # they ride away
    go=t>=SHOOT;u=clamp((t-SHOOT)/9.);x=lerp(760,1180,clamp((t-U)/float(STOPW-U))) if t<STOPW else lerp(1180,1230,clamp((t-STOPW)/20.)) if not go else 1230+1500*u**1.6;x2=x;d=(x-760)*(2.4 if not go else 1.4);wv=t>=WAVE1 and t<STOPW+2;th=sm(THIN,THIN+6,t);cam=(Ch((0,1.05,1,'hold'),(STOPW,1.42,1,'hold'),(SHOOT,1.1,8,'soft'))(t),Ch((0,1100.,1,'hold'),(STOPW,1050.,1,'hold'),(SHOOT,1240.,10,'soft'))(t),Ch((0,560.,1,'hold'),(STOPW,650.,1,'hold'),(SHOOT,560.,8,'soft'))(t))
    ws=sin(t*.6);fz=t>=STOPW
    def g(c):
        fdoor(c,0.);window(c,dict(hr=(100.+15*sin((t-WAVE2)*.55),-400.) if t>=V else (108.,-190.),kr='offen' if t>=V else 'ruhe',ar=-pi/2 if t>=V else None,br=1,vis=1. if t>=VISU else 0.),t)
        spot(c,x,FL+112,250,14);X=x+170 if False else x
        # he sits at the back, turned round
        gh=dict(yaw=-.2 if not fz else .0,px=-.1 if not fz else 0.,py=-.5 if not fz else 0.,hl=(-150.-40*ws,-470.) if wv else ((-150.,-450.) if fz and t<THIN+4 else (-120.,-240.)),kl='offen',al=-pi/2-.3*ws if wv else (-pi/2 if fz else None),bl=-1,hr=(120.,-200.),m=ME(17,.3,1.,0,1) if not fz else (ME(9,0,-.1) if t<THIN else ME(13,1.,-.5)),lid=(.2,.2) if not fz else (0,0),brow=.4 if not fz else (.8 if t<THIN else 1.8),eye=1. if t<THIN else 1.4,pr=1. if t<THIN else .55,a=.94-.6*th,scarf=1. if not go else 0.,shake=1. if THIN<=t else 0.)
        c.save();c.translate(x-330*ES*0-300*ES,FL+110-30);c.scale(ES,ES);ghost(c,dict(at=(-70.,10.),**gh),5.,t);c.restore();riders(c,x,FL+110,d,t,ES,5.,gx=4000.,gst=1.,lampq=dict(a=.0),stop=0. if go else .6)
        if go:
            [ln(c,[(x-300-i*70-200*u,FL-110+i*38),(x-190-i*40,FL-110+i*38)],6,'#C4BBD6',.8) for i in range(5)]
            if t<SCF+8:     # the scarf comes a moment later
                v=EASE['fall'](clamp((t-SCF)/6.));sx=lerp(1230-230,3200,v);sy=FL-120+4*sin(t);G=G_(c,3.6);G.group([(tube([(sx-52-60*v,sy+4),(sx-18-30*v,sy-8),(sx+18,sy+7),(sx+54,sy-5)],[12,13,13,11]),'#D8505A')],[(tube([(sx-40-40*v+i*22,sy-30),(sx-36-40*v+i*22,sy+30)],[5,5]),'#FBEBCB') for i in range(5)])
    o=dawn(scene('front',cam,g),.8)
    if t>=IRIS: r=lerp(1300,0,sm(IRIS,DK-2,t)**.8);k,cx,cy=cam;o=iris(o,(WXN-cx)*k+960,(395-cy)*k+540,max(r,0))
    return o
def part2(t):
    if t<M: return gallery(t)
    if t<N: return heap(t)
    if t<O: return trap(t)
    if t<P: return helmsc(t)
    if t<Q: return eat(t)
    if t<R_: return reach(t)
    if t<T_G: return feast(t)
    if t<U: return morning(t)
    return ride(t)
