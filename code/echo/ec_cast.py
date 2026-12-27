"""THE ECHO: who lives in the valley, who works on the mountain, and what a noise looks like"""
import sys; sys.path[:0]=['/home/claude/show/echo','/home/claude/show/five','/home/claude/show/next']
from fsb import *
from fsb import _pc
import fsb,fs_cast,nx_cast,pl_cast,hr_cast,mp_cast,s0,h0,td_cast,w0
from s0 import _eyes
from td_cast import tb,spr,glow,pan,kettle,cup,puffs
from hr_cast import clock,cuckoo
from nx_cast import badger,hen9
from cast import eye
from fsp1 import tbl9,chr9,bowl9
ECP='/home/claude/show/echo/'; _kb7=fs_cast.kb
def kb(k):
    n='ec:'+k
    if n in td_cast._b: return n
    if os.path.exists(ECP+f'bg_{k}.png'): a=cv2.imread(ECP+f'bg_{k}.png',-1); td_cast._b[n]=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA if a.shape[2]==4 else cv2.COLOR_BGR2RGB); return n
    return _kb7(k)
im=lambda k:tb(kb(k)); im3=lambda k:tb(kb(k))[:,:,:3]
for m_ in(s0,h0,mp_cast,hr_cast,pl_cast,nx_cast,fs_cast,fsb): m_.kb=kb; m_.im=im; m_.im3=im3
INK_='#2c2430'; WHT='#fffaf0'
class lwk:
    """the pen gets thinner when things get smaller, but not as much"""
    def __init__(q,s,k): q.s,q.k=s,k
    def __enter__(q): q.o=q.s.lw; q.s.lw=q.o/max(.02,q.k)**.62
    def __exit__(q,*a): q.s.lw=q.o
# ------------------------------------------------------------------ noises
def moo(s,x,y,k=1.,r=0,sq=0.,c='#c47c48',i=0):
    """his. a pudding with two bumps. sq: how flat it is"""
    with lwk(s,k),s.at(x,y,r,k*(1+sq*.35),k*(1-sq*.35)):
        w=4*math.sin(i*.5); O=[(-96,34),(-112,-14+w),(-92,-58),(-92,-100-w),(-70,-122),(-46,-104-w),(-38,-66),(0,-58+w),(38,-66),(46,-104+w),(70,-122),(92,-100+w),(92,-58),(112,-14-w),(96,34),(48,64),(-48,64)]; s.shape(O,c,8.5)
        with s.inside(O): s.shape([(-110,20),(-40,44),(50,40),(116,10),(110,90),(-110,90)],'#a8623a',0); s.ell(-64,-30,16,22,'#e8b07a',0,24)
        s.shape(O,None,8.5); s.line([(-34,2),(0,16),(38,0)],6,1,1); s.line([(-20,30),(4,36),(26,28)],5,1,1)
def bark(s,x,y,k=1.,r=0,i=0,c='#f08a3c'):
    with lwk(s,k),s.at(x,y,r,k): n=9; s.shape([(math.cos(a)*q,math.sin(a)*q*.92,1) for j in range(n*2) for a,q in[(j*math.pi/n+.2,(84+12*math.sin(j*2.1)) if j%2==0 else 42)]],c,8); s.ell(0,0,24,22,'#ffd878',0); s.line([(-8,-6),(6,-10)],5,1,1,c='#fffaf0')
def loop9(s,P_,w,c,ow=7.): P_=list(P_); s.line(P_+P_[:2],w+ow*2,0,0); s.line(P_+P_[:2],w,0,0,c=c)
def dong(s,x,y,k=1.,r=0,i=0,sq=1.,c='#f2c23c'):
    """the bell's: a ring. sq: seen from the side"""
    with lwk(s,k),s.at(x,y,r,k): loop9(s,[(math.cos(a)*112*sq,math.sin(a)*112) for a in np.linspace(0,6.283,29)[:-1]],34,c,8); [s.line([(math.cos(a)*118*sq,math.sin(a)*118) for a in np.linspace(q,q+.5,5)],7,1,1,c='#fff0b0') for q in(3.5,4.3)]; [s.line([(math.cos(a)*(152+18*j)*sq,math.sin(a)*(152+18*j)) for a in np.linspace(q-.22,q+.22,5)],6,1,1) for j in(0,) for q in(.3,2.8,-1.3)]
def thread(s,P_,w=11,c='#fdfaf2'): P_=[tuple(p) for p in P_]; len(P_)>1 and (s.line(P_,w+13,1,1),s.line(P_,w,1,1,c=c))
def skein(s,x,y,k=1.,r=0,i=0,c='#fdfaf2'):
    """the kettle's, rolled up"""
    with lwk(s,k),s.at(x,y,r,k):
        s.ell(0,0,66,62,c,8.5); [s.line([(math.cos(a+q)*58*(1-abs(a)*.10),math.sin(a*1.4+q*.7)*50) for a in np.linspace(-1.5,1.5,9)],5.5,1,1) for q in(0,1.1,2.2,3.4)]; s.line([(58,24),(96,34),(120,14),(148,30)],18,0,1); s.line([(58,24),(96,34),(120,14),(146,29)],7,0,1,c=c)
def cock(s,x,y,k=1.,r=0,i=0,c='#e0463c'):
    """the rooster's: up, up, up, down"""
    with lwk(s,k),s.at(x,y,r,k): O=[(-150,22,1),(-100,-60,1),(-74,0,1),(-26,-92,1),(6,-14,1),(64,-130,1),(96,-20,1),(158,10,1),(150,40,1),(78,20,1),(56,-60,1),(4,34,1),(-28,-32,1),(-74,50,1),(-98,0,1),(-136,56,1)]; s.shape(O,c,8.5); s.line([(-118,8),(-100,-26)],6,1,1,c='#ffc0a8'); s.line([(36,-46),(58,-92)],6,1,1,c='#ffc0a8')
def cuck(s,x,y,k=1.,r=0,i=0,c='#5f9fd8',j=None):
    """two bricks, the second one lower"""
    with lwk(s,k),s.at(x,y,r,k):
        for q,(dx,dy) in enumerate(((-52,-22),(52,22))): (j is None or j==q) and (s.shape([(dx-44,dy-34,1),(dx+42,dy-38,1),(dx+44,dy+32,1),(dx-42,dy+36,1)],c if q==0 else '#4a84c0',8.5),s.line([(dx-28,dy-20),(dx-6,dy-22)],6,1,1,c='#d8ecff'))
