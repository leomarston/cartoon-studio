"""ort5.py: a level crossing, a hut, a mountain with a hole in it. Pale paint, few lines. python3 ort5.py -> /tmp/ort5.jpg
The mountain's asleep. One sees that from the first picture on, if one looks"""
from wer5 import *
HI=('#1D3040','#284352','#365764','#4B7076','#6C8E88');BE,BED,BEL='#415E66','#2F4853','#577780';SN,SND='#D5DDD0','#9FB4B0';BO5,BO5D='#2E4346','#223336';KI,KID='#77725F','#5A5648';HZ,HZD,HZL='#8C5F43','#6A4433','#B07F55';RT,RTD='#B9443A','#86302E';WS='#EDE6D2';LI5='#F2C766';MO,MOD='#EBE3C2','#CBBF98'
def KZ(c,z,x,y,a=0.): c.translate(960,540);a and c.rotate(math.degrees(a));c.scale(z,z);c.translate(-x,-y)
_PA=[None]
def papier(c,a=.55):
    """the paper under the paint: blotches and a bit of grain. only on what's behind"""
    if _PA[0] is None:
        R=np.random.RandomState(4);b=np.zeros((1080,1920),np.float32)
        for k,w in((7,.6),(17,.35),(40,.2)): b+=cv2.resize(R.randn(max(2,int(k*.56)),k).astype(np.float32),(1920,1080),interpolation=cv2.INTER_CUBIC)*w
        g=cv2.GaussianBlur(R.randn(1080,1920).astype(np.float32),(0,0),.8);v=np.clip(236+9.*b+7.*g,190,255).astype(np.uint8);im=np.dstack([np.clip(v.astype(int)+3,0,255).astype(np.uint8),v,np.clip(v.astype(int)-4,0,255).astype(np.uint8),np.full_like(v,255)]);_PA[0]=skia.Image.fromarray(np.ascontiguousarray(im),colorType=skia.kRGBA_8888_ColorType)
    c.save();c.resetMatrix();k=skia.Paint(BlendMode=skia.BlendMode.kMultiply);k.setAlphaf(a);c.drawImage(_PA[0],0,0,skia.SamplingOptions(),k);c.restore()
def wolke(c,x,y,w,h,cl,a=1.,seed=1):
    R=random.Random(seed);n=5;Pic(c).fill(blob([(x,y+h*.6)]+[(x+w*(i+.5)/n,y+h*R.uniform(-.1,.25)) for i in range(n)]+[(x+w,y+h*.5)]+[(x+w*(n-i-.5)/n,y+h*R.uniform(.8,1.1)) for i in range(n)]),cl,a)
def pinsel(c,x0,y,x1,h,cl,seed=1,a=1.):
    """an edge one has painted by hand"""
    R=random.Random(seed);n=max(4,int((x1-x0)/130));P=[(x0+(x1-x0)*i/n,y+R.uniform(-16,16)) for i in range(n+1)];Pic(c).fill(blob([(x0,y+h,0)]+[(P[0][0],P[0][1],0)]+P[1:-1]+[(P[-1][0],P[-1][1],0),(x1,y+h,0)]),cl,a)
def sterne(c,t,weg=0.,n=46,ziel=(960,240),x0=0,x1=1920,y1=520):
    G=Pic(c)
    for i in range(n):
        R=random.Random(i*3);x,y=R.uniform(x0,x1),R.uniform(10,y1);k=max(0.,min(1.,weg*1.8-R.uniform(0,.8)))**2
        if k>=1: continue
        x,y=lerp(x,ziel[0],k),lerp(y,ziel[1],k);r=R.uniform(1.6,3.6)*(1+.25*sin(t*.15+i));G.fill(ell(x,y,r*(1+3*k),r),'#F3EBCB',.85)
def himmel5(c,t,hell=0.,sterne_=1,weg=0.,ziel=(960,240),hz=820):
    G=Pic(c);F=[mixc(a,b,hell) for a,b in zip(HI,('#5E8CA0','#8FB0AC','#C9C9A8','#EBC48C','#F0A878'))];G.fill(R4(-400,-600,2800,1800),F[0]);[pinsel(c,-400,hz*k,2400,1200,F[i+1],i+3) for i,k in enumerate((.22,.46,.70,.88))];sterne_ and hell<.7 and sterne(c,t,weg,ziel=ziel)
