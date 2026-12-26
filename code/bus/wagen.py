"""wagen.py: buses one can walk round, and a street with depth. Every side is a drawing; a small lens puts them into the room.
x goes along the street, y down, z towards the pavement on the door's side. python3 wagen.py -> /tmp/wagen.jpg"""
from show import *
LG,BR_,HO=1900.,640.,730.                                       # how long, how wide, how high a bus is
FW,FH=760,820                                                   # its front as a drawing: 60 .. 700, the road at 808
def front(c,P=PAL,q=None,t=0):
    """a bus looks at us. lid: how far its lamps are closed (-: wide open), ang: angry. maul: the grille. The driver: there's always something in the way of his face"""
    q={**dict(lid=0.,ang=0.,maul=0.,fahrer=True,wi=0.,px=0.,py=0.,spiegel=0.,licht=1.,pup=0,backe=0.,drin=()),**(q or {})};G=Pic(c,7.,ink=IK);bl=P.get('bl',P is NACHT)
    for sg in(-1,1): G.group([(rrect(380+sg*232-52,700,104,108,18),'#1D1746')])
    G.group([(blob([(64,720,0),(56,420),(70,170),(110,96),(200,76),(560,76),(650,96),(690,170),(704,420),(696,720,0)]),P['a'])],[(R4(0,430,760,330),P['b']),(R4(0,640,760,120),P['bd']),(R4(0,424,760,20),P['st']),(blob([(0,40,0),(130,60),(110,300),(124,800,0),(0,800,0)]),P['sh'],.5),(tube([(150,100),(610,100)],[8,8],False),P['di'])])
    sch=rrect(112,150,536,240,44);G.group([(sch,P['li'] if bl else '#3B5F78')],lw=8)
    def innen_():
        G.fill(R4(100,140,560,260),P['li'] if bl else '#FFE9A0');G.fill(R4(100,330,560,80),P['lid'])
        if q['fahrer'] and not bl: G.group([(blob([(250,420,0),(262,330),(330,300),(430,300),(498,330),(510,420,0)]),'#2E7F86'),]);G.group([(ell(380,262,54,64),'#F0BC93')],[(ell(346,270,36,70),'#C98A72')]);G.group([(blob([(318,232,0),(312,196),(380,182),(448,196),(442,232,0)]),'#2E7F86')],[(tube([(316,226),(444,226)],[8,8],False),'#1E1B33')]);G.group([(rrect(296,226,168,64,16),'#3A2F5E')],[(rrect(306,236,148,44,10),'#8FC4D0')])      # of course
        [f(c) for f in q['drin']]
        G.fill(poly([(480,140),(560,140),(470,400),(390,400)]),'#FFFFFF',.28 if not bl else .08)
    G.clip(sch,innen_);c.drawPath(sch,skia.Paint(AntiAlias=True,Color=col(IK),Style=skia.Paint.kStroke_Style,StrokeWidth=8))
    for sg in(-1,1): b=(380+sg*110,398);a=-pi/2-sg*(.42-.9*q['wi']);G.line([b,polar(b,a,150)],8.,'#17142A',(1,1))
    G.group([(rrect(250,86,260,50,12),'#1D1746')]);G.fill(ell(342,111,16,16),P['sg']);G.fill(ell(350,106,14,14),'#1D1746');[G.fill(ell(x,111,4.6,4.6),P['sg']) for x in(384,410,436)]
    # lamps are eyes
    for sg in(-1,1):
        x,y=380+sg*226,540;E=ell(x,y,56,56);G.group([(ell(x,y,66,66),'#8894B0')],lw=6);G.fill(E,P['la'] if q['licht'] else mixc(P['lad'],'#2B2552',.5))
        def in_():
            G.fill(ell(x-16*sg*0-14,y+14,52,52),P['lad'],.55 if q['licht'] else 0);G.fill(ell(x+q['px']*20,y+q['py']*20,17,20),IK) if (bl or q['pup']) else None;L=q['lid'];g=q['ang']*sg;yy=y-56+112*L;(L>.01 or g) and (G.fill(poly([(x-90,y-140),(x+90,y-140),(x+90,yy-g*60),(x-90,yy+g*60)]),P['b']),G.line([(x-64,yy+g*43),(x+64,yy-g*43)],8.,IK,(1,1)))
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(IK),Style=skia.Paint.kStroke_Style,StrokeWidth=7))
    if q['backe']>0: [G.fill(ell(380+sg*196,626,44,22),'#FF8FB0',.8*q['backe']) for sg in(-1,1)]
    m=q['maul']
    if m<=.02 or not bl: G.group([(blob([(258,540,0),(502,540,0),(470,600),(380,622),(290,600)]),'#17122C')],[(R4(262+i*34,500,16,170),'#8894B0') for i in range(8)],lw=6)
    else:                                                        # it can open that
        k=min(1.,m*1.6);x0,x1=lerp(258,206,k),lerp(502,554,k);y0=540-34*k;y1=lerp(606,744,m);gr=blob([(x0,y0+20*k,0),(380,y0),(x1,y0+20*k,0),(x1-10,lerp(y0,y1,.6)),(380+90,y1),(380-90,y1),(x0+10,lerp(y0,y1,.6))]);n=9;w=(x1-x0)/n
        G.group([(gr,'#5A1030')],[(ell(380,y1+10,130,(y1-y0)*.62),'#FF6A4A'),(ell(380,y1+26,92,(y1-y0)*.40),'#FFC25A')]+[(poly([(x0+i*w,y0-10),(x0+i*w+w,y0-10),(x0+i*w+w/2,y0+24+36*k)]),'#C9D3E4') for i in range(n)]+[(poly([(x0+i*w+w/2,y1+30),(x0+i*w+w*1.5,y1+30),(x0+i*w+w,y1-26-22*k)]),'#C9D3E4') for i in range(n-1)],lw=7)
    jw=70*m if bl else 0.;c.save();c.translate(0,jw*.62)
    G.group([(rrect(40,664,680,44,14),'#8894B0')],[(R4(30,688,700,30),'#5E6A8E')]);c.restore()
    for sg in(-1,1): s_=q['spiegel'] if sg>0 else 0.;a0=(380+sg*314,200);a1=(380+sg*(372+20*s_),190);G.group([(tube([a0,a1],[6,6],False),'#8894B0'),(rrect(a1[0]-20,a1[1]-10,40,92,12),P['bd'])],lw=5)
