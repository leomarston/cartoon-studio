"""platz.py: a mini golf course in autumn, and what it stands on. python3 platz.py -> /tmp/platz.jpg
No lines behind, thin lines where somebody can touch something. x in the world's numbers: hut 60, hammock 700-1120, hourglass 1210, windmill 1900, hole nine 2860, hole eighteen 3030, the end 3420. GY: the ground"""
from wer import *
GY=880
HI,HI2='#F6E2B8','#F1C896';GR,GRD,GRH='#9FB560','#7F9A4E','#B7C878';TE,TED,TEH='#4FA680','#3A8468','#6FBE96';KA,KAD='#F3E8CE','#CFBE9A';ST,STD='#8A6048','#66443A'
LAUB=('#E08A3C','#C9583A','#EDB548','#B8473A','#D9A05A')
def himmel(c,x0=-1800,x1=3800,wolken=0.,t=0,tief=0.):
    """tief: how far down everything lies (when you're suddenly much higher up)"""
    G=Pi(c);G.fill(R4(x0,-1400,x1-x0,3400),HI)
    for y,cl in((300,'#F5D9A8'),(470,'#F2CC98')): G.fill(R4(x0,y+tief*.9,x1-x0,2400),cl)
    for i,(x,y,s) in enumerate(((200,170,1.),(900,90,.8),(1500,240,1.2),(2150,130,.9),(-300,260,1.1))):
        X=(x+t*.35-wolken+600)%3200-700;G.fill(uni([ell(X,y+tief*.8,120*s,34*s),ell(X+70*s,y-26*s+tief*.8,70*s,40*s),ell(X-50*s,y-16*s+tief*.8,56*s,28*s)]),'#FCF1D6')
