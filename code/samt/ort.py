"""ort.py: where it happens. A museum with red lines in the air, the roofs, a bench under a lamp, a warm room. python3 ort.py -> /tmp/ort.jpg
The town is one long place. x=0 is the bench, the roofs go to the right. The thread can lie across all of it"""
from oma import *
N0,N1_,N2_,N3='#1F2A68','#34479A','#5870C4','#8CA0E4';LA,LAD='#FFD07A','#D98A46'
GY=900.                                                          # the street
def KZ(c,z,x,y,a=0.): c.translate(960,540);a and c.rotate(math.degrees(a));c.scale(z,z);c.translate(-x,-y)
def himmel(c,mx=1380,my=300,mr=210,t=0,z=1.):
    """drawn before the camera: it's too far away to move"""
    G=Pic(c);[G.fill(R4(-20,y,1960,1100),cl) for y,cl in((-20,N0),(210,'#27347C'),(400,N1_),(590,'#4359AE'),(760,N2_))];R=random.Random(3)
    for i in range(46): x,y=R.uniform(0,1920),R.uniform(0,520);G.fill(ell(x,y,1.6+R.random()*1.6,1.6+R.random()*1.6),'#DCE6FF',.35+.4*abs(sin(t*.05+i)))
    if mr: G.fill(ell(mx,my,mr*1.34,mr*1.34),'#6E86D6',.35);G.fill(ell(mx,my,mr*1.14,mr*1.14),'#9FB2EC',.35);G.fill(ell(mx,my,mr,mr),'#F4F1D8');[G.fill(ell(mx+a*mr,my+b*mr,r*mr,r*mr*.9),'#DCD8BE') for a,b,r in((-.42,-.2,.2),(.3,.36,.25),(.1,-.52,.11),(-.24,.5,.12),(.56,-.18,.1))]
def fern(c,X,p=.25,y=760,cl='#2E3D8C',seed=1,h=(120,330),l=0):
    """houses far away. X: where the camera is"""
    G=Pic(c);R=random.Random(seed);x=-400-X*p%1e9;x=-(X*p)%260-520;i=int(math.floor((X*p)/260.))*-1
    k0=int(math.floor(X*p/260.))
    for k in range(k0-2,k0+10):
        R=random.Random(seed*1000+k);x=k*260-X*p;H_=R.uniform(*h);w=R.uniform(230,300);G.fill(R4(x,y-H_,w,1200),cl);ty=R.randrange(4)
        if ty==0: G.fill(poly([(x-10,y-H_),(x+w*.5,y-H_-90),(x+w+10,y-H_)]),cl)
        elif ty==1: G.fill(R4(x+w*.6,y-H_-60,34,70),cl)
        elif ty==2: G.fill(R4(x+w*.3,y-H_-54,90,60),cl);G.fill(poly([(x+w*.3-8,y-H_-54),(x+w*.3+45,y-H_-86),(x+w*.3+98,y-H_-54)]),cl)
        for a in range(3):
            for b in range(3):
                if R.random()<.34: G.fill(R4(x+34+a*66,y-H_+40+b*70,24,32),LA if l<.5 else LA,.75)
def fenster(G,x,y,w,h,an=0,R=None):
    G.group([(R4(x,y,w,h),LA if an else '#2A3676')],[(poly([(x,y+h),(x+w,y+h),(x+w,y+h*.42)]),LAD if an else '#222C64')]+([(poly([(x+w*.12,y),(x+w*.45,y),(x+w*.05,y+h),(x-w*.2,y+h)]),'#4256A8')] if not an else []),lw=3.);G.line([(x+w/2,y),(x+w/2,y+h)],4.,TK,(1,1),sm=False);G.line([(x,y+h*.5),(x+w,y+h*.5)],4.,TK,(1,1),sm=False);G.group([(R4(x-8,y+h,w+16,11),'#7F93DC')],lw=2.6)