def heck(c,P=PAL):
    G=Pic(c,7.,ink=IK);[G.group([(rrect(380+sg*232-52,700,104,108,18),'#1D1746')]) for sg in(-1,1)];G.group([(blob([(64,720,0),(56,300),(80,130),(150,86),(610,86),(680,130),(704,300),(696,720,0)]),P['a'])],[(R4(0,430,760,330),P['b']),(R4(0,640,760,120),P['bd']),(R4(0,424,760,20),P['st']),(blob([(0,40,0),(130,60),(110,300),(124,800,0),(0,800,0)]),P['sh'],.5)]);G.group([(rrect(170,170,420,190,36),P['li'])],[(R4(160,300,440,70),P['lid'])]);[G.group([(ell(380+sg*250,560,34,40),'#FF5F5F')]) for sg in(-1,1)];G.group([(rrect(40,664,680,44,14),'#8894B0')],[(R4(30,688,700,30),'#5E6A8E')])
class Linse:
    """a lens in the room. at: where it is, to: where it looks, rol: how crooked it hangs, f: how long it is"""
    def __init__(s,at,to,rol=0.,f=1500.):
        s.p=np.array(at,float);d=np.array(to,float)-s.p;d/=np.linalg.norm(d);u=np.array([0,-1.,0]);r=np.cross(u,d);r/=np.linalg.norm(r);v=np.cross(d,r);s.R=np.stack([r,-v,d]);s.f=f;s.c,s.s=cos(rol),sin(rol)
    def cam(s,P): return (np.asarray(P,float)-s.p)@s.R.T
    def pr(s,Q): x,y=Q[...,0]/Q[...,2]*s.f,Q[...,1]/Q[...,2]*s.f;return np.stack([960+x*s.c-y*s.s,540+x*s.s+y*s.c],-1)
def nahe(Q,n=40.):
    """what's behind the lens gets cut off"""
    o=[]
    for a,b in zip(Q,np.roll(Q,-1,0)):
        ia,ib=a[2]>=n,b[2]>=n
        if ia: o.append(a)
        if ia!=ib: u=(n-a[2])/(b[2]-a[2]);o.append(a+(b-a)*u)
    return np.array(o)