def cowd(s,x,y,k=1.,r=0,i=0,c='#9a7cc0'):
    """the cow's: very low, so most of it is at the bottom"""
    with lwk(s,k),s.at(x,y,r,k): w=5*math.sin(i*.4); O=[(-20,-86),(10,-92),(34,-50),(90,0+w),(118,56),(80,96),(0,106-w),(-84,96),(-118,54),(-86,-2-w),(-40,-46)]; s.shape(O,c,8.5); s.ell(-62,34,15,24,'#d4c0ec',0,24); s.line([(-20,60),(20,68),(56,56)],6,1,1)
def choo(s,x,y,k=1.,r=0,i=0,c='#5fa86a',n=4):
    """the train's: long, in links, a bit of steam"""
    with lwk(s,k),s.at(x,y,r,k):
        for q in range(n-1,-1,-1): X=(q-(n-1)/2.)*84; Y=9*math.sin(i*.5+q*1.1); s.ell(X,Y,56,46,c if q%2==0 else '#4a8f58',8.5); s.line([(X-24,Y-20),(X-6,Y-28)],6,1,1,c='#d0f0c8')
        X=-(n-1)/2.*84; [s.ell(X-50-q*30,-46-q*20,22-q*5,20-q*5,WHT,6.5) for q in(1,0)]
def achoo(s,x,y,k=1.,r=0,i=0,c='#9ccc58'):
    with lwk(s,k),s.at(x,y,r,k): g_=random.Random(3); s.shape([(math.cos(a)*q,math.sin(a)*q*.9) for j,a in enumerate(np.linspace(0,6.283,23)[:-1]) for q in[(92 if j%2 else 52)+g_.uniform(-14,14)]],c,8); [s.ell(math.cos(a)*120,math.sin(a)*104,11,10,c,6) for a in(.3,1.5,2.6,4.,5.2)]; s.ell(-16,-14,16,12,'#dcf0a8',0)
def wah(s,x,y,k=1.,r=0,i=0):
    """a very small person's"""
    with lwk(s,k),s.at(x,y,r,k): s.shape([(math.cos(a)*(74 if j%2==0 else 22),math.sin(a)*(74 if j%2==0 else 22),1) for j,a in enumerate(np.linspace(0,6.283,17)[:-1])],'#f48ab0',8); s.ell(0,0,15,15,'#fff0f4',5)
def zzz(s,x,y,k=1.,r=0,i=0,c='#8fb4d8'):
    with lwk(s,k),s.at(x,y,r,k): s.shape([(-60,10),(-40,-30),(-20,-6,1),(-6,-40),(16,-10,1),(30,-44),(62,-4),(40,24),(-30,30)],c,8)
CRK=([(-40,-120),(-10,-60),(-46,-10),(0,40),(-20,110)],[(-10,-60),(50,-40),(110,-60)],[(0,40),(70,60),(120,40)],[(-46,-10),(-110,10)],[(50,-40),(64,10)])
def thun(s,x,y,k=1.,r=0,i=0,lit=1.):
    """a boulder. light comes out of the cracks"""
    with lwk(s,k),s.at(x,y,r,k):
        O=[(-150,-40,1),(-104,-128,1),(-20,-160,1),(80,-140,1),(150,-70,1),(162,30,1),(110,120,1),(10,158,1),(-90,132,1),(-156,56,1)]; s.shape(O,'#3a3050',10)
        with s.inside(O): s.shape([(20,-170,1),(180,-90,1),(180,170,1),(20,170,1),(70,60,1),(30,-40,1)],'#2a2240',0); s.shape([(-104,-128,1),(-20,-160,1),(-40,-120,1),(-96,-84,1),(-150,-40,1)],'#5a4a78',0)
        s.shape(O,None,10); f=.8+.2*math.sin(i*1.3); [(s.line(q,17*f,0,1,c='#f08a3c'),s.line(q,9*f,0,1,c='#ffe88a')) for q in CRK]
def gold(s,x,y,k=1.,r=0,i=0):
    """very small. nobody has ever heard it"""
    with lwk(s,k),s.at(x,y,r,k): w=2.5*math.sin(i*.6); s.ell(0,0,30+w,30-w,'#ffcf4a',7.5); s.ell(-9,-10,8,6,'#fff6cc',0,-30); [s.line([(math.cos(a)*44,math.sin(a)*44),(math.cos(a)*(56+w),math.sin(a)*(56+w))],5,1,1,c='#f0a83c') for a in np.linspace(i*.03,i*.03+6.283,9)[:-1]]
def hart(s,x,y,k=1.,r=0,i=0,c='#f07a9c'):
    """what he wanted to say to her"""
    with lwk(s,k),s.at(x,y,r,k*(1+.05*math.sin(i*.5)),k*(1-.05*math.sin(i*.5))): s.shape([(0,82,1),(-70,14),(-88,-34),(-58,-74),(-20,-66),(0,-36,1),(20,-66),(58,-74),(88,-34),(70,14)],c,8.5); s.ell(-46,-34,12,17,'#ffd0dc',0,30)
KIND=dict(hart=hart,moo=moo,bark=bark,dong=dong,skein=skein,cock=cock,cuck=cuck,cowd=cowd,choo=choo,achoo=achoo,wah=wah,zzz=zzz,thun=thun,gold=gold)
def fly9(s,kind,P_,k,i,r=0,tr=1,c=None,w=6):
    """something under way: with lines behind it. P_: where it is, and where it was"""
    (x,y),(x0,y0)=P_; d=math.hypot(x-x0,y-y0);
    if tr and d>6: ux,uy=(x0-x)/d,(y0-y)/d; [s.line([(x+ux*105*k-uy*q*k,y+uy*105*k+ux*q*k),(x+ux*(105*k+min(230,d*1.7)*g9)-uy*q*k,y+uy*(105*k+min(230,d*1.7)*g9)+ux*q*k)],w,1,1,c=c or INK_) for q,g9 in((-52,.7),(0,1.),(52,.6))]
    KIND[kind](s,x,y,k,r,i=i)
