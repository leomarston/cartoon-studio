"""zucker.py: "One sugar". python3 zucker.py 480 0 40 ... -> /tmp/fa.jpg; 'all' -> /home/claude/test/zucker.mp4
There's none left. Somebody's got it. A film about how far one goes for something that one could've done without"""
import sofa1 as S
from wer2 import *;from wer import *
from ort2 import WEG,RAUM
from sofa1 import Sp,lin,sm as sm_,lerp,bahn_,EA,mi,LB,KB,LNASE,KNASE,LX,LY,LS,KX,KY,KS,blatt,sofa,becher
import cv2,subprocess,functools
OUT='/home/claude/test/'
@functools.lru_cache(None)
def B(n): return np.load(OUT+n+'.npy')
def kam(n,z,cx,cy,f,sh=(0,0),lz=.9):
    b=B(n);H,W=b.shape[:2];cx=min(W-960/z-10,max(960/z+10,cx))+sh[0];cy=min(H-540/z-10,max(540/z+10,cy))+sh[1];bg=cv2.warpAffine(b,np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]),(1920,1080),flags=cv2.INTER_CUBIC if z>=1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    def g(c): c.translate(960-cx*z,540-cy*z);c.scale(z,z);f(c,4.6/z**lz)
    return bild(g,bg)
def ruck(T,a,g=12,k=.35): e=g*math.exp(-(T-a)*k) if T>=a else 0;return (e*sin(T*2.7),e*cos(T*2.3))
two=lambda T:T//2*2
class Weg:
    def __init__(s,P,frei=0): s.frei=frei;s.Q=bogen(P,12);d=np.hypot(*np.diff(s.Q,axis=0).T);s.s=np.concatenate([[0],np.cumsum(d)]);s.L=s.s[-1]
    def at(s,u):
        v=min(s.L,max(0,u));x,y=float(np.interp(v,s.s,s.Q[:,0])),float(np.interp(v,s.s,s.Q[:,1]))
        if s.frei and u!=v: a,b=(s.Q[0],s.Q[3]) if u<0 else (s.Q[-4],s.Q[-1]);d=b-a;d=d/hypot(*d);x+=d[0]*(u-v);y+=d[1]*(u-v)
        return float(x),float(y)
    def w(s,u): a,b=s.at(u-9),s.at(u+9);return atan2(b[1]-a[1],b[0]-a[0])
grad=math.degrees
LL=lambda x,y:(LX+x*LS,LY+y*LS)
def dampf(c,x,y,T,lw,k=1.):
    G=Tu(c,lw)
    for i in(0,1): v=((T/30.+i*.5)%1);h=v*64;G.strich([(x+i*16-8+7*sin(h*.09+i),y-h),(x+i*16-8+7*sin(h*.09+1.6+i),y-h-14),(x+i*16-8+7*sin(h*.09+3.2+i),y-h-28)],lw*.8*sin(pi*v)*k+.01,'#8C9A9C',(.2,.2))