def flaeche(c,L,P,cl,ink=None,lw=5.,a=1.):
    Q=nahe(L.cam(P))
    if len(Q)<3: return
    X=L.pr(Q);p=poly([tuple(x) for x in np.clip(X,-9000,9000)]);G=Pic(c);cl and G.fill(p,cl,a);z=Q[:,2].min()
    if ink: c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(ink),Style=skia.Paint.kStroke_Style,StrokeWidth=max(1.4,min(9.,lw*L.f/z*1.)),StrokeJoin=skia.Paint.kRound_Join))
def bild(c,L,P,im,ersatz=None):
    """a picture on a four-cornered piece of the room. P: top left, top right, bottom right, bottom left"""
    Q=L.cam(P)
    if (Q[:,2]<60).all(): return False
    if (Q[:,2]<60).any():                                        # it goes past us: piece by piece, as far as it's still in front
        ersatz and flaeche(c,L,P,ersatz);A,B,C_,D=(np.array(p,float) for p in P);w,h=im.width(),im.height();n=14
        for i in range(n):
            u,v=i/n,(i+1)/n;R_=[A+(B-A)*u,A+(B-A)*v,D+(C_-D)*v,D+(C_-D)*u];Z=L.cam(R_)
            if (Z[:,2]<60).any(): continue
            X=L.pr(Z);m=skia.Matrix()
            if np.abs(X).max()<30000 and m.setPolyToPoly([skia.Point(w*u,0),skia.Point(w*v,0),skia.Point(w*v,h),skia.Point(w*u,h)],[skia.Point(float(x),float(y)) for x,y in X]): c.save();c.concat(m);c.clipRect(skia.Rect.MakeLTRB(w*u-1,0,w*v+1,h));c.drawImage(im,0,0,SMP);c.restore()
        return False
    X=L.pr(Q);w,h=im.width(),im.height()
    if X[:,0].max()<-200 or X[:,0].min()>2120 or X[:,1].max()<-200 or X[:,1].min()>1280 or np.abs(X).max()>30000: return False
    m=skia.Matrix();ok=m.setPolyToPoly([skia.Point(0,0),skia.Point(w,0),skia.Point(w,h),skia.Point(0,h)],[skia.Point(float(x),float(y)) for x,y in X])
    if not ok: return False
    c.save();c.concat(m);c.drawImage(im,0,0,SMP);c.restore();return True
def im_(k,w,h,f):
    if k not in IM: IM[k]=skia.Image.fromarray(surf(w,h,f),skia.kBGRA_8888_ColorType)
    return IM[k]
PN={id(PAL):'p',id(NACHT):'n',id(NEU):'u'};DK=640.;DZ=.80      # up to here the wall is straight, then the roof bends in
def seite3(c,P,phi=0,tuer=0.,da=True):
    """1900 x 730, the road is at 730, drives to the right"""
    G=Pic(c,7.,ink=IK);bl=P is NACHT;G.group([(R4(0,88,1900,566),P['a'])],[(R4(0,352,1900,300),P['b']),(R4(0,560,1900,100),P['bd']),(R4(0,346,1900,20),P['st']),(blob([(0,60,0),(60,60,0),(50,300),(64,700,0),(0,700,0)]),P['sh'],.55)])
    f=[(70+i*236,112,196,196) for i in range(6)]+([] if da else [(1480,112,196,196)])+[(1706,112,150,196)]
    for x,y,w,h in f: G.group([(rrect(x,y,w,h,20),P['li'])],[(R4(x-10,y+h-48,w+20,60),P['lid']),(poly([(x+20,y-10),(x+70,y-10),(x+10,y+h),(x-40,y+h)]),'#FFFFFF',.10 if bl else .35)])
    if da:
        x,y,w,h=1490,104,186,522;G.group([(R4(x-10,y-10,w+20,h+16),P['tb'])]);G.fill(R4(x,y,w,h),P['ti']);G.fill(R4(x,y+h-60,w,60),P['tf']);ww=w/2*(1-.8*tuer)
        for X in(x,x+w-ww): G.group([(R4(X,y,ww,h),P['b'])],[(R4(X,y,ww*.3,h),P['bd'])],lw=5.);ww>30 and G.group([(rrect(X+ww*.18,y+20,ww*.64,290,10),P['li'])],lw=4.5)
    G.group([(rrect(-10,590,90,40,12),'#8894B0'),(rrect(1820,590,90,40,12),'#8894B0')])
    for x in(370,1290):
        G.group([(ell(x,622,112,108),'#1D1746')],lw=6.);c.save();c.clipRect(skia.Rect.MakeLTRB(x-200,482,x+200,760));G.group([(ell(x,628,86,86),'#2B2350')]);G.group([(ell(x,628,50,50),'#C9D3E4')],[(ell(x-12,640,50,50),'#8894B0')],lw=5.);[G.fill(ell(*polar((x,628),phi/7.*2*pi/5+k*2*pi/5,30),7,7),IK) for k in range(5)];c.restore()