def mond5(c,x,y,r,t=0,M=0.,lo=(1.,1.),px=0.,py=0.,ae='',cu=0.,lw=3.4,an=0.,cl=MO,cd=MOD,strahlen=0.):
    """it's got a face. it always had"""
    G=P5(c,lw);h=M*r*.62
    if strahlen: [G.group([(poly([polar((x,y+h*.2),k*pi/7+t*.012-.13,r*1.08+h*.4),polar((x,y+h*.2),k*pi/7+t*.012,r*(1.34+.05*sin(t*.3+k*2))+h*.5),polar((x,y+h*.2),k*pi/7+t*.012+.13,r*1.08+h*.4)]),cd)],lw=lw) for k in range(14)]
    G.group([(blob([(x-r,y),(x-r*.72,y-r*.72-h*.2),(x,y-r-h*.4),(x+r*.72,y-r*.72-h*.2),(x+r,y),(x+r*.74,y+r*.72+h*.4),(x,y+r+h*.7),(x-r*.74,y+r*.72+h*.4)]),cl)],[(blob([(x-r*1.4,y-r*1.6,0),(x-r*.35,y-r*1.6,0),(x-r*.62,y),(x-r*.2,y+r*1.9,0),(x-r*1.4,y+r*1.9,0)]),cd)]+[(ell(x+a*r,y+b*r,k*r,k*r*.85),cd) for a,b,k in(((.62,-.42,.12),(.70,.34,.16),(-.1,-.72,.13),(.3,.74+h/r*.4,.09)) if not strahlen else ((-.62,.18,.13),(.62,.18,.13)))],lw=lw)
    q=dict(L0,lo=lo,lu=(0.,0.),px=px,py=py,ae=ae,an=an,ri=.6,pu=1.,na=0.,t_=t);[auge5(G,x+sg*r*.36,y-r*.22-h*.25,r*.17,r*.19,q,i,cd,lw) for i,sg in enumerate((-1,1))]
    if M>.03: E=blob([(x-r*(.20+.24*M),y+r*.30),(x-r*.12,y+r*(.24-.16*M)),(x+r*.16,y+r*(.22-.16*M)),(x+r*(.22+.24*M),y+r*.32),(x+r*(.16+.2*M),y+r*(.36+.62*M)),(x-r*.04,y+r*(.42+.78*M)),(x-r*(.18+.2*M),y+r*(.38+.6*M))]);G.group([(E,MA)],[(ell(x,y+r*(.46+.72*M),r*.26,r*.24*M),ZU)],lw=lw)
    else: G.line([(x-r*.24,y+r*(.36-.08*cu)),(x+r*.02,y+r*(.38+.06*cu)),(x+r*.28,y+r*(.34-.10*cu))],lw*1.3)