def arcp(t,a,b,h=300.): t=max(0.,min(1.,t)); return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t-4*h*t*(1-t)
def tick9(s,x,y,t,k=1.,c=INK_,n=8,r0=44,l=46):
    """where something has been hit"""
    if 0<=t<1: [s.line([(x+math.cos(a)*(r0+l*t*1.6)*k,y+math.sin(a)*(r0+l*t*1.6)*k),(x+math.cos(a)*(r0+l*(1+.9*t))*k,y+math.sin(a)*(r0+l*(1+.9*t))*k)],9*(1-t)*k**.5+1.5,1,1,c=c) for a in np.linspace(.2,6.483,n+1)[:-1]]
# ------------------------------------------------------------------ the one on the mountain
FUR9,FURL,FURD='#b98c5e','#ecd2a4','#8a6240'
def rack(s,x,y,a=0,k=1.,hole=0):
    """a wooden one. the hand is at x,y; a: which way it points (0 = up)"""
    with s.at(x,y,a,k):
        if not hole: [s.line([(q*17,-250-44*math.sqrt(max(0,1-(q*17/62.)**2))*1.8),(q*17,-250+44*math.sqrt(max(0,1-(q*17/62.)**2))*1.8)],3.4,0,0,c='#8a7a60') for q in(-3,-2,-1,0,1,2,3)]; [s.line([(-62*math.sqrt(max(0,1-(q*19/80.)**2)),-250+q*19),(62*math.sqrt(max(0,1-(q*19/80.)**2)),-250+q*19)],3.4,0,0,c='#8a7a60') for q in(-3,-2,-1,0,1,2,3)]
        else: [s.line([(math.cos(b)*62,-250+math.sin(b)*78),(math.cos(b)*(40-9*(j%2)),-250+math.sin(b)*(50-12*(j%3))),(math.cos(b+.2)*34,-250+math.sin(b+.2)*44)],3.4,0,1,c='#8a7a60') for j,b in enumerate(np.linspace(0,6.283,15)[:-1])]
        s.line([(-16,-160),(0,-116),(0,40)],19,0,0); s.line([(16,-160),(0,-116),(0,40)],19,0,0); loop9(s,[(math.cos(b)*66,-250+math.sin(b)*84) for b in np.linspace(0,6.283,25)[:-1]],11,'#d9924a',6.5); s.line([(-16,-164),(0,-116),(0,40)],9,0,0,c='#d9924a'); s.line([(16,-164),(0,-116),(0,40)],9,0,0,c='#d9924a'); s.line([(0,-46),(0,40)],24,0,0); s.line([(0,-44),(0,38)],13,0,0,c='#c84a44'); [s.line([(-7,-34+q*17),(7,-28+q*17)],4,0,0) for q in range(5)]
def marm(s,x,y,k=1.,flip=1,i=0,e=None,mouth='smile',R=None,L=None,cast=1,r=0,down=0.,cap9=0,hr=0.,feet=None,brow=0.,rk=None,sq=0.,wear=1,tail=0.):
    """he plays. x,y between his feet, 400 high. R,L: hands from his feet up. cast: the left arm in plaster. rk: (angle, k) of a racket in R. cap9: it's night"""
    e=e or dict(px=0,py=0,up=.25); lw=s.lw; s.lw=lw/k**.6; b=3*math.sin(i*.1)*(not down)
    with s.at(x,y,r,k*flip*(1+sq*.2),k*(1-sq*.2)):
        F=feet or ((-48,0),(48,0)); s.shape([(-70,-60),(-120,-40),(-176-14*tail,-66-30*tail),(-190-16*tail,-34-30*tail),(-150,-6),(-80,-10)],FURD,8.5)
        for (fx,fy),sg in zip(F,(-1,1)): limb(s,[(sg*40,-70),(sg*42+(fx-sg*48)*.5,-44+fy*.5),(fx,fy-20)],FUR9,30); s.shape([(fx-34,fy+2),(fx-36,fy-26),(fx-4,fy-38),(fx+38,fy-24),(fx+44,fy+2)],WHT,8); s.line([(fx-30,fy-12),(fx+38,fy-12)],5,0,0,c='#c84a44')
        R=R or (-150,-130+b); L=L or (150,-130+b); q9=34*down
        def arm(P_,sg,front=0):
            sh=(sg*84,-222+q9+b); mx=(sh[0]+P_[0])/2+sg*28; my=(sh[1]+P_[1])/2+18; limb(s,[sh,(mx,my),P_],FUR9,34); s.ell(sh[0],sh[1],31,30,WHT,8) if wear else None
            if rk and sg<0: rack(s,P_[0],P_[1],rk[0],rk[1])
            s.ell(P_[0],P_[1],23,21,FURD,7.5)
        if not(rk and R[1]<-190): arm(R,-1)
        B=[(-92,-54),(-122,-120),(-112,-210+q9),(-66,-284+q9+b),(66,-284+q9+b),(112,-210+q9),(122,-120),(92,-54),(0,-36)]; s.shape(B,FUR9,9.5)
        if wear:
            with s.inside(B): s.shape([(-140,-108),(0,-92),(140,-108),(140,-320),(-140,-320)],WHT,0); s.line([(-140,-122),(0,-106),(140,-122)],9,0,0,c='#c84a44'); s.line([(-140,-138),(0,-122),(140,-138)],7,0,0,c='#3f6ea8'); [s.line([(q,-282),(q+3,-150)],3.6,0,0,c='#e4d8c0') for q in range(-90,100,30)]; s.shape([(-44,-300+q9),(0,-204+q9+b),(44,-300+q9)],FURL,0); s.line([(-48,-296+q9),(0,-198+q9+b),(48,-296+q9)],15,0,0,c='#c84a44'); s.line([(-48,-296+q9),(0,-206+q9+b),(48,-296+q9)],6,0,0,c='#3f6ea8'); s.shape([(-100,-100),(0,-84),(100,-100),(110,-20),(-110,-20)],WHT,0);
            s.line([(-118,-104),(0,-90),(118,-104)],6,0,0); s.line([(0,-90),(0,-44)],6,0,0); s.shape(B,None,9.5)
        else:
            with s.inside(B): s.ell(0,-110,70,120,FURL,0)
            s.shape(B,None,9.5)
        if cast==1:                                                          # in a sling
            s.line([(-52,-284+q9),(40,-150),(84,-150)],15,0,0); s.line([(-52,-284+q9),(40,-150),(84,-150)],8,0,0,c='#8fb4d8'); s.line([(100,-220+q9),(116,-150),(60,-134),(-10,-150)],58,0,0); s.line([(100,-220+q9),(116,-150),(60,-134),(-10,-150)],43,0,0,c='#f4f4ee'); s.shape([(20,-170),(100,-186),(130,-130),(60,-104),(16,-120)],'#8fb4d8',7.5); [s.line([(q,-160+q*.1),(q+10,-124)],4,1,1) for q in(-6,8)]; s.ell(-26,-152,19,18,FURD,7)
        elif cast==0: arm(L,1)
        hx,hy=0,-372+30*down+b
        with s.at(hx,hy,hr+3*math.sin(i*.07)*(1-down)):
            [(s.ell(q*74,-66,22,22,FUR9,8.5),s.ell(q*74,-64,10,10,FURD,0)) for q in(-1,1)]
            O=[(-88,-16),(-80,-76),(-36,-104),(36,-104),(80,-76),(88,-16),(106,34),(76,84),(26,96),(-26,96),(-76,84),(-106,34)]; s.shape(O,FUR9,0)
            with s.inside(O): s.shape([(-120,20),(-60,6),(0,22),(60,6),(120,20),(110,110),(-110,110)],FURL,0); s.shape([(-20,-110),(20,-110),(14,-30),(0,4),(-14,-30)],FURD,0)
            s.shape(O,None,9.5)
            [eye(s,q*38,-20,24,27,e['px'],e['py'],e['up'],e.get('lo',0),'#a07850',0,6.5,w=8) for q in(-1,1)]; [s.line([(q*62,-58-brow*(1.)),(q*38,-68-brow),(q*16,-58-brow*.7)],17,1,1) for q in(-1,1)]; [s.line([(q*60,-58-brow),(q*38,-67-brow),(q*18,-58-brow*.7)],9,1,1,c='#f4eee0') for q in(-1,1)]
            s.shape([(-20,20),(20,20),(12,36),(0,42),(-12,36)],'#4a3438',6.5); s.ell(-5,25,5,3,'#a89094',0); [s.line([(q*36,40),(q*70,34)],4,0,1) for q in(-1,1)]; [s.line([(q*36,50),(q*68,54)],4,0,1) for q in(-1,1)]
            if mouth=='o': s.ell(0,66,15,17,'#7a2f3a',7)
            elif mouth=='O': s.ell(0,68,26,27,'#7a2f3a',7.5); s.shape([(-13,44,1),(13,44,1),(12,58,1),(-12,58,1)],WHT,5)
            elif mouth=='flat': s.shape([(-13,58,1),(13,58,1),(12,80,1),(-12,80,1)],WHT,5.5); s.line([(0,58),(0,80)],4,0,0); s.line([(-34,58),(34,58)],7,1,1)
            elif mouth=='sad': s.line([(-28,72),(0,58),(28,72)],7,1,1)
            else: s.shape([(-14,60,1),(14,60,1),(13,86,1),(-13,86,1)],WHT,5.5); s.line([(0,60),(0,85)],4,0,0); s.line([(-46,48),(-26,64),(0,56),(26,64),(46,48)],7,1,1)
            if cap9: s.shape([(-88,-66),(-60,-130),(20,-190),(120,-176),(160,-120),(138,-112),(96,-70),(0,-96)],'#6f8fc0',8.5); s.ell(152,-110,18,18,WHT,6.5); s.shape([(-94,-58),(0,-94),(94,-60),(92,-36),(0,-70),(-92,-34)],WHT,7.5)
            elif wear: s.shape([(-88,-56),(0,-84),(88,-56),(88,-84),(0,-112),(-88,-84)],WHT,8); s.line([(-86,-70),(0,-98),(86,-70)],7,0,0,c='#c84a44')
        if rk and R[1]<-190: arm(R,-1)
    s.lw=lw
