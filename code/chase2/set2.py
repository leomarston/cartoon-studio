"""The house at the height of a dust bunny. Flat paint, thin loose brown line, one plan of light and shadow, floor in perspective. Everything stands at its own depth."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from ink import *
Y0,HZ=636.,372.                                              # wall meets floor; horizon
def dk(y): return (y-HZ)/(940.-HZ)                           # how fast and how large things are at ground line y (1 where the figures run)
class Zone:
    def __init__(s,**k): s.__dict__.update(k)
WARM=Zone(wall='#7B5240',wall2='#6A4436',lit='#D99E57',lit2='#C98B49',base='#5A3A30',basel='#C48B52',fl='#8A5638',fl2='#7C4B32',fl3='#95603F',flit='#E3AE66',flit2='#D69E58',gap='#4A2B22',line='#2C1714',dark='#331C1E',deep='#241318',motif='#8A5F49')
COOL=Zone(wall='#4F7070',wall2='#446262',lit='#A9B98A',lit2='#99AB7E',base='#36504F',basel='#8FA67C',fl='#5F6F61',fl2='#556557',fl3='#6A7A69',flit='#C6BF8A',flit2='#B8B27F',gap='#2C3E3B',line='#142422',dark='#1F3233',deep='#142325',motif='#5B7E7C')
class Brush:
    """paints with flat colour and a loose thin line that does not quite sit on the edge"""
    def __init__(s,c,z,w=3.,seed=0): s.c=c;s.z=z;s.P=Pen(c,w,None,seed);s.k=seed
    def area(s,P,col,line=True,off=(2.5,-2.),a=1.,w=None):
        X=cr(P,True,5);s.c.drawPath(topath(X),fillp(col,a))
        if line: s.P.stroke(X+np.array(off),w,True,col=s.z.line,a=.85,swell=.6)
        return X
    def line(s,P,w=None,a=.8,t=(.05,.1)): s.P.stroke(cr(P,False,5),w,False,t,col=s.z.line,a=a)
def cor(L): return [(x,y,0) for x,y in L]
def sofa(b,z):
    b.area([(40,-150,0),(1500,-150,0),(1500,-20,0),(40,-20,0)],z.deep,False)
    for X in(96,1390): b.area([(X,-150,0),(X+74,-150,0),(X+52,0,0),(X+20,0,0)],'#5B3526')
    b.area([(0,-1300,0),(1540,-1300,0),(1540,-190),(1526,-140),(20,-140),(0,-190)],'#8E3E3A');b.area([(0,-1300,0),(520,-1300,0),(330,-690),(300,-142,0),(20,-140),(0,-190)],'#A84B40',False)
    for X in(60,790): b.area([(X,-690),(X+30,-740),(X+350,-752),(X+660,-736),(X+690,-690),(X+692,-440),(X+660,-392),(X+340,-380),(X+30,-394),(X-2,-440)],'#9B4540');b.line([(X+60,-420),(X+300,-404),(X+560,-414)],2.4,.5,(.4,.4))
    b.line([(8,-372),(760,-362),(1534,-370)],4.)
    for i in range(38): X=14+i*40;b.area([(X,-168,0),(X+32,-168,0),(X+27,-100),(X+17,-62,0),(X+6,-98)],('#C9893F','#B77835')[i%2],True,w=2.)
    b.area([(0,-196),(1540,-196),(1540,-158),(0,-158)],'#6F2D30')
def shelf(b,z):
    b.area(cor([(0,-1500),(1180,-1500),(1180,0),(0,0)]),'#5A3828');b.area(cor([(60,-1500),(1120,-1500),(1120,-130),(60,-130)]),z.deep);r=random.Random(5);x=78
    while x<1040:
        w=44+r.random()*52;h=330+r.random()*250;t=0 if r.random()<.82 else .12;col=r.choice(['#9C4A3C','#C08B42','#4E6A62','#5C5574','#A99A76','#6D3F4E','#5F6F45']);b.area([(x+h*t,-130-h,0),(x+w+h*t,-130-h,0),(x+w,-134,0),(x,-134,0)],col);b.line([(x+5+h*t*.82,-130-h*.82),(x+w-5+h*t*.82,-130-h*.82)],2.4,.7,(0,0));b.line([(x+5+h*t*.2,-130-h*.2),(x+w-5+h*t*.2,-130-h*.2)],2.4,.7,(0,0));x+=w+5+h*t
    b.area([(60,-1500,0),(1120,-1500,0),(1120,-610,0),(560,-690),(60,-620,0)],z.deep,False,a=.55);b.area(cor([(-14,-136),(1194,-136),(1194,-92),(-14,-92)]),'#6E4733')
def cupb(b,z):
    b.area(cor([(30,-150),(1010,-150),(1010,-10),(30,-10)]),z.deep,False)
    for X in(26,930): b.area([(X,-150,0),(X+86,-150,0),(X+60,0,0),(X+22,0,0)],'#3B5660')
    b.area(cor([(0,-1500),(1040,-1500),(1040,-138),(0,-138)]),'#5E8791');b.area([(0,-1500,0),(230,-1500,0),(150,-138,0),(0,-138,0)],'#76A0A6',False)
    for X in(44,536): b.area(cor([(X,-1500),(X+460,-1500),(X+460,-196),(X,-196)]),'#587F89');b.area(cor([(X+52,-1500),(X+408,-1500),(X+408,-250),(X+52,-250)]),'#699299');b.area([(X+(420 if X<100 else 18)+13*cos(t),-640+15*sin(t)) for t in np.linspace(0,2*pi,10,endpoint=False)],'#D8A648')
def lampf(b,z):
    b.area(cor([(-13,-1500),(13,-1500),(13,-40),(-13,-40)]),'#A5793B');b.area([(-150,0,0),(-128,-36),(-34,-58),(34,-58),(128,-36),(150,0,0)],'#A5793B');b.line([(-110,-26),(0,-44),(110,-26)],2.5,.5,(.3,.3))
def pot(b,z):
    for i,(a,l) in enumerate(((-1.15,560),(1.10,580),(-.72,720),(.70,700),(-.28,860),(.30,840),(0.,900))):
        P=[];Q=[]
        for j in range(8): t=j/7.;aa=a*(.45+.75*t);x=sin(aa)*l*t;y=-330-cos(aa)*l*t+abs(a)*90*t*t;w=(12+58*sin(pi*min(1,t*1.05+.06))**.8)*(1-t**4);P.append((x-w*cos(aa)*.5,y-w*sin(aa)*.5));Q.append((x+w*cos(aa)*.5,y+w*sin(aa)*.5))
        b.area(P[:-1]+[(P[-1][0],P[-1][1],0)]+Q[:-1][::-1],('#5E7B45','#4D6A3C')[i%2]);b.line([((p[0]+q[0])/2,(p[1]+q[1])/2) for p,q in zip(P,Q)],2.4,.5,(.05,.5))
    b.area([(-172,-344,0),(172,-344,0),(126,0,0),(-126,0,0)],'#A5583C');b.area([(-172,-344,0),(-60,-344,0),(-50,0,0),(-126,0,0)],'#BB6A47',False);b.area(cor([(-196,-398),(196,-398),(186,-322),(-186,-322)]),'#B4623F')
def stool(b,z):                                              # near and dark
    for X,q in((0,-30),(420,30)): b.area([(X,-1600,0),(X+92,-1600,0),(X+70+q,0,0),(X+22+q,0,0)],z.deep)
    b.area(cor([(-10,-620),(520,-620),(520,-560),(-10,-560)]),z.deep)
def sockt(b,z): b.area([(-70,-70),(70,-70),(70,70),(-70,70)],'#D9CFB2');b.area([(46*cos(t),46*sin(t)) for t in np.linspace(0,2*pi,14,endpoint=False)],'#C4B995');[b.area([(q+7*cos(t),8*sin(t)) for t in np.linspace(0,2*pi,8,endpoint=False)],z.deep,False) for q in(-18,18)]
KINDS=dict(sofa=(sofa,(-30,-1320,1580,30)),shelf=(shelf,(-30,-1510,1210,20)),cupb=(cupb,(-20,-1510,1070,20)),lamp=(lampf,(-170,-1510,170,20)),pot=(pot,(-620,-1260,620,20)),stool=(stool,(-60,-1610,560,20)),socket=(sockt,(-90,-90,90,90)))
_im={}
def sprite(kind,z):
    q=(kind,id(z))
    if q not in _im:
        f,(x0,y0,x1,y1)=KINDS[kind];S=skia.Surface(int(x1-x0),int(y1-y0));c=S.getCanvas();c.clear(0);c.translate(-x0,-y0);f(Brush(c,z,3.6,seed=len(kind)),z);_im[q]=(S.makeImageSnapshot(),x0,y0)
    return _im[q]
SO=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
class House:
    """zones = [(x_start, Zone)], in figure coordinates; things = [(kind, X, ground line y, scale)]; lights = [(x0,x1)] windows' light on wall and floor"""
    def __init__(s,zones,things,lights,near=()): s.zones=zones;s.things=sorted(things,key=lambda t:t[2]);s.lights=lights;s.near=near
    def zone(s,x):
        z=s.zones[0][1]
        for a,q in s.zones:
            if x>=a: z=q
        return z
    def thing(s,c,cam,k,X,y,sc,z,al=1.):
        d=dk(y);im,x0,y0=sprite(k,z);q=d*sc;x=cam[0]+(X-cam[0])*d
        if abs(x-cam[0])*cam[2]>1000+1500*q*cam[2]: return
        c.save();c.translate(x,y);c.scale(q,q);c.drawImage(im,x0,y0,SO,skia.Paint(Alphaf=al));c.restore()
    def back(s,c,cam):
        import dressing as DR
        cx=cam[0];hw=1000/cam[2]+60;z=s.zone(cx);px=lambda X,y:cx+(X-cx)*dk(y);d0=dk(Y0);xa,xb=cx-hw,cx+hw
        # wall
        for i,(a,q) in enumerate(s.zones):
            e=s.zones[i+1][0] if i+1<len(s.zones) else 1e6;l,r=max(xa,px(a,Y0)),min(xb,px(e,Y0))
            if r<=l: continue
            c.drawRect(skia.Rect(l,-900,r,Y0),fillp(q.wall));P=Pen(c,3.,None,i);step=170*d0;n0=int((l-cx)/step+cx/ (170.))
            k0=int(math.floor((cx+(l-cx)/d0)/170.))
            for k in range(k0,k0+int((r-l)/step)+3):
                X=px(k*170,Y0)
                if X>r: break
                if k%2==0: c.drawRect(skia.Rect(max(l,X),-900,min(r,X+step),Y0),fillp(q.wall2,.55))
                for j in range(-5,4): yy=j*150+(75 if k%2 else 0);DR.wallpaper(c,q,X,step,yy,k) if yy<560 else None
                if k%2==0: [c.drawRect(skia.Rect(max(l,X+o),-900,min(r,X+o+2.2),Y0),fillp(q.motif,.55)) for o in(3,step-5) if X+o<r]
            c.drawRect(skia.Rect(l,Y0-96,r,Y0),fillp(q.base));c.drawRect(skia.Rect(l,Y0-96,r,Y0-84),fillp(mix(q.base,'#FFFFFF',.14)));P.stroke(np.array([(l,Y0-97),(r,Y0-97)]),3.,False,col=q.line,a=.85);c.drawRect(skia.Rect(l,Y0-74,r,Y0-70.5),fillp(q.deep,.5));c.drawRect(skia.Rect(l,Y0-22,r,Y0-19),fillp(q.deep,.45))
            for y_,a_ in((250,.07),(120,.08),(-40,.10)): c.drawPath(topath(np.array([(l,-900),(r,-900),(r,y_-30),(l,y_+30)])),fillp(q.deep,a_))                     # it gets darker upwards, in steps
            for k in range(int((cx-hw/d0)/1300)-1,int((cx+hw/d0)/1300)+2): xx=px(k*1300+240*hs(k,8.),Y0);l<xx<r and c.drawRect(skia.Rect(xx,Y0-95,xx+2.4,Y0),fillp(q.deep,.7))
            if i and l>xa: c.drawRect(skia.Rect(l-26,-900,l+26,Y0),fillp(q.deep));P.stroke(np.array([(l-26,-900),(l-26,Y0)]),3.,False,col=q.line);P.stroke(np.array([(l+26,-900),(l+26,Y0)]),3.,False,col=q.line)
        # light on the wall: slanted panes
        for x0,x1 in s.lights:
            q=s.zone(x0);w=(x1-x0)*d0;X=px(x0,Y0)
            if X-900>xb or X+w+200<xa: continue
            for a,b in((0,.46),(.54,1.)):
                for y0,y1 in((-760,-190),(-150,360)): sl=.42;c.drawPath(topath(np.array([(X+w*a-sl*(y0-Y0),y0),(X+w*b-sl*(y0-Y0),y0),(X+w*b-sl*(y1-Y0),y1),(X+w*a-sl*(y1-Y0),y1)])),fillp(q.lit,.92))
        # floor
        q0=z;c.drawRect(skia.Rect(xa,Y0,xb,1500),fillp(q0.fl));bw=205.;yb=1500.;k0=int(math.floor((cx-hw/d0)/bw))
        for k in range(k0,k0+int(2*hw/d0/bw)+2):
            q=s.zone(k*bw);A=[(px(k*bw,Y0),Y0),(px((k+1)*bw,Y0),Y0),(px((k+1)*bw,yb),yb),(px(k*bw,yb),yb)];h=hs(k,3.3);c.drawPath(topath(np.array(A)),fillp(q.fl if h<.4 else q.fl2 if h<.72 else q.fl3))
        for k,X,_ in DR.ONWALL: s.thing(c,cam,k,X,Y0,1.,s.zone(X))
        for x0,x1 in s.lights:                                # light on the floor
            q=s.zone(x0)
            for a,b in((0,.46),(.54,1.)):
                xl,xr=x0+(x1-x0)*a,x0+(x1-x0)*b;c.drawPath(topath(np.array([(px(xl-60,Y0+34),Y0+34),(px(xr-60,Y0+34),Y0+34),(px(xr-420,1010),1010),(px(xl-420,1010),1010)])),fillp(q.flit,.95))
        for k in range(k0,k0+int(2*hw/d0/bw)+3):
            q=s.zone(k*bw);t=np.array([(px(k*bw,y)+1.2*sin(y*.03+k),y) for y in np.linspace(Y0,1300,12)]);d=[(a,b) for a,b in t];P=Pen(c,2.4,None,k);w=np.linspace(1.6,5.,12);nx=1.;c.drawPath(topath(np.r_[np.c_[t[:,0]-w/2,t[:,1]],np.c_[t[:,0]+w/2,t[:,1]][::-1]]),fillp(q.gap,.9))
            for m in range(3):
                y=Y0+40+hs(k,m,1.7)*640
                if hs(k,m,9.)<.6: c.drawRect(skia.Rect(px(k*bw,y),y-1.5*dk(y),px((k+1)*bw,y),y+1.8*dk(y)),fillp(q.gap,.85))
                yy=Y0+60+hs(k,m,4.1)*560;xx=k*bw+bw*(.25+.5*hs(k,m,6.));c.drawPath(ribbon([(px(xx,yy),yy),(px(xx+6,yy+34*dk(yy)),yy+34*dk(yy)),(px(xx,yy+80*dk(yy)),yy+80*dk(yy))],[.5,3.4*dk(yy),.5],3),fillp(q.gap,.45))
        for k in range(k0,k0+int(2*hw/d0/bw)+3):                # nails, two and two
            for m in range(3):
                y=Y0+40+hs(k,m,1.7)*640
                if hs(k,m,9.)<.6: [c.drawCircle(px(k*bw+o,y),y+q*dk(y),1.9*dk(y)+.5,fillp(z.gap,.8)) for o in(26,bw-26) for q in(-13,13)]
        DR.rug(c,px,z,cx,hw)
        c.drawRect(skia.Rect(xa,Y0-2,xb,Y0+14),fillp(z.deep,.55));Pen(c,3.4,None,3).stroke(np.array([(xa,Y0),(xb,Y0)]),3.4,False,col=z.line)
        for k,X,y,sc in sorted(s.things+DR.MORE,key=lambda q:q[2]):
            zz=s.zone(X);d=dk(y);x=px(X,y);im,x0,y0=sprite(k,zz);W_=im.width()*sc*d
            if k!='socket' and abs(x-cx)<hw+W_: c.drawPath(topath(cr([(x+x0*sc*d-10,y-6),(x+x0*sc*d+W_*.5,y-16),(x+x0*sc*d+W_+20,y-4),(x+x0*sc*d+W_+90*d,y+20*d),(x+x0*sc*d+W_*.5,y+30*d),(x+x0*sc*d-20,y+14*d)],True,5)),fillp(zz.deep,.62))
            s.thing(c,cam,k,X,y,sc,zz)
    def front(s,c,cam):
        for k,X,y,sc in s.near: s.thing(c,cam,k,X,y,sc,s.zone(X))
    def air(s,c,cam,t,a=1.):
        """the shaft of light and its dust, over everything; then darker corners"""
        cx=cam[0];d0=dk(Y0)
        for x0,x1 in s.lights:
            q=s.zone(x0);X=cx+(x0-cx)*d0;w=(x1-x0)*d0;c.drawPath(topath(np.array([(X+560,-900),(X+w+560,-900),(cx+(x1-420-cx)*dk(1010),1010),(cx+(x0-420-cx)*dk(1010),1010)])),skia.Paint(AntiAlias=True,Color=C('#FFE2A0',.10*a),BlendMode=skia.BlendMode.kScreen))
            for i in range(16): u=hs(i,2.);yy=60+860*((hs(i,5.)+t*.0012*(1+u))%1);xx=X+w*hs(i,7.)-.30*(yy-Y0)*.9+14*sin(t*.03+i);c.drawCircle(xx,yy,1.6+2.2*u,fillp('#FFE9B8',.55*a))