def berg(c,t,M=0.,lo=(1.,1.),px=0.,py=0.,x=1000.,y=830.,s=1.,lw=3.4,ae='',zu=0.,sch=0.,an=0.,cu=0.,hell=0.,still=0.):
    """still: nobody's noticed yet. the hole's a mouth, the cornice is a nose, the snow's a cap with a bobble. M: how far it's open. zu: the mouth's shut altogether"""
    c.save();c.translate(x,y);c.scale(s,s);G=P5(c,lw);h=150*M;w=1+.10*M;m=lambda a:mixc(a,'#C9A98A',.35*hell);dx=sch
    F=blob([(-860,20,0),(-700*w,-150),(-560*w,-280,0),(-470*w,-330-h*.4),(-330*w,-520-h*.8,0),(-210,-600-h),(-60+dx,-690-h,0),(60+dx,-680-h),(170+dx*.6,-610-h,0),(300*w,-520-h*.8),(380*w,-400-h*.6,0),(520*w,-330-h*.4),(640*w,-190),(880,20,0)]);G.group([(F,m(BE))],[(blob([(-900,60,0),(-740,-200,0),(-330*w,-540-h,0),(-260*w,-420-h),(-330*w,-260),(-280*w,-120),(-380,60,0)]),m(BED)),(blob([(250*w,-560-h,0),(330*w,-400-h*.6),(290*w,-240),(400*w,-120),(370,60,0),(900,60,0),(900,-600,0)]),m(BEL))],lw=lw)
    [G.line(P,lw*.8) for P in([(-620*w,-180),(-560*w,-130),(-570*w,-60)],[(560*w,-220),(520*w,-150),(560*w,-90)],[(430*w,-330-h*.4),(410*w,-270)],[(-450*w,-290-h*.3),(-420*w,-220)])]
    # a cap of snow. it hangs over a bit
    G.group([(blob([(-344*w,-508-h*.8,0),(-300*w,-545-h*.8),(-200,-640-h),(-40+dx,-752-h),(120+dx*1.5,-786-h),(260+dx*2,-736-h),(330+dx*2.4,-640-h,0),(292+dx*2.2,-632-h,0),(236+dx*1.8,-676-h),(196+dx*1.2,-612-h,0),(250*w,-540-h*.9),(180*w,-520-h*.85,0),(110*w,-566-h*.9),(30*w,-512-h*.85,0),(-50*w,-560-h*.9),(-130*w,-500-h*.8,0),(-210*w,-548-h*.85),(-290*w,-488-h*.8)]),SN)],[(blob([(-420*w,-440-h,0),(-300*w,-600-h,0),(-100,-740-h,0),(-60,-660-h),(-190,-590-h),(-150,-440-h,0)]),SND),(blob([(150+dx,-800-h,0),(400+dx*2,-800-h,0),(400+dx*2,-600-h,0),(270+dx*2,-620-h,0),(230+dx*1.6,-720-h)]),SND)],lw=lw);G.group([(ell(314+dx*2.4,-612-h,40,38),SN)],[(ell(300+dx*2.4,-598-h,38,34),SND)],lw=lw)
    # what one takes for ledges
    if still:                                                       # a few ledges, some bushes, a ridge
        for sg in(-1,1): G.line([(sg*178-62,-352),(sg*178,-330),(sg*178+60,-350)],lw*1.2);G.group([(ell(sg*178+u,-430+abs(u)*.12,24,17),'#2F4848') for u in(-58,-24,12,50)],lw=lw*.7)
        G.fill(blob([(-30,-400,0),(-52,-280),(-74,-214),(0,-196),(72,-216),(44,-290),(26,-400,0)]),m(BEL),.55);G.line([(-52,-280),(-74,-214),(-20,-198)],lw*.8)
    else:
        q=dict(L0,lo=lo,lu=(0.,0.),px=px,py=py,ae=ae,an=an,ri=.9,pu=1.1,na=0.,t_=t);[(auge5(G,sg*178*w,-352-h*.55,70,58*(1-.25*M),q,i,m(BED) if i==0 else m(BE),lw*1.1),G.group([(blob([(sg*178*w-88,-428-h*.6+an*20*sg,0),(sg*178*w-40,-456-h*.6+an*8*sg),(sg*178*w+44,-458-h*.6-an*8*sg),(sg*178*w+92,-430-h*.6-an*20*sg,0),(sg*178*w+20,-436-h*.6)]),'#2A4040')],lw=lw)) for i,sg in enumerate((-1,1))]
        G.group([(blob([(-30,-400-h*.5,0),(-52,-280-h*.35),(-74,-214-h*.3),(0,-196-h*.28),(72,-216-h*.3),(44,-290-h*.35),(26,-400-h*.5,0)]),m(BEL))],[(blob([(-100,-420-h,0),(-16,-420-h,0),(-10,-260-h*.35),(-20,-180-h*.2,0),(-100,-180-h*.2,0)]),m(BE))],lw=lw)
    # the hole
    if zu>.5: L=[(-190,-64-30*cu),(-90,-52+10*cu),(0,-60+18*cu),(90,-50+10*cu),(196,-66-30*cu)];Q_=spline(L,46.);[G.group([(poly([add(tuple(Q_[i]),(-22,-2+v)),add(tuple(Q_[i]),(22,-4+v)),add(tuple(Q_[i]),(24,-34+v)),add(tuple(Q_[i]),(-20,-36+v))]),('#8C948A','#7A847E')[i%2])],lw=lw) for i in range(len(Q_)) for v in(0,36)];G.line(L,lw*1.8)
    else:
        a,b=lerp(78,310,M),lerp(150,420,M);A=[(-a,8,0),(-a*1.04,-b*.55),(-a*.62,-b*.93),(0,-b*1.03),(a*.62,-b*.93),(a*1.04,-b*.55),(a,8,0)];o=30+16*M;G.group([(blob([(-a-o,8,0),(-(a+o)*1.03,-b*.56),(-(a+o)*.64,-b*.96-o*.6),(0,-b*1.03-o),((a+o)*.64,-b*.96-o*.6),((a+o)*1.03,-b*.56),(a+o,8,0)]),'#8C948A')],[(blob([(-a-o-20,20,0),(-a-o-20,-b-60,0),(-a*.6,-b-60,0),(-a*.9,-b*.5),(-a*.9,20,0)]),'#69756F')],lw=lw);[G.line([(cos(g)*(a+2)*1.02,-b*.5+sin(g)*b*.55),(cos(g)*(a+o),-b*.5+sin(g)*(b*.55+o*.8))],lw*.7,sm=False) for g in np.linspace(-pi*.96,-pi*.04,9+int(5*M))]
        G.group([(blob(A),mixc('#141B22',MA,min(1.,M*2.4)))],[(blob([(-a*1.2,-b*1.2,0),(a*1.2,-b*1.2,0),(a*1.1,-b*.42),(0,-b*.58),(-a*1.1,-b*.42)]),mixc('#0E1318',MAD,min(1.,M*2.4)))],lw=lw)
        if M>.08: G.clip(blob(A),lambda:(G.group([(blob([(-a*.62,40,0),(-a*.60,-b*.20),(-a*.2,-b*.34),(a*.16,-b*.30),(a*.58,-b*.20),(a*.62,40,0)]),ZU)],[(blob([(-a*.8,40,0),(-a*.6,-b*.06),(0,-b*.13),(a*.6,-b*.06),(a*.8,40,0)]),ZUD)],lw=lw),[G.group([(poly([(u*a-22*(1+M),-b*(1.06-.5*abs(u)**2.4)-10),(u*a+22*(1+M),-b*(1.06-.5*abs(u)**2.4)-10),(u*a,-b*(1.0-.5*abs(u)**2.4)+34*M)]),'#8C948A')],lw=lw) for u in(-.6,-.3,0.,.32,.62)]))
    c.restore()