def bus3(c,L,x,y,z,gier=0.,nick=0.,roll=0.,P=PAL,rad=0.,q=None,tuer=0.,t=0,duck=1.,frontf=None,schatten=True):
    """a bus in the room. (x,y,z): the road under its middle. gier: turned, nick: nose up, roll: leaning over"""
    cg,sg_=cos(gier),sin(gier);cn,sn=cos(nick),sin(nick);cr,sr=cos(roll),sin(roll);q=dict(q or {})
    def W(a,b,d): b*=duck;a,b=a*cn+b*sn,-a*sn+b*cn;b,d=b*cr-d*sr,b*sr+d*cr;return (x+a*cg-d*sg_,y+b,z+a*sg_+d*cg)
    l,w,h=LG/2,BR_/2,HO;u=w*DZ;p_=PN[id(P)];phi=int(rad*7)%7
    if schatten: flaeche(c,L,[(x+a*cg-d*sg_,3.,z+a*sg_+d*cg) for a,d in((-l,-w),(l,-w),(l,w),(-l,w))],'#0E0A22',a=.5)
    def vorn_(P_): a,b,d=(np.array(p) for p in P_[:3]);n=np.cross(b-a,d-a);return np.dot(L.p-a,n)>0
    F=[('seite',[W(-l,-HO,w),W(l,-HO,w),W(l,0,w),W(-l,0,w)]),('links',[W(l,-HO,-w),W(-l,-HO,-w),W(-l,0,-w),W(l,0,-w)]),('front',[W(l,-HO,w*1.18),W(l,-HO,-w*1.18),W(l,0,-w*1.18),W(l,0,w*1.18)]),('heck',[W(-l,-HO,-w*1.18),W(-l,-HO,w*1.18),W(-l,0,w*1.18),W(-l,0,-w*1.18)]),('dach',[W(-l,-h,-u),W(l,-h,-u),W(l,-h,u),W(-l,-h,u)]),('kr',[W(-l,-h,u),W(l,-h,u),W(l,-DK,w),W(-l,-DK,w)]),('kl',[W(l,-h,-u),W(-l,-h,-u),W(-l,-DK,-w),W(l,-DK,-w)])]
    F=[(n,V) for n,V in F if vorn_(V)];F.sort(key=lambda k:('dach','kr','kl','seite','links','heck','front').index(k[0]))
    hell=mixc(P['a'],'#FFFFFF',.16 if P is not NACHT else .08)
    for n,V in F:
        if n=='dach': flaeche(c,L,V,hell,IK,8.);[flaeche(c,L,[W(a-70,-h-3,-90),W(a+70,-h-3,-90),W(a+70,-h-3,90),W(a-70,-h-3,90)],mixc(P['a'],'#8894B0',.5),IK,6.) for a in(-600,0,600)]
        elif n in('kr','kl'): flaeche(c,L,V,P['a'] if n=='kr' else mixc(P['a'],P['sh'],.35),IK,8.)
        elif n=='seite': bild(c,L,V,im_(f'S{p_}{phi}{int(tuer*4)}',1900,730,lambda c:seite3(c,P,phi,int(tuer*4)/4.)),P['b'])
        elif n=='links': bild(c,L,V,im_(f'L{p_}{phi}',1900,730,lambda c:(c.translate(1900,0),c.scale(-1,1),seite3(c,P,phi,0.,False))),P['b'])
        elif n=='front':
            if frontf: bild(c,L,V,frontf,P['b'])
            else: k='F'+p_+repr(sorted((a,round(float(b),2)) for a,b in q.items() if isinstance(b,(int,float))))+str(len(q.get('drin',())));len(IM)>260 and [IM.pop(j) for j in [j for j in IM if j[0]=='F'][:60]];bild(c,L,V,im_(k,760,730,lambda c:(c.translate(0,-78),front(c,P,q,t))),P['b'])
        else: bild(c,L,V,im_(f'H{p_}',760,730,lambda c:(c.translate(0,-78),heck(c,P))),P['b'])
    return W
