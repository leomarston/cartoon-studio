"""schein.py: The slip. Two people, one rule. python3 schein.py 480 a:0 b:20 ... -> /tmp/sa.jpg; 'all' -> /home/claude/test/schein.mp4"""
from stift import *
import eber1 as EB,eber2 as E2,hilde2 as H2,hilde1 as H1,subprocess,sys
from eber2 import *
from zwei import hand_zettel
from mal import hof
BG=hof();OUT='/home/claude/test/'
io=lambda u:u*u*(3-2*u);aus=lambda u:1-(1-u)**2.6;ein=lambda u:u**2.4;li=lambda u:u
def spur(K,f):
    """[(frame, drawing, how it gets there)]; no third = it's simply there"""
    if f<=K[0][0]: return K[0][1]
    for a,c in zip(K,K[1:]):
        if a[0]<=f<c[0]: return a[1] if len(c)<3 else misch(a[1],c[1],c[2]((f-a[0])/(c[0]-a[0])))
    return K[-1][1]
def kam(bg,x,y,k): 
    """the painted background, nearer"""
    return cv2.GaussianBlur(cv2.warpAffine(bg,np.float32([[k,0,W/2-k*x],[0,k,H/2-k*y]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),(0,0),2.2*(k-1)+.01)
def wackel(f,a): 
    r=random.Random(f);return (r.choice((-1,1))*a*.7,(1 if f%2 else -1)*a)
def fertig(bg,b,sh=(0,0)):
    im=auf(bg,b.a)
    if sh!=(0,0): m=16;im=cv2.warpAffine(im,np.float32([[1+2*m/W,0,sh[0]-m],[0,1+2*m/H,sh[1]-m]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return im
def eber(b,k,lehn=(0,0,0,1.,1.),x=120,y=40,z=None):
    """lehn: turn, dx, dy, stretch: the whole hill leans with him"""
    b.push(x,y);b.push(lehn[1],lehn[2],1.,lehn[0],1960,1120,lehn[3],lehn[4]);EB.koerper(b);EB.maehne(b);b.pop();kopf(b,k,z);b.pop()
def hilde(b,f,lehn=0.,arm=None,x=-330,y=300,k=.86):
    """arm: (how far up 0..1, turn, slip)"""
    b.push(x,y,k);b.push(0,0,1.,lehn,780,1100);H1.rumpf(b);H2.kopf(b,f);b.pop()
    if arm: u,r,z=arm;b.push(0,(1-u)*620,1.,r,1320,1300);b.fill([(1196,1010,1),(1240,1410,1),(1420,1420,1),(1424,1000),(1402,900),(1392,838,1),(1304,838,1),(1290,920),(1250,980)],H1.SK,sh=[([(1360,830,1),(1372,960,1),(1330,1420,1),(1460,1420,1),(1460,830,1)],H1.SKS)]);hand_zettel(b,1330,836,1.,4,z);b.pop()
    b.pop()
def luft(b,g,n=13):
    """breath, new on every drawing"""
    r=random.Random(g)
    for i in range(n):
        y0=r.uniform(330,640);x0=r.uniform(560,900);L=r.uniform(260,620);y1=y0+(y0-480)*.35+r.uniform(-10,10);w=r.uniform(5,13);b.fill([(x0,y0,1),(x0-L*.5,(y0+y1)/2-w),(x0-L,y1,1),(x0-L*.5,(y0+y1)/2+w)],'#f4f7e6',line=0,a=170)
    for i in range(7): x,y=r.uniform(120,860),r.uniform(340,860);s=r.uniform(6,14);b.fill([(x-s*1.9,y+r.uniform(-4,4),1),(x,y-s*.6),(x+s,y),(x,y+s*.6)],'#d8ecd8',.7)
# a ------------------------------------------------ he's had enough. She's had a coffee
def a(f):
    g=f//2*2;b=Blatt(lw=4.6);R=30<=g<66
    k=spur([(0,STARR),(10,SCHNAUF),(13,STARR),(16,STARR),(24,HOL,io),(27,HOL),(30,BRUELL,ein),(66,BRUELL),(71,STARR,aus),(104,STARR),(106,LIES)],g)
    if 30<=g<66: k=BRUELL if g//2%2 else BRUELL2
    leh=spur([(0,(0,0,0,1.,1.)),(16,(0,0,0,1.,1.)),(24,(4.,52,-22,1.03,1.07),io),(27,(4.4,56,-24,1.03,1.08),li),(30,(-2.5,-46,10,1.,.98),ein),(66,(-2.5,-46,10,1.,.98)),(72,(0,0,0,1.,1.),aus)],g)
    eber(b,k,leh);h=dict(lid=.5);hl=0.
    if g>=30: h=dict(haar=1+g//2%2,zu=1,schief=.10+.03*(g//2%2),spucke=1);hl=-5+.8*(g//2%2)
    if g>=66: h=dict(haar=3,zu=1,spucke=1);hl=(-3,1.5,0)[min(2,(g-66)//2)]
    if g>=80: h=dict(haar=3,lid=.62,spucke=1)
    if 5<=g<9: h=dict(lid=1.)
    if 92<=g: h=dict(haar=3,lid=.62,spucke=1,lx=2)
    arm=spur([(0,(0.,0,1)),(94,(0.,0,1)),(100,(1.07,3,1),aus),(103,(1.,0,1),io)],g) if g>=94 else None
    hilde(b,h,hl,arm);R and luft(b,g);return fertig(BG,b,wackel(f,9 if f<34 else 5) if 30<=f<66 else (0,0))
# b ------------------------------------------------ he reads it
def b(f):
    g=f//2*2;c=Blatt(lw=4.9);K=1.34;c.push(W/2-K*1190,H/2-K*545,K)
    NAH=key((-2,-150,60),(6,-146,46),ohr=-10,a1=ZU0['a1'],a2=ZU0['a2'],b1=ZU0['b1'],b2=[(1016,408,1),(1004,372),(966,348,1),(964,374,1),(990,394)],pup=(1092,402,7,8),pup2=(988,393,5,7));SCHNAPP=key((15,-100,-6),(-24,-90,64),ohr=12,pup=(1078,402,9,16),pup2=(978,392,7,13))
    seq=[(0,LIES),(8,LIES2),(14,LIES),(18,LIES2),(24,STARR),(27,{**STARR,'b1':key(b1=BOG)['b1']},io),(40,{**STARR,'b1':key(b1=BOG)['b1']}),(45,HOL,io),(48,HOL),(51,SCHNAPP,ein),(53,NAH),(57,NAH),(62,KAU1,aus)]
    k=spur(seq,g)
    if 62<=g<98: k=KAU1 if (g-62)//4%2==0 else KAU2
    if g>=98: k=spur([(98,KAU2),(101,SCHLUCK,io),(109,SCHLUCK),(112,GRINS,aus)],g)
    def z():
        if 53<=g<58: c.fill([(610,600,1),(760,560,1),(1000,600,1),(1000,720,1),(700,740,1),(650,700,1),(672,672,1),(628,650,1)],'#f2d66a')
        elif 58<=g<72: c.push(k['kiefer'][0][0]-890,k['kiefer'][0][1]-612);c.fill([(800,560,1),(960,540,1),(1000,640,1),(860,664,1),(830,640,1),(846,616,1),(812,600,1)],'#f2d66a');c.pop()
    L_=spur([(0,(0,0,0,1.,1.)),(40,(0,0,0,1.,1.)),(47,(2,24,-8,1.02,1.03),io),(51,(-4,-70,14,1.,1.),ein),(53,(-5.5,-96,24,1.02,.98)),(57,(-5.5,-96,24,1.02,.98)),(64,(0,0,0,1.,1.),aus)],g);kk=L_[1]*.95 if g<64 else 0
    c.push(kk*.9 if 47<g<64 else 0,0);c.pop();eber(c,k,L_,120+(kk if 47<g<64 else 0),40,z)
    if 58<=g<98:
        r=random.Random(g);[c.fill([(x,y,1),(x+13,y-4,1),(x+10,y+9,1)],'#f2d66a',.6) for x,y in((r.uniform(880,1080),r.uniform(690,860)) for _ in range(3))]
    c.pop();zt=1 if g<53 else 2;ax,ay=(0,0)
    if g>=53: d=g-53;ax,ay=(-26*math.exp(-d*.4),18*math.exp(-d*.4))
    if g<84 : c.push(-20+ax,250+ay+(0 if g<74 else (g-74)**2*3.2),1.);hand_zettel(c,430,780,1.42,3,zt);c.fill([(376,790,1),(340,1200,1),(560,1200,1),(530,806,1)],H1.SK,line=0,sh=[([(480,780,1),(490,1200,1),(600,1200,1),(560,780,1)],H1.SKS)]);c.line([(379,796),(360,1000),(340,1200)],1,ends=(1,1));c.line([(534,806),(548,1000),(560,1200)],1,ends=(1,1));c.pop()
    return fertig(BGB,c,wackel(f,10) if 53<=f<57 else (0,0))
ZU0=dict(a1=[(1056,408,1),(1084,396,1),(1152,390,1),(1144,404),(1104,412)],a2=[(970,396,1),(984,386,1),(1012,386,1),(1010,396),(990,400)],b1=[(1020,412,1),(1050,376),(1120,356),(1190,334,1),(1186,376,1),(1120,394),(1060,412,1)])
BOG=[(1024,388,1),(1052,338),(1120,304),(1190,290,1),(1186,332,1),(1120,346),(1062,386,1)]
BGB=kam(BG,1190,560,1.34);BGC=kam(BG,700,640,1.42)
# c ------------------------------------------------ she's got more
def c(f):
    g=f//2*2;d=Blatt(lw=4.9);h=dict(haar=3,lid=.6,spucke=1)
    if 12<=g<18: h=dict(h,lid=1.)
    if 18<=g<34: h=dict(h,lid=.72,lx=7,ly=9)
    if 34<=g: h=dict(h,lid=.55,lx=3,hoch=7)
    d.push(W/2-1.42*560,H/2-1.42*720,1.42);hilde(d,h,0.)
    d.pop();u=spur([(0,(0.,)),(38,(0.,)),(44,(1.08,),aus),(47,(1.,),io)],g)[0]
    if u>0: d.push(0,(1-u)*900);hand_zettel(d,1500,1000,1.5,2,1);d.fill([(1450,1012,1),(1420,1400,1),(1640,1400,1),(1610,1026,1)],H1.SK,sh=[([(1560,1000,1),(1570,1400,1),(1680,1400,1),(1640,1000,1)],H1.SKS)]);d.pop()
    return fertig(BGC,d)
# d ------------------------------------------------ a lot more
def d(f):
    g=f//2*2;b=Blatt(lw=4.6);k=spur([(0,GRINS),(14,GRINS),(17,STARR,io),(24,STARR),(29,KLEIN,aus)],g);leh=spur([(0,(0,0,0,1.,1.)),(24,(0,0,0,1.,1.)),(30,(1.,14,26,1.,.97),aus)],g)
    if g>=48: k={**KLEIN,'pup':(KLEIN['pup'][0]+20*(g<60),*KLEIN['pup'][1:]),'pup2':(KLEIN['pup2'][0]+11*(g<60),*KLEIN['pup2'][1:])}
    eber(b,k,leh);h=dict(haar=3,lid=.6,spucke=1)
    if 40<=g<45: h=dict(h,lid=1.)
    u=spur([(0,(1.,0,1)),(6,(1.,0,1)),(11,(.2,0,1),ein),(12,(.2,0,3)),(18,(1.07,3,3),aus),(21,(1.,0,3),io)],g);hilde(b,h,0.,u);return fertig(BG,b)
SZ=[(a,130),(b,126),(c,66),(d,82)];N=sum(n for _,n in SZ)
def bild(t):
    for fn,n in SZ:
        if t<n: return fn(t)
        t-=n
if __name__=='__main__':
    if sys.argv[1]=='all':
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',OUT+'schein_teil.mp4'],stdin=subprocess.PIPE);[p.stdin.write(np.ascontiguousarray(bild(t)).tobytes()) for t in range(N)];p.stdin.close();p.wait()==0 and __import__('os').replace(OUT+'schein_teil.mp4',OUT+'schein.mp4')
    else:
        w=int(sys.argv[1]);L=[]
        for q in sys.argv[2:]: n_,t=q.split(':');x=cv2.resize(globals()[n_](int(t)),(w,w*9//16),interpolation=cv2.INTER_AREA);x=np.ascontiguousarray(x);cv2.putText(x,q,(8,20),0,.6,(200,20,20),2,16);L.append(x)
        q=1920//w
        while len(L)%q: L.append(L[0]*0)
        cv2.imwrite('/tmp/sa.jpg',np.vstack([np.hstack(L[i:i+q]) for i in range(0,len(L),q)])[...,::-1],[1,92])