def uni(L): p=skia.Path();p.setFillType(skia.PathFillType.kWinding);[p.addPath(q) for q in L];return p
def huegel(c,X,tief=0.,stadt=True):
    G=Pi(c);y=tief
    P=lambda x0,h,w,cl,par:[G.fill(ell(x0+i*w*1.25-(X*par)%(w*1.25)-w,GY-120+y,w,h),cl) for i in range(-2-int(1200/w),int(4400/(w*1.25))+3)]
    P(-300,330,560,'#DDB98A',.12)
    if stadt:
        for i in range(18): R=random.Random(i);x=(i*260-X*.20)%4680-1400;h=R.uniform(60,130);w=R.uniform(70,120);G.fill(R4(x,GY-300-h+y,w,h+300),'#C79A7E');G.fill(poly([(x-8,GY-300-h+y),(x+w/2,GY-300-h-46+y),(x+w+8,GY-300-h+y)]),'#A97564');[G.fill(R4(x+14+k*30,GY-280-h+y+20,14,18),'#EBCB98') for k in range(int(w//34))]
    P(0,250,420,'#C2AC74',.28);P(200,190,360,'#A8A866',.42)
def baum(c,x,y,s=1.,seed=1,wind=0.,kahl=0.,vorn=False):
    """a crown out of a few flat heaps, each one a bit brighter"""
    R=random.Random(seed);G=Pi(c,3.2);cl=LAUB[seed%3];G.group([(tube([(x,y+6),(x-4*s,y-150*s),(x+4*s+wind*4,y-300*s)],[22*s,15*s,9*s]),ST)],[(tube([(x+12*s,y+6),(x+10*s,y-300*s)],[14*s,8*s]),STD)],lw=3.2 if vorn else 0)
    for k,(dx,dy,r) in enumerate(((-86,-300,92),(80,-310,98),(0,-400,110),(-40,-330,80),(50,-370,70))): X,Y=x+dx*s+wind*(6+k),y+dy*s;rr=r*s*(1-kahl*.6);p=blob([(X+rr*cos(a)*R.uniform(.86,1.12),Y+rr*.82*sin(a)*R.uniform(.86,1.12)) for a in np.arange(0,2*pi,pi/5)]);G.fill(p,cl if k<3 else mixc(cl,'#FFF0C0',.22))
def zaun(c,x0,x1,y,h=92,n=0.):
    G=Pi(c,2.6,n);G.group([(R4(x0,y-h*.74,x1-x0,10),KAD),(R4(x0,y-h*.34,x1-x0,10),KAD)]);[G.group([(poly([(x,y),(x,y-h),(x+11,y-h-14),(x+22,y-h),(x+22,y)]),KA)]) for x in np.arange(x0,x1,46)]
def blatt(G,x,y,a,s,cl): G.fill(move(blob([(-11,0,0),(-3,-7),(12,-1,0),(-1,6)]),x,y,a,s),cl);G.line([rot((x-10*s,y),a,(x,y)),rot((x+9*s,y),a,(x,y))],1.4,mixc(cl,LI,.45))
_R=random.Random(5);BL=[(_R.uniform(-200,3400),_R.random(),_R.uniform(0,2*pi),_R.uniform(1.,1.9),_R.choice(LAUB)) for _ in range(620)]
def laub(c,X,menge=1.,vorn=False,sog=None,t=0):
    """leaves on the ground. sog: (x, how hard) somebody breathes in"""
    G=Pi(c,2.)
    for i,(x,u,a,s,cl) in enumerate(BL[:int(len(BL)*menge)]):
        y=GY-26+u*u*250
        if (u>.55)!=vorn: continue
        if sog:
            k=sog[1]*max(0.,1.4-abs(x-sog[0])/1500.)*(1+.6*sin(i*3.1))
            if k>.02: d=min(1.,k*k*1.2);a+=k*9+t*.6*min(1,k);y=lerp(y,GY-150,d**2)-90*sin(pi*d)*(.5+.5*sin(i));x=lerp(x,sog[0],d)
            if k>=.94: continue
        if -60<x-X<2100: blatt(G,x-X,y,a,s,cl)
def flug(c,t,n=70,seed=3,v=1.,x0=-200,x1=2200,y0=-300,y1=1200,vy=3.2,vx=-1.2,s=1.3,takt=.12):
    """leaves in the air"""
    G=Pi(c,2.);R=random.Random(seed)
    for i in range(n): x,y,f=R.uniform(x0,x1),R.uniform(y0,y1),R.uniform(.7,1.3);Y=y0+(y-y0+t*vy*f*v)%(y1-y0);X=x0+(x-x0+t*vx*v)%(x1-x0)+46*sin(t*takt*f+i);blatt(G,X,Y,.9*sin(t*takt*f+i+1.)+i,s*R.uniform(.8,1.2),R.choice(LAUB))
def fahne(G,x,y,cl,t=0,h=190,a=0.):
    c=G.c;c.save();c.translate(x,y);c.rotate(math.degrees(a));G.group([(tube([(0,0),(0,-h)],[4,3.4]),'#F6EDD6')]);w=5*sin(t*.35);G.group([(blob([(3,-h,0),(40,-h+8+w),(82,-h+20-w,0),(42,-h+36-w*.5),(3,-h+44,0)]),cl)],[(poly([(0,-h+26),(90,-h+22),(90,-h+60),(0,-h+60)]),mixc(cl,LI,.22))]);c.restore()
def muehle(c,x,y,a=0.,s=1.,kopf=1,blatt_=4):
    """hole five. a: how far its sails have turned"""
    G=Pi(c,3.2);c.save();c.translate(x,y);c.scale(s,s*kopf);G.group([(poly([(-92,0),(-62,-250),(62,-250),(92,0)]),'#E9D3A6')],[(poly([(30,-260),(100,-260),(120,10),(44,10)]),'#C9A97E'),(R4(-120,-92,260,20),'#C9583A'),(R4(-120,-190,260,16),'#C9583A')]);G.group([(blob([(-40,2,0),(-38,-46),(0,-70),(38,-46),(40,2,0)]),'#4A3436')]);G.group([(poly([(-84,-244),(0,-338),(84,-244)]),'#C9583A')],[(poly([(10,-340),(100,-240),(24,-240)]),'#96403A')]);G.group([(ell(0,-160,18,20),'#6B8F9A')])
    c.translate(0,-262)
    for k in range(blatt_): g=a+k*pi/2;G.group([(tube([(0,0),polar((0,0),g,150)],[5,4],sm=False),ST)]);p=lambda r,d:add(polar((0,0),g,r),polar((0,0),g+pi/2,d));G.group([(poly([p(36,4),p(148,4),p(148,42),p(36,34)]),'#F6EDD6')],[(poly([p(36,20),p(150,24),p(150,44),p(36,40)]),'#D9C7A0')],lw=2.6);[G.line([p(r,4),p(r,38)],2.) for r in(74,111)]
    G.group([(ell(0,0,13,13),'#F2B93B')]);c.restore()
def huette(c,x,y):
    G=Pi(c,3.2);G.group([(R4(x,y-250,360,250),'#F3E3BE')],[(R4(x+250,y-260,130,280),'#D9C096'),(R4(x-10,y-60,400,80),'#D9A05A')]);G.group([(R4(x+40,y-200,150,96),'#5A7F88')],[(poly([(x+40,y-104),(x+120,y-210),(x+160,y-210),(x+80,y-104)]),'#7FA3A6')]);G.group([(R4(x+26,y-104,178,14),KA)]);G.group([(R4(x+236,y-190,84,190),'#8C5A44')],[(R4(x+290,y-200,40,210),'#6B4238')]);G.group([(ell(x+250,y-92,5,5),'#F2B93B')])
    G.group([(poly([(x-34,y-246),(x+20,y-350),(x+340,y-350),(x+394,y-246)]),'#C9583A')],[(poly([(x-34+i*61+ (54-0)*0,y-240),(x+20+i*46,y-356),(x+43+i*46,y-356),(x-4+i*61,y-240)]),'#F3E3BE') for i in range(7)]);[G.group([(blob([(x-34+i*61,y-248,0),(x-34+(i+1)*61,y-248,0),(x-34+(i+.5)*61+22,y-222),(x-34+(i+.5)*61-22,y-222)]),'#F3E3BE' if i%2==0 else '#C9583A')],lw=2.6) for i in range(7)]
def sanduhr(c,x,y,u,s=1.,a=0.,t=0):
    """how much time is left. u: 0 just turned .. 1 it's over"""
    G=Pi(c,3.2);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);S_='#E9A93C';gl=blob([(-34,-104,0),(34,-104,0),(33,-74),(5,-52),(33,-30),(34,0,0),(-34,0,0),(-33,-30),(-5,-52),(-33,-74)]);G.group([(gl,'#E4EEE2')]);o=lerp(-96,-54,u);w=lerp(34,2,u)
    def f():
        u<.985 and G.fill(poly([(-w-10,o),(0,o+8*(1-u)),(w+10,o),(6,-50),(-6,-50)]),S_);h=44*u**.7;G.fill(blob([(-40,4,0),(-34,-h*.35),(0,-h),(34,-h*.35),(40,4,0)]),S_);u<.985 and G.line([(0,-54),(1.5*sin(t*2.),-4)],3.6,S_,(1,1),sm=False);G.fill(poly([(-26,-100),(-16,-100),(-20,-80),(-26,-78)]),'#FFFFFF',.8)
    G.clip(gl,f);G.line([(-34,-104),(-33,-74),(-5,-52),(-33,-30),(-34,0)],3.);G.line([(34,-104),(33,-74),(5,-52),(33,-30),(34,0)],3.);[G.group([(rrect(-44,yy,88,13,5),'#8C5A44')],[(R4(16,yy-2,40,20),'#6B4238')]) for yy in(-116,-2)];[G.group([(R4(xx,-104,6,104),'#8C5A44')],lw=2.4) for xx in(-43,37)];c.restore()
def tisch(c,x,y): G=Pi(c,3.2);G.group([(tube([(x-26,y-96),(x-34,y)],[5,5]),ST),(tube([(x+26,y-96),(x+34,y)],[5,5]),ST)]);G.group([(rrect(x-60,y-108,120,14,5),'#B9835A')],[(R4(x+20,y-110,60,20),'#8F6048')])
def matte(c,x0,x1,y,dx=0.,schlaf=True,t=0,zz=0.,um=0.,leer=False,q=None,hut=0.,lid=1.,px=0.):
    """the hammock with the boss in it. dx: how it swings, um: he's falling out"""
    G=Pi(c,3.2);m=(x0+x1)/2+dx;yy=y+92-abs(dx)*.12;A,B=(x0,y),(x1,y);l,r=(m-124,yy-18),(m+124,yy-18);[G.line([A,(l[0]+k*4,l[1]+k*6)],3.,sm=False) for k in(-1,0,1)];[G.line([B,(r[0]-k*4,r[1]+k*6)],3.,sm=False) for k in(-1,0,1)]
    if not leer:                                                 # his belly, his slippers, his hat over his eyes
        a_=5*sin(t*.12);c.save();c.translate(m,yy);G.group([(tube([(96,-8),(126,-46)],[13,11]),TF)]);schuh(G,132,-46,-1.2,.8,'#5A3E3A','#E9DCC0');G.group([(blob([(-86,0),(-70,-42),(-10,-66-a_),(56,-46-a_*.6),(92,-6),(20,20)]),'#E4D6A8')],[(blob([(20,0),(40,-44-a_),(80,-30),(110,0),(60,30)]),'#C9A24E')]);G.group([(tube([(-78,-22),(-112,-34)],[17,17]),TF)]);G.group([(blob([(-150,-34),(-140,-62),(-112,-70),(-90,-54),(-92,-26),(-116,-12),(-140,-14)]),TF)]);w=max(0.,sin(t*.12));G.group([(blob([(-124,-30),(-108,-40),(-92,-34),(-84,-14-w*6),(-104,-18-w*9),(-128,-16-w*9),(-146,-20-w*6),(-140,-34)]),TB)],lw=2.8);hut>.05 and (auge(G,-131,-60,10,12,px,-.2,lid,.8,TF,.0),auge(G,-109,-62,9,11,px,-.2,lid,.8,TF,.0));c.translate(-34*hut,30*hut);c.rotate(-70*hut,-140,-60);G.group([(blob([(-152,-46,0),(-160,-74),(-128,-92),(-98,-80),(-92,-56,0)]),'#8C3F4A')]);G.group([(ell(-134,-92,9,8),'#F2B93B')],lw=2.8);c.restore()
    G.group([(blob([(l[0]-4,l[1]-8,0),(m-60,yy+4),(m+60,yy+4),(r[0]+4,r[1]-8,0),(m+90,yy+44),(m,yy+58),(m-90,yy+44)]),'#D9694A')],[(poly([(m+k*50-14,yy-60),(m+k*50+10,yy-60),(m+k*46+10,yy+90),(m+k*46-14,yy+90)]),'#F3E3BE') for k in(-2,-1,0,1,2)])
def loch(G,x,y,r=38.,cl='#2A2030',f=1.): G.group([(ell(x,y,r*f,r*.36*f),cl)],lw=3.)
def bahn(c,X,x0=1300,x1=3420,teppich=1.,t=0,nase=0.,l1=38.,l2=38.,flag=True,weit=2120,kahl=None,falten=0.):
    """the lane from the first tee to hole nine. teppich: how much of the carpet still lies there, from the left. nase: the hump swells"""
    G=Pi(c,3.2);x=lambda v:v-X;hu=lambda v:(150+34*nase)*math.exp(-((v-2945)/(190.+20*nase))**4) if abs(v-2945)<420 else 0.;xs=np.arange(max(x0,X-120),min(x1,X+weit)+1,30)
    if len(xs)<2: return
    o=[(x(v),GY-44-hu(v)) for v in xs];u=[(x(v),GY+34-hu(v)*.55) for v in xs];cl=TE if teppich>=1 else '#B79A72';G.group([(poly(o+u[::-1]),cl)],[(poly([(p[0],p[1]-16) for p in u]+[(p[0],p[1]+30) for p in u[::-1]]),TED if teppich>=1 else '#94785A')])
    if kahl:                                                     # where the carpet has gone
        n_=sum(1 for v in xs if v<kahl);n_>1 and G.group([(poly(o[:n_]+u[:n_][::-1]),'#BFA279')],[(poly([(p[0],p[1]-16) for p in u[:n_]]+[(p[0],p[1]+30) for p in u[:n_][::-1]]),'#9C8058')]+[(ell(o[i][0]+9,(o[i][1]+u[i][1])/2,7,3),'#9C8058') for i in range(0,n_,2)],lw=2.6)
    if falten:                                                   # put back, more or less
        for v in(1480,1620,2150,2330,2480,2660): p=blob([(x(v)-34,GY+30,0),(x(v)-14,GY-46*falten-14),(x(v)+10,GY-60*falten-20),(x(v)+38,GY+30,0)]);G.group([(p,TEH)],[(R4(x(v)+4,GY-120,60,160),TE)],lw=2.8)
    for k in(0,): G.group([(poly([(p[0],p[1]-3) for p in u]+[(p[0],p[1]+16) for p in u[::-1]]),KA)],[(poly([(p[0],p[1]+8) for p in u]+[(p[0],p[1]+20) for p in u[::-1]]),KAD)]);G.group([(poly([(p[0],p[1]-7) for p in o]+[(p[0],p[1]+3) for p in o[::-1]]),KA)],lw=2.6)
    y9=GY-32-hu(2860);loch(G,x(2860),y9+8,l1);loch(G,x(3030),GY-32-hu(3030)+8,l2);flag and (fahne(G,x(2884),y9+6,'#D8523E',t,a=.02*sin(t*.2)+nase*.1),fahne(G,x(3054),GY-32-hu(3030)+6,'#F2B93B',t+9,a=.03*sin(t*.23)-nase*.1))
def boden_(c,X,ende=False,tief=False):
    """the ground: grass with stripes, everything before the lane"""
    G=Pi(c);r=3480-X if ende else 3800;l=-1800 if not ende else max(-600,-260-X)
    G.fill(poly([(l,GY-52),(r,GY-52),(r+30,GY+60),(r-20,GY+700),(l,GY+700)]),GR);G.fill(poly([(l,GY+96),(r+16,GY+110),(r-20,GY+700),(l,GY+700)]),GRD if 0 else mixc(GR,GRD,.55))
    R=random.Random(8)
    for i in range(90): x,y=R.uniform(-300,3400)-X,GY-30+R.random()**1.5*240;-40<x<2000 and x<r-30 and [G.line([(x+k*7,y),(x+k*11,y-16-6*(k==0))],3.,GRH if i%2 else GRD,(1,.3),sm=False) for k in(-1,0,1)]
def platz(c,X,t=0,laub_=1.,sails=None,tief=0.,wolken=0.,insel=False,sand=0.,matte_=None,uhr=True,hinten=True,flag=True,sog=None,muehle3=False,muehlkopf=1,**b):
    """everything, seen by somebody who stands at X"""
    if hinten: himmel(c,wolken=wolken,t=t,tief=tief);huegel(c,X,tief)
    if not insel:
        for i in range(-3,16): x=-260+i*340-X*.72;-1100<x<3100 and tief<1300 and baum(c,x,GY-40+tief*1.35,.94+.12*(i%3),seed=i+3,wind=2*sin(t*.05+i))
    else: Pi(c)
    hinten and not insel and Pi(c).fill(R4(-1800,-1500,5600,GY+1500),'#F8E6C2',.30)
    boden_(c,X,insel);zaun(c,-200-X if not insel else max(-240-X,-240-X),3440-X,GY-50)
    if X<760: huette(c,80-X,GY-20)
    if X<1500:
        for x,s in((690,5),(1130,6)): baum(c,x-X,GY-4,1.12,seed=s,wind=2*sin(t*.05+x),vorn=True)
        matte(c,700-X,1122-X,GY-190,**{'dx':10*sin(t*.09),'t':t,**(matte_ or {})});tisch(c,1230-X,GY+30);uhr and sanduhr(c,1230-X,GY+30-108,sand,.62,t=t)
    bahn(c,X,t=t,flag=flag,weit=4000 if insel else 2120,**b);(insel or -300<1900-X<2300) and muehle(c,1900-X,GY+14,(t*.03 if sails is None else sails),blatt_=3 if muehle3 else 4) if muehlkopf>0 else muehle(c,1900-X,GY+14-338,(sails or 0.),1.,-1,3);laub_>0 and laub(c,X,laub_,sog=sog,t=t)
if __name__=='__main__':
    def a(X): return lambda c:(platz(c,X,10),laub(c,X,1.,True))
    A=[board(a(x)) for x in(0,1000,1900)]
    def k(c):
        platz(c,1000,10,sand=.3);A_=Sag([(0,dict(lid=(.5,.5),px=.8))],x=700,y=GY+110,sc=1.1);B_=Dime([(0,dict(mund='zaehne',w=.6))],x=1080,y=GY+110,sc=1.1);A_.draw(c,5);B_.draw(c,5);laub(c,1000,1.,True)
    A.append(board(k));cv2.imwrite('/tmp/platz.jpg',np.vstack([np.hstack(A[:2]),np.hstack(A[2:])])[::2,::2],[1,92])