def deckc(s,x,y,k=1.,part='all'):
    """a deck chair, striped"""
    with s.at(x,y,0,k): s.line([(-150,0),(120,-250)],17,0,0); s.line([(150,0),(-130,-150)],17,0,0); s.line([(-150,0),(120,-250)],8,0,0,c='#d9a05a'); s.line([(150,0),(-130,-150)],8,0,0,c='#d9a05a'); O=[(118,-256,1),(60,-130),(0,-84),(-60,-92),(-128,-156,1),(-112,-172,1),(-56,-116),(0,-108),(44,-146),(98,-262,1)]; s.shape(O,'#f4e8cc',8.5)
def umpc(s,x,y,k=1.):
    """the umpire's: a ladder with a chair on top. the seat is 520 up"""
    with s.at(x,y,0,k):
        for q in(-1,1): s.line([(q*130,0),(q*84,-520)],23,0,0); s.line([(q*130,0),(q*84,-520)],12,0,0,c='#6fa88a')
        [ (s.line([(-122+j*9,-80-j*96),(122-j*9,-80-j*96)],19,0,0),s.line([(-120+j*9,-80-j*96),(120-j*9,-80-j*96)],9,0,0,c='#6fa88a')) for j in range(5)]
        s.shape([(-110,-544,1),(110,-544,1),(110,-516,1),(-110,-516,1)],'#6fa88a',8.5); s.line([(108,-540),(120,-760)],19,0,0); s.line([(108,-540),(120,-760)],9,0,0,c='#6fa88a'); s.shape([(100,-690,1),(126,-692,1),(130,-790,1),(104,-790,1)],'#8fc4a4',8)
