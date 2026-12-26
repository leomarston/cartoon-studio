"""demo2.py: Lennon the Kid, "Cold Feet", animated. Every shot is a set of curves (when, where, how) on drawings that bend.
python3 demo2.py 380 a1:0:126:4 a4:30 ... -> /tmp/da.jpg ; all -> bild2.mp4"""
import demo as D
from demo import *
from leben import *
from figur import *
from figur2 import *
lennon2=voll
class Rede:
    """a line: mouth, how loud, where the stresses are"""
    def __init__(s,z,N,ab): s.z,s.ab=z,ab;s.l,s.s=stimme(z,N,ab);s.n=len(ST[z]['mund'])*2
    def m(s,g,ruhe=5): return sprich(s.z,g,s.ab,ruhe)
    def auf(s,g): return .62+.85*float(s.l[min(g,len(s.l)-1)])
    def an(s,g): return s.ab<=g<s.ab+s.n
_sp={}
def einmal(n,fn):
    if n not in _sp: _sp[n]=fn()
    return _sp[n]
def augen_zu(g,Z):
    """blinks: half, shut, half"""
    for z in Z:
        d=g-z
        if 0<=d<8: return (.55,1.,1.,.5)[d//2]
    return 0
def hg(n,x0,y0,w,un=0.,z=1.,px=0.,py=0.):
    """background with a camera of its own (it moves less than what's in front)"""
    im=nah_bg(n,x0,y0,w,un)
    if abs(z-1)<1e-3 and abs(px)+abs(py)<.5: return im.copy()
    return cv2.warpAffine(im,np.float32([[z,0,W/2-z*(W/2+px)],[0,z,H/2-z*(H/2+py)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def wackel(g,a,b_=0): r=random.Random(int(g)*7+b_);return a*(r.random()*2-1)
# ================================================= Icebox alive: walks, sways, swings his hoses
def eis3(b,x,y,k=1.,g=0.,st=1.,lw=None,atem=0.,**q):
    """x: middle of his body, y: the ground. g: he bends. st: tall (>1) or squashed"""
    b.push(x-540,y-1000,k,0,540,1000,1/math.sqrt(st),st);b.biege(beuge(g,540,900,560,atem=atem));ice(b,**q);b.entbiege();b.pop()
def bein(hx,fx,fy,hy=730): 
    d=math.hypot(fx-hx,fy-50-hy);q=max(0.,250-d);return ((hx+fx)/2-18-q*.42,(hy+fy-50)/2)
def a1(f):
    g=f if f<78 else f//2*2;N=126
    def mach():
        x=kurve(N+8,[(0,2230),(6,2010,lin),(13,1880),(20,1660,lin),(26,1560),(33,1350,lin),(42,1318,aus),(126,1318)]);x[:44]=np.convolve(np.pad(x,2,'edge'),np.ones(5)/5,'valid')[:44]
        A_=kurve(N+8,[(0,2080),(6,1800,lin),(21,1800),(33,1168,io),(126,1168)]);Al=np.array([math.sin(math.pi*np.clip((f_-21)/12.,0,1))*96 if f_>=21 else math.sin(math.pi*np.clip((f_+4)/10.,0,1))*96 for f_ in range(N+8)])
        B_=kurve(N+8,[(0,2240),(8,2240),(20,1560,io),(35,1560),(42,1420,io),(126,1420)]);Bl=np.array([math.sin(math.pi*np.clip((f_-8)/12.,0,1))*96+math.sin(math.pi*np.clip((f_-35)/7.,0,1))*50 for f_ in range(N+8)])
        st=np.ones(N+8)
        for t0,a in((6,.07),(20,.08),(33,.10),(42,.03),(76,.05)): st[t0:]-=a*np.array([math.exp(-i/5.)*math.cos(i*.62) for i in range(N+8-t0)])
        w=kurve(N+8,[(0,-5),(6,5),(13,-4),(20,-7),(26,5),(33,6),(40,0),(46,9,aus),(50,-7,rueck),(68,-5),(76,3),(82,0),(98,8),(106,-6,aus),(118,-3),(126,-2)]);return x,A_,Al,B_,Bl,st,w,nach(x,.10,.80,.9),nach(w,.12,.8,3.),Rede('I1',N+8,60)
    x,A_,Al,B_,Bl,st,w,sw,hw,R=einmal('a1',mach);X=x[g];k=.92;lo=lambda wx:540+(wx-X)/k
    fr=np.clip((g-46)/26.,0,1);im=bg('strasse');E=bg('strasse_eis')
    if fr>0: XX=np.arange(W,dtype=np.float32)[None,:];e=1500-1900*io(fr);kk=np.clip((XX-e+60*np.sin(np.arange(H)[:,None]*.021)+26*np.sin(np.arange(H)[:,None]*.09+g))/90.,0,1)[...,None];im=(im*(1-kk)+E*kk).astype(np.uint8)
    im=auf(im,blatt(lambda b:auto(b))) if fr<=.5 else auf(im,blatt(lambda b:auto_eis(b,300,960,1.)))
    of=spur([(0,0.),(43,0.),(49,1.,rueck),(70,1.),(75,0.,ein)],g);lach=(math.sin((g-80)*2.1)*(1 if 79<=g<101 else 0));zi=wackel(g,3.5) if 50<=g<70 else 0
    im=auf(im,(blatt(lambda b:b.oval(X+30,966,330,30,'#22303c'),0)*.5).astype(np.uint8))
    if 50<=g<71: im=auf(im,blatt(lambda b:strahl(b,g,X-60,600+zi,-160,spur([(50,1050),(58,860),(70,640)],g),spur([(50,30),(54,70),(66,74),(70,20)],g),330),0))
    u=A_[g],B_[g];FA=(lo(u[0]),962-Al[g]/k),;FB=(lo(u[1]),962-Bl[g]/k),
    beine=((bein(420,*FA[0]),FA[0]),(bein(600,*FB[0]),FB[0]))
    s=sw[g];R1_=((205-s*.25,540),(180-s*.75,690-abs(s)*.25),12+s*.12);R2_=((812-s*.25,550),(826-s*.8,700-abs(s)*.2),-8+s*.12)
    auf_=spur([(40,0.),(46,-.25),(51,1.,rueck),(70,1.),(78,.1),(98,.0),(104,1.,rueck),(120,.9)],g);t_=math.sin(g*2.6)*6 if 50<=g<70 else lach*10
    mi=lambda P,Q:tuple(tuple(a+(c-a)*auf_ for a,c in zip(p,q)) if isinstance(p,tuple) else p+(q-p)*auf_ for p,q in zip(P,Q))
    W1=((150,430+t_),(40,250+t_*1.6),150.) if g>=90 else ((170,470+t_),(60,520+t_*2),70.);W2=((880,430-t_),(980,270-t_*1.5),-150.) if g>=90 else ((900,470-t_),(1000,540-t_*2),-70.)
    q1,q2=mi(R1_,W1),mi(R2_,W2);off=auf_>.5;arme=((*q1,1) if off else q1,(*q2,1) if off else q2)
    maul=maul_i('I1',g//2*2,60)*(.7+.6*R.l[g]) if g>=60 else (.75+.1*(g%2) if 46<=g<70 else .0)
    im=auf(im,blatt(lambda b:eis3(b,X+zi,970-abs(lach)*12,k,w[g],st[g]+lach*.012,maul=maul,tuer=max(0.,of),arme=arme,beine=beine,kopf=hw[g]*.8-7*R.s[g]+(9+lach*4 if 79<=g<101 else 0),blick=spur([(0,(0,0)),(56,(-6,3)),(84,(-2,-4)),(102,(-6,4))],g))))
    for t0 in(6,20,33):
        if t0<=g<t0+18: im=auf(im,blatt(lambda b:staub(b,(A_ if t0!=20 else B_)[t0]-20,985,g-t0,16,340,t0)))
    return im
# ================================================= Lennon has lunch
def a2(f):
    g=f//2*2;N=62
    def mach():
        S=spuren(N,yaw=[(0,2),(8,0),(15,12,rueck),(24,16),(34,6),(42,14),(62,12)],pit=[(0,12),(6,14),(13,2),(18,-9),(28,-2),(36,8),(50,4),(62,2)],r=[(0,5),(12,3),(19,-7,aus),(30,-4),(37,9,rueck),(62,6)],g=[(0,-4),(12,-3),(18,-9,aus),(28,-6),(35,8,rueck),(48,7),(62,4)],heb=[(0,0),(29,0),(37,30,aus),(46,26),(56,0)],hx=[(0,440),(7,440),(14,390),(27,370),(34,410),(62,400)],hy=[(0,706),(7,706),(14,826),(27,806),(34,846),(62,836)],hr=[(0,2),(14,6),(27,-6),(34,4),(62,2)],rx=[(0,1010),(22,1010),(27,930,aus),(34,1190,rueck),(46,1166),(50,1196),(62,1184)],ry=[(0,960),(22,960),(27,800,aus),(34,770,rueck),(46,792),(50,760),(62,776)],br=[(0,0),(14,0),(18,1),(30,.8),(36,-.2),(62,0)]);R=Rede('L1',N,16);y=6*np.sin(np.arange(N)*1.5)*(np.arange(N)<14)-10*R.s;S['y']=y;S['zx']=nach(S['g']*7+S['yaw']*3+S['r']*3,.15,.76,.8);S['zy']=nach(y+S['pit']*2,.2,.7,.9);return S,R
    S,R=einmal('a2',mach);v={k:x[g] for k,x in S.items()};s=R.s[g];kau=g<14;m=(5,3,5,1,5,3,5)[g//2] if kau else R.m(g,3);z=1+.05*g/62.
    im=hg('laeden_eis',420,60,1500,2.2,1+.02*g/62.,-v['g']*1.2)
    zt=(3 if g//2%2 else -3);b=Blatt(lw=3.4,ink=INK);b.push(0,0,z,0,860,560)
    b.push(1180,30,1.12);wagen(b,300,1010,1.16,0.,1);rb=26*math.sin(g*1.1);mann4(b,300+zt,1092+abs(zt),.86,2*math.sin(g*.25),14+abs(zt),dict(maul=.24 if g//2%2 else .10,blick=(spur([(0,-7),(18,-7),(24,7),(44,7),(50,-7)],g),2),braue=1.1,zu=augen_zu(g,(12,40)),yaw=spur([(0,-10),(18,-10),(26,12,io),(44,12),(52,-8,io)],g)),l=(74,-520+rb),r=(-60,-486-rb),oben=1);wagen(b,300,1010,1.16,0.,2);b.pop()
    b.push(60,30,1.02);W_=lambda b:wurst(b,4,-158,-8,1.36)
    held3(b,dict(art='r',yaw=v['yaw']+3*s,pit=v['pit']-9*s,r=v['r'],y=v['y'],m=m,auf=R.auf(g) if not kau else .5,zu=augen_zu(g,(4,44)),hoch=v['br']*13,zug=(v['zx'],v['zy']),blick=(3 if g>14 else 0,-1)),g=v['g']-2*s,heb=v['heb']+8*s,atem=3*math.sin(g*.2),links=dict(H=(v['hx']+wackel(g,2)*(g<14),v['hy']-14*s),hand='halb',hr=v['hr']+10*s,vor=W_),rechts='huefte' if g<22 else dict(H=(v['rx'],v['ry']-18*s),hand='halb' if g<30 else 'zeig',hr=6,vorn=1));b.pop();b.pop();im=auf(im,b.a)
    b=Blatt(lw=0);r=random.Random(3);[b.oval((r.uniform(0,1960)-g*r.uniform(5,11))%1960,(r.uniform(0,1100)+g*r.uniform(5,11))%1100,r.uniform(3,8),r.uniform(3,8),'#ffffff') for _ in range(46)];return auf(im,b.a)
# ================================================= excuse me?
def a3(f):
    g=f if f<14 else f//2*2;N=40
    def mach(): S=spuren(N,sx=[(0,-1.),(3,-1.),(4,-.86,lin),(5,-.6,lin),(6,.55,),(7,.8,lin),(9,1.06,lin),(12,1.),(40,1.)],g=[(0,3),(3,8),(8,-9,aus),(13,3),(18,-3),(30,-6),(40,-5)],st=[(0,1.),(3,.92,aus),(7,1.10),(12,.97),(17,1.01),(40,1.)],vor=[(0,0),(10,0),(18,1,rueck),(40,1.25)],by=[(0,0),(10,0),(14,6),(40,6)]);R=Rede('I2',N,12);S['k']=nach(S['g'],.14,.78,2.);return S,R
    S,R=einmal('a3',mach);v={k:x[g] for k,x in S.items()};s=R.s[g];im=hg('strasse_eis',860,200,960,4.,1+.05*v['vor']);sx=v['sx'] if abs(v['sx'])>.12 else .12
    def z(b): b.push(300+(-20)*v['vor'],60+34*v['vor'],1.+.13*v['vor'],0,660,540,sx,v['st']);b.push(160,180,2.15,0,480,240);b.biege(beuge(v['g'],540,900,560));ice(b,maul=maul_i('I2',g//2*2,12)*(.7+.5*R.l[g]),kopf=v['k']-6*s,blick=(-v['by'],v['by']),arme=(((196,500),(150,640),24.),((818,520),(850,660),-20.)));b.entbiege();b.pop();b.pop()
    return auf(im,blatt(z,3.8))
# ================================================= the name
def a4(f):
    g=f//2*2 if not(8<=f<16 or 26<=f<50) else f;N=78
    def mach():
        S=spuren(N,yaw=[(0,16),(5,20),(10,-4,rueck),(20,-10),(26,2),(34,-14,rueck),(44,-6),(50,-16,rueck),(78,-12)],pit=[(0,4),(5,12),(10,-10,aus),(18,-3),(26,-12),(32,-4),(42,10),(49,-6,rueck),(60,4),(78,8)],r=[(0,3),(5,8),(11,-7,rueck),(20,-3),(28,5),(36,-6),(44,8),(50,-5,rueck),(78,2)],g=[(0,4),(6,10),(12,-8,rueck),(22,-5),(30,-9),(36,-2),(44,13,aus),(50,-12,rueck),(60,-8),(78,-10)],heb=[(0,0),(6,-10),(11,18),(18,4),(43,24),(50,-6),(78,0)],
          hx=[(0,400),(5,420),(9,230,ein),(13,470,aus),(17,560),(30,560),(36,470),(43,40,aus),(49,560,ein),(78,560)],hy=[(0,770),(5,870),(9,330,ein),(13,560),(17,660,rueck),(30,650),(36,740),(43,520,aus),(49,846,ein),(78,846)],hr=[(0,0),(9,-10),(17,30),(34,30),(43,-20),(49,0),(78,0)],
          rx=[(0,1000),(22,1000),(31,1120,aus),(34,1112),(40,1146),(50,1096),(78,1090)],ry=[(0,900),(22,900),(31,372,aus),(34,430,ein),(40,560,rueck),(50,640),(78,650)],br=[(0,.2),(11,-.9),(22,-.4),(34,.6),(50,1.1),(78,1.)]);R=Rede('L2',N,6);S['y']=-13*R.s;S['zx']=nach(S['g']*7+S['yaw']*3,.15,.76,.9);S['zy']=nach(S['y']+S['pit']*3,.2,.7,.9);return S,R
    S,R=einmal('a4',mach);v={k:x[g] for k,x in S.items()};s=R.s[g];z=spur([(0,1.),(42,1.03),(50,1.13,rueck),(78,1.17)],g);im=hg('laeden_eis',120,40,1640,1.8,1+(z-1)*.5,-v['g']*1.6)
    hand='halb' if g<8 else 'offen' if g<12 else 'daumen' if g<38 else 'offen' if g<48 else 'faust'
    b=Blatt(lw=3.3,ink=INK);b.push(350,26,z,0,612,560);ri='huefte' if g<24 else dict(H=(v['rx'],v['ry']),hand='offen' if g<33 else 'halb',hr=6,vor=(lambda b:wurst(b,0,-158,-6,1.36)) if g>=33 else None)
    fl=None
    if 8<=g<33: u=(g-8)/25.;fl=(210+u*905,300-math.sin(math.pi*u)*620-u*20,g*31.)
    if fl and g<24: wurst(b,*fl,1.3)
    held3(b,dict(art='l',yaw=v['yaw']+2*s,pit=v['pit']-8*s,r=v['r'],y=v['y'],m=R.m(g,0 if g>62 else 3),auf=R.auf(g),boese=v['br'],zu=augen_zu(g,(21,)),zug=(v['zx'],v['zy'])),g=v['g']-3*s,heb=v['heb']+8*s,w=0. if g<50 else 4*math.sin(g),glut=1. if g>50 else 0.,links=dict(H=(v['hx'],v['hy']),hand=hand,hr=v['hr'],vor=(lambda b:wurst(b,4,-158,-8,1.3)) if g<8 else None),rechts=ri)
    if fl and g>=24: wurst(b,*fl,1.3)
    b.pop();return auf(im,b.a)
# ================================================= small figure: any pose between two poses
import figur
figur.kopf=lambda b,**K: kopf3(b,**{q:w for q,w in K.items()})
def mixp(A,B,u):
    """from pose to pose with limbs that keep their length"""
    P={}
    sh=lambda p,s:np.array([p['brust'][0]*.86+(46 if s else -34),p['brust'][1]*.86+(4 if s else 0)]);le=lambda a,b_:math.hypot(a[0]-b_[0],a[1]-b_[1])
    br=[A['brust'][i]+(B['brust'][i]-A['brust'][i])*u for i in(0,1)];l=math.hypot(*A['brust'])*(1-u)+math.hypot(*B['brust'])*u;q=l/math.hypot(*br);P['brust']=(br[0]*q,br[1]*q);P['kopf']=A.get('kopf',0.)*(1-u)+B.get('kopf',0.)*u
    for n,s in(('na',1),('fa',0),('nb',None),('fb',None)):
        o=lambda p:sh(p,s) if s is not None else np.zeros(2);a,b_=A[n],B[n];C=o(P);E=np.array(a[0],float)*(1-u)+np.array(b_[0],float)*u;h=np.array(a[1],float)*(1-u)+np.array(b_[1],float)*u;l1=le(o(A),a[0])*(1-u)+le(o(B),b_[0])*u;l2=le(a[0],a[1])*(1-u)+le(b_[0],b_[1])*u;d=E-C;E=C+d/(np.linalg.norm(d)+1e-6)*l1;d=h-E;h=E+d/(np.linalg.norm(d)+1e-6)*l2;w=(b_[2]-a[2]+180)%360-180;P[n]=(tuple(E),tuple(h),a[2]+w*u,*((a if u<.5 else b_)[3:]))
    return P
def lauf_(ph): ph=ph%4.;i=int(ph);Z=(R1,R2,R3,R4);return mixp(Z[i],Z[(i+1)%4],ph-i)
def folge(K,f):
    """[(picture, pose, how)]"""
    if f<=K[0][0]: return K[0][1]
    for a,c in zip(K,K[1:]):
        if a[0]<=f<c[0]: return mixp(a[1],c[1],(c[2] if len(c)>2 else io)((f-a[0])/(c[0]-a[0])))
    return K[-1][1]
ZA=dict(brust=(40,-226),kopf=10.,na=((130,-100),(-10,-104),-60.),fa=((-70,-60),(-40,-104),60.),nb=((-70,150),(-110,300),0.),fb=((70,150),(120,290),10.))
ZB=dict(brust=(-96,-208),kopf=-12.,na=((-10,-60),(-120,-92),-60.),fa=((-200,-80),(-150,-96),60.),nb=((-90,130),(-80,290),0.),fb=((70,160),(130,300),14.))
SCHAU=dict(brust=(26,-229),kopf=16.,na=((130,-140),(170,-30),30.,1),fa=((-90,-130),(-150,-40),-20.,1),nb=((-50,160),(-70,310),0.),fb=((50,160),(80,305),6.))
KUGEL=dict(brust=(-120,-196),kopf=-24.,na=((-130,-70),(-190,50),60.),fa=((-200,-110),(-230,20),60.),nb=((-170,30),(-60,170),30.),fb=((-130,80),(10,210),50.))
HOCKE=dict(brust=(-110,-202),kopf=14.,na=((-60,-70),(-150,60),20.,1),fa=((-190,-90),(-250,50),-10.,1),nb=((-130,40),(-60,180),0.),fb=((-20,120),(110,170),50.))
JUBEL=dict(brust=(20,-229),kopf=10.,na=((120,-290),(150,-420),190.),fa=((-120,-280),(-170,-410),170.),nb=((-60,150),(-40,300),0.),fb=((60,150),(90,290),12.))
# ================================================= the wrong way
def a6(f):
    g=f;N=34;_,kk,sx,sy=[z for z in SCHR if z[0]<=max(0,g-6)][-1]
    def mach(): S=spuren(N,g=[(0,-7),(8,-4),(14,4),(20,-6),(34,-13)],kp=[(0,-3),(12,6),(20,-6),(34,-12)]);R=Rede('L3',N,4);return S,R
    S,R=einmal('a6',mach);im=bg('strasse_eis').copy();t=max(0,g-6);im=auf(im,(blatt(lambda b:boden_schatten(b,760,1010,kk),0)*.5).astype(np.uint8))
    P=mixp(ZA,ZB,.5-.5*math.cos(g*2*math.pi/7.));zi=wackel(g,5)*kk
    def fi(k_,sx_,sy_,zi_=0.): return lambda b:(b.push(760+zi_,1008,1.,0,0,0,sx_,sy_),lennon2(b,P,0,-352*k_*1.12,k_*1.12,-1,wackel(g,2),-130.,1. if k_>.5 else .7 if k_>.2 else .34,dict(m=R.m(g//2*2,1),auf=R.auf(g)+.2,boese=-.9,yaw=-10*math.sin(g*.9),pit=6*math.cos(g*.9),zug=(18*math.sin(g*.9),0))),b.pop())
    for i,z in enumerate([z for z in SCHR if z[0]<t and z[0] in(0,8,12,16)][-2:][::-1]):
        if t-z[0]<12: im=auf(im,schatten(blatt(fi(z[1],1.,1.)),('#e6fbff','#8fdcf8')[i],(.6,.35)[i]*max(0,1-(t-z[0])/13.)))
    im=auf(im,blatt(fi(kk,sx,sy,zi)));h=math.sin(g*1.3)*(1 if g>14 else 0);im=auf(im,blatt(lambda b:eis3(b,1560,970,.92,S['g'][g]+h*1.5,1+h*.014,tuer=spur([(0,1.),(10,1.),(16,0.,ein)],g),arme=(((170,470),(70,560+6*wackel(g,1)),60.,1),((890,480),(980,580),-60.,1)) if g<9 else (((190,560),(230,700+h*8),0.),((830,560),(800,700-h*8),0.)),maul=.8 if g<10 else .35+.3*max(0,h),kopf=S['kp'][g]+(6+h*4 if g>14 else 0),blick=(-5,spur([(0,0),(20,9)],g)))))
    if g<8: im=auf(im,blatt(lambda b:strahl(b,g,1480,600,700,620,60,170),0));im=blitz(im,(.55,.35,.22,.14,.08,.04,0,0)[g],(230,248,255))
    return im
def a7(f):
    g=f if f<14 else f//2*2;N=36;R=einmal('a7',lambda:Rede('L3',N,-32));im=eis(bg('boden'),.8);z=spur([(0,1.16),(20,1.06),(36,1.0)],g)
    hop=spur([(0,0),(22,0),(24,-46,aus),(27,0,ein),(28,-10),(30,0)],g);im=auf(im,blatt(lambda b:(b.push(0,hop*.5,1.,wackel(g,.5) if 22<=g<30 else 0),orte.dinge(b),b.pop())));im=ton(im,'#cfe8ff',.4);im=auf(im,(blatt(lambda b:b.oval(990,1000,190,18,'#2a3a48'),0)*.6).astype(np.uint8))
    P=mixp(ZA,ZB,.5-.5*math.cos(g*2*math.pi/6.)) if g<18 else folge([(18,ZB),(24,SCHAU,rueck),(36,mixp(SCHAU,ZA,.25))],g);u=spur([(0,0),(20,0),(27,1,rueck)],g)
    im=auf(im,blatt(lambda b:lennon2(b,P,960+(wackel(g,4) if g<18 else -u*30),756+hop+(wackel(g,2) if g>=26 else 0),.80,1,0.,-130.,.72,dict(m=R.m(g//2*2,5 if g<20 else 4),auf=R.auf(g),boese=-.8 if g<18 else -1.,pit=-20*u,yaw=8*u,zug=(12*math.sin(g) if g<18 else 0,-10*u)))));
    im=ton(im,'#7f9ab4',.75*spur([(20,0.),(34,1.)],g)) if g>20 else im
    return cv2.warpAffine(im,np.float32([[z,0,960-z*1000],[0,z,540-z*600]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def a8(f):
    g=f if f>=54 else f//2*2;N=70
    def mach(): S=spuren(N,g=[(0,-2),(10,-9),(24,9),(36,-6),(46,-3),(54,9),(62,-3,rueck),(70,-2)],kp=[(0,4),(9,10),(22,-10),(34,8),(44,-4),(54,6),(70,-6)],bx=[(0,0),(8,-8),(14,-8),(24,8),(32,8),(40,-6),(70,-2)],st=[(0,1.),(50,1.),(56,1.06),(62,.97),(70,1.)],a=[(0,0),(8,1),(22,0),(32,1),(46,0),(56,1),(70,.8)]);S['sw']=nach(S['g'],.12,.8,8.);return S,Rede('I3',N,8)
    S,R=einmal('a8',mach);v={k:x[g] for k,x in S.items()};s=R.s[g];im=bg('himmel').copy();im=eis(im,.75);im=auf(im,orte.wolken(-g*1.2));b=Blatt(lw=0);[b.fill([(x-w,-10,1),(x,l,1),(x+w,-10,1)],'#dff4fc',line=0) for x,w,l in((80,30,220),(200,22,120),(1700,30,200),(1820,40,320),(1600,18,90))];im=auf(im,cv2.GaussianBlur(b.a,(0,0),3))
    a=v['a'];w_=v['sw'];A=(((205-30*a-w_*.4,500-20*a),(180-70*a-w_,690-60*a+10*s),12-30*a,*((1,) if a>.5 else ())),((820+20*(1-a)-w_*.4,520),(830+70*(1-a)-w_,690-70*(1-a)),-10+30*a,*((1,) if a<.5 else ())))
    def z(b):
        b.push(430,110,1.06,0,540,1000);unten(b,lambda b:(b.biege(beuge(v['g'],540,900,560)),ice(b,maul=maul_i('I3',g//2*2,8)*(.7+.5*R.l[g]),kopf=v['kp']-6*s,blick=(v['bx'],9),beine=(((396,850),(372,960)),((610,846),(640,960))) if g<56 else (((396,820),(372,900)),((610,846),(640,960))),arme=A),b.entbiege()));b.pop()
        if g>=57: u=(g-57)/12.;k=.30*math.exp(u*2.5);b.push(760-960+u*60,1040-u*330-540,k,-8+u*6,960,540);b.fill([(560,250,1),(1360,250,1),(1470,360,1),(1470,760,1),(1360,860,1),(560,860,1),(450,760,1),(450,360,1)],CR,1.3,sh=[([(1200,240,1),(1230,870,1),(1480,870,1),(1480,240,1)],CRS)]);b.fill([(590,300,1),(1330,300,1),(1410,390,1),(1410,740,1),(1330,810,1),(590,810,1),(510,740,1),(510,390,1)],'#39435a',1.2,sh=[([(500,600,1),(1420,560,1),(1420,820,1),(500,820,1)],'#1f2638')]);[b.fill([(x,y-46,1),(x+50,y,1),(x,y+46,1),(x-50,y,1)],IC,1.,sh=[([(x,y-46,1),(x+50,y,1),(x,y+46,1)],ICS)]) for y in(430,560,690) for x in(640,800,960,1120,1280)];b.pop()
    return auf(im,blatt(z,3.6))
def a9(f):
    g=f;N=44;im=eis(bg('boden'),.8);hop=0 if g<24 else 90*abs(math.sin((g-24)*.42))*math.exp(-(g-24)/6.);im=auf(im,blatt(lambda b:(b.push(0,-hop,1.,wackel(g,1.5)*(hop>8)),orte.dinge(b),b.pop())));im=ton(im,'#8fa8c0',.7);y=spur([(0,-560),(8,-330),(23,330,ein),(24,980,ein),(26,956),(28,974)],g)
    x=spur([(0,1000.),(4,1012.,aus),(9,930.,ein),(19,430.,lin),(24,300.,lin),(33,-40.,aus),(44,-60.)],g);hy=spur([(0,764),(3,700,aus),(6,764,ein),(18,764),(21,690,aus),(24,740,ein),(29,560,aus),(35,800,ein),(37,770),(39,800)],g);r=0. if g<24 else -(g-24)*38. if g<34 else 0.
    P=folge([(0,SCHAU),(3,JUBEL,aus),(6,HOCKE)],g) if g<6 else lauf_((g-6)*.62) if g<18 else folge([(18,SPRUNG),(24,FLIEG)],g) if g<24 else KUGEL if g<34 else HOCKE;im=auf(im,(blatt(lambda b:b.oval(960,985,700*min(1,.3+g/24.),60,'#101a26'),0)*.6).astype(np.uint8))
    im=auf(im,blatt(lambda b:lennon2(b,P,x,hy,.74,1,r if g>=24 else (-10. if g>=18 else 0.),-130.,.72,dict(m=2 if g<30 else 1,auf=1.2,boese=-.9,pit=-16 if g<6 else 0,zug=(-26 if 6<g<24 else 0,0)))));im=auf(im,blatt(lambda b:(b.push(0,0,1.,0,960,1000,1+(.05 if g in(24,25) else 0),1-(.05 if g in(24,25) else 0)),stiefel(b,y),b.pop()),4.))
    if g>=24: im=auf(im,blatt(lambda b:(splitter(b,960,980,g-22,30,40,5,s=30),staub(b,960,990,g-24,30,1100,3),staub(b,360,1000,g-24,12,500,9))))
    return im
# ================================================= all right then: small
def a10(f):
    g=f if f<12 or f>=62 else f//2*2;N=74
    def mach():
        S=spuren(N,Y=[(0,760),(7,-40,aus),(11,14),(15,0),(60,0),(66,70,aus),(74,30)],X=[(0,0),(61,0),(66,-90,aus),(74,1500,ein)],st=[(0,1.12),(7,1.08),(11,.94),(16,1.01),(20,1.),(60,1.),(66,.93),(72,1.1),(74,1.1)],yaw=[(0,0),(10,-4),(16,-20),(21,-20),(27,14),(32,12),(38,-4),(46,-10,rueck),(58,-6),(64,14),(74,20)],pit=[(0,16),(8,-6),(14,10),(22,12),(28,-10),(36,-4),(44,10),(48,-4,rueck),(56,0),(61,-20),(66,-8),(74,0)],
          r=[(0,0),(12,-8),(22,-10),(28,9),(36,4),(46,-6,rueck),(58,-4),(74,10)],g=[(0,0),(8,-5),(18,-7),(28,7),(38,3),(45,9),(49,-10,rueck),(60,-6),(66,-14),(74,16)],heb=[(0,20),(12,26),(20,8),(28,30),(36,0),(45,20),(49,-8,rueck),(74,0)],br=[(0,-.8),(16,-.8),(26,-.6),(38,-.2),(46,.7),(58,.9),(74,.8)],
          lx=[(0,250),(8,190),(15,240),(23,300),(30,96,rueck),(39,230),(45,240,aus),(49,520,ein),(60,520),(66,360),(74,120)],ly=[(0,900),(8,600,aus),(15,700),(23,860),(30,800,rueck),(39,880),(45,620,aus),(49,760,ein),(60,760),(66,900),(74,700)],
          rx=[(0,1000),(8,1060),(15,1000),(23,930),(30,1130,rueck),(39,1000),(45,1090,aus),(49,776,ein),(60,776),(66,980),(74,1150)],ry=[(0,900),(8,600,aus),(15,690),(23,850),(30,780,rueck),(39,870),(45,560,aus),(49,742,ein),(60,742),(66,900),(74,640)]);R=Rede('L4',N,6);S['y']=-12*R.s;S['zx']=nach(S['X']*.5+S['g']*8+S['yaw']*3,.15,.76,.8);S['zy']=nach(S['Y']*.6+S['pit']*3,.18,.74,.6);return S,R
    S,R=einmal('a10',mach);v={k:x[g] for k,x in S.items()};s=R.s[g];im=np.zeros((H,W,3),np.uint8);im[:]=cv('#9fb4c2').astype(np.uint8);im=einmal('a10bg',lambda:cv2.GaussianBlur(auf(im,blatt(lambda b:(b.push(-900,900,1.5),stiefel(b,60),b.pop()),4.)),(0,0),7))
    zx,zy=max(-90,min(90,v['zx'])),max(-90,min(90,v['zy']));faust=g>=43 and g<62
    b=Blatt(lw=3.3,ink=INK);b.push(330+v['X'],40+v['Y'],1.05,0,612,1080,1/math.sqrt(v['st']),v['st'])
    def eisplatte(b,B): x_,y_=punkt(B,612,846);b.push(x_-612,y_-846);b.fill([(500,770,1),(560,720,1),(660,716,1),(730,770,1),(740,880,1),(680,960,1),(560,966,1),(496,900,1)],'#a8e4fa',1.,a=130);b.line([(560,720),(600,820),(560,966)],.7,c='#e6fbff',ends=(1,1));b.line([(600,820),(740,880)],.7,c='#e6fbff',ends=(1,1));b.pop()
    held3(b,dict(art='l',yaw=v['yaw']+2*s,pit=v['pit']-8*s,r=v['r'],y=v['y'],m=R.m(g//2*2,4 if g<6 else 5 if g<40 else 0 if g>=62 else 3),auf=R.auf(g),boese=v['br'],zu=augen_zu(g,(10,34)),blick=(-4 if 14<g<22 else 5 if 24<g<32 else 0,5 if 14<g<24 else -6 if g>58 else 0),zug=(zx,zy)),g=v['g']-3*s,heb=v['heb']+8*s,w=-130.,glut=1.,
        rechts=dict(H=(v['rx'],v['ry']),hand='faust' if faust else 'offen',vorn=0,hr=-20 if faust else 0),links=dict(H=(v['lx'],v['ly']),hand='offen',hr=20 if faust else 0) if not faust or 1 else None)
    b.pop();return ton(auf(im,b.a),'#b8d0e8',.6)
# ================================================= up and in
def a11(f):
    g=f
    if g<22:
        im=ton(eis(bg('boden'),.8),'#a8c4dc',.5);x=spur([(0,1800.),(8,1330.,lin),(10,1320.),(14,1160.,aus),(16,1150.),(22,1000.,lin)],g);y=spur([(0,760),(7,760),(9,806),(10,800),(14,498,aus),(16,524),(22,-300,ein)],g)
        P=lauf_(g*.62) if g<7 else folge([(7,R1),(9,HOCKE),(11,SPRUNG),(13,SPRUNG),(15,KUGEL),(17,SPRUNG),(22,SPRUNG)],g);r=spur([(0,0.),(10,0.),(12,-14.),(15,20.),(18,4.),(22,0.)],g)
        def z(b): b.push(-300,980,1.);stiefel(b,0);b.pop();lennon2(b,P,x,y-(abs(math.sin(g*1.55))*22 if g<8 else 0),.66,1,r,-130.,.7,dict(m=0 if g>8 else 5,boese=.8,zug=(-24 if g<8 else 0,26 if g>16 else 0)))
        im=auf(im,blatt(z,3.6))
        if 14<=g<20: im=auf(im,blatt(lambda b:splitter(b,1130,760,g-13,8,14,3,s=14)))
        return im
    g-=22;y=spur([(0,1050),(6,610,aus),(8,656,ein),(11,636),(14,642),(16,650),(21,560,aus),(25,500,ein)],g);P=folge([(0,SPRUNG),(5,SPRUNG),(7,HAENG),(15,HAENG),(18,mixp(HAENG,KUGEL,.55)),(23,KUGEL)],g);r=(18*math.cos((g-6)*.72)*math.exp(-(g-6)/9.) if 6<=g<16 else spur([(16,0.),(20,-14.),(25,-70.)],g)) if g>=6 else -6.
    if 7<=g<16: k_=math.sin(g*1.5)*40;P=dict(P,nb=((P['nb'][0][0]+k_*.5,P['nb'][0][1]),(P['nb'][1][0]+k_,P['nb'][1][1]),P['nb'][2]+k_*.4),fb=((P['fb'][0][0]-k_*.5,P['fb'][0][1]),(P['fb'][1][0]-k_,P['fb'][1][1]),P['fb'][2]-k_*.4))
    def z(b):
        b.push(0,0,1.+.004*g,0,960,500);tuerwand(b)
        if g<25: b.push(0,0,1.,r,960,460);lennon2(b,P,960,y+40,.66,1,0.,-130.,.7,dict(m=5 if g<16 else 0,boese=.8,zu=1 if 17<=g<22 else 0,zug=(-r*1.2,0)));b.pop()
        if g>=21: b.fill([(420,470,1),(1500,444,1),(1500,540,1),(420,566,1)],NO,line=0,a=min(255,int((g-20)*64)));zapfen(b,440,452,1480,430,16,60,3)
        if g>=25: q=(g-25)*9;w=math.sin(g*1.9)*26*(g<33);b.clip([(420,470,1),(1500,444,1),(1500,562,1),(420,588,1)]);schuh(b,916,530+q+w*.3,66.+w);schuh(b,1004,528+q-w*.3,70.-w);b.end()
        b.pop()
    return auf(np.zeros((H,W,3),np.uint8),blatt(z,3.6))
ZEIG=dict(STEH,fa=((-130,-190),(-250,-236),96.,0),brust=(-34,-230),kopf=2.);ZEIGA=dict(STEH,fa=((-60,-160),(-20,-60),40.,0),brust=(22,-230),kopf=10.);GEH1=dict(brust=(-26,-229),kopf=2.,na=((70,-110),(-10,-20),30.),fa=((-110,-110),(-150,-20),10.),nb=((-80,140),(-120,290),-14.),fb=((50,150),(130,270),36.));GEH2=dict(brust=(-20,-230),kopf=0.,na=((20,-90),(-30,20),10.),fa=((-60,-90),(-50,20),6.),nb=((-10,160),(20,308),0.),fb=((-60,130),(20,230),40.));GEH3=dict(GEH1,na=((-20,-100),(-120,-40),70.),fa=((-20,-100),(30,0),-10.),nb=((60,150),(130,270),36.),fb=((-80,140),(-120,290),-14.));GEH4=dict(GEH2,nb=((-50,130),(20,230),40.),fb=((-10,160),(20,308),0.))
def geh_(ph): ph=ph%4.;i=int(ph);Z=(GEH1,GEH2,GEH3,GEH4);return mixp(Z[i],Z[(i+1)%4],ph-i)
def a12(f):
    g=f if 22<=f<44 or f>=54 else f//2*2;N=66;R=einmal('a12',lambda:Rede('L5',N,16));s=R.s[g];im=bg('kuehlschrank').copy();x=spur([(0,170.),(13,640.,lin),(18,660.,aus),(24,640.),(28,628.,aus),(56,628.),(58,600.,aus),(66,1220.,ein)],g)
    P=geh_(g/3.4) if g<13 else folge([(13,geh_(13/3.4)),(18,STEH),(23,HOCKE),(26,JUBEL,aus),(31,STEH),(37,ZEIGA),(42,ZEIG,rueck),(54,ZEIG),(58,HOCKE,aus)],g) if g<58 else lauf_((g-58)*.62);y=632+spur([(0,0),(18,0),(23,40),(26,-70,aus),(30,14,ein),(33,0),(66,0)],g)-(abs(math.sin(g*.92))*10 if g<13 else 0)-26*s*(g>30)
    im=auf(im,blatt(lambda b:innen(b,-122.),4.));gl=einmal('a12gl',lambda:cv2.resize(cv2.GaussianBlur(cv2.resize(blatt(lambda b:b.oval(1620,470,330,330,'#2aa8ff'),0)[...,:3],(W//4,H//4)),(0,0),30),(W,H)));im=np.minimum(255,im.astype(np.uint16)+(gl.astype(np.float32)*(.30+.06*math.sin(g*.5))).astype(np.uint16)).astype(np.uint8)
    K=dict(m=R.m(g//2*2,3 if g>8 else 5),auf=R.auf(g),boese=spur([(0,.6),(18,.3),(23,-.9),(40,-.6),(46,.3),(66,.7)],g),yaw=spur([(0,0),(11,-16),(16,-18),(21,8,aus),(66,-4)],g)+3*s,pit=spur([(0,0),(12,-12),(18,-8),(23,6),(26,-14),(34,0),(66,-3)],g)-8*s,zu=augen_zu(g,(12,52)),zug=(-10 if g<13 else 0,spur([(22,0),(26,20),(30,-14),(34,0)],g)))
    im=auf(im,(blatt(lambda b:b.oval(x+20,846,150-max(0,632-y)*.6,14,'#04101e'),0)*.6).astype(np.uint8));return auf(im,blatt(lambda b:lennon2(b,P,x,y,.70,-1,0.,-130.,.72,K)))
DR1=DRUECK;DR2=dict(brust=(-176,-150),kopf=6.,na=((-200,-60),(-320,-130),100.,1),fa=((-250,-160),(-340,-220),100.,1),nb=((-110,140),(-20,290),0.),fb=((30,170),(210,280),-8.))
def a13(f):
    g=f;N=58;R=einmal('a13',lambda:Rede('L6',N,4));s=R.s[g];w=spur([(0,-122.),(4,-122.),(8,-114.,aus),(12,-118.),(17,-104.,aus),(21,-108.),(27,-94.,aus),(31,-100.),(35,-96.),(42,136.,ein),(44,124.),(46,130.)],g)+(wackel(g,1.2) if g<35 else 0);u=np.clip((w+100)/230.,0,1)
    im=einmal('a13bg',lambda:cv2.GaussianBlur(cv2.resize(bg('kuehlschrank')[90:900,900:1920],(W,int(W*810/1020)),interpolation=cv2.INTER_CUBIC)[200:200+H],(0,0),4)).copy();im=licht(im,1240,520,0,1,.75*u,HEISS) if u>0 else im
    ph=.5-.5*math.cos(g*2*math.pi/10.);P=mixp(DR1,DR2,ph) if g<35 else folge([(35,DR2),(38,SPRUNG,aus),(44,FLIEG),(48,HOCKE),(52,JUBEL,aus),(58,JUBEL)],g)
    def z(b):
        regler(b,1240,500,400,w,1.,1);b.fill([(-20,960,1),(1940,960,1),(1940,1100,1),(-20,1100,1)],'#8fb0c4',1.2,sh=[([(-20,1010,1),(1940,1010,1),(1940,1100,1),(-20,1100,1)],'#4f7690')])
        if g<35: lennon2(b,P,800+(g*1.1)+ph*16+wackel(g,2.5),690+ph*12,.92,-1,0.,-130.,.86,dict(m=R.m(g//2*2,0),auf=R.auf(g),boese=1.2,zu=1 if (g//6)%2 and not R.an(g) else 0,pit=14-10*s,yaw=6,zug=(-8*ph,0)))
        else: x=spur([(35,840),(40,640,aus),(47,420,lin),(58,410)],g);y=spur([(35,680),(41,300,aus),(47,720,ein),(49,744),(53,590,aus),(57,692,ein)],g);lennon2(b,P,x,y,.92,-1,spur([(35,0.),(41,-60.),(47,-360.,lin)],g) if g<47 else 0.,-130.,.86,dict(m=2 if g<47 else 0,auf=1.2,boese=-.8 if g<47 else .3,zug=(0,30 if g<47 else 10*math.sin(g))))
    im=auf(im,blatt(z,3.8))
    if u>0: gl=blatt(lambda b:b.oval(1240,500,420,420,farbe((w+130)/260.)),0);im=np.minimum(255,im.astype(np.uint16)+(cv2.resize(cv2.GaussianBlur(cv2.resize(gl[...,:3],(W//4,H//4)),(0,0),30),(W,H)).astype(np.float32)*.42*u).astype(np.uint16)).astype(np.uint8)
    return im
# ================================================= he doesn't feel well
def a14(f):
    g=f if f>=36 else f//2*2;N=58
    def mach(): S=spuren(N,g=[(0,0),(8,-6),(18,5),(28,-4),(36,8),(44,-8),(52,9),(58,-6)],kp=[(0,2),(6,-7),(12,4),(22,9),(30,3),(40,12),(58,6)],st=[(0,1.),(6,.95),(12,1.03),(24,.98),(58,1.02)],fa=[(0,0),(13,0),(18,1,rueck),(40,1),(46,1.),(58,1.)]);S['k2']=nach(S['g'],.14,.78,2.4);return S,Rede('I4',N,10)
    S,R=einmal('a14',mach);v={k:x[g] for k,x in S.items()};s=R.s[g];wa=np.clip(g/40.,0,1);im=hg('strasse_eis',860,200,960,4.,1+.05*g/58.);zi=wackel(g,5)*np.clip((g-24)/20.,0,1);au='boese' if g<5 else 'traurig' if g<30 else 'gross';fe=math.sin(g*1.35);A=v['fa'];bo=1+.035*math.sin(g*1.1)*np.clip((g-30)/16.,0,1)
    arme=(((205-50*A,520-50*A),(190+20*A+fe*34*A,690-400*A+fe*20*A),12+150*A,*((1,) if A>.4 else ())),((812,540),(840+zi,690),-10.))
    def z(b): b.push(300+zi,60+wackel(g,3,5)*(g>30),1+.10*g/58.,0,660,540,bo,v['st']/bo);b.push(160,180,2.15,0,480,240);b.biege(beuge(v['g'],540,900,560,atem=26*np.clip((g-30)/20.,0,1)*(.6+.4*math.sin(g*1.1))));ice(b,maul=maul_i('I4',g//2*2,10)*(.7+.5*R.l[g]) if R.an(g) else (0. if g<44 else .3+.2*fe),kopf=v['kp']+v['k2']*.4-6*s,warm=wa,auge=au,schnee=1-.75*wa,tropf=1+g//4 if g>8 else 0,blick=(0,6 if g<26 else 0),arme=arme);b.entbiege();b.pop();g>14 and dampf(b,g,520,120,8,1.5,2);b.pop()
    return auf(im,blatt(z,3.8))
def a15(f):
    g=f;im=bg('strasse_eis').copy();bl=np.clip((g-1)/13.,0,1);fl=math.sin(g*1.7);u=g-16;X=1180+(wackel(g,8)*bl if g<16 else spur([(16,0),(22,110,aus),(36,130)],g));im=auf(im,blatt(lambda b:auto_eis(b,300,960,1.)))
    st=1-.05*bl+.05*bl*math.sin(g*2.3) if g<16 else spur([(16,.84),(19,1.10,aus),(24,.97),(30,1.01),(36,1.)],g);G=6*bl*math.sin(g*1.2) if g<16 else spur([(16,-6),(20,15,aus),(27,8),(36,11)],g);of=0. if g<16 else 1.+.18*math.sin(u*1.1)*math.exp(-u/7.)
    A=(((185+fl*20,380),(130+fl*50,220-fl*40),160+fl*20,1),((860-fl*20,370),(900-fl*40,220+fl*40),190-fl*20,1)) if g<16 else (((170,330-u*3),(60-min(u,8)*4,210+fl*30),150.,1),((890,330),(990+min(u,8)*4,230-fl*30),200.,1))
    hoch=(abs(math.sin(g*1.15))*26*bl if g<16 else 0);im=auf(im,(blatt(lambda b:b.oval(X+20,966,320,28,'#22303c'),0)*.5).astype(np.uint8))
    im=auf(im,blatt(lambda b:eis3(b,X,970-hoch,.92,G,st,atem=70*bl*(.75+.25*math.sin(g*2.1)) if g<16 else 0.,warm=.9,auge='gross',schnee=.12,maul=.45+.45*abs(math.sin(g*1.3)) if g<16 else .95,tuer=of,arme=A,tropf=1+g//3,kopf=(6*math.sin(g*2.) if g<16 else spur([(16,-4),(20,22,aus),(28,8),(36,12)],g)))))
    if g<16: im=auf(im,blatt(lambda b:(dampf(b,g,X-60,200,9,1.4,2),dampf(b,g,X+180,480,6,1.,4))))
    else:
        b=Blatt(lw=3.3,ink=INK);r=random.Random(4+g//2);w=min(1.,(u+3)/9.);X0=X-40;dr=1. if u<13 else max(.25,1-(u-13)/9.);F=lambda t,o:(X0-40-t*(700+min(u,14)*62),640+t*t*270+(6*math.sin(t*9-u*1.7))*t*6+o*(120+t*175)*w*(1 if t>.35 else dr+(1-dr)*t/.35));O_=[];U_=[]
        for i in range(12): t=i/11.;O_.append((*F(t,-1.-.30*(i%2)*r.uniform(.5,1.4)),1 if i%2 else 0));U_.append((*F(t,1.+.22*(i%2)*r.uniform(.5,1.2)),1 if i%2 else 0))
        Pp=[tuple(p) if p[2] else p[:2] for p in O_]+[(*F(1.10,-.5),1),F(1.03,-.2),(*F(1.17,.1),1),F(1.04,.3),(*F(1.12,.7),1)]+[tuple(p) if p[2] else p[:2] for p in U_[::-1]];M=[(*F(i/8.,.25+.12*((i+u)%2)),1) for i in range(9)]
        b.fill(Pp,'#7ccff0',1.2,sh=[(M+[(*F(1.2,2.4),1),(*F(-.1,2.4),1)],'#3f9fd2'),([(*F(i/8.,-.62+.16*((i+u)%2)),1) for i in range(9)]+[(*F(i/8.,-.28-.10*((i+u)%2)),1) for i in range(8,-1,-1)],'#e6fbff')])
        for i in range(12): t=(i/12.+u*.07)%1.1;o=(-1)**i*(.7+.5*r.random());q=(18+26*r.random())*(.5+t);b.oval(*F(t,o),q+3,q*.9+3,INK);b.oval(*F(t,o),q,q*.9,'#f4fcff')
        splitter(b,X-300-u*30,560,u+4,24,28,6,'#d6f6ff','#7ccff0',22);im=auf(im,b.a)
        if g<34: im=auf(im,blatt(lambda b:lennon2(b,mixp(FLIEG,KUGEL,.5-.5*math.cos(u*.8)),X-330-u*52,470-u*30+u*u*1.35,.24+u*.016,1,-u*24.,-130.,.5,dict(m=2,auf=1.2,boese=-.5))))
        if u<8: im=licht(im,X-60,600,(.62,.55,.42,.30,.2,.12,.06,.03)[u],3+g//2,(.85,.75,.6,.45,.3,.2,.1,.05)[u],HEISS)
    return im
def a16(f):
    g=f;N=36
    def mach():
        S=spuren(N,Y=[(0,620),(4,560),(5,240,lin),(7,96,aus),(10,-22),(13,0),(36,0)],st=[(0,.9),(4,.80),(7,.86,aus),(10,1.05),(14,1.),(36,1.)],g=[(0,0),(6,8),(11,-5),(19,-7),(23,12),(29,-14,rueck),(36,-15)],yaw=[(0,14),(6,10),(11,-10,rueck),(20,-6),(23,16),(29,-18,rueck),(36,-16)],pit=[(0,-10),(6,22),(12,-4),(20,2),(23,12),(29,-8),(36,-6)],r=[(0,0),(6,6),(12,-6),(23,8),(29,-8),(36,-6)],heb=[(0,30),(6,-14),(12,0),(23,24),(29,-8),(36,0)],gr=[(0,-10),(21,-10),(24,-46,aus),(30,60,rueck),(36,64)],w=[(0,-130),(21,-130),(24,-134),(30,124,ein),(36,130)],
          lx=[(0,120),(4,60),(7,200),(9,430,ein)],ly=[(0,420),(4,380),(7,700),(9,800,ein)],rx=[(0,1120),(4,1180),(8,1100),(13,980)],ry=[(0,420),(4,380),(8,760),(13,900)]);S['zy']=nach(S['Y']*.7+S['pit']*3,.2,.74,.6);S['zx']=nach(S['g']*8+S['yaw']*4,.16,.76,.9);return S,Rede('L7',N,8)
    S,R=einmal('a16',mach);v={k:x[g] for k,x in S.items()};s=R.s[g];im=linien(g//2,'#2f93a6','#7fd6da');b=Blatt(lw=3.3,ink=INK);b.push(380,30+v['Y'],1.06,0,612,1080,1/math.sqrt(v['st']),v['st']);zg=wackel(g,3)*(g>=30)
    li=dict(griff=v['gr']+zg) if g>=9 else dict(H=(v['lx'],v['ly']),hand='offen' if g<7 else 'halb')
    held3(b,dict(art='l',yaw=v['yaw']+2*s,pit=v['pit']-7*s,r=v['r'],m=R.m(g//2*2,4 if g<5 else 0),auf=R.auf(g),boese=1.1 if g>6 else -.2,zug=(max(-90,min(90,v['zx'])),max(-80,min(80,v['zy'])))),g=v['g']-2*s,heb=v['heb']+6*s,w=v['w'],glut=1.,links=li,rechts=dict(H=(v['rx'],v['ry']),hand='offen') if g<13 else 'huefte',
        nachher=lambda b,B:(b.push(punkt(B,612,846)[0]-612,punkt(B,612,846)[1]-846),b.fill([(500,770,1),(560,720,1),(660,716,1),(730,770,1),(740,880,1),(680,960,1),(560,966,1),(496,900,1)],'#a8e4fa',1.,a=150) if g<10 else splitter(b,612,840,g-8,20,26,8,s=32) if g<24 else None,b.pop()))
    b.pop();im=auf(im,b.a) if g>=4 else auf(im,blatt(lambda b:lennon2(b,KUGEL,900+g*14,180+g*g*52,.7+.34*g,1,-150.-g*70,-130.,.9,dict(m=2,auf=1.2,boese=-.8))))
    if 4<=g<12: im=auf(im,blatt(lambda b:staub(b,980,1070,g-4,20,900,3)))
    return licht(im,1010,880,(.12,.2,.35,.5,.75,1.0,1.3,1.6)[min(7,g-28)],5+g//2,(.3,.4,.55,.7,.85,1.,1.,1.)[min(7,g-28)],HEISS) if g>=28 else im
# ================================================= big
def a18(f):
    g=f if f<20 else f//2*2;N=48
    def mach(): S=spuren(N,y=[(0,820),(9,-70,aus),(14,26),(18,0),(48,0)],st=[(0,1.12),(8,1.06),(13,.96),(18,1.01),(24,1.),(48,1.)],yaw=[(0,6),(9,4),(16,20),(25,18),(33,-16,rueck),(48,-12)],pit=[(0,20),(8,-14),(14,-4),(25,-6),(31,14),(36,8),(48,12)],r=[(0,0),(10,-5),(17,5),(27,5),(34,-6,rueck),(48,-2)],g=[(0,0),(10,-4),(18,3),(27,4),(35,-7,rueck),(48,-9)],heb=[(0,20),(12,-8),(20,6),(48,0)],br=[(0,0),(24,.3),(34,1.),(48,1.1)],hx=[(0,540),(16,540),(24,360),(30,250,aus),(48,244)],hy=[(0,846),(16,846),(24,900),(30,960,aus),(48,962)]);S['zy']=nach(S['y']*.55+S['pit']*3,.14,.78,.7);S['zx']=nach(S['g']*8+S['yaw']*4,.14,.78,.9);return S
    S=einmal('a18',mach);v={k:x[g] for k,x in S.items()};im=ort('himmel').copy();im=auf(im,orte.wolken(-g*1.2-20)) if 0 else im
    def z(b): b.push(350,v['y']+24,1.03,0,612,1080,1/math.sqrt(v['st']),v['st']);held3(b,dict(art='l',yaw=v['yaw'],pit=v['pit'],r=v['r'],m=0 if g<40 else 3,boese=v['br'],blick=(3 if g<26 else -2,0 if g<26 else 6),zu=augen_zu(g,(22,)),zug=(max(-90,min(90,v['zx']))+5*math.sin(g*.5),max(-90,min(90,v['zy'])))),g=v['g'],heb=v['heb'],atem=4*math.sin(g*.25),w=130.,glut=1.,links=dict(griff=40) if g<17 else dict(H=(v['hx'],v['hy']),hand='halb' if g<24 else 'faust'),rechts='huefte');b.pop()
    im=auf(im,blatt(z,3.4));k=np.clip((np.arange(H,dtype=np.float32)-520)/560.,0,1)[:,None,None]*.42;im=(im*(1-k)+cv('#cfe6d4')*k).astype(np.uint8);im=auf(im,orte.wolken(-g*2.4));ru=(wackel(g,5) if g<14 else 0);im=auf(im,np.roll(ort('daecher'),int(ru),0));b=Blatt(lw=3.)
    for i in range(9): u=((g*9.+i*37)%700);vogel(b,430+u*1.7+i*22,590-u*.44+(i*53)%90,.62+.2*(i%3),g//2+i)
    im=auf(im,b.a);return licht(im,960,700,(.9,.7,.5,.3,.2,.1,0,0)[min(7,g)],9+g//2,(1.,.85,.7,.55,.4,.3,.2,.1)[g],HEISS) if g<8 else im
def a19(f):
    g=f//2*2;N=66
    def mach(): S=spuren(N,g=[(0,-4),(8,3),(16,-3),(24,8),(32,-2),(40,7),(48,-5),(56,4),(66,0)],y=[(0,0),(14,0),(20,-16),(26,-14),(32,-34),(40,-32),(66,-34)],kp=[(0,12),(12,4),(24,14),(36,6),(50,12),(66,2)],a=[(0,0),(26,0),(34,1,rueck),(66,1)],st=[(0,.96),(10,1.),(20,.97),(26,1.02),(32,.97),(40,1.),(66,.94)]);return S,Rede('I5',N,6)
    S,R=einmal('a19',mach);v={k:x[g] for k,x in S.items()};s=R.s[g];im=bg('von_oben').copy();sa=Blatt(lw=0);q=8*math.sin(g*.1);sa.fill([(-50,640+q),(300,560+q),(700,600),(1000,700-q),(1400,640),(1900,720+q),(1960,1100,1),(-60,1100,1)],'#26262c',line=0);im=auf(im,(cv2.GaussianBlur(sa.a,(0,0),14)*.55).astype(np.uint8))
    im=auf(im,(blatt(lambda b:b.oval(1000,520+v['y'],190,56,'#26262c'),0)*.5).astype(np.uint8));im=auf(im,(blatt(lambda b:(b.oval(970,530,230+g*.6,70+g*.2,'#9fd8f0'),b.oval(860,570,90,30,'#9fd8f0'),b.oval(1130,560,70,24,'#9fd8f0')),0)*.8).astype(np.uint8))
    zi=wackel(g,3.5);w1=math.sin(g*.7);w2=math.sin(g*.7+1.6);a=v['a'];ri=10*math.sin(g*1.6)*(1-a);A=(((230-40*a,560-80*a),(420-290*a+ri,640-290*a+w1*40*a),-20+170*a,*((1,) if a>.5 else ())),((780+80*a,560-80*a),(560+360*a-ri,640-280*a+w2*40*a),20+180*a,*((1,) if a>.5 else ())))
    def z(b): b.push(960+zi-540,520+v['y']+.5*380-1000,.50,0,540,1000,1/math.sqrt(v['st']),v['st']);b.c.save();neig(b,1.5,.62);b.biege(beuge(v['g'],540,900,560));ice(b,maul=maul_i('I5',g,6)*(.7+.5*R.l[g]),auge='traurig',warm=.55,schnee=.1,tropf=1+g//4,blick=(0,-5),kopf=v['kp']-5*s,arme=A);b.entbiege();b.c.restore();b.pop()
    im=auf(im,blatt(z,2.4));return auf(im,blatt(lambda b:(b.oval(1310,300,86,76,'#e0483c',1.),[b.fill([(1310,300,1),(1310+math.cos(a_)*86,300+math.sin(a_)*76,1),(1310+math.cos(a_+.52)*86,300+math.sin(a_+.52)*76,1)],'#f3ecdc',.6) for a_ in np.arange(0,6.28,1.047)],b.oval(1310,300,8,7,CRB,.8)),2.4))
def a20(f):
    g=f if f>=32 else f//2*2;N=48
    def mach(): S=spuren(N,k=[(0,1.30),(10,1.42),(24,1.46),(34,1.52),(48,1.56)],y=[(0,20),(8,66,aus),(13,48),(48,60)],yaw=[(0,-4),(7,-12),(12,8,rueck),(20,12),(28,-4),(34,-14,rueck),(48,-12)],pit=[(0,10),(5,2),(9,18),(13,8),(20,4),(27,14),(48,12)],r=[(0,0),(7,-5),(13,11,rueck),(21,9),(29,-4),(36,-8,rueck),(48,-7)],g=[(0,-4),(12,5),(22,6),(32,-6),(48,-10)],heb=[(0,0),(8,0),(13,40,rueck),(21,30),(27,0),(48,0)],br=[(0,-.5),(16,-.7),(26,-.2),(33,.9),(48,1.1)],fy=[(30,1500),(37,770,aus),(41,820),(48,806)],fr=[(30,-60),(37,-22,aus),(41,-32),(48,-34)]);S['zx']=nach(S['g']*8+S['yaw']*4,.12,.8,.9);S['zy']=nach(S['y']*.6+S['pit']*3,.14,.78,.8);return S,Rede('L8',N,6)
    S,R=einmal('a20',mach);v={k:x[g] for k,x in S.items()};s=R.s[g];im=bg('himmel').copy();im=cv2.warpAffine(im,np.float32([[1+.05*g/48.,0,-48*g/48.],[0,1+.05*g/48.,-20*g/48.]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    im=auf(im,blatt(lambda b:(b.push(360,v['y'],v['k'],0,612,500),held3(b,dict(art='l',yaw=v['yaw']+2*s,pit=v['pit']-7*s,r=v['r'],m=R.m(g//2*2,3),auf=R.auf(g),boese=v['br'],blick=(0,6),zu=augen_zu(g,(17,)),zug=(v['zx']+5*math.sin(g*.5),v['zy'])),g=v['g']-2*s,heb=v['heb']+6*s,atem=4*math.sin(g*.25),w=130.,glut=1.,links=dict(H=(300,1010),hand='faust'),rechts='huefte'),b.pop()),3.8));kk=np.clip((np.arange(H,dtype=np.float32)-620)/460.,0,1)[:,None,None]*.4;im=(im*(1-kk)+cv('#cfe6d4')*kk).astype(np.uint8);im=auf(im,orte.wolken(-g*2.6-60))
    if g>=30: im=auf(im,blatt(lambda b:finger(b,560+wackel(g,3)*(g>40),v['fy']+wackel(g,3,2)*(g>40),v['fr'],1.5),4.))
    return im
import inspect
exec(inspect.getsource(D.a21).replace("g=f//2*2","g=f",1).replace("x=spur([(0,240),(4,200),(6,470,ein),(8,560),(12,540)],g)","x=spur([(0,250),(4,196,io),(5,206),(6,470,ein),(9,566,aus),(13,536),(20,528)],g)+(wackel(g,4) if g<5 else 0)").replace("X,Y,R,k=(900,970,0.,.62)","X,Y,R,k=(900+wackel(g,7),970,0.,.62)"))
def mann3(b,x,y,k,g=0.,arm=None,blick=0,maul=0.,st=1.,schau='l'):
    b.push(x,y,k,0,0,40,1/math.sqrt(st),st);b.biege(beuge(g,0.,40.,700))
    if arm is not None: b.push(0,0,1.,arm,130,-370);b.fill([(120,-330,1),(200,-360),(268,-480),(280,-600,1),(228,-606,1),(200,-500),(150,-440),(90,-400,1)],'#f3ecdc',1.,sh=[([(150,-340,1),(250,-480,1),(270,-610,1),(300,-600,1),(290,-440,1),(180,-330,1)],'#b9b4a8')]);b.fill([(222,-600,1),(230,-660,1),(292,-664,1),(290,-596,1)],SK,sh=[([(262,-670,1),(258,-590,1),(300,-590,1),(300,-670,1)],SKS)]);z_=5*math.sin(arm*.6);b.fill([(246,-650,1),(262-z_,-790,1),(272-z_,-790,1),(270,-650,1)],CRB,.9);b.fill([(268,-650,1),(292+z_,-786,1),(302+z_,-782,1),(284,-648,1)],CR_,.9);b.pop()
    mann(b,0,0,1.,blick,maul,0,schau);b.entbiege();b.pop()
def a22(f):
    g=f if f<14 else f//2*2;N=58
    def mach(): S=spuren(N,y=[(0,520),(6,-46,aus),(9,18),(12,0),(58,0)],g=[(0,0),(6,-8),(12,8,rueck),(20,4),(28,-6),(36,10,rueck),(44,0),(50,8),(58,6)],st=[(0,1.1),(6,1.07),(9,.93),(13,1.01),(16,1.),(58,1.)],par=[(0,0),(6,-26,aus),(10,8),(14,0),(58,0)],lx=[(0,-120),(7,-250),(16,-250),(22,-190),(28,-120,aus),(34,-300,rueck),(46,-290),(58,-270)],ly=[(0,-400),(7,-760,aus),(16,-740),(22,-560),(28,-520),(34,-640,rueck),(46,-600),(58,-560)],rx=[(0,160),(8,230,rueck),(58,226)],ry=[(0,-420),(8,-960,rueck),(58,-930)],yaw=[(0,0),(10,-10),(24,10),(36,-12),(58,4)],zg=[(0,0),(58,0)]);S['bz']=nach(S['g']*4+S['y']*.2,.2,.7,.5);return S,Rede('V1',N,4)
    S,R=einmal('a22',mach);v={k:x[g] for k,x in S.items()};s=R.s[g];im=hg('laeden',60,120,1420,2.4,1+.05*g/58.);i=(g//2*2-4)//2;m=(0,.45,.95,0,.6)[ST['V1']['mund'][i]]*(.65+.6*R.l[g]) if 0<=i<len(ST['V1']['mund']) else 0;sch=26*math.sin(g*1.25)*(.25+R.l[g])
    def z(b):
        b.push(-180,-10,1.35);b.push(0,v['par']);wagen(b,840,1090,1.25,0.,1);b.pop();mann4(b,836,1152+v['y']+8*s,1.02,v['g']-3*s,10*s,dict(maul=min(1.,m),blick=(3,-9),braue=.9,yaw=v['yaw'],pit=-13-6*s,zu=augen_zu(g,(20,46)),bz=v['bz']+8*s),l=(v['lx']+sch*.6,v['ly']-26*s),r=(v['rx']+sch,v['ry']+abs(sch)*.4),st=v['st']+.03*s,werkzeug=lambda b:zange(b,abs(math.sin(g*1.25))*R.l[g]),oben=1);wagen(b,840,1090,1.25,0.,2);b.pop()
    return ton(auf(ton(im,'#8f98a8',.45),blatt(z,3.8)),'#c8ccd8',.35)
def a23(f):
    g=f if f<44 else f//2*2;im=bg('laeden').copy();SL=16;u=g-SL
    mx=spur([(0,1060),(4,1044,aus),(11,1440,lin),(14,1452,aus),(88,1452)],g);luft=spur([(0,0),(4,0),(7,150,aus),(11,0,ein),(SL,0),(SL+5,190,aus),(SL+10,0,ein),(88,0)],g);st=spur([(0,1.),(3,.90),(6,1.10),(11,.88,ein),(15,1.02),(SL,1.),(SL+3,1.10),(SL+10,.84,ein),(SL+14,1.05),(SL+18,1.),(88,1.)],g)
    im=auf(im,(blatt(lambda b:(b.oval(960,985,120+min(g,SL)*26,16+min(g,SL)*2.4,'#20242c'),b.oval(mx+10,990,150-luft*.3,18,'#20242c')),0)*.55).astype(np.uint8))
    G=spur([(0,0),(3,-10),(7,16),(11,-12),(15,0),(SL,0),(SL+5,8),(SL+10,-14,ein),(SL+16,4),(34,-13,rueck),(41,-12),(47,7),(70,8),(76,0),(82,-2),(88,-2)],g);wo=math.exp(-u/9.)*math.sin(u*.95)*5 if u>=0 else 0
    lx=spur([(0,-150),(4,-120),(7,-330,aus),(12,-150),(SL,-150),(SL+5,-360,aus),(SL+11,-170),(33,-160),(38,-190),(74,-180),(79,-290,rueck),(88,-286)],g);ly=spur([(0,-340),(4,-300),(7,-760,aus),(12,-420),(SL,-420),(SL+5,-820,aus),(SL+11,-330),(33,-330),(74,-330),(79,-520,rueck),(88,-512)],g);rx=spur([(0,170),(7,330,aus),(12,190),(SL,190),(SL+5,360,aus),(SL+11,190),(36,186),(74,180),(79,290,rueck),(88,286)],g);ry=ly
    le=luft/190.;be=(((110+30*le,-luft*.0-40*le),(150+20*le,-190-30*le)),((-104-50*le,-20*le),(-150-40*le,-190-10*le))) if le>.05 else None
    au=(2,-9) if g<3 or 46<=g<74 else (-9,5) if g<46 else (0,1);pit=spur([(0,-14),(4,0),(33,12),(41,12),(47,-15,io),(73,-15),(77,0,io),(88,2)],g);yaw=spur([(0,0),(10,-10),(34,-18),(46,-4),(73,-4),(78,6),(88,6)],g);mau=.0 if g<2 else .95 if g<SL+13 else .12 if g<74 else 0.
    def z(b):
        if g<4: mann4(b,mx,975,.70,G,0,dict(maul=mau,blick=au,pit=pit,yaw=yaw,braue=1.),l=(lx,ly),r=(rx,ry),st=st)
        if g<SL: wagen(b,960+wackel(g,3)*(g>8),990,.92)
        else: wagen(b,960,1000,.92,.80 if g>SL+2 else .9)
        y=spur([(0,-1000),(SL-6,-360),(SL,800,ein),(SL+4,744,aus),(SL+8,800,ein),(SL+11,786,aus),(SL+13,800,ein),(88,800)],g);b.push(0,0,1.,wo,960,980);muenze(b,960,y,360,104,86);b.pop()
        if g>=4: mann4(b,mx,985-luft,.70,G,(30 if 78<=g else 0)+luft*.1,dict(maul=mau,blick=au,pit=pit,yaw=yaw,braue=1. if g<76 else .2,zu=augen_zu(g,(36,)) if g<82 else (.55 if g<84 else 1. if g<86 else .5),bz=10*math.sin(g*.9)*math.exp(-max(0,g-26)/8.)),l=(lx,ly),r=(rx,ry),st=st,beine=be)
        if u>=0: q=u;py=700-q*62+q*q*2.6;py<1010 and (b.push(1130+q*9,py,.5,q*19.),b.fill([(-180,40,1),(-120,-40),(0,-90,1),(120,-40),(180,40,1),(90,20),(0,40,1),(-90,20)],'#e0483c',1.,sh=[([(0,-90,1),(-60,30,1),(0,40,1),(60,30,1)],'#f3ecdc'),([(110,-60,1),(120,60,1),(200,60,1)],'#8f2a2a')]),b.pop())
    im=auf(im,blatt(z,3.6))
    if 0<=u<26: im=auf(im,blatt(lambda b:(staub(b,960,1000,u,34,900,4,('#d3cdb8','#8f8a78')),splitter(b,960,900,u+2,20,34,7,'#e0483c','#8f2a2a',26))))
    return ton(im,'#c8ccd8',.3)
SH2={}
ONES={'a1','a3','a4','a6','a7','a8','a9','a10','a11','a13','a14','a15','a16','a17','a18','a20','a21','a22','a23','a12'}
KAM2=dict(a12=[(0,16,(1.42,560,640),(1.42,640,640),io),(18,27,(1.42,640,640),(1.,960,540),io),(40,66,(1.,960,540),(1.05,1200,520),io)],a13=[(0,34,(1.,960,540),(1.16,1000,580),io),(35,40,(1.16,1000,580),(1.,960,540),aus)],a18=[(4,48,(1.10,960,470),(1.,960,540),io)],a19=[(0,66,(1.,960,540),(1.30,980,450),io)],a23=[(34,88,(1.,960,540),(1.24,1340,560),io)],a8=[(0,26,(1.32,980,720),(1.32,960,410),io),(26,58,(1.32,960,410),(1.08,960,500),io)],a1=[(56,126,(1.,960,540),(1.24,1330,470),io)])
STOSS2={('a1',6):12,('a1',20):13,('a1',33):16,('a1',75):8,('a4',49):9,('a7',22):9,('a9',24):26,('a10',49):7,('a13',42):13,('a15',16):19,('a16',5):13,('a17',14):22,('a18',9):10,('a21',6):18,('a23',16):25,('a24',34):8,('a24',40):16}
def frame(t):
    for fn,n in D.SHOTS:
        nm=fn.__name__;a=D.AB[nm]
        if a<=t<a+n:
            f=t-a;fn=globals().get(nm,fn);neu=fn.__module__=='__main__' or fn.__module__=='demo2';q_=f if nm in ONES else f//2
            if D._l2.get('k')!=(a,q_): D._l2['k'],D._l2['im']=(a,q_),weich(fn(f))
            im=D._l2['im'];sh=(0,0)
            for (m_,t0),q in ({**D.STOSS,**STOSS2} if not neu else STOSS2).items():
                if m_==nm and 0<=f-t0<9: q=q*(1-(f-t0)/9.)**1.5;sh=((-1)**f*q*.6,(1 if f%2 else -1)*q)
            K=KAM2.get(nm) if neu else D.KAM.get(nm);z,cx,cy=(1.,960.,540.)
            if K: D.KAM['_']=K;z,cx,cy=D.kamera('_',f)
            if z<=1.001 and sh==(0,0): return im
            if sh!=(0,0): z=max(z,1.03)
            cx=min(max(cx,W/2/z),W-W/2/z);cy=min(max(cy,H/2/z),H-H/2/z);return cv2.warpAffine(im,np.float32([[z,0,W/2-z*cx+sh[0]],[0,z,H/2-z*cy+sh[1]]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
if __name__=='__main__':
    TD=D.TD
    if sys.argv[1]=='all':
        n=N_=D.N;ps=[];Q=[(i*n//6,(i+1)*n//6,TD+f'neu_{i}.mp4') for i in range(6)]
        while Q or ps:
            while Q and len(ps)<2: q=Q.pop(0);ps.append(subprocess.Popen([sys.executable,__file__,'teil',str(q[0]),str(q[1]),q[2]]))
            ps[0].wait();ps.pop(0)
        open(TD+'l2.txt','w').write(''.join(f"file 'neu_{i}.mp4'\n" for i in range(6)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',TD+'l2.txt','-c','copy',TD+'bild2.mp4'],check=True)
    elif sys.argv[1]=='teil': p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE);[p.stdin.write(np.ascontiguousarray(frame(t)).tobytes()) for t in range(int(sys.argv[2]),int(sys.argv[3]))];p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);L=[]
        for q in sys.argv[2:]:
            n_,*t=q.split(':');T=[int(t[0])] if len(t)<2 else range(int(t[0]),int(t[1]),int(t[2]) if len(t)>2 else 2)
            for t in T: x=np.ascontiguousarray(cv2.resize(frame(D.AB[n_]+t),(w,w*9//16),interpolation=cv2.INTER_AREA));cv2.putText(x,f'{n_}:{t}',(6,16),0,.5,(255,40,40),1,16);L.append(x)
        q=1920//w
        while len(L)%q: L.append(L[0]*0)
        cv2.imwrite('/tmp/da.jpg',np.vstack([np.hstack(L[i:i+q]) for i in range(0,len(L),q)])[...,::-1],[1,88])