def gleis(c,x=1000.,y=830.,bis=1100.,b0=26.,b1=330.,x1=700.,biege=0.,t=0,zunge=0.):
    """the track, from down here to over there"""
    G=P5(c,3.);n=16;f=lambda u:(lerp(x1,x,u**.55)+biege*sin(pi*u),lerp(bis,y,u**.55),lerp(b1,b0,u**.62));K=[f(i/20.) for i in range(21)];G.fill(poly([(k[0]-k[2]*1.5,k[1]) for k in K]+[(k[0]+k[2]*1.5,k[1]) for k in K[::-1]]),KI);G.fill(poly([(k[0]-k[2]*1.5,k[1]) for k in K]+[(k[0]-k[2]*1.1,k[1]) for k in K[::-1]]),KID)
    for i in range(n): u=1-(1-i/float(n))**1.9;k=f(u);h=lerp(24,2,u**.6);G.group([(poly([(k[0]-k[2]*1.2,k[1]),(k[0]+k[2]*1.2,k[1]),(k[0]+k[2]*1.16,k[1]-h),(k[0]-k[2]*1.16,k[1]-h)]),HZD)],lw=lerp(3.,.8,u))
    for sg in(-1,1): G.fill(poly([(k[0]+sg*k[2]*.74-k[2]*.05-1,k[1]) for k in K]+[(k[0]+sg*k[2]*.74+k[2]*.05+1,k[1]) for k in K[::-1]]),'#B9C2BC')