def bask(s,x,y,k=1.,n=5,seed=1,i=0):
    """a wire basket with what nobody has come for"""
    KD=('bark','skein','cuck','cock','cowd','wah','achoo','bark','moo'); g9=random.Random(seed)
    with s.at(x,y,0,k):
        for q in range(n): KIND[KD[(q+seed)%9]](s,g9.uniform(-70,70),-110-(q//3)*62-g9.uniform(0,30)+3*math.sin(i*.1+q),.52,g9.uniform(-30,30),i=i)
        [s.line([(-104+q*26,-104),(-84+q*21,0)],6,0,0) for q in range(9)]; [s.line([(-104+j*7,-104+j*36),(104-j*7,-104+j*36)],7 if j else 11,0,0) for j in range(3)]; s.line([(-86,0),(86,0)],10,0,0)
def heap(s,x,y,k=1.,w=300,h=200,n=22,seed=3,i=0,skip=()):
    """a great many of them"""
    KD=('bark','bark','cuck','cowd','cock','skein','bark','achoo','cuck','choo','wah','dong','cowd'); g9=random.Random(seed); L=[]
    for q in range(n): u=g9.uniform(-1,1); v=g9.random()**.8*(1-abs(u)**1.7); L.append((v,x+u*w,y-v*h-34*k,KD[g9.randrange(13)],g9.uniform(.42,.66)*k,g9.uniform(-40,40),q))
    for v,X,Y,kd,kk,r,q in sorted(L,key=lambda a:-a[0]): q in skip or KIND[kd](s,X,Y+2.5*math.sin(i*.12+q),kk*(.6 if kd in('choo','dong') else 1),r,i=i*.5+q)
def netq(s,At,Ab,Bt,Bb,bul=(0,0),nu=11,nv=5,post=1,band=1,w=4.2,pw=.5):
    """a net between two posts: tops and feet of the near and of the far one. bul: how far something has pushed it"""
    def P9(u,v): a=(At[0]+(Bt[0]-At[0])*u,At[1]+(Bt[1]-At[1])*u); b=(Ab[0]+(Bb[0]-Ab[0])*u,Ab[1]+(Bb[1]-Ab[1])*u); q=(math.sin(math.pi*u)**pw)*(math.sin(math.pi*(.12+.76*v))**pw) if 0<u<1 else 0; sag=14*math.sin(math.pi*u); return a[0]+(b[0]-a[0])*v+bul[0]*q,a[1]+(b[1]-a[1])*v+bul[1]*q+sag
    U=np.linspace(0,1,25); [s.line([P9(j/nu,v) for v in np.linspace(0,1,13)],w,0,0,c='#5a5048') for j in range(1,nu)]; [s.line([P9(u,j/nv) for u in U],w,0,0,c='#5a5048') for j in range(1,nv+1)]
    if band: s.line([P9(u,0) for u in U],25,0,0); s.line([P9(u,0) for u in U],14,0,0,c=WHT)
    if post: [(s.line([a,b],24,0,0),s.line([a,b],12,0,0,c='#6fa88a'),s.ell(a[0],a[1]-6,13,12,'#e8b04a',7)) for a,b in((Bt,Bb),(At,Ab))]
# ------------------------------------------------------------------ the people down there
def dog(s,x,y,k=1.,flip=1,i=0,e=None,mo_=0.,r=0,ear=0.,wag=0.,brow=0.,sq=0.):
    """sits. looks right. 330 high. mo_: how far open"""
    e=e or dict(px=.4,py=0,up=.3); lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,r,k*flip,k):
        w=22*math.sin(i*.9)*wag; s.shape([(-96,-24),(-150,-60),(-186-w*.4,-130+w),(-168-w*.4,-140+w),(-130,-90),(-84,-62)],'#e8a860',8.5)
        s.shape([(-110,0),(-124,-60),(-90,-140),(-40,-210),(40,-214),(76,-140),(84,-60),(80,0)],'#fdf4e2',9.5); s.shape([(-108,-8),(-118,-70),(-80,-130),(-24,-120),(-14,-40),(-40,0)],'#e8a860',8); [s.shape([(q-26,2),(q-24,-20),(q+4,-28),(q+34,-18),(q+38,2)],'#fdf4e2',8) for q in(-52,54)]; s.line([(26,-110),(34,-20)],6,1,0)
        with s.at(24,-252,-8*mo_):
            s.shape([(-46,-50),(-96,-60-20*ear),(-118,10-40*ear),(-92,54-30*ear),(-52,10)],'#c98a48',8.5)
            if mo_>.05: s.shape([(6,34),(120,30),(104,54+58*mo_),(50,66+66*mo_),(4,60+20*mo_)],'#7a2f3a',8); s.shape([(26,56+30*mo_),(60,50+30*mo_),(92,58+30*mo_),(84,56+52*mo_),(44,60+56*mo_)],'#e87a80',6)
            s.shape([(-66,-20),(-52,-76),(4,-92),(52,-70),(70,-30),(130,-16-10*mo_),(150,10-12*mo_),(136,36-10*mo_),(70,46),(0,54),(-52,34)],'#fdf4e2',9.5); s.shape([(-62,-26),(-50,-72),(0,-88),(20,-50),(6,-4),(-30,6)],'#e8a860',0); s.shape([(-66,-20),(-52,-76),(4,-92),(52,-70),(70,-30),(130,-16-10*mo_),(150,10-12*mo_),(136,36-10*mo_),(70,46),(0,54),(-52,34)],None,9.5)
            eye(s,-8,-34,17,20,e['px'],e['py'],e['up'],0,'#c98a48',0,6,w=7); eye(s,38,-36,14,18,e['px'],e['py'],e['up'],0,'#e8dcc0',0,5.5,w=7); s.ell(140,-6-10*mo_,20,17,'#3a2c34',6.5); s.ell(134,-12-10*mo_,6,4,'#a898a0',0); mo_<=.05 and s.line([(132,26),(96,36),(66,28)],7,1,1); brow and [s.line([(q-14,-68-brow),(q+12,-72-brow)],8,1,1) for q in(-8,38)]
        s.line([(-22,-206),(20,-192),(62,-206)],25,0,0); s.line([(-22,-206),(20,-192),(62,-206)],13,0,0,c='#c84a44'); s.ell(24,-172,15,15,'#f2c23c',7)
    s.lw=lw
def cow(s,x,y,k=1.,flip=1,i=0,e=None,mo_=0.,r=0,chew=0,brow=0.,hr=0.):
    """from the side, looks right. 420 high, 620 long"""
    e=e or dict(px=.4,py=.1,up=.45); lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,r,k*flip,k):
        s.line([(-272,-300),(-330,-240),(-322,-140)],17,0,0); s.line([(-272,-300),(-330,-240),(-322,-150)],7,0,0,c='#fdf6e8'); s.shape([(-334,-150),(-308,-150),(-304,-100),(-322,-84),(-342,-102)],'#8a5a40',7)
        [s.shape([(X-24,-150,1),(X-19,0,1),(X+19,0,1),(X+26,-150,1)],'#f4e8d4',8.5) for X in(-206,130)]
        s.shape([(-286,-290),(-262,-338),(-120,-344),(60,-336),(190,-350),(226,-300),(224,-180),(170,-122),(-40,-104),(-230,-126),(-288,-190)],'#fdf6e8',9.5); s.ell(-140,-104,54,34,'#f4a8a8',8); [s.line([(-160+q*36,-78),(-160+q*36,-60)],12,0,1) for q in(0,1)]
        B=[(-286,-290),(-262,-338),(-120,-344),(60,-336),(190,-350),(226,-300),(224,-180),(170,-122),(-40,-104),(-230,-126),(-288,-190)]
        with s.inside(B): s.shape([(-300,-360),(-150,-350),(-130,-280),(-190,-220),(-300,-230)],'#a8683e',6); s.shape([(-60,-250),(20,-290),(90,-240),(70,-170),(-10,-150),(-70,-190)],'#a8683e',6); s.shape([(150,-360),(240,-360),(240,-260),(180,-270)],'#a8683e',6)
        s.shape(B,None,9.5); [s.shape([(X-24,-150,1),(X-19,0,1),(X+19,0,1),(X+26,-150,1)],'#fdf6e8',8.5) for X in(-240,176)]; [s.shape([(X-22,-24,1),(X-20,2,1),(X+21,2,1),(X+22,-24,1)],'#4a3a40',7) for X in(-240,-206,130,176)]
        c9=5*math.sin(i*.5)*chew
        with s.at(262,-356,hr-10*mo_):
            [s.shape([(q*40+8,-70),(q*62+8,-120),(q*36+8,-140),(q*30+8,-96),(q*18+8,-72)],'#f0e0b8',7.5) for q in(-1,1)]; s.shape([(-50,-50),(-104,-58),(-112,-30),(-56,-20)],'#a8683e',8)
            if mo_>.05: s.shape([(0,70),(104,66),(94,100+60*mo_),(46,112+64*mo_),(0,96+36*mo_)],'#7a2f3a',8); s.shape([(18,96+36*mo_),(50,88+34*mo_),(86,96+34*mo_),(70,104+54*mo_),(34,104+56*mo_)],'#e87a80',6)
            O=[(-58,-20),(-46,-74),(8,-90),(60,-72),(76,-16),(98,40),(108,78),(60,98+c9),(0,96+c9),(-30,60)]; s.shape(O,'#fdf6e8',0)
            with s.inside(O): s.shape([(-70,-90),(-4,-100),(-2,-30),(-40,10),(-70,10)],'#a8683e',0); s.shape([(-40,50),(30,36),(120,40),(120,120),(-40,120)],'#f0b0a0',0)
            s.shape(O,None,9.5); [s.ell(q,62,8,6,'#7a4a4a',0) for q in(34,74)]; eye(s,-6,-22,19,22,e['px'],e['py'],e['up'],0,'#c98a68',0,6.5,w=7.5); eye(s,44,-24,17,21,e['px'],e['py'],e['up'],0,'#eadcc4',0,6,w=7.5); mo_<=.05 and s.line([(96,82+c9*.4),(50,88+c9),(4,82+c9)],7,1,1); brow and [s.line([(q-16,-56-brow),(q+14,-60-brow)],8,1,1) for q in(-6,44)]
        s.line([(176,-330),(214,-262),(280,-270)],21,0,0); s.line([(176,-330),(214,-262),(280,-270)],10,0,0,c='#8a5636'); s.shape([(214,-262),(254,-262),(266,-214),(204,-214)],'#e8b04a',7.5)
    s.lw=lw
