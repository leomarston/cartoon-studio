"""stadt.py: the town in the evening. n: 0 the sun stands low on the right .. 1 it's night. python3 stadt.py -> /tmp/stadt.jpg"""
from tier import *
YG=960
def himmel(c,n=0.,su=0.,sx=1500,t=0,x0=-900,x1=2900):
    """su: how far the sun has gone down behind the houses"""
    M=lambda a,b:mixc(a,b,n);G=Pic(c)
    for y,a,b in((-1200,'#4A2E7E','#0C1034'),(120,'#8A3E86','#10153E'),(270,'#D2557E','#141A48'),(400,'#F5815A','#18204E'),(520,'#FFB45E','#1C2656'),(630,'#FFD88A','#202C60')): G.fill(R4(x0,y,x1-x0,2600),M(a,b))
    if n>.5: R=random.Random(4);[G.fill(ell(R.uniform(-300,2300),R.uniform(-300,560),z,z),'#C9D6FF',(n-.5)*2*(.5+.5*sin(t*.1+i))) for i in range(70) for z in(R.choice((2,2.8,3.8)),)]
    if su<1: y=560+su*260;[G.fill(ell(sx,y,k,k),'#FFF0B0',.16*(1-n)) for k in(330,230)];G.fill(ell(sx,y,150,150),mixc('#FFF3C0','#FF7A3A',su))