def vorn(c,cl=BO5D,x0=-60,y=1010):
    Pic(c).fill(blob([(x0,1200,0),(x0,y-10,0),(x0+160,y+6),(x0+330,y-4),(x0+470,y+30),(x0+640,y+90),(x0+760,1200,0)]),cl)
def huette(c,x,y,s=1.,t=0,an=1.,lw=3.4):
    """from far"""
    c.save();c.translate(x,y);c.scale(s,s);G=P5(c,lw/s**.8);G.group([(R4(-150,-230,300,230),HZ)],[(R4(-150,-230,90,230),HZD)]);[G.line([(-150,-230+k*46),(150,-228+k*46)],2.4/s**.8,TI,(1,1),.6,sm=False) for k in range(1,5)];G.group([(poly([(-190,-220),(-120,-330),(130,-330),(196,-220)]),'#5B4A4E')],[(poly([(-190,-220),(-120,-330),(-60,-330),(-90,-220)]),'#423639')]);G.group([(R4(60,-390,44,70),'#7A5A50')]);G.group([(R4(-60,-180,110,90),LI5 if an else '#2B3A40')]);G.line([(-5,-180),(-5,-90)],3./s**.8,sm=False);G.group([(R4(80,-170,50,170),HZD)]);c.restore()
def schranke(c,x,y,l=560.,a=0.,s=1.,lw=3.4,sg=1):
    """a: 0 it's down, 1 it's up"""
    c.save();c.translate(x,y);c.scale(s*sg,s);G=P5(c,lw/s**.8);G.group([(blob([(-26,0,0),(-22,-150,0),(22,-150,0),(26,0,0)]),'#7C8580')],[(R4(-30,-160,22,170),'#59635F')]);c.save();c.translate(0,-128);c.rotate(-80*a);G.group([(poly([(-120,-17),(l,-9),(l,9),(-120,17)]),WS)],[(poly([(-120+k*160,-20),(-40+k*160,-20),(-40+k*160,20),(-120+k*160,20)]),RT) for k in range(int(l/160)+2)]+[(R4(-130,5,l+160,20),TI,.18)]);G.group([(rrect(-190,-34,84,68,8),'#59635F')]);G.group([(ell(l*.62,20,12,14),RT)]);c.restore();G.group([(ell(0,-128,15,15),KN)]);c.restore()
def eule(c,x,y,s=1.,t=0,M=0.,lo=(.3,.3),px=0.,py=0.,ae='',dreh=0.,lw=3.4,an=0.,sq=1.):
    c.save();c.translate(x,y);c.scale(s/sq**.5,s*sq);G=P5(c,lw/s**.8);[G.group([(tube([(u,-8),(u+3,6)],[5,4]),KN)],lw=2.6) for u in(-12,12)];h=26*M;G.group([(blob([(-34,-8,0),(-42,-40),(-40,-84-h),(-44,-112-h,0),(-20,-100-h),(18,-100-h),(42,-114-h,0),(40,-84-h),(42,-40),(32,-8,0),(0,-2)]),'#9A8468')],[(blob([(-60,0,0),(-60,-130-h,0),(-22,-130-h,0),(-26,-50),(-16,0,0)]),'#75624E'),(ell(4,-26,22,26),'#D3C19C')]);G.c.save();G.c.translate(dreh*8,-h);q=dict(L0,lo=lo,lu=(0.,0.),px=px,py=py,ae=ae,an=an,ri=.3,pu=1.,na=0.,t_=t);[auge5(G,sg*18,-78,16,17,q,i,'#B79F7E',lw/s**.8) for i,sg in enumerate((-1,1))];G.c.restore()
    if M>.03: G.group([(blob([(-20*M-5,-58-h*.6,0),(0,-74-h*1.1),(20*M+5,-58-h*.6,0),(14*M+4,-52+18*M),(0,-46+30*M),(-14*M-4,-52+18*M)]),MA)],[(ell(0,-42+22*M,9,14*M),ZU)]);G.group([(blob([(-9,-62-h*1.1,0),(0,-70-h*1.1),(9,-62-h*1.1,0),(0,-46-h*1.05,0)]),KN)],lw=2.6)
    else: G.group([(blob([(-8,-66,0),(0,-71),(8,-66,0),(0,-48,0)]),KN)],lw=2.6)
    c.restore()