def roo(s,x,y,k=1.,flip=1,i=0,e=None,mo_=0.,r=0,wing=0.,brow=0.,st9=0.):
    """the rooster. looks right. 330 high. st9: up on his toes"""
    e=e or dict(px=.4,py=0,up=.25); lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,r,k*flip,k):
        [s.line([(q*24-10,-80),(q*28-10,-6)],13,0,0) or s.line([(q*24-10,-80),(q*28-10,-6)],6,0,0,c='#e8a03c') or [s.line([(q*28-10,-4),(q*28-10+d,4)],9,0,0) for d in(-20,4,26)] for q in(-1,1)]; u=-26*st9
        for j,(c,a) in enumerate((('#2f6a6a',0),('#3f8f7a',1),('#d9503f',2),('#f0a83c',3))): s.shape([(-70,-150+u+j*12),(-130,-240+j*20+u),(-196+j*8,-262+j*36+u),(-224+j*10,-206+j*42+u),(-196+j*8,-186+j*42+u),(-140,-170+j*18+u),(-66,-108+u+j*8)],c,8)
        s.shape([(-96,-130+u),(-70,-180+u),(0,-196+u),(40,-280+u),(92,-276+u),(104,-190+u),(76,-100+u),(10,-60+u),(-60,-76+u)],'#c8603a',9.5); s.shape([(34,-286+u),(96,-284+u),(112,-206+u),(84,-180+u),(62,-204+u),(40,-178+u),(20,-210+u)],'#f0c052',8); s.shape([(-52,-150+u),(6,-162+u),(34,-128+u-30*wing),(10-20*wing,-92+u-10*wing),(-50-70*wing,-96+u-70*wing),(-84-60*wing,-122+u-96*wing)],'#8a3f34',8); s.line([(-10,-128+u),(-46-40*wing,-116+u-54*wing)],6,1,1)
        with s.at(66,-306+u,-24*mo_+2):
            [s.ell(-24+q*22,-52-7*(q==1),15,20,'#e0463c',7) for q in range(3)]; s.ell(0,0,46,46,'#f0c052',9); s.shape([(18,24),(42,22),(44,62),(26,72),(14,50)],'#e0463c',7); s.shape([(34,-14-14*mo_,1),(98,-2-34*mo_,1),(38,14-8*mo_,1)],'#f09a3c',7); mo_>.05 and s.shape([(36,14,1),(88,16+26*mo_,1),(32,28+10*mo_,1)],'#d97a30',7); mo_<=.05 and s.shape([(36,12,1),(82,10,1),(34,24,1)],'#d97a30',6.5)
            eye(s,2,-10,17,19,e['px'],e['py'],e['up'],0,'#d9a03c',0,6,w=7); brow and s.line([(-14,-38-brow),(18,-42-brow)],8,1,1)
    s.lw=lw