# the roofs he runs over: (x from, x to, height of the edge, what's on it)
DA=[(420,1480,250,('kamin',900)),(1640,2500,180,('mast',2050)),(2680,3560,290,('hahn',3160)),(3740,4700,210,('tank',4300)),(4860,5900,270,('kamin',5300)),(6060,7000,190,('mast',6500))]
KAM=(900,250);MAST=(2050,180);HAHN=(3160,290);TANK=(4300,210)
def kamin(G,x,y,s=1.): G.group([(R4(x-46*s,y-150*s,92*s,156*s),'#A05A6E')],[(R4(x-46*s,y-150*s,40*s,160*s),'#6E3A58')]+[(R4(x-46*s+(i%2)*22*s+j*46*s,y-140*s+i*26*s,3,22*s),'#5A2E4C') for i in range(6) for j in range(3)],lw=4.);G.group([(R4(x-58*s,y-172*s,116*s,26*s),'#C27A80')],[(R4(x-58*s,y-172*s,44*s,30*s),'#8A4C64')],lw=4.);[G.group([(tube([(x+u*s,y-172*s),(x+u*s,y-212*s)],[13*s,15*s],False),'#7A4460')],lw=3.4) for u in(-24,24)]
def mast(G,x,y,t=0): G.group([(tube([(x,y),(x,y-420)],[9,6],False),'#C9D4F6')],[(tube([(x-5,y),(x-4,y-420)],[4,3],False),'#7F8FC8')],lw=3.6);G.group([(ell(x,y-428,14,14),GU)],lw=3.4);w=[(x+6+i*26,y-404+9*sin(t*.3-i*.7)*i/6.) for i in range(9)];G.group([(poly(w+[(p[0],p[1]+92) for p in w[::-1]]),'#54B0A0')],[(poly([w[2],w[4],(w[4][0],w[4][1]+100),(w[2][0],w[2][1]+100)]),'#EAF2E0'),(poly([w[6],w[7],(w[7][0],w[7][1]+100),(w[6][0],w[6][1]+100)]),'#3A8478')],lw=3.6)
def hahn(G,x,y,a=0.): 
    G.group([(poly([(x-70,y+4),(x,y-120),(x+70,y+4)]),'#6E5AA8')],[(poly([(x-70,y+4),(x,y-120),(x-10,y+4)]),'#4A3A80')],lw=4.);G.group([(tube([(x,y-110),(x,y-270)],[6,5],False),'#C9D4F6')],lw=3.4);k=cos(a);T=lambda P:[(x+p[0]*k,y-300+p[1])+tuple(p[2:]) for p in P];G.group([(blob(T([(-70,-40,0),(-46,-4),(-10,24),(30,14),(46,-20),(66,-24,0),(50,-44),(34,-52),(18,-30),(-8,-20),(-34,-30)])),GU)],[(blob(T([(-70,-10),(0,4),(60,-6),(60,40),(-70,40)])),GUD)],lw=3.8);G.group([(blob(T([(26,-50,0),(24,-70),(36,-60),(42,-74),(50,-46,0)])),ROT)],lw=3.);G.group([(tube([(x-60*k,y-240),(x+60*k,y-240)],[5,5],False),'#C9D4F6')],lw=3.)