def uhr5(c,x,y,r=74.,std=5.92,lw=3.4):
    G=P5(c,lw);G.group([(ell(x,y,r,r),'#4F5E62')]);G.group([(ell(x,y,r*.84,r*.84),WS)],[(ell(x-r*.16,y+r*.14,r*.84,r*.84),'#D2C9B0')],lw=lw*.8);[G.line([polar((x,y),k*pi/6,r*.74),polar((x,y),k*pi/6,r*(.60 if k%3 else .52))],lw*(1. if k%3 else 1.8),sm=False,taper=(1,1)) for k in range(12)];h=(std%12)/12.*2*pi-pi/2;m=(std%1.)*2*pi-pi/2;G.line([(x,y),polar((x,y),h,r*.42)],lw*2.6,sm=False,taper=(1,.7));G.line([(x,y),polar((x,y),m,r*.66)],lw*1.8,sm=False,taper=(1,.7));G.fill(ell(x,y,r*.08,r*.08),RT)
def tafel(c,x,y,s=1.,lw=3.4):
    """a train, and six o'clock. that's all there is to it"""
    c.save();c.translate(x,y);c.scale(s,s);G=P5(c,lw);G.group([(rrect(-120,-90,240,180,8),'#3E5F5A')]);G.fill(rrect(-108,-78,216,156,5),'#4E726B');G.group([(blob([(-92,34,0),(-92,-10),(-80,-24,0),(-10,-24,0),(-6,34,0)]),WS)],lw=lw*.7);[G.fill(R4(-82+k*24,-12,16,18),'#3E5F5A') for k in range(3)];[G.fill(ell(u,38,8,8),TI) for u in(-74,-48,-24)];c.restore();uhr5(c,x+58*s,y-4*s,44*s,6.,lw*.8)
def rad5(c,x,y,a=0.,s=1.,lw=3.4): c.save();c.translate(x,y);c.scale(s,s);G=P5(c,lw);G.group([(blob([(-26,150,0),(-18,0,0),(18,0,0),(26,150,0)]),'#7C8580')],[(R4(-40,-10,30,170),'#59635F')]);c.rotate(math.degrees(a));G.group([(tube([polar((0,0),k*pi/12,62) for k in range(25)],[8]*25,False),RT)]);[G.group([(tube([(0,0),polar((0,0),k*pi/2,60)],[5,5],False),'#59635F')],lw=lw*.8) for k in range(4)];G.group([(ell(0,0,14,14),KN)]);G.group([(tube([polar((0,0),.5,62),polar((0,0),.5,92)],[7,7],False),HZL)]);c.restore()
def wand5(c,t,hell=0.,an=1.,**kk): wand(c,t,an=an*(1-hell),lampe=1.-hell,hell=hell,himmel_=0,**kk)
def wand(c,t,an=1.,std=5.92,rad=0.,papier_=1,lampe=1.,hell=0.,weit=1,eule_=None,schr=1.,M=0.,blo=(1.,1.),still=1.,zu=0.,tassen=4,himmel_=1,**kb):
    """right in front of the hut"""
    himmel_ and himmel5(c,t,hell,hz=640);berg(c,t,M,blo,x=330.,y=700.,s=.46,lw=6.5,hell=hell,still=still,zu=zu,sch=10*sin(t*.07),**kb);G=P5(c,3.4);pinsel(c,-400,690,1100,600,mixc(BO5,'#6A7A56',hell),21);G.fill(R4(-400,900,2800,600),mixc(BO5D,'#5A5A48',hell));pinsel(c,-400,905,2400,500,mixc('#35494A','#7E7A5C',hell),23)
    G.group([(poly([(640,-60),(2300,-60),(2300,884),(640,884)]),HZ)],[(poly([(640,-60),(730,-60),(730,884),(640,884)]),HZD)]);[G.line([(640,y),(2300,y+4*sin(y))],3.,TI,(1,1),.55,sm=False) for y in range(40,880,92)];[G.line([(x,y+14),(x+70,y+17)],2.4,TI,(.2,.2),.45,sm=False) for x,y in((800,60),(1240,150),(1500,520),(900,430),(1760,330),(1180,620),(1620,700),(780,700))];G.fill(R4(640,-60,1660,70),HZD)
    if lampe: G.fill(poly([(1120,10),(1330,10),(1760,884),(700,884)]),LI5,.26*lampe);G.group([(poly([(1180,-60),(1268,-60),(1300,14),(1148,14)]),'#4F5E62')]);G.group([(blob([(1186,14,0),(1262,14,0),(1246,40),(1224,48),(1202,40)]),'#FBEFC0' if lampe>.4 else '#7A7A66')])
    G.group([(R4(1420,250,300,250),HZL)]);G.group([(R4(1444,274,252,202),mixc('#22323A',LI5,an))],[(poly([(1444,476),(1444,380),(1600,274),(1696,274),(1696,300)]),mixc('#1B282F','#F7DC96',an))]);G.line([(1570,274),(1570,476)],5.,sm=False,taper=(1,1));G.group([(blob([(1480,476,0),(1474,430),(1486,416,0),(1530,416,0),(1540,430),(1536,476,0)]),'#5C7A80')]);G.line([(1540,430),(1560,426),(1556,456),(1537,460)],6.)
    uhr5(c,800,190,78,std);tafel(c,1290,170,.8)
    [G.group([(R4(x,820,26,96),HZD)]) for x in(880,1470)];G.group([(rrect(840,784,700,34,6),HZL)],[(R4(830,804,720,20),HZ)]);G.group([(rrect(850,690,680,28,6),HZL)],[(R4(840,706,700,20),HZ)]);[G.group([(R4(x,718,18,70),HZD)]) for x in(900,1460)]
    rad5(c,1780,760,rad)
    [(G.group([(blob([(x-22,784,0),(x-26,744,0),(x+24,744,0),(x+20,784,0)]),cl)],[(R4(x-30,740,18,50),mixc(cl,TI,.3))]),G.line([(x+22,752),(x+40,756),(x+34,774),(x+19,776)],5.)) for x,cl in((1185,'#5C7A80'),(1494,'#A8553F'),(1140,'#C9A24E'),(1524,'#5C7A80'))[:tassen]]
    schranke(c,480,920,640.,schr,.9,sg=-1);eule_ and eule(c,480,920-150*.9,1.15,t,**eule_);papier_ and papier(c)