def goat(s,x,y,k=1.,flip=1,i=0,e=None,r=0,chew=1,brow=0.,look=0):
    """on the other side of the mountain. eats. 300 high"""
    e=e or dict(px=.3,py=0,up=.45); lw=s.lw; s.lw=lw/k**.6; c9=5*math.sin(i*.6)*chew
    with s.at(x,y,r,k*flip,k):
        [s.shape([(X-14,-110,1),(X-11,0,1),(X+11,0,1),(X+15,-110,1)],'#e8dcc4',8) for X in(-96,60)]; s.shape([(-150,-210),(-172,-232),(-150,-250),(-120,-222)],'#fdf8ec',8); s.shape([(-144,-160),(-130,-220),(-40,-232),(60,-226),(104,-190),(98,-120),(40,-84),(-100,-84)],'#fdf8ec',9.5); [s.line([(X,-84),(X+6,-62)],6,1,1) for X in range(-90,50,22)]; [s.shape([(X-14,-110,1),(X-11,0,1),(X+11,0,1),(X+15,-110,1)],'#fdf8ec',8) for X in(-116,82)]
        with s.at(122,-236,4*math.sin(i*.1)):
            [s.shape([(q-10,-50),(q-30,-110),(q-66,-140),(q-52,-148),(q-8,-120),(q+12,-54)],'#c9b48a',7.5) for q in(-4,30)]; s.shape([(-34,-30),(-84,-34),(-90,-12),(-36,-6)],'#e8dcc4',7.5); s.shape([(-40,-24),(-20,-58),(34,-58),(54,-20),(74,34),(66,56+c9),(30,62+c9),(-16,40)],'#fdf8ec',9); s.shape([(24,60+c9),(48,62+c9),(40,104+c9)],'#fdf8ec',7); eye(s,0,-20,15,18,e['px'],e['py'],e['up'],0,'#e0d4bc',0,5.5,w=7); eye(s,36,-20,13,17,e['px'],e['py'],e['up'],0,'#e0d4bc',0,5.5,w=7); s.line([(66,40+c9*.6),(36,46+c9)],6.5,1,1); [s.ell(q,24,4,4,'#5a4a50',0) for q in(52,64)]; chew and s.line([(60,48+c9),(96,40+c9),(110,52+c9)],5,0,1,c='#6fa050'); brow and [s.line([(q-12,-46-brow),(q+12,-50-brow)],7,1,1) for q in(0,36)]
    s.lw=lw
def bell9(s,x,y,a=0,k=1.,cl=0.):
    """hangs at x,y. a: how far it swings"""
    with lwk(s,k),s.at(x,y,a,k): s.line([(0,0),(0,60)],20,0,0); s.ell(cl*70,372,34,34,'#8a6a3c',8); s.line([(0,120),(cl*66,350)],12,0,0); s.shape([(-40,52),(40,52),(84,90),(112,200),(150,310),(176,346),(0,356),(-176,346),(-150,310),(-112,200),(-84,90)],'#e8b03c',9.5); s.line([(-140,300),(0,312),(140,300)],7,0,0); s.line([(-104,196),(0,206),(104,196)],6,0,0); s.line([(-62,110),(-82,190)],10,1,1,c='#fff0b0')
def train(s,x,y,k=1.,i=0,n=2,mo_=0.,flip=1):
    """the little train. x,y the front wheel on the rail. looks right"""
    lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,0,k*flip,k):
        for q in range(n): X=-560-q*330; b=3*math.sin(i*.6+q); s.shape([(X-140,-60+b,1),(X-140,-240+b,1),(X+140,-240+b,1),(X+140,-60+b,1)],('#d9604c','#e8b04a')[q%2],9); s.shape([(X-156,-238+b),(X-120,-270+b),(X+120,-270+b),(X+156,-238+b)],'#5a4a60',8); [s.shape([(X+j*84-30,-206+b,1),(X+j*84+30,-206+b,1),(X+j*84+30,-140+b,1),(X+j*84-30,-140+b,1)],'#cfe8ec',7) for j in(-1,0,1)]; [s.ell(X+j*84,-34,34,34,'#4a3f55',8) for j in(-1,1)]; [s.ell(X+j*84,-34,11,11,'#e8b04a',5) for j in(-1,1)]; s.line([(X+140,-80),(X+190,-80)],14,0,0)
        b=4*math.sin(i*.6); s.shape([(-380,-60+b,1),(-380,-320+b,1),(-200,-320+b,1),(-200,-60+b,1)],'#3f8a6a',9); s.shape([(-404,-316+b),(-360,-350+b),(-220,-350+b),(-176,-316+b)],'#5a4a60',8); s.shape([(-346,-280+b,1),(-240,-280+b,1),(-240,-190+b,1),(-346,-190+b,1)],'#cfe8ec',7.5); s.shape([(-204,-70+b,1),(-204,-216+b,1),(20,-220+b),(44,-150+b),(24,-70+b,1)],'#4fa07a',9); [s.line([(q,-216+b),(q,-72+b)],8,0,0) for q in(-130,-50)]; s.shape([(-40,-214+b,1),(-46,-292+b,1),(-64,-330+b,1),(24,-330+b,1),(6,-292+b,1),(2,-214+b,1)],'#4a3f55',8.5); s.ell(-140,-226+b,30,22,'#e8b04a',7.5)
        [ (s.ell(q,-40,40,40,'#4a3f55',8.5),s.ell(q,-40,13,13,'#e8b04a',5)) for q in(-310,-220,-120)]; s.ell(-20,-30,30,30,'#4a3f55',8); s.shape([(20,-60,1),(80,0,1),(4,0,1)],'#c84a44',8); a=i*.45; s.line([(-310+math.cos(a)*22,-40+math.sin(a)*22),(-120+math.cos(a)*22,-40+math.sin(a)*22)],13,0,0); s.ell(48,-150+b,17,17,'#fff0b0',7)
    s.lw=lw