# ------------------------------------------------------------------ 1 there's none left
AR0=[(84,-262),(172,-240),(240,-280),(266,-356)];AR1=[(84,-262),(176,-300),(250,-372),(316,-384)];AR2=[(84,-262),(110,-360),(10,-430),(-126,-452)]
def s1(T):
    t=two(T);D=Sp(dict(x=266,y=-396,a=0.),[(22,dict(x=316,y=-390,a=152.),6,'hau'),(38,lambda t:dict(y=-390+(18 if (t//2)%2 else -14),a=152+(9 if (t//2)%2 else -9)),2),(70,dict(y=-390,a=152.),3),(92,dict(x=-196,y=-500,a=38.),6,'pop')]).at(t)
    L=Sp({**LB,'ar':AR0,'hr':'faust','har':-1.2,'h_px':.5,'h_py':.7,'h_lid':.4},[(20,dict(ar=AR1,har=-.2,h_px=.95,h_py=.35),6,'hau'),(38,lambda t:dict(ar=[(84,-262),(176,-300),(250,-372),(316,-384+(18 if (t//2)%2 else -14))]),2),(70,dict(ar=AR1),3),(76,dict(h_lid=.05,h_br=8.),2,'pop'),(92,dict(ar=AR2,har=-2.9,h_px=-.9,h_py=.85,h_lid=.2,h_a=-6.,h_br=0.,nx=10.),6,'pop')])
    K=Sp({**KB,'px':.9,'py':-.4},[(26,dict(px=1.,py=-.1,lid=.3),3),(78,dict(px=.2,py=.1,lid=.4),3),(98,dict(px=1.,py=-.75,lid=.12,ro=5.,dr=.7),5,'pop')])
    q=L.at(t);X,Y=LL(D['x'],D['y'])
    def f(c,lw):
        sofa(c,1250,1120,1.,lw);becher(c,1662,828,.8,lw);dampf(c,1662,778,t,lw);vogel(c,1560,722,.95,0.,px=.9,py=(.6 if (t//40)%2==0 else -.2),lid=.15,lw=lw);S.kroete(c,K.at(t),lw,t)
        if D['x']>120: dose(c,X,Y,.72,D['a'],lw)
        S.lama(c,q,lw,t)
        if D['x']<=120: dose(c,X,Y,.72,D['a'],lw)
    return kam('halt',1.34+.0004*T,1270,690,f)
# ------------------------------------------------------------------ 2 somebody's in there
def s2(T):
    t=two(T);ab=74;W=Weg([(960,1040),(1240,1046),(1500,980),(1600,820),(1480,640),(1300,540),(1190,440)]);u=EA['lin'](lin(ab,118,T))*W.L;ax,ay=W.at(u);s=lerp(2.5,.85,lin(ab+10,118,T));bl=(max(-1,min(1,(ax-980)/420.)),max(-.6,min(1.,(ay-500)/330.)))
    L=dict(px=bl[0]*.9-.1,py=bl[1],lid=.05 if t>22 else .35,br=7. if t>22 else 0.,mund=0.,cu=-.3)
    def f(c,lw):
        c.save();c.clipPath(ell(980,430,370,328),skia.ClipOp.kIntersect,True);blink=1. if t in(30,32) else None
        kroete_sitz(c,800,800,1.02,t,px=bl[0],py=bl[1],lid=blink or L['lid'],br=L['br'],cu=-.4,lw=4.6,ro=8.,ar=[(120,-112),(186,-118),(206,-66),(150,-20)],hr='haengt')
        G=Tu(c,4.6);lama_kopf(G,1190,420,-8.,1.05,hals=(schlauch([(1236,440),(1330,560),(1420,860)],[86,92,110]),pfad([(1000,430),(1236,470),(1290,620),(1330,900),(900,900)])),**L);c.restore()
        ph=t/18. if T>=ab else 0;ameise(c,ax,ay+20,s,ph,1,px=.2 if 26<=t<66 else 1.,py=-1. if 26<=t<66 else .1,lid=.0 if 26<=t<66 else .42 if t<66 else .3,geht=int(T>=ab),a=grad(W.w(u))*.8 if T>=ab else 0,lw=4.6,fuehl=sin(t*.4))
    return kam('dosen',1.0,960,540,f,lz=1)
# ------------------------------------------------------------------ 3 off it goes
AW=Weg([(1272,470),(1330,458),(1366,436),(1384,392),(1392,336),(1430,318),(1474,340),(1488,420),(1496,520),(1512,640),(1536,716),(1590,726),(1650,764),(1716,822),(1748,900),(1752,1020),(1790,1112),(1960,1122)])
def s3(T):
    t=two(T);u=t*10.4;ax,ay=AW.at(u);auf=132;an=u<AW.L
    def zu_(x,y): return dict(px=max(-1,min(1,(ax-x)/130.)),py=max(-1,min(1,(ay-y)/120.)))
    l=zu_(1376,428);k=zu_(1080,700)
    L=Sp({**LB,'ar':AR0,'hr':'faust','har':-1.2,'h_lid':.1,'h_br':6.},[(0,lambda t:dict(h_px=l['px'],h_py=l['py'],h_kx=max(0,1-abs(ax-1376)/70.)*.9 if ay<500 else 0.,h_a=0.),0),(108,dict(h_kx=0.,h_px=-.9,h_py=.8,h_lid=.42,h_br=0.),3),(auf-6,dict(h_px=1.,h_py=.3,h_lid=.05,sq=.92),4),(auf,dict(sq=1.06),2)]);K=Sp({**KB,'lid':.1,'br':4.},[(0,lambda t:dict(px=k['px'],py=k['py']),0),(110,dict(px=1.,py=-.35,lid=.42,br=0.),3),(auf-6,dict(px=1.,py=.2,lid=.05,sq=.86),4),(auf,dict(sq=1.08),2)])
    dx=0 if T<auf else (T-auf)**2*22;q,p=L.at(t),K.at(t);q['dx']=dx;p['dx']=dx*.9;q['dy']=p['dy']=-min(60,dx*.3);vx=1560 if T<auf+12 else lerp(1560,1640,lin(auf+12,auf+17,T));vy=722 if T<auf+12 else lerp(722,782,lin(auf+12,auf+17,T))-60*sin(pi*lin(auf+12,auf+17,T));hop=-22*sin(pi*lin(70,78,t))
    def f(c,lw):
        sofa(c,1250,1120,1.,lw);becher(c,1662,828,.8,lw);dampf(c,1662,778,t+170,lw);vogel(c,vx,vy+hop,.95,0.,px=.9,py=.9 if T>60 else -.3,lid=0. if 64<T<90 else .15,lw=lw)
        if dx<1200: S.kroete(c,p,lw,t);dose(c,*LL(266+dx/LS,-396),.72,0,lw) if T<auf else None;S.lama(c,q,lw,t)
        if T>=auf: v=T-auf;dose(c,1610-v*6,740+min(330,v*v*2.2),.72,min(1,v/12.)*96,lw)
        an and ameise(c,ax,ay,.52,t/9.,1,a=grad(AW.w(u)),lw=lw*.85)
        if auf<=T<auf+8: G=Tu(c,lw);[G.strich([(1100+i*70,560+i*70),(1330+i*70+dx*.2,556+i*70)],lw*1.2,'#FFFFFF',(.1,.1)) for i in range(6)]
    return kam('halt',1.4,1330,630,f)
# ------------------------------------------------------------------ 4 after it
def leine(c,t,lw,wk=0.,tief=0.):
    y=lambda x:336+14*(x-1010)/730.+(30+tief)*sin(pi*(x-1010)/730.)+wk*sin(pi*(x-1010)/730.)*sin(t*.9);G=Tu(c,lw);G.strich([(x,y(x)) for x in np.linspace(1010,1740,24)],lw*.8,spitz=(1,1),glatt_=False)
    def klammer(x): G.form([(glatt([(x-7,y(x)-16,0),(x+7,y(x)-16,0),(x+5,y(x)+22,0),(x-5,y(x)+22,0)]),'#D9B97E')],lw=lw*.7)
    def socke(x,cl,k): z=y(x);a=5*sin(t*.12+x);c.save();c.translate(x,z);c.rotate(a);G.form([(glatt([(-17,0,0),(17,0,0),(18,60),(40,84),(34,104),(8,104),(-16,82)]),cl)],[(pfad([(-30,8),(30,8),(30,20),(-30,20)]),k)]);c.restore();klammer(x)
    socke(1056,'#C97F6C','#F0E6D6');socke(1108,'#C97F6C','#F0E6D6')
    for x,w,h,cl,k in((1650,70,150,'#8FB0B4','#EDE3C8'),): c.save();c.translate(x,y(x));c.skew(.05*sin(t*.1),0);G.form([(glatt([(-w,0,0),(w,0,0),(w+4,h*.6),(w-2,h,0),(-w+6,h+4,0),(-w-3,h*.5)]),cl)],[(pfad([(-w-20,h-34),(w+20,h-34),(w+20,h-22),(-w-20,h-22)]),k)]);G.strich([(-w*.3,10),(-w*.36,h*.6)],lw*.6);c.restore();klammer(x-w+10);klammer(x+w-10)
    return y,klammer
def lama_leine(c,x,y,lw,t,s=.52,auf=0.):
    """he's a towel"""
    c.save();c.translate(x,y);c.scale(s,s);G=Tu(c,lw/s);w=9*sin(t*.5)*math.exp(-t*.05)
    for dx in(-26,22): q=[(-84+dx,300),(-88+dx+w,380),(-86+dx+w*2,470)];lama_bein(G,q,-60 if 0 else 18,0)
    K_=schlauch([(-84,340),(-80,200),(-62,60),(0,-26),(70,60),(92,200),(98+w,330),(98+w,410)],[66,72,60,50,54,48,40,38]);br=schlauch([(-20,330),(-24,200),(-10,96),(0,60),(20,96),(38,200),(48+w,330),(48+w,440)],[34,36,26,20,24,26,24,24]);lama_kopf(G,116+w,424,-84.,1.,px=-.8,py=-.6,lid=1. if auf<.5 else .5,hals=(K_,br),cu=-.2)
    for P in([(-150,230),(-190+w,330),(-176+w*2,440)],[(140,190),(196+w,290),(186+w*2,400)]): arm(G,P,18,LA,'haengt',offen=26,hs=1.1)
    c.restore()
def s4(T):
    t=two(T);v=7.7;H1,H2=60,136;d=v*min(T,H1)+v*max(0,T-H2);da=v*min(T,H1)+v*max(0,T-H2+14);haengt=H1+5<=T<H2-4;ph=d/184.;pk=d/(4*58*.58);schau=H1+2<=T<H2-20;tt=T-H1-5
    lx,kx=790+d,1020+d
    def f(c,lw):
        y,kl=leine(c,t,lw,(14*math.exp(-tt*.06) if haengt else (12*math.exp(-(T-H2+4)*.12) if T>=H2-4 else 0)),52 if haengt else 0)
        if haengt:
            lama_leine(c,lx,y(lx),lw,tt,auf=0);kl(lx-26);kl(lx+30);w=7*sin(tt*.5+1)*math.exp(-tt*.05);c.save();c.translate(kx,y(kx));c.rotate(w);kroete_sitz(c,0,8+342*.58,.58,t,lid=1.,cu=0.,px=0,py=0,lw=lw,be=[[(-62,-20),(-72,30),(-70,70),(-66,104)],[(66,-20),(78,30),(74,70),(70,104)]],fa=(24,-24),al=[(-110,-118),(-150,-70),(-156,-20),(-150,30)],ar=[(114,-118),(150,-70),(156,-20),(150,30)],hr='haengt');c.restore();kl(kx-34);kl(kx+36)
        else:
            sq=1.;fz=H1<=T<H1+5;la=T-(H2-4);sq=1-.24*math.exp(-la*.5) if la>=0 else 1.
            q=dict(geht=ph,h_px=-.9,h_py=.55,h_lid=.34) if not fz else dict(h_px=-1.,h_py=.4,h_lid=0.,h_br=12.,sq=1.08,dy=-14.);p=dict(geht=pk,px=1.,py=.5,lid=.30) if not fz else dict(px=1.,py=.3,lid=0.,br=12.,dr=1.,sq=1.12,dy=-10.);q['sq']=q.get('sq',1)*sq;p['sq']=p.get('sq',1)*sq
            lama(c,lx,914,.52,fl=1,lw=lw,**q);kroete(c,kx,922,.58,lw=lw,**p)
        for i in range(5):
            x=1210+i*196+da;letzte=i==0
            ameise(c,x,968+3*(i%2),.84,(da/196.*1.9+i*.37),1,fl=int(letzte and schau),lid=0. if (letzte and schau) else .36,px=1. if not(letzte and schau) else (.9 if (T//14)%2 else .2),py=0. if not (letzte and schau) else -.75,geht=int(T<H1 or T>=H2-14),lw=lw,fuehl=sin(t*.5) if schau else 0)
    return kam('hinten',1.18,1270+d*.94,600,f)
# ------------------------------------------------------------------ 5 down there
def s5(T):
    t=two(T);d=7.7*min(T,46);ph=d/184.;pk=d/(4*58*.58);st=T>=46;v=7.7*T
    L=Sp(dict(nx=0.,h_a=0.,h_py=.55,h_lid=.3,h_br=0.),[(50,dict(nx=-84.,h_a=-24.,h_py=1.,h_lid=.05,h_br=6.),6,'soft')]).at(t);K=Sp(dict(ro=0.,py=.5,lid=.3,sq=1.,br=0.),[(54,dict(ro=9.,py=1.,lid=.05,br=5.),6,'soft')]).at(t)
    def f(c,lw):
        lama(c,3440+d,914,.52,fl=1,lw=lw,**(dict(geht=ph,h_px=-.9,h_py=.55,h_lid=.3) if not st else dict(h_px=-.8,**L)));kroete(c,3560+d,922,.58,lw=lw,**(dict(geht=pk,px=1.,py=.5,lid=.3) if not st else dict(px=.9,dr=1.,**K)))
        for i in range(5):
            x=3800+i*150+v;ein=x>4060;yy=950-34*lin(3850,4030,x)+(x-4060)*1.6*ein;xx=min(x,4060+(x-4060)*.25)
            if yy>1140: continue
            c.save();ein and c.clipPath(pfad([(3000,0),(4600,0),(4600,900),(4246,914),(4200,934),(4090,948),(3980,936),(3930,914),(3000,900)]),skia.ClipOp.kIntersect,True);ameise(c,xx,yy,.84,v/196.*1.9+i*.37,1,lid=.36,lw=lw,a=28*lin(4010,4090,x));c.restore()
    return kam('hinten',1.18,3650+min(d,330)*.3,600,f)
# ------------------------------------------------------------------ 6 and they look at us
def s6(T):
    t=two(T);a=B('loch');v=B('loch_v');h=Sp(dict(x=1700.,y=560.,s=1.0,a=10.,px=-.7,py=.8,lid=.3,br=0.,mund=0.),[(10,dict(x=1300.,y=500.),8,'hau'),(34,dict(lid=0.,br=6.),2),(44,dict(x=1130.,y=640.,s=2.1,a=-6.,lid=.12,py=.3),12,'soft'),(62,dict(px=1.,py=.2),3),(74,dict(px=-1.,py=.2),3),(84,dict(px=-.2,py=1.,lid=0.,br=16.,a=-12.,mund=.0),2,'pop'),(90,dict(x=1000.,y=1500.,s=6.4,a=-46.,mund=.9),8,'rein')]).at(T if T>=84 else t)
    k=Sp(dict(y=1420.,s=1.2,px=.3,py=.9,lid=.3,sq=1.,br=0.,dy=0.,mund=0.),[(14,dict(y=1150.),7,'hau'),(46,dict(px=.7,py=.5),3),(98,dict(px=.2,py=1.,lid=0.,br=8.),2),(106,dict(lid=.42,py=.2,br=0.,sq=.95),3),(112,dict(y=1090.,sq=1.1,s=1.3),4,'raus'),(118,dict(y=1900.,s=5.4,mund=.8,lid=0.),9,'rein')]).at(T if T>=112 else t);up=106<=T<118
    vor=T>=46;kv=T>=118
    def lam(c):
        G=Tu(c,4.6);x,y,s=h['x'],h['y'],h['s'];lama_kopf(G,x,y,h['a'],s,hals=(schlauch([(x+44*s,y+14*s),(lerp(x+44*s,1700,.45),lerp(y+70*s,430,.45)),(1830,430-160*(s>1.5))] if T<87 else [(x+44*s,y+14*s),(x+120*s,y-20*s),(1560,-60),(1580,-300)],[80*s,70*s,90] if T<87 else [80*s,84*s,120,120]),pfad([(x-90*s,y),(x+40*s,y+30*s),(x+70*s,y+500*s),(x-90*s,y+500*s)]) if s<1.6 else pfad([(0,0),(1,0),(1,1)])),**{n:h[n] for n in('px','py','lid','br','mund')})
    def kro(c): kroete_sitz(c,790 if not kv else lerp(790,960,lin(118,127,T)),k['y'],k['s'],t,px=k['px'],py=k['py'],lid=k['lid'],br=k['br'],mund=k['mund'],sq=k['sq'],lw=4.6,**(dict(ar=[(120,-112),(186,-118),(206,-66),(150,-20)],hr='haengt') if not(up or kv) else {}),**(dict(al=[(-120,-140),(-200,-170),(-210,-240),(-190,-300)],ar=[(120,-140),(200,-170),(210,-240),(190,-300)],hl='offen',hr='offen') if up or kv else {}))
    def hinter(c): c.translate(-90,-30);kv or kro(c);T<87 and lam(c)
    im=bild(hinter,a[30:1110,90:2010]).copy();q=v[30:1110,90:2010];al=q[...,3:].astype(np.uint16);im=((im*(255-al)+q[...,:3]*al)//255).astype(np.uint8)
    def vorne(c):
        c.translate(-90,-30)
        for i in(0,1): y=600+(T-20-i*26)*11.;x=1690+(y-600)*.16;560<y<1300 and T<60 and ameise(c,x,y,1.15,t/9.+i*.4,1,a=80,lw=4.6)
        87<=T<101 and lam(c);kv and kro(c)
    return bild(vorne,im)
# ------------------------------------------------------------------ 7 a long way
PW=Weg(WEG,1)
def zimmer(c,t,lw):
    G=Tu(c,lw)
    x,y=RAUM[0][:2]                                               # they sleep in matchboxes
    for j,(X,Y) in enumerate(((x-20,y+118),(x-20,y+18))): G.form([(glatt([(X-150,Y-40,0),(X+150,Y-40,0),(X+150,Y+14,0),(X-150,Y+14,0)]),'#C98A62')],[(pfad([(X-170,Y-20),(X+170,Y-20),(X+170,Y-4),(X-170,Y-4)]),'#EDE3C8')]);c.save();c.translate(X-30,Y-46);c.rotate(-90);c.restore();b=4*sin(t*.12+j*2);G.form([(ell(X-96,Y-58,28,26),AM)]);auge(G,X-106,Y-62,12,lid=1.,cl=AM);auge(G,X-84,Y-63,12,lid=1.,cl=AM);G.form([(glatt([(X-66,Y-40,0),(X-50,Y-66-b),(X+30,Y-78-b),(X+120,Y-58),(X+142,Y-40,0)]),('#8FB0B4','#D3A8A0')[j])]);G.strich([(X-20,Y-60-b*.5),(X-14,Y-46)],lw*.6)
    [G.form([(schlauch([(x+u,y-20),(x+u,y+134)],6),'#A7857A')]) for u in(-176,136)]
    x,y=RAUM[1][:2];y+=60                                            # and have baths
    G.form([(glatt([(x-110,y-46,0),(x+110,y-46,0),(x+84,y+60),(x+40,y+84),(x-40,y+84),(x-84,y+60)]),'#F4EEE2')],[(pfad([(x-140,y-16),(x+140,y-16),(x+140,y-4),(x-140,y-4)]),'#C9808A')]);c.save();c.clipPath(pfad([(x-300,y-400),(x+300,y-400),(x+300,y-46),(x-300,y-46)]),skia.ClipOp.kIntersect,True);volk(c,x-6,y+40,1.05,.75+.25*sin(t*.5),px=1.,py=-.2,lid=.1,lw=lw);c.restore();[G.form([(ell(x+u,y-50-h,r),'#FFFFFF')],lw=lw*.7) for u,h,r in((-78,4,20),(-50,14,24),(54,8,22),(84,2,18),(28,2,16))];G.f(pfad([(x-104,y-44),(x+104,y-44),(x+102,y-36),(x-102,y-36)]),'#F4EEE2')
    x,y=RAUM[2][:2];y+=130                                           # somebody has to count it
    for i,(u,h) in enumerate(((60,30),(124,30),(188,30),(92,88),(156,88),(124,146))): wuerfel(c,x+u-20,y-h,58,0,lw)
    h=abs(sin(t*.35));volk(c,x-110,y,1.1,.4+.5*h,px=1.,py=.6,lid=.3,lw=lw);wuerfel(c,x-40,y-28,54,0,lw);G.form([(schlauch([(x-72,y-96-44*h),(x-40,y-64-44*h)],6),'#A7857A')])
def lama_rutsch(c,u,lw,t,s=.44,ri=1):
    L=[PW.at(u-ri*k*s) for k in(620,500,380,260,130,20)];G=Tu(c,lw/s);c.save();c.scale(s,s);Q=[(a/s,b/s) for a,b in L];wi=PW.w(u)+(pi if ri<0 else 0);hx,hy=PW.at(u);n=lambda p,q,r:(lambda d:(-d[1]/hypot(*d)*r,d[0]/hypot(*d)*r))((q[0]-p[0],q[1]-p[1]))
    for sg in(-1,1): o=n(Q[0],Q[1],22*sg);b=PW.at(u-ri*(720*s));e=PW.at(u-ri*(800*s));w=16*sin(t*1.1+sg);lama_bein(G,[(Q[0][0]+o[0],Q[0][1]+o[1]),(b[0]/s+o[0]*1.6+w,b[1]/s+o[1]*1.6),(e[0]/s+o[0]*2.4-w,e[1]/s+o[1]*2.4)],grad(wi)+90,0)
    for sg in(-1,1): o=n(Q[3],Q[4],sg);w=26*sin(t*1.3+sg*2);arm(G,[(Q[3][0]+o[0]*30,Q[3][1]+o[1]*30),(Q[2][0]+o[0]*96,Q[2][1]+o[1]*96+w),(Q[1][0]+o[0]*120-w,Q[1][1]+o[1]*120)],18,LA,'offen',offen=0,hs=1.1)
    kl=cos(wi)>0;K_=schlauch(Q,[52,66,58,46,40,38]);o=[n(Q[max(0,i-1)],Q[min(5,i+1)],(24 if kl else -24)) for i in range(6)];br=schlauch([(q[0]+p[0],q[1]+p[1]) for q,p in zip(Q,o)],[24,30,26,22,20,20]);G.form([(K_,LA)],[(br,LAB)])
    c.save();c.translate(hx/s,hy/s)
    if kl: c.scale(-1,1);a=grad(atan2(sin(wi),-cos(wi)))-180
    else: a=grad(wi)-180
    r_=math.radians(a);c.translate(-(30*cos(r_)-20*sin(r_)),-(30*sin(r_)+20*cos(r_)));lama_kopf(G,0,0,a,1.,px=-.7,py=.5*sin(t*.7),mund=.7+.3*sin(t*.9),br=14.,cu=0);c.restore();c.restore()
def kroete_rutsch(c,u,lw,t,s=.46,mund=.8):
    x,y=PW.at(u);w=PW.w(u);k=grad(w)-90;kroete_sitz(c,x+4*sin(t*2.),y+30,s,t,mund=mund,px=0.,py=1.,br=12.,ro=max(-34,min(34,k*.5)),lw=lw,al=[(-118,-140),(-190,-190),(-180,-260),(-200+18*sin(t),-330)],ar=[(118,-140),(190,-190),(180,-260),(200+18*sin(t+1),-330)],hl='offen',hr='offen')
def s7(T):
    t=two(T);u=bahn_(T,(0,330.),(14,560.,'rein'),(150,PW.L+300,'lin'));x,y=PW.at(u+90)
    def f(c,lw): zimmer(c,t,lw);kroete_rutsch(c,u-560,lw,T) if u>640 else None;lama_rutsch(c,u,lw,T)
    return kam('bau',.94,lerp(1050,x,.4),y+60,f)
# ------------------------------------------------------------------ 8 so that's where
BAL=((230,500,120,96),(600,420,130,104),(330,820,126,98),(740,760,120,92),(1140,560,120,96),(1190,880,104,82))
def rang(c,lw,t,jubel=0.,px=1.,py=.2,reihe=1,mund=0.,mued=0,ab=0,x1=1330):
    """everybody who's come to watch"""
    R=random.Random(5)
    for i,(x,y,w,h) in enumerate(BAL):
        for j in(-1,1): a=R.random();J=jubel*(.5+.5*sin(t*.55+a*9)) if jubel else 0;schlaeft=mued and a<.75;volk(c,x+j*w*.42,y+h*.60-(6*abs(sin(t*.5+a*7)) if jubel else 0)+(4 if schlaeft else 0),.86,.25*(jubel>0)+.75*J,px=px,py=py,mund=mund*(.5+.5*sin(t*.7+a*8)) if mund else 0,lid=1. if schlaeft else .18+.2*a,lw=lw,cl=int(a*30),sg=1)
    if reihe:
        for i in range(12): a=R.random();x=60+i*112+R.uniform(-16,16);J=jubel*(.5+.5*sin(t*.6+a*9)) if jubel else 0;schlaeft=mued and a<.6;x<x1 and volk(c,x,1176+8*(i%2)-(8*abs(sin(t*.5+a*7)) if jubel else 0),.98+.1*a,.25*(jubel>0)+.75*J,px=px if abs(x-760)>200 else 0,py=py,mund=mund*(.5+.5*sin(t*.7+a*8)) if mund else 0,lid=1. if schlaeft else .15+.2*a,lw=lw,cl=int(a*30))
QX,QY=2190.,612.
def s8a(T):
    t=two(T);R=random.Random(8);P=Weg([(1840,-160),(1830,780),(1740,900),(1560,1090),(1330,1250),(1180,1290)]);u=bahn_(T,(0,0.),(9,940.,'lin'),(34,PW_(P),'soft'));x,y=P.at(u);x2,y2=P.at(max(0,u-240));dreh=bahn_(T,(0,0.),(34,-700.,'lin'),(40,-720.,'raus'))
    def f(c,lw):
        rang(c,lw,t,px=1.,py=.1 if T<30 else .5);koenigin(c,QX,QY,.62,lid=.62 if T<20 else .5,px=-1,py=.6,lw=lw,t=t)
        if T>=9:
            for i in range(34): v=T-9-R.random()*18;a=R.uniform(-2.6,-1.);g=R.uniform(8,22);X=1830-R.random()*430*min(1,(T-9)/20.)+g*cos(a)*v;Y=830+R.random()*380*min(1,(T-9)/22.)+g*sin(a)*v+1.1*v*v;0<v<40 and Y<1330 and wuerfel(c,X,Y,R.uniform(34,54),v*17+i*20,lw)
        fertig=T>=36
        if not fertig:
            c.save();c.translate(x2,y2-60);c.rotate(dreh*1.1+60);kroete_sitz(c,0,80,.52,t,mund=.7,px=0,py=-1,lw=lw,al=[(-118,-140),(-190,-190),(-180,-260),(-200,-330)],ar=[(118,-140),(190,-190),(180,-260),(200,-330)],hl='offen');c.restore()
            c.save();c.translate(x,y-110);c.rotate(dreh);lama(c,0,240,.50,lw=lw,h_mund=.8,h_br=12.,h_px=0.,h_py=-1.,al=[(-60,-236),(-150,-290),(-190,-360),(-230,-420)],ar=[(84,-262),(170,-310),(210,-380),(250,-440)],hl='offen',hr='offen');c.restore()
        else: paar(c,lw,t,T-36)
    return kam('saal',.755,1500,760,f,ruck(T,9,20,.22))
def PW_(P): return P.L
def paar(c,lw,t,v,q={},p={}):
    """sat down where they stopped"""
    sq=1-.18*math.exp(-v*.4);c.save();c.translate(1180,1236);c.scale(-1,1);lama_sitz(c,0,0,.50,t,{'px':-.4,'py':.2,'lid':.3,**{n[2:]:w for n,w in q.items() if n[:2]=='h_'}},lw=lw,sq=sq,**{n:w for n,w in q.items() if n[:2]!='h_'});c.restore();kroete_sitz(c,960,1262,.54,t,lw=lw,**{'px':.8,'py':-.2,'lid':.25,'dr':.7,'sq':sq,'ar':[(120,-112),(186,-118),(206,-66),(150,-20)],'hr':'haengt',**p})
def s8b(T):
    t=two(T);L=Sp({'h_px':-.3,'h_py':.35,'h_lid':.3,'h_kx':-.0,'h_mund':0.,'h_cu':0.,'h_a':0.,'h_br':0.,'al':[(-60,-236),(-128,-196),(-152,-120),(-118,-58)],'hl':'haengt'},[(10,dict(h_lid=1.),2),(13,dict(h_lid=.05,h_kx=.55,h_py=.5,h_br=8.),2,'pop'),(24,dict(al=[(-60,-236),(-170,-240),(-270,-330),(-196,-540)],hl='faust',h_kx=.4),5,'hau'),(32,dict(al=[(-60,-236),(-180,-240),(-280,-330),(-300,-470)],h_kx=0.,h_px=-.9,h_py=-.3,h_mund=.35,h_cu=1.,h_lid=.2),4,'pop'),(54,dict(h_mund=0.,h_cu=-1.,h_px=-1.,h_py=-1.,h_lid=0.,h_br=12.,h_a=8.),2,'pop')]).at(t);K=Sp(dict(px=.8,py=-.2,lid=.25,mund=0.,cu=0.,br=0.,dr=.7),[(16,dict(px=1.,py=-.7,lid=.05),2),(36,dict(mund=.35,cu=.8,lid=.2),3),(56,dict(mund=0.,cu=-1.,px=1.,py=-1.,lid=0.,br=10.),2,'pop')]).at(t)
    w_=(1180+190*.5,1236-560*.5-34) if T<27 else (1180-L['al'][-1][0]*.5+14,1236+L['al'][-1][1]*.5-22)
    def f(c,lw):
        rang(c,lw,t,px=.4,py=.6);T>=27 and wuerfel(c,*w_,46,-8,lw);paar(c,lw,t,30,L,K);T<27 and wuerfel(c,*w_,46,-8,lw)
    return kam('saal',1.75,1130,1070,f)
def s8c(T):
    t=two(T);q=Sp(dict(lid=.62,px=-.9,py=.7,br=0.,mund=0.,ny=0.,al=[(-40,-186),(-96,-140),(-140,-180),(-116,-240)],hl='haengt',tx=-150.,ty=-250.,hal=None),[(16,dict(lid=.44),3),(22,dict(ny=-8.,lid=.16,br=8.),4),(30,dict(al=[(-40,-186),(-96,-130),(-150,-120),(-190,-90)],tx=-230.,ty=-96.),5),(42,dict(al=[(-40,-186),(-120,-180),(-160,-250),(-96,-330)],hl='zeig',lid=.05),5,'pop'),(58,dict(al=[(-40,-186),(-110,-200),(-190,-190),(-270,-160)],lid=.3,py=.9),4,'hau'),(72,dict(mund=.9,lid=.1,br=10.,ny=-16.),3,'pop')]).at(t);weg=T>=40
    def f(c,lw): koenigin(c,QX,QY,.62,px=q['px'],py=q['py'],lid=q['lid'],mund=q['mund'],br=q['br'],ny=q['ny'],al=q['al'],hl=q['hl'],tasse=None if weg else (q['tx'],q['ty']),lw=lw,t=t);weg and becher_k(c,QX-250*.62,QY-8,.62,lw)
    return kam('saal',2.35+.002*T,2150,452,f)
def becher_k(c,X,Y,s,lw):
    c.save();c.translate(X,Y);c.scale(s,s);G=Tu(c,lw/s);G.form([(schlauch([(30,-20),(56,-12),(32,14)],5),'#F4EEE2')]);G.form([(glatt([(-40,-34,0),(40,-34,0),(28,26),(0,34),(-28,26)]),'#F4EEE2')],[(pfad([(-60,-16),(60,-16),(60,-6),(-60,-6)]),'#C9808A')]);c.restore()
# ------------------------------------------------------------------ 9 the big one
MX,FY=1090.,1306.
def block(c,lw,x=700.): wuerfel(c,x,1236,132,0,lw)
def nah_lama(c,T,lid,zit,wasser,px=-.75):
    c.save();c.translate(1920,0);c.scale(-1,1);c.translate(1190,1130+zit*3*sin(T*2.9));c.scale(7.2,7.2);G=Tu(c,5.4/7.2);K_=pfad([(30,10),(90,-20),(120,200),(-10,200)]);lama_kopf(G,0,0,0,1.,px=px,py=.02,lid=lid,br=4.+6*zit,an=-1.*zit,hals=(K_,pfad([(0,0),(20,20),(30,200),(-60,200)])),cu=-.8)
    if lid<.9:
        for x,y,r in((-52,-74,29),(4,-80,34)):
            G.clip(ell(x,y,r),lambda:adern(G,x,y,r,.9*zit,int(x)+80,.42))
            if wasser>.02: G.form([(glatt([(x-r*.8,y+r*.62,0),(x,y+r*(.62-.3*wasser)),(x+r*.8,y+r*.62,0),(x+r*.5,y+r*.92),(x,y+r*1.02),(x-r*.5,y+r*.92)]),'#BFE0EA')],lw=G.lw*.7)
    c.restore()
def s9(T):
    t=two(T);AN=8
    if 60<=T<76: return kam('glut',1.,960,540,lambda c,lw:nah_meister(c,0.,(0,0),.2,t=T),lz=1)
    if 76<=T<100: z=lin(78,90,T);return kam('glut2',1.,960,540,lambda c,lw:nah_lama(c,T,(.05 if T<92 else 1. if T<97 else .05),z,z if T<92 else 0),lz=1)
    my=bahn_(T,(0,FY-1300),(AN,FY,'rein'));msq=1-.16*math.exp(-(T-AN)*.45) if T>=AN else 1.
    hop=-70*sin(pi*lin(AN,AN+11,T));L=Sp(dict(x=470.,h_px=-.8,h_py=-.5,h_lid=0.,h_br=10.,h_a=0.,nx=0.,h_cu=-1.,sq=1.,h_mund=0.),[(24,dict(h_lid=.35,h_br=0.,h_cu=.3),3),(28,dict(h_a=16.,nx=26.),4,'hau'),(35,dict(h_a=-16.,nx=-26.),4,'hau'),(42,dict(h_a=0.,nx=-10.,x=760.,h_py=-.1,h_br=-6.,h_an=1.),8,'soft'),(100,dict(h_br=10.,h_an=0.,h_cu=-1.,h_lid=.5,sq=.93,nx=20.,h_py=.7),4),(114,dict(x=500.,sq=1.,h_px=.9,h_py=.9,h_lid=.2,h_br=0.),6)]).at(t)
    K=Sp(dict(x=250.,px=1.,py=-.6,lid=0.,br=8.,mund=0.,cu=-.8,dy=0.),[(24,dict(lid=.3,br=0.,cu=0.),3),(106,dict(px=.9,py=-.5,lid=0.),2),(116,dict(x=480.),4),(121,dict(x=700.,dy=-215.,br=12.,px=0.,py=1.),6,'raus'),(127,dict(dy=-148.,sq=.84,br=0.,lid=.3,px=1.,py=0.),4,'hau')]).at(T if T>112 else t)
    M=Sp(dict(px=-1.,py=.1,lid=.22,mund=0.,br=0.),[(100,dict(mund=.7,lid=.4),3),(118,dict(mund=0.,lid=.22),3)]).at(t);sch=T>=112
    def f(c,lw):
        rang(c,lw,t,px=.6,py=.5,jubel=1. if 100<=T<116 else 0,mund=1. if 100<=T<116 else 0);T>=60 and block(c,lw);q=dict(L);x=q.pop('x');k=dict(K);kx=k.pop('x');k['dy']/=.56
        if 114<=T: q.update(ar=[(84,-262),(20,-200),(-70,-190),(-170,-190+40*lin(122,128,T))],hr='flach')
        lama(c,x,1296+hop,.50,fl=1,lw=lw,geht=None if not 42<=T<54 else (T-42)/12.,**{**q,**({'nx':0.} if 42<=T<54 else {})});kroete(c,kx,1310+hop*.8,.56,lw=lw,dr=1.,**k)
        meister(c,MX,my,.74*(2-msq)**.5,t=t,lw=lw,**M)
        if AN<=T<AN+16:
            v=T-AN;G=Tu(c,lw)
            for sg in(-1,1): [G.form([(ell(MX+sg*(110+v*16+k*46),FY-16-k*10-v*2,34+v*1.5-k*8,24+v-k*6),'#E9D8BC')],lw=lw*.8) for k in range(3) if v<14-k*2]
    return kam('saal',1.26,790,1010,f,ruck(T,AN,26,.2))
# ------------------------------------------------------------------ 10 who blinks
def fliege(c,x,y,s,a,t,lw):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=Tu(c,lw/s);[G.strich([(u,0),(u+(8 if u>0 else -8)+4*sin(t*1.7+u),14)],lw/s*.8,spitz=(1,.6)) for u in(-12,-4,5,13)];[G.form([(glatt([(2,-8,0),(-18,-30+k*6),(-44,-24+k*8),(-30,-6)]),'#E4EEF0')],lw=lw/s*.7) for k in(0,1)];G.form([(glatt([(-24,-4),(-10,-16),(12,-15),(26,-6),(12,4),(-12,5)]),'#4A5358')]);G.form([(ell(25,-8,10),'#4A5358')]);auge(G,24,-13,7,1,0,lw=lw/s*.6);auge(G,33,-12,6,1,0,lw=lw/s*.6);[G.strich([(24,0),(36,6+4*sin(t*2+k*3)),(42,2-3*sin(t*2+k*3))],lw/s*.7,spitz=(1,.6)) for k in(0,1)];c.restore()
def netz(c,A_,lw):
    G=Tu(c,lw)
    for (x0,y0),Z in A_:
        for x,y in Z: G.strich([(x0,y0),((x0+x)/2,(y0+y)/2+14),(x,y)],lw*.5,'#F7F2EA',(1,1))
        for k in(.3,.5,.7,.9): G.strich([p for a,b in zip(Z,Z[1:]) for p in((x0+(a[0]-x0)*k,y0+(a[1]-y0)*k+10*k),(x0+((a[0]+b[0])/2-x0)*k*.9,y0+((a[1]+b[1])/2-y0)*k*.9+12*k))]+[(x0+(Z[-1][0]-x0)*k,y0+(Z[-1][1]-y0)*k+10*k)],lw*.42,'#F7F2EA',(1,1))
def ring(T,t,z,cx,cy,zeit=0,rot=0.,zit=0.,sh=(0,0)):
    def f(c,lw):
        rang(c,lw,t,px=.0,py=.4,mued=int(zeit==2));block(c,lw);M=dict(px=-1.,py=.1,lid=.06,rot=rot,zit=zit)
        q=(dict(h_px=-.8,h_py=.1,h_lid=.2),dict(h_px=-.8,h_py=.1,h_lid=1.,h_mund=.8 if t%60<44 else 0.,h_a=10.),dict(h_px=0.,h_py=.3,h_lid=1.,h_a=-14.,nx=-20.,ro=-4.+1.5*sin(t*.12)))[zeit];lama(c,440,1296,.50,fl=1,lw=lw,**q)
        if zeit==2: G=Tu(c,lw);b=5*sin(t*.12);G.form([(glatt([(478,968,0),(500,978),(538,964,0),(546,1040),(536+b*.4,1110),(541+b*.6,1170),(516+b,1262,0),(502+b*.8,1190),(490+b*.5,1120),(484,1040)]),'#E3DED6')]);[G.strich([(494+i*14,996),(496+i*12+b*.4,1080),(505+i*6+b*.7,1170)],lw*.6) for i in range(3)]
        kroete(c,700,1310,.56,lw=lw,dr=1.,dy=-148./.56,px=1.,py=0.,lid=.30);meister(c,MX,FY,.74,t=t,lw=lw,**M)
        if zeit==2: netz(c,[((606,960),[(560,820),(640,780),(740,800),(800,860)]),((790,1040),[(960,960),(950,1060),(930,1150)])],lw)
    return kam('saal',z,cx,cy,f,sh)
SK=[30,24,22,22,30,44,46,14,14,36];SA=np.concatenate([[0],np.cumsum(SK)])
def s10(T):
    i=int(np.searchsorted(SA,T,'right')-1);v=T-SA[i];t=two(T);K=lambda **q:kam('glut2',1.,960,540,lambda c,lw:nah_kroete(c,.34,.74,-.02,3*sin(T*.13),t=t,**{}) or q['f'](c) if q else nah_kroete(c,.34,.74,-.02,3*sin(T*.13),t=t),lz=1)
    if i==0: return ring(T,t,1.46+.004*v,860,1040)
    if i in(1,7): return K()
    if i==2: return kam('glut',1.,960,540,lambda c,lw:nah_meister(c,.12,(0,0),.10,t=T),lz=1)
    if i==3: return ring(T,t,1.46,860,1040,1,.2,.3)
    if i==4: return ring(T,t,1.46,860,1040,2,.45,.8)
    if i==5:                                                      # it's got nothing to do with him
        def fl(c):
            W=Weg([(1010,40),(1130,250),(1240,420),(1400,470),(1540,420),(1640,430)]);u=bahn_(v,(0,0.),(8,250.,'lin'),(14,250.),(26,620.,'lin'),(36,620.),(43,W.L,'lin'));x,y=W.at(u);fliege(c,x,y,2.5,grad(W.w(u))*.4,t if (v<14 or 14<=v<26 or v>36) else t*2,5.);netz(c,[((60,560),[(-40,300),(120,200),(330,120),(420,40)])],5.)
        return K(f=fl)
    if i==6: k=lerp(.45,1.,lin(0,40,v));return kam('glut',1.,960,540,lambda c,lw:nah_meister(c,k,(7*k*sin(T*2.7),6*k*cos(T*3.1)),lerp(.10,.0,k),t=T,traene=lin(8,44,v)*1.3),lz=1)
    if i==8: return kam('glut',1.,960,540,lambda c,lw:nah_meister(c,1.,(16*sin(T*2.9),12*cos(T*3.3)),0,zu=0 if v<4 else 1,t=T,traene=1.5 if v<4 else 0),lz=1)
    fl_=lin(4,20,v);x=MX+720*fl_*1.1;y=FY-420*sin(pi*fl_*.9)*1.0
    def f(c,lw):
        rang(c,lw,t,px=.4,py=.2,jubel=1.,mund=1.);block(c,lw);lama(c,440,1296-30*abs(sin(v*.5)),.50,fl=1,lw=lw,h_px=-.8,h_py=.1,h_lid=0.,h_br=10.,h_mund=.7,h_cu=1.,al=[(-60,-236),(-150,-290),(-190,-380),(-170+10*sin(v),-470)],ar=[(84,-262),(170,-310),(210,-400),(190+10*sin(v),-490)],hl='offen',hr='offen');kroete(c,700,1310,.56,lw=lw,dr=1.,dy=-148./.56,px=1.,py=0.,lid=.30)
        c.save();c.translate(x,y-240);c.rotate(-0+grad(fl_*5.4));meister(c,0,240,.74,t=T,lw=lw,rot=1.-fl_*.6,zu='froh' if 0 else '',lid=1.,mund=.9,zit=0,al=[(-110,-330),(-200,-380),(-240,-440),(-250,-520)],ar=[(108,-330),(200,-380),(240,-440),(250,-520)],hl='offen',hr='offen',band=1.);c.restore()
        G=Tu(c,lw)
        if v<18: [G.strich([(x-120-i*30,y-120-i*50),(x-300-i*30,y-60-i*50)],lw*1.1,'#FFFFFF',(.1,.1)) for i in range(5)]
        for i in range(6): a=i*1.1;w=v;G.form([(glatt([(X_,Y_-14,0),(X_+8,Y_+2),(X_,Y_+10),(X_-8,Y_+2)]),'#BFE0EA')],lw=lw*.7) if (X_:=MX-60+cos(a)*w*16,Y_:=FY-340-sin(a)*w*13+w*w*.9) and Y_<FY else None
    return kam('saal',1.2,960,1010,f,ruck(v,4,16,.2))
# ------------------------------------------------------------------ 11 he's won. somebody should tell him
def s11a(T):
    t=two(T);R=random.Random(4);h=abs(sin(T*.42));Y=1130-46*h
    def f(c,lw):
        rang(c,lw,t,jubel=1.,mund=1.,px=.2,py=-.2);lama(c,380,1300-40*abs(sin(T*.5)),.50,fl=1,lw=lw,h_px=-.9,h_py=-.2,h_mund=.7,h_cu=1.,h_lid=.1,al=[(-60,-236),(-150,-290),(-190,-380),(-170,-470+20*sin(t))],ar=[(84,-262),(170,-310),(210,-400),(190,-490-20*sin(t))],hl='offen',hr='offen')
        kroete(c,800,Y+60,.60,lw=lw,dr=1.,px=1.,py=0.,lid=.30,ro=5*sin(T*.42),al=[(-120,-112),(-170,-90),(-190,-40),(-170,10)],ar=[(120,-112),(170,-90),(190,-40),(170,10)],hr='haengt')
        for i in range(7): volk(c,590+i*70,1316+10*(i%2),1.15,.55+.45*(1-h) if 0 else .92,px=0.,py=-1.,mund=.6,lid=.05,lw=lw,cl=i)
        for i in range(17): x=R.uniform(200,1500);v=(T*R.uniform(8,12)+R.uniform(0,900))%900;wuerfel(c,x,560+v,R.uniform(28,40),v*1.3+i*40,lw*.8)
    return kam('saal',1.34,790,1010,f,(0,3*sin(T*.84)))
def s11b(T):
    t=two(T);PO=44;w=T>=PO;bl=0 if T>=PO else .25+.75*(.5-.5*cos(T*.24)) if T>8 else .1;wi=sin(t*.75)*70 if 14<=T<38 else 0
    K=Sp(dict(px=1.,py=0.,lid=.30,br=0.,mund=0.,cu=0.,sq=1.),[(PO,dict(lid=1.,sq=.93),1),(PO+3,dict(lid=0.,br=16.,px=0.,py=0.,sq=1.1,cu=-1.),2,'pop'),(PO+9,dict(px=1.,py=-.3),2),(PO+15,dict(px=-1.,py=-.1),2),(PO+21,dict(px=1.,py=-.5,lid=.3,br=0.,cu=0.,sq=1.),3)]).at(T if PO<=T<PO+4 else t)
    L=Sp(dict(h_px=-1.,h_py=.7,h_lid=.1,h_br=6.,h_cu=0.,h_a=-6.,h_mund=0.),[(40,dict(h_lid=.4,h_br=0.,h_a=0.),3),(PO,dict(h_lid=0.,h_br=12.,h_a=6.,h_cu=-1.),2,'pop'),(PO+14,dict(h_lid=.46,h_br=0.,h_cu=.4,h_a=0.),4)]).at(t)
    def f(c,lw):
        rang(c,lw,t,jubel=.4,px=.6,py=.3);kroete(c,800,1300,.62,lw=lw,dr=1.,**K);a=[(-60,-236),(-190,-250),(-330,-310+wi*.4),(-440,-330+wi)] if 10<=T<40 else [(-60,-236),(-128,-196),(-152,-120),(-118,-58)];lama(c,560,1330,.56,fl=1,lw=lw,al=a,hl='offen' if 10<=T<40 else 'haengt',hv=0,al_vorn=1,**L)
        X,Y=800+.62*(26+48),1300-.62*(108+200);G=Tu(c,lw)
        if bl>.02: r=30*bl;G.form([(glatt([(X-2,Y,0),(X+r*.9,Y-r*.9),(X+r*1.9,Y-r*.1),(X+r*1.4,Y+r*1.1),(X+r*.4,Y+r*.8)]),'#D8EEF2')],lw=lw*.85);G.strich([(X+r*.7,Y-r*.3),(X+r*1.,Y-r*.6),(X+r*1.3,Y-r*.5)],lw*.6)
        if PO<=T<PO+5: [G.strich([pol((X+24,Y),g,16+5*(T-PO)),pol((X+24,Y),g,30+9*(T-PO))],lw) for g in(-2.4,-1.4,-.5,.4,1.3,2.4)]
    return kam('saal',1.74+.001*T,780,1076,f)
# ------------------------------------------------------------------ 12 and out
def s12a(T):
    t=two(T);q=Sp(dict(lid=.4,px=-.9,py=.8,br=0.,mund=0.,ny=0.,al=[(-40,-186),(-96,-140),(-110,-70),(-70,-30)],hl='haengt',h=0.),[(6,dict(mund=1.1,lid=1.,ny=-10.),4),(18,dict(mund=0.,lid=.55,ny=0.),4),(24,dict(al=[(-40,-186),(-110,-190),(-170,-200),(-206,-214)],hl='faust'),4),(32,dict(al=[(-40,-186),(-110,-160),(-170,-120),(-216,-84)],h=1.),3,'hau')]).at(t)
    def f(c,lw):
        G=Tu(c,lw);X,Y=QX-140,QY+6;a=lerp(-1.75,-2.5,q['h']);e=(X+130*cos(a),Y+130*sin(a));G.form([(schlauch([(X,Y),e],6),'#8C9296')]);G.form([(ell(*e,15),'#C4524A')]);G.form([(glatt([(X-34,Y+10,0),(X-22,Y-16),(X+22,Y-16),(X+34,Y+10,0)]),'#6A7075')])
        koenigin(c,QX,QY,.62,px=q['px'],py=q['py'],lid=q['lid'],mund=q['mund'],ny=q['ny'],al=q['al'],hl=q['hl'],tasse=None,lw=lw,t=t)
    return kam('saal',2.3,2130,460,f)
def s12b(T):
    u=PW.L-lin(0,30,T)*(PW.L+200);R=random.Random(3);x,y=PW.at(u-100)
    def f(c,lw):
        zimmer(c,T,lw)
        for i in range(120): k=u+40+i*13+R.uniform(-20,20);X,Y=PW.at(k);n=PW.w(k)+pi/2;o=R.uniform(-92,92);k<PW.L and abs(Y-y)<800 and wuerfel(c,X+cos(n)*o,Y+sin(n)*o,R.uniform(40,62),R.uniform(0,90)+T*9,lw)
        if u>-150: kroete_rutsch(c,max(u+140,0),lw,T,mund=.9);lama_rutsch(c,max(u-200,0),lw,T,ri=-1) if u>240 else None
        G=Tu(c,lw);[G.strich([(400+i*190,y-500+((i*337+T*260)%1100)),(400+i*190,y-260+((i*337+T*260)%1100))],lw*1.1,'#FFFFFF',(.1,.1)) for i in range(8)]
    return kam('bau',.94,lerp(1050,x,.3),y,f,(5*sin(T*2.7),0))
def s12c(T):
    R=random.Random(6);v=T-3;x=4090-v*66;y=900-v*92+v*v*2.4
    def f(c,lw):
        for i in range(70):
            w=T-2-R.random()*16;a=R.uniform(-2.3,-.9);g=R.uniform(20,46)
            if w<=0: continue
            X,Y=4090+g*cos(a)*w,900+g*sin(a)*w+1.5*w*w;Y<1000 and wuerfel(c,X,Y,R.uniform(34,56),w*19+i*30,lw)
        if v>=0:
            c.save();c.translate(x-150,y-60);c.rotate(-v*17);kroete_sitz(c,0,80,.54,T,mund=.8,px=-1,py=0,br=12.,lw=lw,al=[(-118,-140),(-190,-190),(-180,-260),(-200,-330)],ar=[(118,-140),(190,-190),(180,-260),(200,-330)],hl='offen');c.restore();c.save();c.translate(x+60,y-130);c.rotate(-v*13-20);lama(c,0,240,.50,lw=lw,h_mund=.8,h_br=12.,h_px=-1.,h_py=0.,al=[(-60,-236),(-150,-290),(-190,-360),(-230,-420)],ar=[(84,-262),(170,-310),(210,-380),(250,-440)],hl='offen',hr='offen');c.restore()
    return kam('hinten',1.05,3760,540,f,ruck(T,3,16,.12))
# ------------------------------------------------------------------ 13 one sugar
def s13(T):
    t=two(T);AU,DR,PL,UM,HI,AN,NA=14,62,70,88,140,122,172
    voll=dict(ar=[(84,-262),(176,-300),(250,-330),(306,-300)],hr='faust',har=.6)
    L=Sp({**LB,'h_lid':0.,'h_br':10.,'h_cu':-1.,'h_px':0.,'h_py':0.,'sq':.80,'h_muetz':1},[(AU+2,dict(sq=1.),6,'hau'),(AU+16,dict(h_lid=1.),2),(AU+20,dict(h_lid=.44,h_br=0.,h_cu=0.),2),(AU+28,dict(voll,h_px=.95,h_py=.3,h_lid=.3),7,'soft'),(DR,dict(hr='offen'),2),(PL+4,dict(h_lid=.0,h_py=.6),2),(PL+10,dict(h_lid=.3),3),(PL+13,dict(ar=[(84,-262),(176,-250),(240,-220),(284,-176)],hr='faust',har=.2),4),(UM,dict(ar=[(84,-262),(176,-300),(246,-350),(300,-330)],h_py=.0),5,'hau'),(UM+9,dict(h_py=.8,h_lid=.42),3),(AN,dict(h_px=-.95,h_py=.75,h_lid=.44,ar=LB['ar'],hr='haengt',har=pi*.6),6),(NA,dict(LNASE,h_lid=0.,h_br=8.,h_a=-4.,ny=-14.,h_px=-.7,h_py=.8,h_cu=.7),5,'pop'),(NA+24,dict(h_lid=.46,h_br=0.,h_cu=0.,ny=0.,h_a=0.),3)]).at(T if AU<=T<AU+8 else t)
    K=Sp({**KB,'lid':0.,'br':12.,'cu':-1.,'px':0.,'py':0.,'sq':.72},[(AU+4,dict(sq=1.),6,'hau'),(AU+18,dict(lid=1.),2),(AU+22,dict(lid=.44,br=0.,cu=0.,px=1.,py=-.2),2),(PL+4,dict(lid=.05),2),(PL+12,dict(lid=.42),3),(AN+4,dict(px=1.,py=-.35,lid=.46),3),(NA,dict(KNASE,lid=0.,br=10.,sq=1.05,px=1.,py=-.3,cu=.9),5,'pop'),(NA+28,dict(lid=.46,br=0.,cu=0.,sq=1.),3)]).at(T if AU<=T<AU+8 else t)
    f0=T-AU;ho=-1100*(1-lin(AU-7,AU,T)) if T<AU else -26*abs(sin(f0*.5))*math.exp(-f0*.2);kip=bahn_(T,(UM,0.),(UM+5,180.,'raus'));mh=PL+16<=T<AN+5
    V=Sp(dict(px=.6,py=.5,lid=.4,a=0.,schn=0.),[(AU,dict(px=-1.,py=-.4,lid=0.,a=-6.),1),(AU+10,dict(lid=.4,a=0.,py=.2),4),(UM+8,dict(px=-1.,py=.2,lid=.05),2),(HI,dict(schn=1.,a=-10.,lid=.0),1),(HI+5,dict(schn=0.,a=0.,lid=.3,px=1.,py=-.6),3)]).at(t);R=random.Random(9);HX,HY=L['ar'][-1][:2]
    def f(c,lw):
        sofa(c,1250,1120+(10 if 0<=f0<4 else 0),1.,lw);vogel(c,1560,722-(34*sin(pi*lin(AU,AU+8,T))),1.05,1.,px=V['px'],py=V['py'],lid=V['lid'],a=V['a'],schn=V['schn'],fluegel=1. if T>=NA+8 else 0.,lw=lw);G=Tu(c,lw)
        if T>=AU: [G.f(ell(x,y,r,r*.8),'#D58A78') for x,y,r in((1575,690,4.5),(1586,701,3.4),(1571,706,2.6))] if not HI<=T<HI+5 else None
        if T>=AN+5: c.save();c.translate(1662,782);c.scale(1,-1);becher(c,0,0,.8,lw);c.restore()
        elif not mh: (DR<=T<PL) or becher(c,1662,828,.8,lw)
        else:
            X,Y=LL(HX+26,HY-10);c.save();c.translate(X,Y);c.rotate(kip);becher(c,0,26,.8,lw);c.restore()
        if T>=AU-7: S.kroete(c,{**K,'dy':ho*.9},lw,t);S.lama(c,{**L,'dy':ho},lw,t)
        if AU+31<=T<DR: wuerfel(c,*LL(HX+16,HY+24),40,6,lw)
        elif DR<=T<PL: v=T-DR;wuerfel(c,1656,lerp(LL(0,HY+24)[1],806,(v/8.)**2),40,6+v*9,lw);becher(c,1662,828,.8,lw)
        elif T>=UM+7: v=T-UM-7;y=min(1138,770+v*v*3.4);z=v-10.4;y=1138-26*sin(pi*lin(0,7,z)) if z>0 else y;wuerfel(c,1690 if z<0 else 1690+min(z,9)*5,y,40,20+v*16 if z<0 else 20+166+min(z,9)*8.2,lw)
        for i in range(20):
            v=T-AU+6-i*1.7;X=R.uniform(820,1720);Y=200+v*v*2.6;g=R.uniform(1090,1180);r=R.uniform(26,44)
            if v>0: wuerfel(c,X,min(g,Y),r,(i*37+v*14 if Y<g else i*37%90-45),lw)
        if AU<=T<AU+7: G=Tu(c,lw);[G.form([(ell(1250+sg*(330+f0*22+k*40),1130-k*12,36+f0*2-k*7,24+f0-k*5),'#E9D8BC')],lw=lw*.8) for sg in(-1,1) for k in(0,1)]
        if HI<=T<HI+26:
            v=T-HI;G=Tu(c,lw);X,Y=1609,652;[G.form([(ell(X+v*(1.6+k*.5)+k*9,Y-v*(1.5+k*.7)-k*7,(5+k*2.2)*min(1,v/5.+.4)*(1-v/30.)+.2),'#FFFFFF')],lw=lw*.7) for k in range(4)]
    if T>=NA+50: return np.zeros((1080,1920,3),np.uint8)
    if HI-10<=T<HI+22: return kam('halt',3.3,1590,690,f)
    return kam('halt',1.36+.0003*T,1290,700,f,ruck(T,AU,16,.3))
def s14(T):
    """into the mug, from above"""
    def f(c):
        G=Tu(c,5.);G.f(pfad([(0,0),(1920,0),(1920,1080),(0,1080)]),'#B9A9A7');G.strich([(-20,250),(260,180),(420,-20)],4.);G.strich([(1980,760),(1640,880),(1500,1110)],4.);G.strich([(240,1100),(300,960),(420,860)],3.4);G.strich([(1560,120),(1660,210),(1800,240)],3.4);X,Y=930,540
        G.form([(schlauch([(X+330,Y-120),(X+560,Y-130),(X+600,Y+40),(X+320,Y+110)],34),'#D9675B')]);G.form([(ell(X,Y,402),'#D9675B')]);G.form([(ell(X,Y,366),'#F4EEE2')]);G.f(ell(X+10,Y+14,300),'#E9DFCF');G.form([(ell(X+10,Y+14,232),'#F1E8D8')],lw=3.6);G.strich([pol((X+10,Y+14),a,268) for a in np.linspace(.4,2.5,16)],9,'#D58A78',(.1,.1),False);G.strich([pol((X+10,Y+14),a,276) for a in np.linspace(3.4,5.2,14)],7,'#D58A78',(.1,.1),False)
        for x,y,r in((X-120,Y+110,17),(X+130,Y-96,12),(X+60,Y+150,9)): G.f(ell(x,y,r,r*.8),'#C9604E')
        v=T-4
        if v>=0:
            k=v/7.
            if k<1: s,x,y,a=lerp(620,190,k),lerp(X+210,X-10,k),lerp(-160,Y+20,k),-60+k*70
            else: w=v-7;h=abs(sin(pi*min(1,w/6.)))*60 if w<6 else abs(sin(pi*min(1,(w-6)/4.)))*22 if w<10 else 0;s=190+h*.5;x=X-10+min(w,10)*5.4;y=Y+20-h+min(w,10)*2.;a=10+min(w,10)*7
            wuerfel(c,x,y,s,a,5.);7<=v<12 and [G.strich([pol((X,Y+20),g,150+9*(v-7)),pol((X,Y+20),g,186+14*(v-7))],5.) for g in(-2.7,-2.,-1.1,-.4,.5,2.6)]
    return bild(f)
def s13c(T): return s13(T+70)
SZ=[(s1,132),(s2,118),(s3,158),(s4,196),(s5,78),(s6,128),(s7,146),(s8a,62),(s8b,76),(s8c,86),(s9,140),(s10,int(SA[-1])),(s11a,54),(s11b,76),(s12a,46),(s12b,30),(s12c,24),(s13,70),(s14,32),(s13c,160)]
AB=np.concatenate([[0],np.cumsum([n for _,n in SZ])]).astype(int);N=int(AB[-1])
def frame(t): i=int(np.searchsorted(AB,t,'right')-1);return SZ[i][0](t-int(AB[i]))
if __name__=='__main__':
    a1=sys.argv[1]
    if a1=='plan': print(N,round(N/24,1),[(f.__name__,int(a)) for (f,_),a in zip(SZ,AB)],[int(AB[11]+x) for x in SA])
    elif a1=='all': n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}zucker_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'zucker.txt','w').write(''.join(f"file 'zucker_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'zucker.txt','-c','copy',OUT+'zucker.mp4'])
    elif a1=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(a1);R_=[];import traceback
        nm={f.__name__:int(a) for (f,_),a in zip(SZ,AB)}
        for d in sys.argv[2:]:
            q=nm[d.split(':')[0]]+int(d.split(':')[1]) if ':' in d else int(d)
            try: a=cv2.resize(np.ascontiguousarray(frame(q))[...,::-1].copy(),(w,w*9//16),interpolation=3)
            except Exception: print(d);traceback.print_exc(limit=-3);a=np.zeros((w*9//16,w,3),np.uint8)
            cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