# ------------------------------------------------------------------ houses. eight fronts, and boxes made of them
def fassade(c,i,tag=False):
    R=random.Random(40+i);cl=('#5A2F7E','#3E3490','#6E3585','#2F3F8E','#4A2A72','#7A3A6E','#33307E','#5A3078')[i%8];cl=mixc(cl,'#F2A58A',.42) if tag else cl;G=Pic(c,5.,ink=mixc(cl,'#120C30',.6));G.fill(R4(0,0,600,900),cl);G.fill(R4(0,0,600,26),mixc(cl,'#FFFFFF',.16));nx=3+i%3;ny=5+i%3;w=600/nx;h=820/ny
    for a in range(nx):
        for b in range(ny):
            on=R.random()<.5;f=R.choice(('#F7C65B','#F09A5E','#7ED6E8','#FBE6A8')) if on and not tag else mixc(cl,'#120C30',.35);G.group([(R4(a*w+w*.2,40+b*h+h*.16,w*.6,h*.62),f)],lw=3.4)
            if on and not tag and R.random()<.4: G.fill(R4(a*w+w*.2,40+b*h+h*.50,w*.6,h*.28),mixc(f,'#8A3A2E',.35))
    if i%2==0 and not tag:
        x,y=300,260;n=('#FF5FA2','#5FF0E0','#FFD84A','#FF7A4A')[(i//2)%4];G.group([(rrect(x-120,y-110,240,220,26),'#1D1746')],lw=6);k=skia.Paint(AntiAlias=True,Color=col(n),Style=skia.Paint.kStroke_Style,StrokeWidth=17,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join);c.drawPath([ell(x,y,66,66),poly([(x,y-74),(x+20,y-20),(x+74,y-17),(x+32,y+17),(x+46,y+70),(x,y+38),(x-46,y+70),(x-32,y+17),(x-74,y-17),(x-20,y-20)]),poly([(x-70,y-30),(x+26,y-30),(x+26,y-70),(x+78,y),(x+26,y+70),(x+26,y+30),(x-70,y+30)]),blob([(x+30,y-70,0),(x-50,y-42),(x-56,y+34),(x+30,y+70,0),(x-10,y+28),(x-10,y-30)])][(i//2)%4],k)
def haus(c,L,x,z,l,t_,h,i,tag=False):
    """a box: x,z its near corner towards the street, l along it, t_ deep away from it"""
    sg=1 if z>0 else -1;z1=z+sg*t_;v=L.p;im=im_(f'fa{i%8}{int(tag)}',600,900,lambda c:fassade(c,i,tag));cl=('#5A2F7E','#3E3490','#6E3585','#2F3F8E','#4A2A72','#7A3A6E','#33307E','#5A3078')[i%8];cl=mixc(cl,'#F2A58A',.42) if tag else cl;dk=mixc(cl,'#120C30',.45);ink='#1A1240'
    if v[1]<-h: flaeche(c,L,[(x,-h,z),(x+l,-h,z),(x+l,-h,z1),(x,-h,z1)],mixc(cl,'#120C30',.28),ink,9.);flaeche(c,L,[(x+l*.3,-h-4,z+sg*t_*.3),(x+l*.6,-h-4,z+sg*t_*.3),(x+l*.6,-h-4,z+sg*t_*.6),(x+l*.3,-h-4,z+sg*t_*.6)],mixc(cl,'#FFFFFF',.10),ink,6.)
    for X,vis in((x,v[0]<x),(x+l,v[0]>x+l)):
        if vis: flaeche(c,L,[(X,-h,z),(X,-h,z1),(X,0,z1),(X,0,z)],dk,ink,9.)
    P=[(x,-h,z),(x+l,-h,z),(x+l,0,z),(x,0,z)] if sg<0 else [(x+l,-h,z),(x,-h,z),(x,0,z),(x+l,0,z)];bild(c,L,P,im,cl) or flaeche(c,L,P,cl);flaeche(c,L,P,None,ink,9.)
def stadt3(c,L,x0,seed=1,weit=(-3,16),tag=False,vor=()):
    """a street of houses. vor: [(distance from the lens is found by itself, f)] whoever is between them"""
    G=Pic(c);sky='#2A2160' if not tag else '#F9B98A';H0=L.cam((L.p[0]+1e6,0,L.p[2]));LX=L.p[0];A,B=LX-14000,LX+26000
    flaeche(c,L,[(A,2,-9000),(B,2,-9000),(B,2,9000),(A,2,9000)],'#3A2F74' if not tag else '#C98AA0')
    flaeche(c,L,[(A,0,-1500),(B,0,-1500),(B,0,1500),(A,0,1500)],'#6C5A9A' if not tag else '#E0AE94');flaeche(c,L,[(A,0,-1060),(B,0,-1060),(B,0,1060),(A,0,1060)],'#2B2552' if not tag else '#6E5078')
    for z in(-1060,1060): flaeche(c,L,[(A,-1,z-16),(B,-1,z-16),(B,-1,z+16),(A,-1,z+16)],'#A79AD0' if not tag else '#F6DCC4')
    k0=int(LX//900)
    for k in range(k0-6,k0+22): flaeche(c,L,[(k*900,-1,-15),(k*900+420,-1,-15),(k*900+420,-1,15),(k*900,-1,15)],'#D8CFF0' if not tag else '#F6E3D0')
    E=[]
    for k in range(int(LX//1500)+weit[0],int(LX//1500)+weit[1]):
        for sg in(-1,1): R=random.Random(k*7+sg*3+seed);l=1380 if R.random()<.8 else 1080;h=R.choice((1500,1900,2400,3000,3600));E.append((k*1500+60,sg*1560,l,1400,h,R.randrange(8)))
    M=[(np.hypot(e[0]+e[2]/2-LX,e[1]-L.p[2]),(lambda e:lambda c:haus(c,L,*e,tag=tag))(e)) for e in E]
    # lamps
    if not tag: [flaeche(c,L,[(X+500*cos(a),-2,sg*850+300*sin(a)) for a in np.arange(0,2*pi,.2)],"#F7E08A",a=.13) for k in range(int(LX//2250)-2,int(LX//2250)+9) for sg in(-1,1) for X in(k*2250+700,)]
    for k in range(int(LX//2250)-2,int(LX//2250)+9):
        for sg in(-1,1):
            X,Z=k*2250+700,sg*1180
            def lampe(c,X=X,Z=Z,sg=sg):
                Q=L.cam([(X,0,Z),(X,-1150,Z),(X,-1210,Z-sg*330)])
                if (Q[:,2]<80).any(): return
                p=L.pr(Q);s=L.f/Q[:,2].mean();G=Pic(c,max(1.6,7*s),ink=IK);G.group([(tube([tuple(p[0]),tuple(p[1]),tuple(p[2])],[16*s,13*s,13*s],False),'#4A3C7C' if not tag else '#6E5078')]);G.group([(ell(p[2][0],p[2][1]+10*s,58*s,22*s),'#FFF3C2' if not tag else '#D9C7B0')])
            M.append((np.hypot(X-LX,Z-L.p[2]),lampe))
    M+=[(np.linalg.norm(np.array(p)-L.p),f) for p,f in vor]
    for d,f in sorted(M,key=lambda m:-m[0]): f(c)
def himmel(c,L,tag=False):
    """sky, moon, stars. it hangs with the lens"""
    G=Pic(c);G.fill(R4(-200,-200,2400,1500),'#2A2160' if not tag else '#F9B98A');R=random.Random(9)
    for i in range(130):
        a=R.uniform(-pi,pi);e=R.uniform(.02,1.1);Q=L.cam(L.p+1e5*np.array([cos(a)*cos(e),-sin(e),sin(a)*cos(e)]))
        if Q[2]>0 and not tag: x,y=L.pr(Q);G.fill(ell(float(x),float(y),2.4,2.4),'#F6EBC4')
def fern3(c,L,tag=False):
    """what one sees at the end of a street: more city"""
    R=random.Random(4);G=Pic(c)
    for i in range(90):
        a=-pi+i*2*pi/90;h=R.uniform(.03,.13);b=2*pi/90*1.06;P=[L.p+6e4*np.array([cos(a+u*b),-e-0*1.,sin(a+u*b)]) for u,e in((0,h),(1,h),(1,-.02),(0,-.02))];P=[(p[0],L.p[1]*0+(p[1]-L.p[1]),p[2]) for p in P];flaeche(c,L,P,('#3A2F74','#43358A','#352A68')[i%3] if not tag else ('#D98A9E','#C97A96','#E09AA0')[i%3])
def tempo(c,n=26,a=.6,cx=960,cy=540,r0=520,t=0,cl='#FFF8DC'):
    for i in range(n): R=random.Random(i*31+t*7);g=R.uniform(0,2*pi);r=R.uniform(r0,r0+420);l=R.uniform(180,520);Pic(c).line([(cx+cos(g)*r*1.3,cy+sin(g)*r*.8),(cx+cos(g)*(r+l)*1.3,cy+sin(g)*(r+l)*.8)],R.uniform(5,13),cl,(.05,1.),a=a)
def zack(c,x,y,r,n=11,seed=1,cl='#FFF3C2',cl2='#F2C14E',lw=8.):
    """a bang one can see"""
    R=random.Random(seed);G=Pic(c,lw);P=lambda k,s:poly([(x+cos(i*pi/n+s)*(k*(1. if i%2 else .56)*R.uniform(.82,1.15)),y+sin(i*pi/n+s)*(k*(1. if i%2 else .56)*R.uniform(.82,1.15))) for i in range(2*n)]);G.group([(P(r,.1),cl2)]);G.fill(P(r*.66,.25),cl)
if __name__=='__main__':
    import time;T=time.time()
    def a(c):
        c.clear(col('#5E6C9C'));c.save();c.translate(60,60);c.scale(.8,.8);front(c);c.restore();c.save();c.translate(700,60);c.scale(.8,.8);front(c,NACHT,dict(lid=.25,ang=.5,maul=.5,fahrer=False));c.restore();c.save();c.translate(1330,120);c.scale(.62,.62);heck(c);c.restore();c.save();c.translate(20,720);c.scale(.42,.42);bus(c,0.,P=NACHT);c.restore();c.save();c.translate(900,720);c.scale(.42,.42);bus(c,1.,P=NEU);c.restore()
    def b(c):
        L=Linse((2500,-330,1050),(300,-420,-100),-.04);himmel(c,L);fern3(c,L);stadt3(c,L,0,vor=[((-3000,-300,-420),lambda c:bus3(c,L,-3200,0,-420,P=NACHT,q=dict(ang=.5,lid=.2,fahrer=False))),((0,-300,420),lambda c:bus3(c,L,0,0,420))])
    def d(c):
        L=Linse((-3300,-2300,-900),(1200,0,100),.10,1200);himmel(c,L);fern3(c,L);stadt3(c,L,0,vor=[((900,-300,-420),lambda c:bus3(c,L,900,0,-420,.06,P=NACHT)),((0,-300,420),lambda c:bus3(c,L,0,0,420,-.05))])
    def e(c):
        L=Linse((-1900,-420,900),(500,-420,100),.06,900);himmel(c,L);fern3(c,L);stadt3(c,L,0,vor=[((700,-300,-420),lambda c:bus3(c,L,900,0,-420,0,P=NACHT)),((0,-300,420),lambda c:bus3(c,L,0,-260,420,.1,.12,.1))]);tempo(c,26)
    A=[]
    for f in(a,b,d,e): T=time.time();A.append(board(f));print(round(time.time()-T,2))
    z=lambda x:cv2.resize(x,(960,540),interpolation=3);cv2.imwrite('/tmp/wagen.jpg',np.vstack([np.hstack([z(A[0]),z(A[1])]),np.hstack([z(A[2]),z(A[3])])]),[1,90])