def cloud9(s,x,y,k=1.,i=0,e=None,lit=0.,sq=0.,brow=1.):
    """it's in a bad mood. e: eyes, only seen now and then"""
    with lwk(s,k),s.at(x,y,0,k*(1+sq*.3),k*(1-sq*.3)):
        w=lambda q:8*math.sin(i*.12+q); c='#4a3f66' if lit<.5 else '#8a7ab0'
        O=[(-420,60),(-470,-10+w(0)),(-420,-90),(-330,-110+w(1)),(-300,-200),(-180,-250+w(2)),(-60,-220),(20,-290+w(3)),(150,-280),(230,-200+w(4)),(340,-190),(400,-100+w(5)),(480,-60),(490,40),(400,100+w(1)),(250,90),(150,130+w(2)),(0,104),(-120,136+w(3)),(-260,96),(-360,110+w(4))]; s.shape(O,c,10)
        with s.inside(O): s.shape([(-500,40),(-300,30+w(2)),(-100,60),(100,40),(300,60+w(1)),(520,20),(520,200),(-500,200)],'#332a4c' if lit<.5 else '#6a5a94',0); [s.line([(X-60,Y+20),(X-20,Y-20),(X+40,Y-10),(X+60,Y+16)],8,1,1) for X,Y in((-220,-120),(80,-190),(270,-80))]
        s.shape(O,None,10)
        if e: [ (s.ell(q*96,-40,48,40,'#ffe88a',9),s.ell(q*96+e['px']*26,-40+e['py']*20,13,16,INK_,0),brow and s.shape([(q*160,-100+(0 if brow>0 else 10)),(q*150,-66 if brow>0 else -100),(q*30,-34 if brow>0 else -110),(q*30,-70 if brow>0 else -130)],'#332a4c',8)) for q in(-1,1)]
def bolt(s,x,y,k=1.,r=0,c='#ffe88a'):
    with s.at(x,y,r,k): s.shape([(-20,0,1),(50,0,1),(16,120,1),(70,116,1),(-10,300,1),(10,176,1),(-50,182,1)],c,8)
def egg9(s,x,y,k=1.,cup9=1,cr=0.,top=1,c='#f8e0c0',r=0,ring=0):
    """an egg, in its cup. cr: cracked; top=0: opened"""
    with lwk(s,k),s.at(x,y,r,k):
        if cup9: s.shape([(-44,0),(-30,-20),(-12,-32),(12,-32),(30,-20),(44,0)],'#5f9fd8',8)
        O=[(-44,-84),(-36,-134),(0,-164),(36,-134),(44,-84),(30,-46),(-30,-46)]
        if top: s.shape(O,c,8.5); s.ell(-14,-122,8,13,'#fffaf0',0,20)
        else: s.shape([(-46,-90),(-28,-100),(-14,-88),(4,-100),(20,-88),(34,-100),(46,-88),(30,-46),(-30,-46)],c,8.5); s.ell(0,-94,30,12,'#ffb83c',6)
        if cup9: s.shape([(-52,-84),(-46,-46),(-22,-28),(22,-28),(46,-46),(52,-84),(20,-74),(-20,-74)],'#5f9fd8',8.5); s.line([(-46,-62),(0,-50),(46,-62)],7,0,0,c=WHT)
def stov(s,x,y,k=1.,i=0,egg=1,lid=0.,boil=1.):
    """a spirit stove with a small pot; the egg's in it"""
    with lwk(s,k),s.at(x,y,0,k):
        [s.line([(q*44,0),(q*36,-70)],10,0,0) for q in(-1,1)]; s.shape([(-30,0),(-26,-26),(26,-26),(30,0)],'#e8b04a',7.5); f=5*math.sin(i*.8); s.shape([(-13,-28),(-16+f*.3,-46),(0+f,-68),(14+f*.3,-46),(12,-28)],'#7fb8f0',6)
        egg and s.shape([(-20,-126),(-24,-156+2*math.sin(i*.9)*boil),(0,-184+3*math.sin(i*.9)*boil),(24,-156+2*math.sin(i*.9)*boil),(20,-126)],'#f8e0c0',7.5); s.shape([(-66,-142,1),(66,-142,1),(58,-76),(40,-70),(-40,-70),(-58,-76)],'#8fb4c4',8.5); s.line([(64,-118),(124,-126)],16,0,0); s.line([(64,-118),(122,-126)],7,0,0,c='#5f4638'); s.line([(-56,-134),(56,-134)],5,0,0,c='#e4f2f4')
        if boil: [s.line([(-34+q*30+5*math.sin(i*.2+q),-160-((i*2+q*17)%50)),(-28+q*30-5*math.sin(i*.2+q),-184-((i*2+q*17)%50))],6,1,1,c='#fdfaf2') for q in range(3)]
def rings(s,x,y,i,k=1.,c=INK_): pass
def hband(s,m,M_):
    """a tennis player's headband, on somebody with antlers: drawn over the head"""
    h=m['head']; fr=h['v']=='f'; P9=[(-66,-80),(-22,-103),(36,-103),(64,-76)] if not fr else [(-70,-82),(-28,-106),(28,-106),(72,-82)]
    def w9(x,y): x,y=rt(x*h['sx'],y*h['sy'],h['r']); return M_.w(h['x']+x,h['y']+y)
    L=[w9(*p) for p in P9]; k=M_.k/.5; s.line(L,38*k,0,0); s.line(L,25*k,0,0,c=WHT); s.line(L,7*k,0,0,c='#c84a44')
if __name__=='__main__':
    s=Sheet(W,H*2,(252,244,228,255)); s.lw=.85
    for j,(n,f) in enumerate(KIND.items()): f(s,130+(j%7)*270,130+(j//7)*250,.8,i=3)
    marm(s,230,960,.9,1,3); marm(s,560,960,.9,1,3,dict(px=.3,py=-.3,up=.1),'O',R=(-170,-330),rk=(-30,.9)); marm(s,900,960,.9,1,3,dict(px=0,py=0,up=.98),'flat',cap9=1,cast=0); deckc(s,1220,960,.9); umpc(s,1560,1130,.9); bask(s,1810,960,.9,6)
    dog(s,160,1420,.9,1,3,mo_=.8); cow(s,600,1420,.8,1,3,mo_=.7); roo(s,1010,1420,1.,1,3,mo_=.9,st9=1,wing=.6); goat(s,1330,1420,1.,1,3); bell9(s,1680,1160,12,.8,.6)
    train(s,900,1780,.8,3); cloud9(s,1420,1700,.75,3,dict(px=-.2,py=.3)); egg9(s,80,2060,1.); stov(s,240,2060,1.,5); rack(s,430,2130,20,.8); netq(s,(1130,1920),(1150,2130),(1000,1860),(1000,2010),(120,0)); heap(s,1620,2130,1.,280,190); badger(s,640,2130,.55,1,3); hen9(s,820,2130,.55,1,3)
    cv2.imwrite('/tmp/a.jpg',cv2.cvtColor(s.a[:,:,:3],cv2.COLOR_RGB2BGR))