def tank(G,x,y): [G.group([(tube([(x+u,y-90),(x+u*1.12,y+2)],[7,7],False),'#5A4A7E')],lw=3.4) for u in(-70,0,70)];G.group([(R4(x-94,y-250,188,164),'#9A6A5E')],[(R4(x-94,y-250,70,170),'#6E4456')]+[(R4(x-94+i*27,y-250,3,170),'#5A3848') for i in range(8)]+[(R4(x-100,y-220,200,9),'#4C3A5E'),(R4(x-100,y-120,200,9),'#4C3A5E')],lw=4.2);G.group([(poly([(x-108,y-246),(x,y-330),(x+108,y-246)]),'#7E8FD0')],[(poly([(x-108,y-246),(x,y-330),(x-14,y-246)]),'#56669E')],lw=4.2)
DING=dict(kamin=kamin,mast=mast,hahn=hahn,tank=tank)
def daecher(c,t=0,ab=0,bis=99,dreh=0.,nur=None):
    """the row of houses. the camera is already set"""
    G=Pic(c)
    for i,(a,b,y,(was,wx)) in enumerate(DA):
        if i<ab or i>bis: continue
        R=random.Random(i+5);w=b-a;cl=('#5A6CB8','#6A62AE','#4F74B4')[i%3];cd=mixc(cl,'#1E2766',.42);G.group([(R4(a,y,w,1400),cl)],[(R4(a,y,w*.16,1400),cd),(R4(a,y,w,64),mixc(cl,'#1E2766',.55))]+[(R4(a+R.uniform(0,w-60),y+R.uniform(90,1000),46,14),cd,.5) for _ in range(26)],lw=4.6)
        n=int((w-120)//190)
        for j in range(n):
            for k in range(4): fenster(G,a+100+j*(w-120)/n,y+130+k*210,84,118,an=R.random()<.30)
        if was=='mast': mast(G,wx,y,t)
        elif was=='hahn': hahn(G,wx,y,dreh)
        else: DING[was](G,wx,y)
        G.group([(R4(a-26,y-6,w+52,34),'#8597E0')],[(R4(a-26,y+14,w+52,30),'#5466B4'),(R4(a-26,y-6,w+52,6),'#C9DAFF')],lw=4.4)
def stadt(c,z,x,y,t=0,mond=(1380,300,210),a=0.,ab=0,bis=99,dreh=0.,n=1):
    """sky, far, middle, the roofs. (x,y): what the camera looks at"""
    himmel(c,mond[0]-x*.03,mond[1]-(y-300)*.05,mond[2],t);c.save();c.translate(0,-(y-300)*.22);fern(c,x,.12,800,'#3C4E9E',1,(160,420));fern(c,x,.30,980,'#2F3F8A',2,(200,430));c.restore();KZ(c,z,x,y,a);n and daecher(c,t,ab,bis,dreh)
def bank(c,x=0.,y=GY,vorn=0):
    """the bench, seat at y-96"""
    G=Pic(c,4.6);H_,HD_='#B5703E','#7E4632'
    if not vorn:
        [G.group([(tube([(x+u,y-190),(x+u+8,y-96),(x+u-6,y)],[8,8,9],False),'#3B3F6E')],lw=3.6) for u in(-196,196)];[G.group([(rrect(x-230,y-208+i*38,460,28,6),H_)],[(R4(x-230,y-190+i*38,460,14),HD_)],lw=4.) for i in range(2)]
    else: G.group([(rrect(x-236,y-104,472,26,6),H_)],[(R4(x-236,y-90,472,16),HD_)],lw=4.);[G.group([(tube([(x+u,y-80),(x+u-4,y)],[8,9],False),'#3B3F6E')],lw=3.6) for u in(-196,196)]
def laterne(c,x,y=GY,licht=1.,h=560.,vorn=1):
    G=Pic(c,4.6)
    if licht: G.fill(poly([(x-40,y-h+10),(x+40,y-h+10),(x+430,y+10),(x-430,y+10)]),'#FFD98A',.22*licht);G.fill(poly([(x-30,y-h+10),(x+30,y-h+10),(x+250,y+10),(x-250,y+10)]),'#FFE6A8',.20*licht);G.fill(ell(x,y+16,430,44),'#FFD98A',.30*licht);G.fill(ell(x,y-h,130,130),'#FFE6A8',.25*licht)
    if vorn: G.group([(tube([(x,y),(x,y-h)],[11,7],False),'#2F3468')],[(tube([(x-5,y),(x-3,y-h)],[4,3],False),'#1F2350')],lw=4.);G.group([(poly([(x-34,y-h),(x+34,y-h),(x+24,y-h-70),(x-24,y-h-70)]),'#FFF1C4')],lw=4.);G.group([(poly([(x-44,y-h-68),(x+44,y-h-68),(x,y-h-108)]),'#2F3468')],lw=4.)
def strasse(c,t=0,licht=1.,x0=-1500,x1=2200):
    """the little square: a wall, a door, a shop that's shut"""
    G=Pic(c)
    G.group([(R4(x0,-500,x1-x0,1400),'#4A5CA8')],[(R4(x0,-500,x1-x0,760),'#3F509A')]+[(R4(x0+((i*137)%(x1-x0)),300+(i*71)%560,50,14),'#40529A') for i in range(60)],lw=0)
    for i,x in enumerate((-1150,-760,330,760,1180)): fenster(G,x,330,120,180,an=i in(1,4));fenster(G,x,0,120,180,an=i in(2,))
    G.group([(R4(-420,470,190,GY-470),'#7A4A7E')],[(R4(-420,470,60,GY-470),'#553260')],lw=4.4);G.group([(R4(-394,500,138,170),'#2A3676')],[(poly([(-394,670),(-300,500),(-256,500),(-350,670)]),'#4256A8')],lw=3.4);G.group([(ell(-262,710,9,9),GU)],lw=3.);G.group([(R4(-450,446,250,28),'#8597E0')],lw=4.)
    G.fill(R4(x0,GY,x1-x0,500),'#39488C');G.fill(R4(x0,GY,x1-x0,12),'#7F93DC');[G.line([(x0+i*210,GY+12),(x0+i*210-130,GY+300)],4.,'#2C3978',(1,1),sm=False) for i in range(19)]
# ------------------------------------------------------------------ the museum
HB_,HBD_='#1E5A66','#123A4A'
def halle(c,X=0.,t=0,strahl=1.,sockel=None,zeug=1):
    """X: how far we are along the hall"""
    G=Pic(c);G.fill(R4(0,0,1920,1080),HB_);G.fill(R4(0,0,1920,330),'#184A58');G.fill(R4(0,860,1920,220),'#2E7078');G.fill(R4(0,860,1920,10),'#6FC0BC')
    for k in range(-1,8):
        x=k*620-X*.7%620*1.
        G.fill(R4(x+130,250,360,610),'#1A4F5C');G.group([(R4(x+190,330,240,300),'#C89A4A')],[(R4(x+212,352,196,256),('#5A3A5E','#7A4A3E','#2F5A7E','#5E6A3A')[(k+int(X*.7//620))%4])]+[(poly([(x+212,608),(x+300,440),(x+350,520),(x+408,430),(x+408,608)]),('#8E5BA8','#C27A50','#4F90B4','#93A050')[(k+int(X*.7//620))%4])],lw=4.)
        G.group([(R4(x-40,0,96,860),'#3A8288')],[(R4(x-40,0,34,860),'#23606C'),(R4(x+30,0,8,860),'#74C4BE')],lw=4.4);G.group([(R4(x-62,820,140,42),'#4F9A9A')],lw=4.2);G.group([(R4(x-62,40,140,44),'#4F9A9A')],lw=4.2)
    for i in range(16): x=i*180-X%180;G.line([(x,870),(x-190,1080)],3.,'#246068',(1,1),sm=False)
def mondstrahl(c,x,b0=90,b1=300,y1=960,a=.34): G=Pic(c);G.fill(poly([(x-b0,-20),(x+b0,-20),(x+b1,y1),(x-b1,y1)]),'#CFF3EE',a*.55);G.fill(poly([(x-b0*.6,-20),(x+b0*.6,-20),(x+b1*.62,y1),(x-b1*.62,y1)]),'#E6FFFA',a*.6);G.fill(ell(x,y1,b1,34),'#CFF3EE',a)
def laser(c,a,b,an=1.,t=0):
    if an<=0: return
    b=(lerp(a[0],b[0],an),lerp(a[1],b[1],an));G=Pic(c);G.line([a,b],20.,'#FF2F55',(1,1),.22,sm=False);G.line([a,b],7.,'#FF3F5E',(1,1),sm=False);G.line([a,b],2.6,'#FFE3E6',(1,1),sm=False)
def diamant(c,x,y,s=1.,a=0.,t=0,rand=True):
    G=Pic(c,4.4);T=lambda P:[(lambda q:(x+q[0],y+q[1]))(rot((p[0]*s,p[1]*s),a)) for p in P];O=T([(-34,-22),(34,-22),(54,2),(0,56),(-54,2)]);G.group([(poly(O),'#8FF0F4')],[(poly(T([(-34,-22),(-54,2),(-20,2)])),'#C9FBFA'),(poly(T([(-34,-22),(0,-22),(-20,2)])),'#FFFFFF'),(poly(T([(0,-22),(34,-22),(20,2),(-20,2)])),'#A8F5F6'),(poly(T([(34,-22),(54,2),(20,2)])),'#5CCFE0'),(poly(T([(-54,2),(-20,2),(0,56)])),'#74E0EA'),(poly(T([(20,2),(54,2),(0,56)])),'#3AA8C8')],lw=4.*min(1.,s**.5));G.line(T([(-54,2),(54,2)]),2.6*s,'#2B86A8',(1,1),sm=False)
def funkel(c,x,y,d,s=40.,n=12):
    if 0<=d<n: k=sin(pi*d/n)*s;Pic(c).fill(poly([(x,y-k),(x+k*.16,y-k*.16),(x+k,y),(x+k*.16,y+k*.16),(x,y+k),(x-k*.16,y+k*.16),(x-k,y),(x-k*.16,y-k*.16)]),'#FFFFFF')
def sockel(c,x,y=870,h=300,glas=None,kissen=1):
    """the pedestal, its cushion, its glass (None: gone, else how far it's been lifted)"""
    G=Pic(c,4.6);G.group([(R4(x-90,y-h,180,h),'#D9D3E6')],[(R4(x-90,y-h,58,h),'#8F88B8'),(R4(x-60,y-h+60,120,h-100),'#C3BBD8')],lw=4.6);G.group([(R4(x-120,y-h-26,240,34),'#F1EDFA')],[(R4(x-120,y-h-26,70,34),'#A9A2CC')],lw=4.4);kissen and G.group([(blob([(x-84,y-h-26,0),(x-92,y-h-50),(x,y-h-58),(x+92,y-h-50),(x+84,y-h-26,0)]),'#8E3F86')],[(blob([(x-100,y-h-20,0),(x-100,y-h-60,0),(x-30,y-h-60,0),(x-40,y-h-20,0)]),'#5E2860')],lw=4.)
def haube(c,x,y,a=0.): G=Pic(c,4.);c.save();c.translate(x,y);c.rotate(math.degrees(a));B=blob([(-96,0,0),(-96,-110),(0,-190),(96,-110),(96,0,0)]);G.fill(B,'#D9FBF8',.26);c.drawPath(B,skia.Paint(AntiAlias=True,Color=col('#E9FFFC'),Style=skia.Paint.kStroke_Style,StrokeWidth=5.));G.line([(-62,-24),(-62,-90),(-36,-132)],9.,'#FFFFFF',(.4,.2),.8);G.group([(ell(0,-196,12,12),GU)],lw=3.4);c.restore()
if __name__=='__main__':
    R=[]
    def a(c): halle(c,100);mondstrahl(c,1200);sockel(c,1200);diamant(c,1200,470,1.3);haube(c,1200,548);laser(c,(200,0),(700,860));laser(c,(0,700),(1100,300));c.translate(560,900);c.scale(1.2,1.2);katze(c,dict(),5,rand='#CFF3EE')
    def b(c): stadt(c,.8,1500,100);c.translate(1100,250);c.scale(1.1,1.1);katze(c,dict(),5)
    def d(c): c.save();KZ(c,1.1,0,560);strasse(c);bank(c);c.save();c.translate(-40,GY-100);c.scale(1.25,1.25);oma(c,{},0,stk=80);c.restore();bank(c,vorn=1);laterne(c,250);knaeuel(c,150,GY-40,40);faden(c,[(-40,GY-190),(60,GY-120),(120,GY-60)]);c.restore()
    def e(c): stadt(c,.5,3400,0,mond=(700,260,190))
    for f in(a,b,d,e): R.append(cv2.resize(np.ascontiguousarray(board(f)),(960,540),interpolation=3))
    cv2.imwrite('/tmp/ort.jpg',np.vstack([np.hstack(R[:2]),np.hstack(R[2:])]),[1,92])