FA=(('#7A4478','#4E2A5A'),('#A85450','#6E3044'),('#3E6880','#28425E'),('#B0763E','#74462E'),('#5A5A92','#383868'))
def fern(c,X,n):
    """what stands behind, without lines"""
    M=lambda a,b:mixc(a,b,n);G=Pic(c)
    for v,y0,cl,sd,bw in((.12,700,M('#B8566E','#182050'),3,190),(.28,760,M('#8A3E6A','#141A44'),8,240)):
        o=X*v;k0=int((o-500)//bw)
        for k in range(k0,k0+int(3000/bw)+3):
            R=random.Random(k*13+sd);h=R.uniform(120,330);x=k*bw-o;G.fill(R4(x,y0-h,bw+2,900),cl);R.random()<.35 and G.fill(poly([(x+20,y0-h),(x+bw*.5,y0-h-70),(x+bw-20,y0-h)]),cl);R.random()<.4 and [G.fill(R4(x+bw*.6,y0-h-90,8,90),cl),G.fill(R4(x+bw*.6-24,y0-h-90,56,6),cl)]
HS=[];_r=random.Random(21);_x=-2600
for _i in range(40): _w=_r.choice((360,430,520,600));HS.append((_x,_w,_r.choice((430,520,610,700)),_r.randrange(5),_i));_x+=_w+(_r.choice((0,0,0,170)))
def haus(G,x,w,h,ci,i,n,hell):
    a,b=FA[ci];y=YG-60-h;R=random.Random(i*7);G.group([(R4(x,y,w,h+4),a)],[(R4(x,y,w*.34,h+4),b),(R4(x+w-16,y,16,h),mixc(a,'#FFB070',.55*(1-n)))]);G.group([(poly([(x-14,y+4),(x+w+14,y+4),(x+w+4,y-26),(x-4,y-26)]),mixc(a,'#1A1230',.45))],[(R4(x-20,y-30,w*.36,40),mixc(b,'#0A0818',.5))])
    nx=max(2,int(w/130));k=(w-40)/nx
    for r_ in range(int((h-190)//135)):
        for j in range(nx):
            fx,fy=x+20+k*(j+.5),y+44+r_*135;li=R.random()<.22+.3*n;G.group([(R4(fx-32,fy,64,88),'#2A2148' if not li else '!'+mixc('#FFD98A','#FFC24A',.5))],[(poly([(fx-32,fy),(fx+6,fy),(fx-20,fy+88),(fx-32,fy+88)]),'#1A1434' if not li else '!#F29A3A')],lw=3.,rand=False);G.fill(R4(fx-38,fy+88,76,8),mixc(a,'#F6D0A0',.3))
    # a shop
    sx=x+w*(.62 if i%2 else .34);G.group([(R4(sx-100,YG-198,200,140),'!'+mixc('#FFCF7A','#FFB23A',.4) if hell>0 else '#241C40')],[(poly([(sx-100,YG-198),(sx-20,YG-198),(sx-70,YG-58),(sx-100,YG-58)]),'!#F2943A' if hell>0 else '#1A1434')],lw=3.4,rand=False);n_=6;G.group([(poly([(sx-108,YG-236),(sx+108,YG-236),(sx+122,YG-190),(sx-122,YG-190)]),('#C93A4A','#2F8F8A','#D9862E')[i%3])],[(poly([(sx-108+216/n_*j,YG-236),(sx-108+216/n_*(j+1),YG-236),(sx-122+244/n_*(j+1),YG-190),(sx-122+244/n_*j,YG-190)]),'#E8D8C8') for j in range(1,n_,2)]+[(R4(sx-130,YG-240,90,60),'#1A1230',.3)],lw=3.4)
    dx=x+w*(.18 if i%2 else .80);G.group([(R4(dx-40,YG-206,80,150),mixc(b,'#1A1230',.3))],[(R4(dx-50,YG-210,34,160),'#140E28',.6)],lw=3.4)
def dachy(X,x):
    """how high the roof is there, or the ground"""
    for a,w,h,_,_ in HS:
        if a<=x+X<a+w: return YG-60-h-26
    return YG+20
def strasse(c,X=0.,n=0.,t=0,su=0.,hell=1.,hinten=None,lampen=(),sx=1500,kran=0):
    """X: how far along. lampen: [(x, on 0..1)], in the picture's own numbers + X"""
    himmel(c,n,su,sx,t);fern(c,X,n);hinten and hinten(c);G=Ab(c,4.2,n,None)
    c.save();c.translate(-X,0);[haus(G,*h_,n,hell) for h_ in HS if X-700<h_[0]+h_[1] and h_[0]<X+2700]
    M=lambda a,b:mixc(a,b,n);P=Pic(c);P.fill(R4(X-900,YG-58,3800,700),M('#9A5E78','#1E2350'));P.fill(R4(X-900,YG-58,3800,7),M('#FFC890','#3A4488'));P.fill(R4(X-900,YG+34,3800,700),M('#5E3E68','#161A40'));P.fill(R4(X-900,YG+28,3800,10),M('#C98A88','#2E3670'));k0=int((X-900)//300);[P.fill(poly([(k*300,YG+96),(k*300+150,YG+96),(k*300+120,YG+108),(k*300-34,YG+108)]),M('#F2C9A0','#3A4484')) for k in range(k0,k0+14)];[P.fill(poly([(k*150,YG-50),(k*150+3,YG-50),(k*150-50,YG+28),(k*150-54,YG+28)]),M('#7E4868','#181C44')) for k in range(k0*2,k0*2+28)]
    for x,an_ in lampen:                                         # its shadow is longer than itself
        if n<.9 and an_>=0: P.fill(poly([(x-10,YG-20),(x+12,YG-20),(x-640,YG+70),(x-720,YG+70)]),'#2A1448',.50*(1-n))
        an_>=0 and laterne(c,x,YG-14,0.,1.,an_,n)
    c.restore()
def wand(c,n=0.,hell=1.,t=0,cl='#D97A52',cd='#B85C48'):
    """a big empty wall. everything on it is shadow"""
    M=lambda a:mixc(a,'#141A48',n*(1-hell*.75));G=Pic(c);G.fill(R4(-900,-900,3800,3000),M(cl));R=random.Random(6)
    for j in range(-10,22):
        for i in range(-6,26):
            if R.random()<.30: G.fill(R4(i*118+(59 if j%2 else 0),j*50,110,42),M(cd if R.random()<.6 else '#E89468'),.7)
    [G.fill(R4(-900,j*50-5,3800,4),M('#A04E44'),.5) for j in range(-10,24)];G.fill(R4(-900,YG-10,3800,600),M('#8A4E66'));G.fill(R4(-900,YG-10,3800,8),M('#FFC890'))
def yard(c,n=0.,t=0,su=0.,schatten=1.,kranx=1420,ko=0.):
    """where they build. the crane, and its shadow right across everything. schatten: how much of that is left (from its foot on), ko: how far the crane has turned"""
    himmel(c,n,su,1750,t);fern(c,2300,n);G=Ab(c,4.2,n,GOLD if n<.5 else None);M=lambda a,b:mixc(a,b,n);P=Pic(c);k=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
    def gitter(a,b,w,cl,wd,m):
        d=(b[0]-a[0],b[1]-a[1]);l=hypot(*d);d=(d[0]/l,d[1]/l);q=(-d[1]*w,d[0]*w);k.setStrokeWidth(wd);k.setColor(col(cl));A_=lambda u,s:(a[0]+d[0]*l*u+q[0]*s,a[1]+d[1]*l*u+q[1]*s);S=[(A_(0,1),A_(1,1)),(A_(0,-1),A_(1,-1))]+[(A_(i/m,1 if i%2 else -1),A_((i+1)/m,-1 if i%2 else 1)) for i in range(m)];[c.drawLine(*map(float,x),*map(float,y),k) for x,y in S]
    for wd,cl in((17,G.ink),(9,M('#E8A83A','#2E3A78'))): gitter((kranx,YG-40),(kranx,-60),26,cl,wd,15);gitter((kranx+230,-30),(kranx-980,-30),22,cl,wd,20)
    G.group([(R4(kranx+150,-40,90,90),'#4E4A78')]);G.group([(R4(kranx-34,-20,70,76),'#D9862E')],[(R4(kranx-24,-6,44,34),'#2A2148')]);P.fill(R4(kranx-703,-20,5,260),M('#3A2A54','#0C1034'));G.group([(poly([(kranx-720,240),(kranx-682,240),(kranx-690,276),(kranx-712,276)]),'#D9862E')])
    for i in range(16): x=-500+i*190;G.group([(R4(x,YG-230,176,170),('#B0763E','#A06A3A')[i%2])],[(R4(x,YG-230,50,170),'#74462E'),(R4(x,YG-180,176,8),'#74462E'),(R4(x,YG-110,176,8),'#74462E')],lw=3.4)
    P.fill(R4(-900,YG-62,3800,800),M('#A8705E','#1A2050'));P.fill(R4(-900,YG-62,3800,6),M('#FFC890','#3A4488'));R=random.Random(9);[P.fill(poly([(x,y),(x+14,y-7),(x+26,y+2),(x+12,y+7)]),M('#8A5650','#141A42')) for x,y in((R.uniform(-600,2500),R.uniform(YG-40,YG+230)) for _ in range(70))]
    if schatten>0 and n<.9:                                      # lattice on the ground, lying towards us
        c.save();u=schatten;Z=lambda s:(lerp(kranx,-320,s),lerp(YG-40,YG+128,s));a,b=Z(0),Z(u)
        for w_,cl in((0,'#2A1448'),): gitter(a,b,20,cl,13,max(2,int(26*u)));
        if u>.62: k_=(u-.62)/.38;e=Z(.62);gitter((e[0]+40,e[1]-58),(lerp(e[0]+40,e[0]-330,k_),lerp(e[1]-58,e[1]+150,k_)),14,'#2A1448',11,max(2,int(9*k_)))
        c.restore()
    G.group([(blob([(120,YG+30,0),(190,YG-60),(330,YG-150),(420,YG-160),(560,YG-70),(660,YG+30,0)]),'#C98A5E')],[(blob([(60,YG+40,0),(160,YG-60),(330,YG-160),(360,YG-60),(300,YG+40,0)]),'#8A5648')])
if __name__=='__main__':
    L=[(300+X,1.) for X in(0,520,1040,1560)]
    I_=[cv2.resize(np.ascontiguousarray(board(f)),(960,540),interpolation=cv2.INTER_AREA) for f in(lambda c:strasse(c,0.,0.,3,lampen=L),lambda c:strasse(c,900.,1.,3,1.,0.),lambda c:yard(c),lambda c:wand(c))];cv2.imwrite('/tmp/stadt.jpg',np.vstack([np.hstack(I_[:2]),np.hstack(I_[2:])]))
