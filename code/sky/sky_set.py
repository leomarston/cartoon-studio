"""sky_set.py: the Steps. Painted places: no lines, only light and shade, and the brush stays visible. The figures have the line.
python3 sky_set.py -> /tmp/skyset.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/sky']
from sky_cast import *
DAY=dict(sky=('#1F6FC4','#4FB0E4','#A8E0EA','#FFF3D2'),cl=('#FFFFFF','#CFE6F2','#9CC7E2'),sea=('#2E8FC0','#1F6FA6','#BFF0EE'),haze='#A8DCEA',lit='#FFF1D0',shade='#5E7FB8',sun=1.)
EVE=dict(sky=('#34246A','#9A3A82','#FF7A4E','#FFD684'),cl=('#FFB26A','#C9507A','#7A3A86'),sea=('#8A3A78','#5A2A6E','#FFC46A'),haze='#D8607A',lit='#FFB070',shade='#4A2F78',sun=0.)
def grad(c,x,y,w,h,L,st=None):
    c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,y),(0,y+h)],[col(q) for q in L],st)))
def brush(a,amt=.02,seed=1):
    """a painter's hand: slow broad strokes, fine grain"""
    r=np.random.RandomState(seed);h,w=a.shape[:2];n=r.randn(h//4+1,w//4+1).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),11,sigmaY=2.2)+.35*cv2.GaussianBlur(n,(0,0),3.,sigmaY=3.);n/=n.std();n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);g=r.randn(h,w).astype(np.float32)*.35;k=np.clip((1+amt*(n*.6+g))*128,0,255).astype(np.uint8);return cv2.multiply(a,cv2.merge([k]*3),scale=1/128.)
def cloud(c,x,y,s,P,seed=0,n=9,flat=.55):
    """a heap of light, flat underneath"""
    R=random.Random(seed);p=skia.Path();L=[]
    for i in range(n): u=(i+.5)/n;X=(u-.5)*520;r=(70+80*sin(u*pi)*(.6+.6*R.random()));L.append((X,-r*.7*flat-60*sin(u*pi)*R.random(),r))
    for X,Y,r in L: p=skia.Op(p,ell(X,Y,r,r*.86),skia.PathOp.kUnion_PathOp)
    p=skia.Op(p,rrect(-420,0,840,400,0),skia.PathOp.kDifference_PathOp);c.save();c.translate(x,y);c.scale(s,s);F(c,p,P['cl'][0]);c.clipPath(p,True)
    for X,Y,r in L: F(c,ell(X+r*.30,Y+r*.42,r*.80,r*.62),P['cl'][1])
    F(c,rrect(-420,-34,840,50,0),P['cl'][1]);F(c,rrect(-420,-14,840,50,0),P['cl'][2]);[F(c,ell(X+r*.4,Y+r*.8,r*.7,r*.36),P['cl'][2]) for X,Y,r in L];c.restore()
def sky(c,P=DAY,x0=-1600,w=5600,hz=560,top=-1500,big=1.):
    """hz: where the sea begins"""
    grad(c,x0,top,w,hz-top,P['sky'],[0,.52,.86,1.]);
    for i,(x,y,s,sd) in enumerate(((-900,250,1.2,3),(150,140,.9,5),(1250,330,1.5,7),(2300,60,1.1,11),(3200,300,1.6,13),(-300,-420,1.5,17),(1700,-520,1.9,19),(3000,-700,1.4,23))): cloud(c,x,y,s*big,P,sd,9 if s<1.3 else 11)
    [F(c,blob([(x,y),(x+w_*.5,y-7),(x+w_,y+2),(x+w_*.5,y+6)]),P['cl'][0],.55) for x,y,w_ in((-1200,430,700),(300,470,520),(1500,455,900),(2700,480,640),(-200,40,600),(900,-160,760),(2400,-260,620))]
def sea(c,P=DAY,x0=-1600,w=5600,hz=560,d=520):
    grad(c,x0,hz,w,d,(mixc(P['sea'][0],P['haze'],.45),P['sea'][0],P['sea'][1]));R=random.Random(8)
    for x,W_,h in((-700,900,60),(700,520,34),(2300,1200,84)): F(c,blob([(x,hz+2,0),(x+W_*.2,hz-h*.7),(x+W_*.45,hz-h),(x+W_*.7,hz-h*.5),(x+W_,hz+2,0)]),mixc(P['shade'],P['haze'],.55));F(c,blob([(x+W_*.45,hz-h),(x+W_*.7,hz-h*.5),(x+W_,hz+2,0),(x+W_*.5,hz+2,0)]),mixc(P['shade'],P['haze'],.35))
    for i in range(150): y=hz+6+d*R.random()**1.7;l=(20+90*R.random())*(.3+1.6*(y-hz)/d);x=x0+w*R.random();F(c,ell(x,y,l,1.2+3*(y-hz)/d),P['sea'][2],.18+.3*R.random())
    for x,y,s in((250,hz+26,.8),(1500,hz+44,1.),(2650,hz+30,.8)): ship(c,x,y,s,P)
def ship(c,x,y,s,P): c.save();c.translate(x,y);c.scale(s,s);D=mixc('#B23A3A',P['shade'],.35);F(c,poly([(-70,-12),(70,-12),(56,8),(-58,8)]),D);F(c,poly([(-44,-12),(-44,-32),(20,-32),(20,-12)]),mixc('#FFF6E4',P['shade'],.2));F(c,poly([(-10,-32),(-6,-60),(10,-60),(12,-32)]),mixc('#F2A13A',P['shade'],.25));F(c,ell(26,-76,20,10),'#FFFFFF',.5);F(c,ell(52,-88,28,11),'#FFFFFF',.35);c.restore()
WALL=['#FFF6E2','#F7D9A8','#F2B48A','#FBE6C6','#E9C7B0','#CFE3D2','#FFE9B8','#F3A98C']
def house(c,x,y,w,h,k,P,far=0.,win=1,roof='flat',sh=.24):
    """y: the roof's edge. light from the left, a dark side to the right"""
    m=lambda q,a=0.: mixc(mixc(q,P['lit'],.16),P['haze'],far);wl=WALL[k%len(WALL)];sd=mixc(wl,P['shade'],.46);sw=w*sh;F(c,rrect(x,y,w,h,0),m(wl));F(c,poly([(x+w-sw,y),(x+w,y),(x+w,y+h),(x+w-sw,y+h)]),m(sd))
    if roof=='flat': F(c,rrect(x-6,y-12,w+12,20,2),m(mixc(wl,'#FFFFFF',.45)));F(c,rrect(x-6,y+4,w+12,7,0),m(mixc(wl,P['shade'],.55)))
    if roof=='dome': F(c,blob([(x+w*.12,y,0),(x+w*.16,y-w*.30),(x+w*.45,y-w*.44),(x+w*.76,y-w*.30),(x+w*.8,y,0)]),m('#5FA6C8'));F(c,blob([(x+w*.5,y,0),(x+w*.55,y-w*.40),(x+w*.76,y-w*.30),(x+w*.8,y,0)]),m('#2F6E9E'));F(c,rrect(x-6,y-6,w+12,14,2),m('#FFF6E4'))
    if roof=='tile': F(c,poly([(x-10,y+4),(x+w*.18,y-w*.24),(x+w*.86,y-w*.24),(x+w+10,y+4)]),m('#D8663F'));F(c,poly([(x+w-sw-6,y+4),(x+w*.7,y-w*.24),(x+w*.86,y-w*.24),(x+w+10,y+4)]),m('#9A3E3E'));[F(c,poly([(x-6+i*w/9.,y+4),(x+w*.18+i*w*.68/9.,y-w*.24),(x+w*.18+i*w*.68/9.+2,y-w*.24),(x-3+i*w/9.,y+4)]),m('#B24A38')) for i in range(1,10)]
    if win:
        n=max(1,int(w/70));R=random.Random(k*7+int(x))
        for j in range(max(1,int((h-20)/84))):
            for i in range(n):
                if R.random()<.18: continue
                X=x+w*(i+.5)/n-10;Y=y+30+j*84;dk=X>x+w-sw-10;F(c,rrect(X-2,Y-2,24,38,1),m(mixc('#FFFFFF',P['shade'],.45 if dk else .05)));F(c,rrect(X,Y,20,34,1),m('#2C3A66' if P['sun'] else ('#FFD36A' if R.random()<.4 else '#2C2452')));sc=['#3E9E8E','#2F6EA8','#C8553D','#7A5AA0'][k%4];sc=mixc(sc,P['shade'],.4 if dk else 0);F(c,rrect(X-13,Y-1,11,36,1),m(sc));F(c,rrect(X+22,Y-1,11,36,1),m(mixc(sc,P['shade'],.25)))
def tank(c,x,y,s,P,far=0.): m=lambda q:mixc(q,P['haze'],far);[F(c,rrect(x+d*s-3*s,y-26*s,6*s,28*s,0),m('#6A5A6E')) for d in(-26,0,26)];F(c,rrect(x-36*s,y-90*s,72*s,66*s,4*s),m('#C87A4A'));F(c,rrect(x+8*s,y-90*s,28*s,66*s,4*s),m('#8A4A4A'));F(c,poly([(x-42*s,y-88*s),(x,y-116*s),(x+42*s,y-88*s)]),m('#7A3E4A'))
def antenna(c,x,y,s,P,far=0.): cl=mixc('#4A3E5E',P['haze'],far);line_(c,[(x,y),(x,y-90*s)],3.4*s,cl);[line_(c,[(x-(30-6*i)*s,y-(86-12*i)*s),(x+(30-6*i)*s,y-(86-12*i)*s)],2.6*s,cl) for i in range(3)]
def cypress(c,x,y,h,P,far=0.): m=lambda q:mixc(mixc(q,P['shade'],0 if P['sun'] else .5),P['haze'],far);F(c,blob([(x,y-h,0),(x+h*.13,y-h*.45),(x+h*.10,y),(x-h*.10,y),(x-h*.13,y-h*.45)]),m('#2F6E54'));F(c,blob([(x+2,y-h*.94,0),(x+h*.13,y-h*.45),(x+h*.10,y),(x+h*.02,y),(x+h*.04,y-h*.5)]),m('#1E4A4E'))
def town(c,P=DAY,x0=-1600,x1=4000,base=620,far=.45,seed=4,step=150,k=1.,rise=0.):
    """a row of houses that climbs. rise: how fast"""
    R=random.Random(seed);x=x0;i=0
    while x<x1:
        w=(130+110*R.random())*k;y=base-(60+130*R.random())*k-rise*(x-x0);rf=R.choice(['flat','flat','flat','tile','dome','flat']);house(c,x,y,w,900*k,int(R.random()*50),P,far,1,rf)
        if rf=='flat':
            z=R.random()
            if z<.25: tank(c,x+w*.3,y-10*k,.8*k,P,far)
            elif z<.5: antenna(c,x+w*.4,y-8*k,1.*k,P,far)
            elif z<.66: hw=60*k;house(c,x+w*.5,y-70*k,hw,62*k,int(R.random()*50),P,far,0)
        if R.random()<.2: cypress(c,x-6,base+40*k,190*k,P,far)
        x+=w*(.86+.3*R.random());i+=1
def tiles(c,x0,x1,y0,y1,a,b,vx=1200.,vy=-1400.,n=9):
    """a floor of clay, running away from you"""
    grad(c,x0,y0,x1-x0,y1-y0,(a,b));dk=mixc(a,'#5A2A4A',.34);ys=[y0+(y1-y0)*(i/float(n))**1.5 for i in range(n+1)]
    for y in ys: F(c,rrect(x0,y,x1-x0,2+3*(y-y0)/(y1-y0),0),dk,.55)
    for i in range(int((x1-x0)/130)+1): X=x0+i*130;d=(y1-y0)/(y0-vy);line_(c,[(X,y0),(X+(X-vx)*d,y1)],2.6,dk,.5)
    R=random.Random(3)
    for i in range(46): j=int(R.random()*n);y,y2=ys[j],ys[j+1];X=x0+130*int(R.random()*(x1-x0)/130);e=lambda X_,Y:X_+(X_-vx)*(Y-y0)/(y0-vy);F(c,poly([(e(X,y),y),(e(X+130,y),y),(e(X+130,y2),y2),(e(X,y2),y2)]),'#FFE2B8' if R.random()<.5 else '#7A2E46',.13)
def parapet(c,x0,x1,y,h,P,cl='#FFF3DC'):
    F(c,rrect(x0,y,x1-x0,h,0),mixc(cl,P['shade'],.40));F(c,rrect(x0,y-16,x1-x0,24,3),mixc(cl,P['lit'],.2));F(c,rrect(x0,y+8,x1-x0,9,0),mixc(cl,P['shade'],.62));R=random.Random(5)
    for i in range(int((x1-x0)/210)): X=x0+60+i*210+40*R.random();F(c,blob([(X,y+34),(X+36,y+28),(X+70,y+40),(X+40,y+52)]),mixc(cl,P['shade'],.30))
def pot(c,x,y,s,k,P):
    m=lambda q:mixc(q,P['shade'],0 if P['sun'] else .35);R=random.Random(k)
    for i in range(11): a=-pi/2+(R.random()-.5)*2.3;L=(40+44*R.random())*s;q=polar((x,y-44*s),a,L);F(c,blob([(x,y-40*s,0),add(lerpp((x,y-44*s),q,.6),(-8*s,0)),q+(0,),add(lerpp((x,y-44*s),q,.6),(8*s,4*s))]),m('#3E9A5E' if i%2 else '#2A7452'));(i%3==0) and k%3!=1 and F(c,ell(*q,9*s,9*s),m(['#F2494F','#F5B82E','#FF9CC4'][k%3]))
    F(c,poly([(x-28*s,y-46*s),(x+28*s,y-46*s),(x+20*s,y),(x-20*s,y)]),m('#D8713F'));F(c,poly([(x+4*s,y-46*s),(x+28*s,y-46*s),(x+20*s,y),(x+4*s,y)]),m('#A04A3A'));F(c,rrect(x-32*s,y-52*s,64*s,13*s,2),m('#E88A52'))
# ================================================================== her roof
FLR=900.;CHX,CHY=400.,330.                                # the chimney of the wash boiler: where the steam comes out
MATX=1180.;PX0,PX1=660.,1740.;TKX=1976.
def roofA(c,P=DAY):
    x0,x1=-900.,2350.;parapet(c,x0,x1,742,140,P);tiles(c,x0,x1,878,1700,'#E08A5A' if P['sun'] else '#B4586A','#B85A4A' if P['sun'] else '#7A3A62',vx=1100.)
    F(c,poly([(x0,878),(x1,878),(x1,906),(x0,896)]),mixc('#8A3A4A',P['shade'],.4),.5)
    for i,(x,s,k) in enumerate(((960,.9,3),(1060,1.05,1),(1730,1.,6),(1820,.85,2),(1920,1.1,5))): pot(c,x,884,s,k,P)
    # the stair house, with the door her father comes out of
    house(c,-420,420,470,480,0,P,0,0,sh=.0);F(c,poly([(50,408),(170,470),(170,900),(50,900)]),mixc('#FFF6E2',P['shade'],.5));F(c,rrect(-300,560,190,336,4),mixc('#2F8E8A',P['shade'],.55));F(c,rrect(-288,572,166,324,2),'#1E2448' if P['sun'] else '#FFC46A');F(c,rrect(-300,548,190,16,2),mixc('#FFFFFF',P['lit'],.3));F(c,poly([(-122,572),(-52,600),(-52,930),(-122,896)]),mixc('#2F8E8A',P['lit'],.1));F(c,poly([(-104,612),(-68,626),(-68,740),(-104,728)]),mixc('#2F8E8A',P['shade'],.4))
    # the wash boiler: brick, a fire, a copper, a long pipe
    X=CHX;m=lambda q:mixc(q,P['shade'],0 if P['sun'] else .3)
    F(c,rrect(X-20,CHY+20,40,470,0),m('#7E88A2'));F(c,rrect(X+4,CHY+20,16,470,0),m('#4E567A'));F(c,rrect(X-15,CHY+20,6,470,0),m('#C6D2DE'));[F(c,rrect(X-25,y,50,12,2),m('#5E6688')) for y in(CHY+130,CHY+280)];F(c,rrect(X-30,CHY+8,60,20,3),m('#5E6688'))
    F(c,rrect(X-150,760,300,150,6),m('#C85A44'));F(c,rrect(X+60,760,90,150,6),m('#8A3444'));R=random.Random(2)
    for j in range(5):
        for i in range(6): xx=X-150+i*52+(26 if j%2 else 0);xx<X+140 and F(c,rrect(xx+2,764+j*29,min(48,X+148-xx),24,2),m('#E07A58' if R.random()<.4 else '#D26A4C'),.55 if xx>X+50 else .9)
    F(c,rrect(X-62,820,104,90,8),'#2A1430');F(c,blob([(X-50,906,0),(X-44,870),(X-24,848,0),(X-10,872),(X+6,842,0),(X+20,872),(X+30,906,0)]),'#FF8A2A');F(c,blob([(X-34,906,0),(X-26,884),(X-14,868,0),(X-4,886),(X+8,870,0),(X+16,906,0)]),'#FFE07A')
    F(c,rrect(X-168,742,336,26,5),m('#F0A27A'));F(c,ell(X,744,132,22),m('#8A4A2A'));F(c,ell(X,742,118,17),m('#5A2A2E'))
    # posts for the washing
    for x in(PX0,PX1): F(c,rrect(x-9,470,18,420,3),m('#C99A62'));F(c,rrect(x+1,470,8,420,3),m('#8E5E3E'));F(c,rrect(x-46,486,92,14,3),m('#A8784A'))
    # a water tank at the end
    [F(c,rrect(x,700,16,200,0),m('#6A5266')) for x in(2010,2210)];F(c,rrect(1980,470,280,250,14),m('#4E9AA8'));F(c,rrect(2140,470,120,250,14),m('#2E6A86'));[F(c,rrect(1974,y,292,12,4),m('#2A5474')) for y in(520,600,680)];F(c,ell(2120,472,140,24),m('#7EC4C8'));F(c,rrect(1996,484,26,220,8),m('#9ADCD8'),.7)
def roofT(c,P=DAY):
    """his: everything at a right angle"""
    x0,x1=-900.,2350.;parapet(c,x0,x1,742,140,P,'#EAF0F4');tiles(c,x0,x1,878,1700,'#E9DDC8' if P['sun'] else '#B08AA0','#C4AE98' if P['sun'] else '#7A5A86',vx=1000.);F(c,poly([(x0,878),(x1,878),(x1,906),(x0,896)]),mixc('#8A6A6A',P['shade'],.5),.5)
    for i in range(5): pot(c,-560+i*150,884,.9,1,P)
    house(c,1500,380,640,520,0,P,0,0,sh=0);F(c,rrect(1640,560,170,340,2),mixc('#3F6FB0',P['shade'],.3));[F(c,rrect(1656+i*74,580+j*108,60,92,2),mixc('#3F6FB0',P['shade'],.55)) for i in range(2) for j in range(3)];F(c,rrect(1626,546,198,16,2),'#FFFFFF');F(c,rrect(1920,560,120,130,2),'#2C3A66');F(c,rrect(1974,560,8,130,0),'#FFFFFF');F(c,rrect(1920,620,120,8,0),'#FFFFFF')
def carpet(c,x,y,s=1.,w=250.):
    c.save();c.translate(x,y);c.scale(s,s);p=poly([(-w*.88,-26),(w*.88,-26),(w,30),(-w,30)]);F(c,p,'#C8283F');c.clipPath(p,True)
    F(c,poly([(-w*.80,-19),(w*.80,-19),(w*.9,22),(-w*.9,22)]),'#F2B84A');F(c,poly([(-w*.75,-14),(w*.75,-14),(w*.84,17),(-w*.84,17)]),'#8C1838')
    for i in range(7): X=(i-3)*w*.22;F(c,poly([(X-16,2),(X,-9),(X+16,2),(X,12)]),'#F2B84A' if i%2 else '#5FB4C8')
    c.restore()
def mat(c,x,y,s=1.): c.save();c.translate(x,y);c.scale(s,s);F(c,ell(4,8,112,25),'#7A2E3E',.45);F(c,ell(0,0,108,24),'#7FD0C0');F(c,ell(0,0,90,18.5),'#F6F1E0');F(c,ell(0,0,70,13.5),'#7FD0C0');F(c,ell(0,0,48,8.5),'#F6F1E0');c.restore()
# ================================================================== the Steps
STW,STH=150.,62.
sty=lambda i:1500.-i*STH
def steps(c,P=DAY):
    """seen from the side: up to the right"""
    m=lambda q:mixc(q,P['shade'],0 if P['sun'] else .35)
    # the wall behind, with doors that climb too
    for i in range(9):
        X=-300+i*420;Y=sty(2)-i*420*STH/STW;house(c,X,Y-900,430,1500,i*3+1,P,.0,0,sh=0);F(c,rrect(X+400,Y-900,30,1500,0),mixc(WALL[(i*3+1)%8],P['shade'],.45));dx=X+140;dy=Y-150
        if i%2==0: F(c,rrect(dx-10,dy-190,130,330,4),mixc('#FFFFFF',P['lit'],.2));F(c,rrect(dx,dy-180,110,320,2),mixc(['#2F6EA8','#3E9E8E','#C8553D','#7A5AA0','#E0A13A'][i//2],P['shade'],.25));F(c,rrect(dx+58,dy-180,4,320,0),'#1E2448',.4)
        else: F(c,rrect(dx-10,dy-240,110,140,2),mixc('#FFFFFF',P['lit'],.2));F(c,rrect(dx,dy-230,90,120,2),'#2C3A66' if P['sun'] else '#FFD36A');F(c,rrect(dx-60,dy-236,48,132,2),m('#3E9E8E'));F(c,rrect(dx+102,dy-236,48,132,2),mixc('#3E9E8E',P['shade'],.35));pot(c,dx+45,dy-100,.8,i,P)
        F(c,poly([(X,Y+STH*0-60),(X+430,Y-60-430*STH/STW),(X+430,Y+400-430*STH/STW),(X,Y+400)]),mixc('#E8B48A',P['shade'],.25))
    for i in range(27):
        x=-300+i*STW;y=sty(i);F(c,rrect(x,y,STW+2,1500,0),m('#C9B79E'));F(c,rrect(x,y,STW+2,24,0),m('#FFF0D2'));F(c,rrect(x,y+24,STW+2,8,0),mixc('#C9B79E',P['shade'],.55));F(c,rrect(x,y,9,STH+2,0),mixc('#C9B79E',P['shade'],.5));R=random.Random(i);[F(c,blob([(x+20+90*R.random(),y+40+200*R.random()),(x+60+60*R.random(),y+52+190*R.random()),(x+40+60*R.random(),y+70+200*R.random())]),'#8A6E6E',.14) for _ in range(3)]
        F(c,poly([(x,y+STH),(x+STW,y+STH),(x+STW,y+1500),(x,y+1500)]),'#6A4A62',.0)
# ================================================================== everybody at once
WB=(960.,250.)                                              # the bun, up on its pole
WP=dict(oru=(560.,905.),tej=(1500.,640.),duda=(300.,560.),goro=(1010.,470.))
def wide(c,P=DAY):
    sky(c,P,-700,3400,540,-500,.62);sea(c,P,-700,3400,540,420);m=lambda q:mixc(q,P['shade'],0 if P['sun'] else .3)
    town(c,P,-700,760,700,.5,21,k=.55,rise=-.02);town(c,P,1100,2700,700,.5,22,k=.55,rise=.02);town(c,P,-700,560,800,.28,23,k=.8,rise=.0);town(c,P,1250,2700,800,.28,24,k=.8,rise=.0)
    # the baker's roof in the middle, and the pole
    house(c,840,480,300,900,3,P,.12,1);F(c,rrect(WB[0]-7,206,14,276,2),m('#B98A5A'));F(c,rrect(WB[0]+1,206,6,276,2),m('#7E5440'));F(c,rrect(WB[0]-7,200,74,11,2),m('#B98A5A'));F(c,ell(WB[0],198,11,11),m('#F2C14E'));F(c,rrect(900,440,60,40,3),m('#C85A44'));F(c,rrect(912,396,24,50,2),m('#8A3444'))
    # hers, his, the other one's
    house(c,120,575,390,900,2,P,.06,1);house(c,1300,655,460,900,5,P,.05,1);antenna(c,1720,650,1.1,P,.05);tank(c,170,568,1.,P,.05);cypress(c,620,900,300,P,.15);cypress(c,1230,880,340,P,.12)
    F(c,rrect(-700,860,2100,60,0),mixc('#FFF3DC',P['shade'],.4));F(c,rrect(-700,850,2100,18,3),mixc('#FFF3DC',P['lit'],.2));tiles(c,-700,1400,918,1500,'#E08A5A' if P['sun'] else '#B4586A','#B85A4A' if P['sun'] else '#7A3A62',vx=600.);pot(c,1210,922,.8,3,P);pot(c,1290,922,.95,5,P);pot(c,140,922,.8,2,P)
def bitmap(f,x0,y0,w,h,s=1.,amt=.02,seed=1,al=False):
    S=skia.Surface(int(w*s),int(h*s));c=S.getCanvas();c.clear(0);c.scale(s,s);c.translate(-x0,-y0);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);b=brush(a[...,:3],amt,seed);return np.dstack([np.minimum(b,a[...,3:]),a[...,3]]) if al else b
if __name__=='__main__':
    R=[]
    def shot(f,k=1.,cx=960,cy=540,x=None):
        S=skia.Surface(1920,1080);c=S.getCanvas();c.clear(col('#FF00FF'));c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];R.append(brush(a))
    def A(P): return lambda c:(sky(c,P),sea(c,P),town(c,P,far=.5),town(c,P,base=760,far=.25,seed=9,k=1.2),roofA(c,P),mat(c,MATX,908),person(c,'oru',dict(at=(MATX,908),yaw=.6,nod=-.3,**eyes(0,.5,-.5))))
    shot(A(DAY),.75,1000,470);shot(A(EVE),.75,1000,470);shot(wide);shot(lambda c:wide(c,EVE));shot(lambda c:(sky(c),steps(c),goat(c,dict(at=(1275,sty(10))))),.7,1100,900);shot(lambda c:(sky(c),sea(c),town(c,base=760,far=.3,seed=31,k=1.1),roofT(c),carpet(c,900,908),person(c,'tej',dict(at=(900,908),yaw=-.5,**eyes(.2,-.6,-.2)))),.8,900,560)
    cv2.imwrite('/tmp/skyset.jpg',np.vstack([np.hstack([cv2.resize(q,(1280,720),interpolation=cv2.INTER_AREA) for q in R[i:i+2]]) for i in range(0,6,2)]),[1,90])
