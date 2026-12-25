"""Two new places for episode 1: under the sofa, and inside the monster's bag."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from fluff2 import *;from fx2 import *;from set2 import Brush,cor,Zone,mix
from mote import mote,button,BR_,BRD,BRL
U_=Zone(wall='#4A3440',wall2='#412D39',line='#1A1017',deep='#1E131B',dark='#281A24',fl='#5C4146',fl2='#543A40',fl3='#644A4D',gap='#2B1B22',lit='#C98A55',lit2='#A86E49',base='#3A2832')
DUSTL='#9A8590'
def R_(L,a,x=0,y=0,s=1.): ca,sa=cos(a),sin(a);return [(x+(q[0]*ca-q[1]*sa)*s,y+(q[0]*sa+q[1]*ca)*s,*q[2:]) for q in L]
# ---- the collection. every thing is an outline (silhouette) and a drawing
SIL=dict(clip=[(-13,-20),(0,-30),(14,-22),(15,20),(2,34),(-12,24)],button=[(23*cos(t),23*sin(t)) for t in np.linspace(0,2*pi,12,endpoint=False)],comb=[(-92,-24,0),(92,-24,0),(92,26,0),(-92,26,0)],key=[(-70,-22),(-44,-34),(-18,-20),(-10,-8,0),(74,-8,0),(74,26,0),(50,26,0),(50,8,0),(-10,8,0),(-20,22),(-46,34),(-70,20)],marble=[(34*cos(t),34*sin(t)) for t in np.linspace(0,2*pi,12,endpoint=False)],
 tooth=[(-24,-26),(0,-20),(24,-26),(28,-4),(16,30),(6,8),(-6,8),(-16,30),(-28,-4)],cap=[(-31,-15),(-44,12),(-20,20),(0,22),(20,20),(44,12),(31,-15),(0,-24)],domino=[(-34,-62,0),(34,-62,0),(34,62,0),(-34,62,0)],stamp=[(-40,-48,0),(40,-48,0),(40,48,0),(-40,48,0)],
 thimble=[(-30,34),(-22,-26),(0,-38),(22,-26),(30,34)],empty=[(-6,-44),(-2,-66),(14,-84),(34,-88),(24,-66),(18,-44),(36,-30),(42,-4),(34,24),(14,36),(-12,36),(-36,28),(-44,4),(-36,-24)])
def outline(c,kind,x,y,a=0.,s=1.,col=DUSTL,al=.75):
    X=cr(R_(SIL[kind],a,x,y,s*1.07),True,6);c.drawPath(topath(X),fillp('#6A5360',.55));Pen(c,3.4,None,len(kind)).stroke(X,5.,True,col=col,a=al,swell=1.6)
def thing(c,kind,x,y,a=0.,s=1.,w=4.):
    P=Pen(c,w);T=lambda L:R_(L,a,x,y,s)
    if kind=='clip': X=cr(T([(-6,14),(-8,-14),(0,-22),(9,-14),(9,18),(2,26),(-5,20),(-4,-8),(1,-12),(4,-8),(4,12)]),False,6);P.stroke(X,3.6*s+P.w*1.3,False);P.stroke(X,3.6*s,False,col='#C9C3B4')
    if kind=='button':
        P.shape(T([(20*cos(v),20*sin(v)) for v in np.linspace(0,2*pi,16,endpoint=False)]),'#C9A24A');P.stroke(cr(T([(14*cos(v),14*sin(v)) for v in np.linspace(0,2*pi,14,endpoint=False)]),True),w*.6,True,col='#8E6528');[P.fill(T([(q+3.6*cos(v),q+3.6*sin(v)) for v in np.linspace(0,2*pi,8,endpoint=False)]),INK) for q in(-5.2,5.2)]
    if kind=='comb':
        P.shape(T([(-90,-24,0),(90,-24,0),(94,-14),(90,-2,0),(-90,-2,0),(-94,-14)]),'#B5613F');[P.shape(T([(-84+i*13.4,-2,0),(-76+i*13.4,-2,0),(-77.5+i*13.4,26,0),(-82.5+i*13.4,26,0)]),'#B5613F',w*.6) for i in range(13) if i not in(4,9)]
    if kind=='key': X=P.shape(T(SIL['key']),'#8F8A7E');P.fill(T([(-44+13*cos(t),13*sin(t)) for t in np.linspace(0,2*pi,10,endpoint=False)]),'#3A2832');P.line(T([(-6,-3),(70,-3)]),w*.6,(.1,.3),'#C9C3B4')
    if kind=='marble':
        X=P.shape(T(SIL['marble']),'#3F6F70');P.clip(X,lambda:(P.fill(T([(-34,6),(-10,18),(14,16),(34,2),(34,40),(-34,40)]),'#6FAEA4'),P.fill(T([(-26,16),(-6,-4),(-2,-20),(6,-22),(6,-4),(-10,16),(-18,26)]),'#D9A63E'),P.fill(T([(0,22),(10,4),(8,-14),(15,-16),(20,2),(12,20)]),'#B8483C'),P.fill(T([(-20,30),(0,34),(22,27),(10,40),(-12,40)]),'#A6D6C8')));P.fill(T([(-24,-12),(-15,-23),(-7,-24),(-14,-10),(-20,-3)]),'#F4FBF4');P.fill(T([(-4,-27),(2,-28),(1,-23),(-3,-22)]),'#F4FBF4')
    if kind=='tooth': P.shape(T(SIL['tooth']),'#EFE6D2');P.line(T([(-12,-18),(-8,-6)]),w*.7)
    if kind=='domino': P.shape(T(SIL['domino']),'#E9DFC8');P.line(T([(-28,0),(28,0)]),w*.8,(0,0));[P.fill(T([(q+6*cos(t),r+6*sin(t)) for t in np.linspace(0,2*pi,8,endpoint=False)]),INK) for q,r in((-15,-42),(15,-20),(0,-31),(-15,20),(15,42))]
    if kind=='stamp':
        P.shape(T(SIL['stamp']),'#E9DFC8',w*.7);[P.fill(T([(q+4*cos(t),r+4*sin(t)) for t in np.linspace(0,2*pi,6,endpoint=False)]),'#3A2832') for q,r in [(-40+i*16,-48) for i in range(6)]+[(-40+i*16,48) for i in range(6)]+[(-40,-32+i*16) for i in range(5)]+[(40,-32+i*16) for i in range(5)]];P.fill(T(cor([(-30,-38),(30,-38),(30,38),(-30,38)])),'#8E4A45');P.fill(T([(-30,38,0),(-30,14),(-8,-6),(8,8),(20,-2),(30,10),(30,38,0)]),'#C98A55')
    if kind=='thimble':
        P.shape(T(SIL['thimble']),'#A9A59A');P.stroke(P.pts(T([(-29,24),(0,30),(29,24)]),False),w*.8,False);[P.fill(T([(q+2.6*cos(t),r+2.6*sin(t)) for t in np.linspace(0,2*pi,6,endpoint=False)]),'#5E5A55') for q,r in((-12,-14),(0,-18),(12,-14),(-16,2),(-5,-2),(6,-2),(17,2),(-10,14),(2,12),(13,14))]
def matchbed(c,x,y,s=1.,w=4.5):
    """a matchbox, cotton wool, half a handkerchief"""
    P=Pen(c,w);T=lambda L:R_(L,0,x,y,s);P.shape(T([(-190,-62,0),(170,-70,0),(214,-34,0),(-160,-24,0)]),'#3A2832');P.shape(T([(-186,-58),(-160,-104),(-96,-96),(-40,-112),(40,-104),(110,-116),(176,-90),(206,-40),(120,-30),(-40,-24),(-150,-28)]),'#D9CDD3');P.line(T([(-120,-84),(-96,-70),(-60,-74)]));P.line(T([(60,-92),(84,-78),(110,-84)]))
    P.shape(T([(10,-112),(90,-124),(190,-98),(224,-40),(228,0,0),(60,10),(40,-40)]),'#7E8FA3');[P.line(T([(50+i*44,-112+i*6),(76+i*42,-56),(86+i*42,2)]),w*.7,(.1,.2),'#56657A') for i in range(4)]
    P.shape(T([(-190,-62,0),(-160,-24,0),(-160,44,0),(-190,4,0)]),'#7D5A3B');F=P.shape(T([(-160,-24,0),(214,-34,0),(214,36,0),(-160,46,0)]),'#A97C4C');P.clip(F,lambda:(P.fill(T([(-130,-16,0),(120,-22,0),(120,30,0),(-130,38,0)]),'#8E3E3A'),P.fill(T([(60-6,-6),(20,-14),(-20,10),(0,24),(44,20)]),'#D9A63E')))
def under(c,t=0,cap=True,things=('comb','key','marble','tooth','domino','stamp','thimble'),lit=1.,sl=0.,lc=None,fc=None):
    """1920x1080. The wall with the outlines at the back, the fringe with the day behind it on the right"""
    z=U_;b=Brush(c,z,3.4,1);c.clear(C(z.deep));VX,VY=1120.,470.;lc=lc or z.lit;fc=fc or(('#E3AE66','#C98A55') if lit>.5 else ('#4C5A6E','#3C485A'))   # sl moves the stripes in the course of a day, lc is their colour, fc the day behind the fringe
    c.drawPath(topath(np.array([(300,196),(1330,196),(1330,716),(300,716)])),fillp(z.wall));[c.drawRect(skia.Rect(300+i*86,196,343+i*86,716),fillp(z.wall2,.8)) for i in range(12)]
    c.drawPath(topath(np.array([(-10,-60),(300,196),(300,716),(-10,1000)])),fillp(z.dark))
    # light through the fringe: slanted stripes over the wall
    c.save();c.clipRect(skia.Rect(300,196,1330,716))
    for i in range(9): x=560+i*92+7*sin(i*2.);w_=26+14*hs(i,2);c.drawPath(topath(np.array([(x+190+sl*1.5,196),(x+190+w_+sl*1.5,196),(x+w_-60+sl*.6,716),(x-60+sl*.6,716)])),fillp(lc,.40*lit))
    c.restore();b.area(cor([(300,650),(1330,650),(1330,716),(300,716)]),z.base,False);b.line([(300,650),(1330,650)],3.,.8,(0,0))
    # floor
    F=topath(np.array([(300,716),(1330,716),(2300,1120),(-600,1120)]));c.save();c.clipPath(F,doAntiAlias=True);c.drawRect(skia.Rect(-10,700,1930,1090),fillp(z.fl))
    for i in range(-9,13):
        x0,x1=VX+(i*96-120),VX+(i*96-120)*2.65;c.drawPath(topath(np.array([(x0,716),(x0+96,716),(x1+254,1100),(x1,1100)])),fillp((z.fl,z.fl2,z.fl3)[i%3]));Pen(c,3.).stroke(np.array([(x0,716),(x1,1100)]),3.4,False,(0,0),col=z.gap)
    for i in range(10): x=700+i*140;w_=48+30*hs(i,2);c.drawPath(topath(np.array([(x+210+sl*.6,716),(x+210+w_*.7+sl*.6,716),(x-560+w_*2.2-sl*.9,1100),(x-560-sl*.9,1100)])),fillp(lc,.62*lit))
    # knots, nails, crumbs: somebody lives here
    for i in range(16): x=-60+2050*hs(i,21);y=735+330*hs(i,22)**1.2;d_=.45+.75*(y-716)/340.;Pen(c,2.).shape([(x+13*d_*cos(v)*(1+.2*sin(3*v)),y+4.6*d_*sin(v)) for v in np.linspace(0,2*pi,9,endpoint=False)],mix(z.fl2,z.deep,.35),1.6*d_);Pen(c,2.).stroke(cr([(x-34*d_,y+2),(x-10*d_,y-8*d_),(x+16*d_,y-8*d_),(x+44*d_,y+1)],False,5),2.2*d_,False,(.4,.4),col=z.gap,a=.7)
    for i in range(34): x=360+1560*hs(i,31);y=728+330*hs(i,32);d_=.45+.75*(y-716)/340.;r=(3.+5.*hs(i,33)**2)*d_;c.drawPath(topath(np.array([(x+r*(1+.3*sin(i+m*2))*cos(m*1.05),y+r*.7*(1+.3*cos(i+m*3))*sin(m*1.05)) for m in range(6)])),fillp(('#C08B52','#A5713F','#D2A469')[i%3] if i%4 else '#6B5A78'))
    Pen(c,3.2).stroke(cr([(1016,1000),(1044,984),(1070,996),(1100,980),(1140,990),(1190,972),(1196,984),(1150,1000),(1110,994)],False,8),4.4,False,(.02,.02),col='#8F8A9A')                                                                  # a hairpin
    c.restore();b.line([(300,716),(1330,716)],4.,.9,(0,0));b.line([(300,196),(300,716)],3.4,.8,(0,0));b.line([(300,716),(-10,1000)],3.4,.8,(0,0))
    # sofa from below: cloth, slats, one tired spring
    c.drawPath(topath(np.array([(-10,-60),(1930,-60),(1930,40),(1330,196),(300,196)])),fillp('#3B2029'))
    for i in range(5): y0=196-i*i*13-i*16;y1=y0-16-i*7;xl=300-(196-y0)*1.30;xr=1330+(196-y0)*3.6;b.area(cor([(xl,y0),(xr,y0),(xr+30,y1),(xl-12,y1)]),'#6B4433' if i%2==0 else '#5E3B2E')
    # what hangs down from a sofa: threads, and in the corner somebody who also lives here
    for i,(x,l) in enumerate(((410,120),(452,74),(1180,150),(1222,60),(1262,104))): s_=5*sin(t*.045+i);Pen(c,2.6).stroke(cr([(x,176),(x+4+s_*.3,176+l*.5),(x-3+s_,176+l)],False,8),2.6,False,(0,.4),col='#6B4A52');Pen(c,2.2).shape([(x-3+s_+7*cos(v)*(1+.3*sin(3*v+i)),176+l+7*sin(v)) for v in np.linspace(0,2*pi,9,endpoint=False)],'#7F6A92',1.8)
    W_=[(300,196)];[Pen(c,1.8).stroke(np.array([(300,196),(300+q[0],196+q[1])]),1.8,False,(0,0),col='#B8A6B4',a=.45) for q in((92,2),(84,34),(62,62),(34,82),(2,92))]
    for r in(.34,.58,.84): Pen(c,1.6).stroke(cr([(300+92*r,196+2*r),(300+74*r,196+26*r),(300+84*r*.97,196+34*r),(300+60*r,196+50*r),(300+62*r,196+62*r),(300+42*r,196+62*r),(300+34*r,196+82*r),(300+16*r,196+76*r),(300+2*r,196+92*r)],False,4),1.6,False,(0,0),col='#B8A6B4',a=.45)
    P=Pen(c,5.);X=[(520+44*sin(q*2*pi)+q*5,34+q*34) for q in np.linspace(0,4.6,60)];P.stroke(cr(X,False,3),12.,False);P.stroke(cr(X,False,3),6.,False,col='#8F8A7E')
    # the fringe: day behind, dark tassels in front
    c.drawPath(topath(np.array([(1330,196),(1930,-10),(1930,1120),(1330,716)])),fillp(fc[0]));c.drawPath(topath(np.array([(1330,610),(1930,860),(1930,1120),(1330,716)])),fillp(fc[1]))
    for i in range(9):
        u=(i/9.)**1.25;v=((i+.80)/9.)**1.25;f=lambda q:1330+600*q;yt=lambda q:196-206*q;yb=lambda q:640+300*q;sw=8*sin(t*.06+i*.7)*(.4+u);b.area([(f(u),yt(u),0),(f(v),yt(v),0),(f(v)+sw,yb(v)-90-40*v),(f((u+v)/2)+sw*1.4,yb((u+v)/2),0),(f(u)+4+sw,yb(u)-90-40*u)],('#7A3A34','#6A302D')[i%2])
    b.area([(1330,176,0),(1930,-40,0),(1930,74,0),(1330,232,0)],'#5A2829')
    # the collection
    PL=dict(comb=(470,300,-.03),key=(730,296,.08),domino=(1236,330,.05),stamp=(960,300,-.05),marble=(420,468,0),thimble=(570,470,0),tooth=(1090,316,0),cap=(700,470,0),clip=(800,472,.12),button=(884,470,0),empty=(990,674,0))
    for k,(x,y,a) in PL.items(): outline(c,k,x,y,a,1.10)
    for k in things: x,y,a=PL[k];c.drawPath(shift(topath(cr(R_(SIL[k],a,x,y,1.1),True,5)),-12,14),fillp(z.deep,.45));thing(c,k,x,y,a,1.10)
    return PL
def denfront(c,t=0,lit=1.):
    """nearest to us and nearly black: the foot of the sofa, lint in the corners"""
    k='#1B0F18';e='#5A3A34' if lit>.5 else '#3A3450'
    A=[(-40,-80,0),(112,-80,0),(120,60),(96,150),(60,250),(84,340),(104,420),(74,520),(50,640),(66,760),(96,820),(100,884),(-40,900,0)];Pen(c,4.).shape(A,k,4.);Pen(c,4.).stroke(cr([(108,40),(86,150),(52,250),(74,340),(92,420),(62,520),(40,640),(56,760),(84,824)],False,7),5.,False,(.1,.2),col=e);Pen(c,3.).stroke(cr([(-10,300),(40,310),(70,300)],False,6),3.,False,(.1,.3),col=e,a=.6);Pen(c,3.).stroke(cr([(-10,790),(40,800),(74,790)],False,6),3.,False,(.1,.3),col=e,a=.6)
    for X,Y,s_,sd in((40,1100,1.5,1),(1840,1120,1.7,5),(1640,1130,1.0,9)): L=[];n=22;[L.extend([(X+150*s_*cos(a)*1.0,Y+92*s_*sin(a),0),(X+(168+30*hs(i,sd))*s_*cos(a+.10),Y+(104+26*hs(i,sd+1))*s_*sin(a+.10))]) for i,a in enumerate(np.linspace(pi,2*pi,n))];c.drawPath(topath(np.vstack([cr(L,False,4),[(X+170*s_,Y+200),(X-170*s_,Y+200)]])),fillp(k));[Pen(c,2.6).stroke(cr([(X+(q-2)*52*s_,Y-86*s_),(X+(q-2)*62*s_+10,Y-118*s_-10*q),(X+(q-2)*80*s_+24,Y-112*s_)],False,6),2.6,False,(0,.5),col=k) for q in range(4)]
B_=Zone(wall='#7E2C33',wall2='#6E242D',line='#2A0D14',deep='#33101A',dark='#4A1721',fl='#8D7488',fl2='#7A6177',fl3='#A08A9B',gap='#4B2C3B',lit='#C9584A',lit2='#E08A5C',base='#5B1C27')
def bagin(c,t=0,breath=0.):
    """inside the bag: seams run up into the dark like the ribs of a church; one patch of light where a lamp shines through the cloth"""
    z=B_;b=Brush(c,z,4.,2);c.clear(C(z.dark));cx,top=1010.,-260.;br=1+.04*breath
    G=[(-900,-60),(-560,60),(-260,150),(-60,196),(120,190),(330,140),(620,50),(960,-80)]
    n=len(G)
    def seam(i,q): X=G[i][0]*br;y=830+G[i][1]*.1;return (cx+X*(1-(1-q)**2.1*.0-q**1.9*.93)+30*sin(q*pi)*np.sign(X)*br*2.2,y+(top-y)*q)
    for i in range(n-1):
        L=[seam(i,q) for q in np.linspace(0,1,14)];R=[seam(i+1,q) for q in np.linspace(0,1,14)];c.drawPath(topath(np.array(L+R[::-1])),fillp(mix(z.wall,z.deep,(.55,.30,.08,.0,.10,.34,.60)[i])))
    # the lamp outside: rings of lighter cloth, hard edges, only between the seams
    for r,a in((430,.16),(300,.22),(180,.34)): c.drawPath(circle(1190,300,r*1.05,r),fillp(z.lit2,a))
    for k in range(26): y=-40+k*34;c.drawPath(topath(np.array([(0,y+14*sin(k)),(1920,y+30+14*cos(k*2.)),(1920,y+33+14*cos(k*2.)),(0,y+3+14*sin(k))])),fillp(z.deep,.10))
    for i in range(n):
        S=[seam(i,q) for q in np.linspace(0,1,18)];P=Pen(c,5.);P.stroke(np.array(S),13.,False,(0,.5),col=z.line);P.stroke(np.array([(x+5,y) for x,y in S]),4.,False,(0,.5),col=z.lit,a=.8)
        for q in range(1,16): x,y=seam(i,q/17.);P.stroke(np.array([(x-13,y-4),(x+13,y+6)]),4.,False,(.2,.2),col=z.line)
    # hills of dust, far to near
    H=[([(-20,760),(180,700),(420,724),(640,650),(900,690),(1130,640),(1400,700),(1660,660),(1940,730)],mix(z.fl2,z.wall,.55),mix(z.fl3,z.wall,.45)),([(-20,860),(200,800),(420,834),(700,762),(960,694),(1170,664),(1330,700),(1560,800),(1760,780),(1940,840)],z.fl2,z.fl3)]
    for j,(L,col,li) in enumerate(H):
        X=cr(L,False,8);A=np.vstack([X,[(1940,1120),(-20,1120)]]);c.drawPath(topath(A),fillp(col));c.save();c.clipPath(topath(A),doAntiAlias=True);c.drawPath(topath(np.vstack([X,(X+np.array([-10,26+j*10]))[::-1]])),fillp(li,.9));c.restore();b.P.stroke(X,4.4,False,col=z.line)
        for i in range(26): x=40+i*74+30*hs(i,j);y=np.interp(x,X[:,0],X[:,1])+34+150*hs(i,j+4);b.P.stroke(cr([(x,y),(x+16,y-10),(x+36,y-4)],False,4),3.,False,(.4,.5),col=z.gap,a=.7)
def bagfront(c,t=0):
    """near hill, dark"""
    z=B_;b=Brush(c,z,4.,3);X=cr([(-20,930),(150,880),(360,930),(620,1010),(900,1030),(1240,1010),(1500,960),(1700,900),(1940,930)],False,8);c.drawPath(topath(np.vstack([X,[(1940,1120),(-20,1120)]])),fillp('#5A4054'));b.P.stroke(X,5.,False,col=z.line)
    for i in range(12): x=60+i*160+40*hs(i,1);y=np.interp(x,X[:,0],X[:,1])+26+40*hs(i,4);b.P.stroke(cr([(x,y),(x+22,y-12),(x+48,y-4)],False,4),3.4,False,(.4,.5),col=z.line,a=.6)
def lint(c,t,n=46,col='#C9B4C4',seed=0):
    for i in range(n):
        sp=.5+hs(i,1);y=(hs(i,2)*1200+t*sp*1.6)%1200-60;x=hs(i,3)*1960+40*sin(t*.03*sp+i);r=2.2+5.5*hs(i,4)**2;c.drawPath(topath(cr([(x-r*1.3,y),(x,y-r*.8),(x+r*1.4,y-r*.2),(x+r*.3,y+r*.9)],True,4)),fillp(col,.9))
def coin(c,x,y,r,a=0.,fl=1.,w=4.):
    P=Pen(c,w);T=lambda L:R_([(q[0],q[1]*fl) for q in L],a,x,y);E=lambda r_:[(r_*cos(t),r_*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)];P.shape([(q[0]+3,q[1]+7) for q in T(E(r))],'#8E6528');P.shape(T(E(r)),'#D0A24A');P.stroke(P.pts(T(E(r*.78)),True),w*.6,True,col='#8E6528')
def knight(c,x,y,s,a=0.,w=4.5):
    P=Pen(c,w);T=lambda L:R_(L,a,x,y,s);P.shape(T([(-60,0,0),(62,0,0),(58,-22),(40,-34),(38,-50),(-36,-50),(-40,-34),(-58,-22)]),'#E3D6B8');P.shape(T([(-34,-50,0),(38,-50,0),(30,-90),(44,-130),(36,-172),(8,-196),(4,-214,0),(-12,-196),(-44,-176),(-74,-140),(-82,-118),(-66,-104),(-40,-112),(-20,-122),(-30,-90)]),'#E3D6B8');P.line(T([(-28,-160),(-22,-164),(-18,-158)]),w);P.line(T([(-70,-122),(-64,-126)]),w*.8);[P.line(T([(10+i*8,-184+i*18),(28+i*4,-170+i*22),(30,-150+i*24)]),w*.7) for i in range(3)]
if __name__=='__main__':
    import sys
    F=[]
    fr=Frame('#000000');c=fr.c;under(c);matchbed(c,560,850,1.0)
    shadow(c,1150,890,150,18,a=.4);fluff(c,1150,884,1.24,4.8,flip=-1,seed=1,btn=19.,mouth='smile',look=(.55,-.55),eye=(1.05,1.05),hN=(-96,-52,'fist',2.2),eN=-1.3,hF=(150,-166,'point',.1),eF=-.5,earN=(-.25,.3,1.),earF=(.30,.5,1.));vig=lambda col:c.drawRect(skia.Rect(0,0,1920,1080),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(960,560),1260,[C(col,0.),C(col,0.),C(col,.6)],[0,.5,1.])));vig(U_.deep);F.append(fr.arr())
    fr=Frame('#000000');c=fr.c;c.save();c.translate(960,540);c.scale(1.34,1.34);c.translate(-1050,-600);bagin(c);sock(c,330,690,1.9,-.5);knight(c,1560,808,1.25,.16);coin(c,520,862,58,-.2,.42);coin(c,640,884,46,.1,.5);duck(c,1770,838,.9,-.3)
    lint(c,30,26);shadow(c,985,748,120,14,'#33101A',.5);fluff(c,880,748,1.02,4.5,seed=2,btn=0,hide='c',mouth='o',m=.7,look=(.75,.5),eye=(1.15,1.15),lean=.10,bend=.12,earN=(-.5,.5,1.),earF=(.05,.3,1.),hN=(-40,-60,'fist',.2),hF=(118,-78,'open',.1),brow=(.3,.3),browa=(-.2,.2));shadow(c,1170,712,46,8,'#33101A',.5);mote(c,1170,712,1.02,4.2,flip=-1,seed=1,eye=(1.15,1.15),look=(.5,-.5),tuft=(.1,.5,1.15),lean=-.06);bagfront(c);lint(c,90,16,'#E3D3DE');c.restore();vig(B_.deep);F.append(fr.arr())
    sheet(F,'places.png',1,1500)