if __name__=='__main__':
    R=[]
    def weit(M=0.,lo=(1.,1.),hell=0.,zu=0.,**k):
        def go(c):
            himmel5(c,5,hell);mond5(c,430,220,96,5);berg(c,5,M,lo,zu=zu,hell=hell,**k);pinsel(c,-100,815,2100,500,BO5,9);gleis(c,t=5);vorn(c);huette(c,1500,960,1.,5);schranke(c,1330,990,560.,0.,.8,sg=-1);papier(c)
        R.append(cv2.resize(np.ascontiguousarray(board(go)),(960,540),interpolation=3))
    weit();weit(1.,(1.,1.));weit(0.,(.3,.35),zu=1.,cu=-.3,px=-.3,py=.6,an=.4);weit(.4,(.7,.7),.9)
    def go(c): wand(c,8,eule_=dict(lo=(.3,.3)));c.save();c.translate(1330,790);c.scale(1.15,1.15);kroete(c,dict(lw=3.2),5);c.restore();c.save();c.translate(1010,935);c.scale(1.38,1.38);lama(c,dict(lw=2.8),5);c.restore()
    R.append(cv2.resize(np.ascontiguousarray(board(go)),(960,540),interpolation=3))
    def go(c): himmel5(c,5,0.,weg=.4,ziel=(700,560));mond5(c,700,420,260,5,1.,(1.,1.),lw=4.5);[eule(c,1300+i*180,700,2.,5,**q) for i,q in enumerate((dict(),dict(M=1.,lo=(1.,1.)),dict(lo=(-.1,-.1),ae='leer')))];papier(c)
    R.append(cv2.resize(np.ascontiguousarray(board(go)),(960,540),interpolation=3));cv2.imwrite('/tmp/ort5.jpg',np.vstack([np.hstack(R[i:i+2]) for i in range(0,6,2)]),[1,92])