def vignette(c,z,a=.55):
    """in picture coordinates: the corners fall into the dark colour of the zone"""
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(960,560),1240,[C(z.deep,0.),C(z.deep,0.),C(z.deep,a)],[0,.52,1.]));c.drawRect(skia.Rect(0,0,W,H),p)
if __name__=='__main__':
    from fluff2 import fluff;from vrumm2 import vac
    h=House([(-9000,WARM),(6100,COOL)],[('lamp',200,690,1.1),('pot',2350,730,1.),('sofa',3000,716,1.05),('shelf',4900,700,1.),('cupb',6700,860,1.),('socket',9560,470,1.)],[(1000,1900),(8600,9500)],[('stool',-500,1240,1.)]);F=[]
    def scene(cam,f):
        fr=Frame();c=fr.c;fr.world(cam);h.back(c,cam);f(c);h.front(c,cam);h.air(c,cam,10);fr.end();vignette(c,h.zone(cam[0]));F.append(fr.arr())
    def a(c):
        vac(c,860,905,1.18,5.2,hx=170,hy=-330,hr=.46,jaw=.8,bag=1.15,pole=-.2,look=(.7,.55),snarl=1.,lean=.10,tail=[(-420,-420),(-560,-160),(-700,-30),(-1100,-16)],plug=False)
        fluff(c,1430,960,1.30,5.2,mouth='chew',chew=1.2,puff=1.,eye=(.05,.05),hN=(20,-62,'fist',-.5),hF=(104,-58,'fist',2.6),eN=.8,eF=-.9,over='F',earN=(-.55,.8,1.),earF=(.5,-.5,1.),bend=.06)
    scene((1120,600,1.12),a)
    def b(c):
        vac(c,3560,905,1.18,5.2,tail=[(-560,-420),(-760,-300),(-1100,-200)],plug=False,hx=170,hy=-130,hr=-.05,jaw=1.1,bag=.9,pole=.55,lean=.22,look=(.8,.1),snarl=1.,wheel=1.,bagsway=.2)
        fluff(c,4230,940,1.22,5.2,bend=.42,lean=.20,mouth='scream',m=.85,look=(-.95,-.05),eye=(1.1,1.08),pup=.7,brow=(.2,.2),browa=(-.3,.25),earN=(-1.35,-.55,1.1),earF=(-1.10,-.5,1.1),hN=(-116,-96,'fist',0.),hF=(196,-150,'open',0.),eN=1.1,eF=.9,fN=(-112,-32,.95),fF=(104,-22,-.5),sx=1.04)
    scene((3900,570,1.05),b);scene((6500,570,1.),lambda c:None);scene((9200,600,1.1),lambda c:fluff(c,9100,950,1.4,5.2,bend=-.16,mouth='smirk',lid=(.46,.44),lida=(.04,-.02),look=(.55,.12),brow=(.02,.30),browa=(.12,-.12),earN=(-.25,-.9,1.),earF=(.42,.95,1.),hN=(-104,-52,'fist',2.2),eN=-1.5,hF=(128,-168,'point',-.3),eF=1.1,over='F'))
    sheet(F,'set2.png',2,960)
