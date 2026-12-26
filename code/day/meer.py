"""meer.py: the sea. It's a dog, and it's the moon's. python3 meer.py -> /tmp/meer.jpg
What it's made of: a brush line with fish in it (L, R: where it goes and how thick), a head, ears that are breaking waves, a tail that's another one"""
from ort import *
WA,WAD,WAH='#2CACE4','#1A7CC6','#86E0F6';FO,FOD='#FFFFFF','#BFE6F6';NAS='#1B2468'
M0=dict(head=(0.,-330.),k=1.,tilt=0.,ohr=.8,lid=(.1,.1),px=.4,py=0.,pr=1.,brow=0.,w=0.,mund='zu',J=1.,z=1.,ball=0.,froh=0,L=None,R=None,pf=((-40.,0.),(60.,0.)),schw=(-330.,-120.,-2.2,1.),wedel=0.,wf=.8,fisch=4,schaum=1.,schatten=1,hb=1)
OU=[(-46,-72),(-104,-74),(-122,-8),(-104,52)];OO=[(-46,-78),(-84,-138),(-58,-196),(-6,-204)]
def schaumlinie(G,P,r=12.,t=0.,cl=FO,v=.10):
    """foam along a line of points"""
    P=np.array([p[:2] for p in P],float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(1,int(d[-1]/(r*1.7)));o=[]
    for i in range(n+1): u=i*r*1.7;x=np.interp(u,d,P[:,0]);y=np.interp(u,d,P[:,1]);k=r*(.72+.42*sin(i*2.3+t*v)*sin(i*.7+t*.05));o.append((ell(x,y,k*1.15,k),cl))
    G.group(o)
def ball(G,x,y,r=40.,a=0.,sx=1.,sy=1.):
    c=G.c;c.save();c.translate(x,y);c.scale(sx,sy);c.rotate(math.degrees(a));G.group([(ell(0,0,r,r),'#FFFFFF')],[(poly([(0,0)]+[polar((0,0),k*2*pi/6+j*2*pi/36,r*1.2) for j in range(7)]),'#F22E4E' if k%4==0 else '#FFC72E') for k in(0,2,4)]);G.fill(ell(0,0,r*.2,r*.2),'#FFFFFF');c.rotate(-math.degrees(a));p=ell(0,0,r,r);G.clip(p,lambda:G.fill(poly([(-r*2,-r*2),(-r*.5,-r*2),(-r*.62,0),(-r*.1,r*.7),(r,r*1.1),(-r*2,r*2)]),'#6A3AA0',.28));G.fill(ell(r*.36,-r*.5,r*.2,r*.13,.6),'#FFFFFF');c.restore()
def fischchen(G,x,y,s=1.,cl='#FF8A3A',cd='#D9602A',a=0.,t=0,auge=True):
    w=.28*sin(t*.7+x);G.group([(move(ell(0,0,26,14),x,y,a,s),cl),(move(poly([(-20,0),(-44,-16+20*w),(-40,20*w),(-44,16+20*w)]),x,y,a,s),cl)],[(move(R4(-60,3,100,30),x,y,a,s),cd)]);auge and (G.fill(move(ell(13,-3,5,5.6),x,y,a,s),'#FFFFFF'),G.fill(move(ell(14.4,-3,2.4,3),x,y,a,s),TIN))
def meerkopf(G,q,t):
    c=G.c;c.save();c.translate(*map(float,q['head']));c.rotate(math.degrees(q['tilt']));k=q['k'];c.scale(k,k);o=(q['ohr']+1)/2.
    def ohr(dx,dy,near,s=1.):
        P=[(lerp(a[0],b[0],o)*s+dx+(4*sin(t*.3+i) if i else 0),lerp(a[1],b[1],o)*s+dy) for i,(a,b) in enumerate(zip(OO,OU))];cl=WA if near else WAD;G.group([(tube(P,[26,34,28,15]),cl)],[(tube([add(p,(-9,9)) for p in P],[18,24,20,10]),WAD if near else mixc(WAD,NAS,.3))]);e=P[3];d=P[2];an=atan2(e[1]-d[1],e[0]-d[0]);G.group([(ell(*polar(e,an+b,u),r,r),FO) for b,u,r in((-1.3,16,15),(-.4,18,18),(.5,17,17),(1.4,16,13),(0,0,17))],[(ell(*add(e,(-12,14)),22,20),FOD)])
    ohr(76,-4,False,.92);m=q['mund'];J={'hechel':1.,'offen':1.35,'bell':1.7}.get(m,0.)*q['J']
    if J>.05:                                                    # its jaw, and a tongue that never fits in there
        G.group([(blob([(-20,34),(60,30),(158,28,0),(150,48+44*J),(92,64+56*J),(20,60+30*J),(-20,56)]),WAD)]);G.group([(blob([(44,34,0),(160,24,0),(148,40+38*J),(96,50+50*J),(60,46+34*J)]),'#7A1238')])
        z=q['z'];z>0 and G.group([(tube([(84,44+24*J),(130,44+34*J),(158+18*z,56+44*J+34*z+6*sin(t*1.1)),(152+16*z,70+50*J+72*z+9*sin(t*1.1))],[24,24,24,22]),'#FF7A9A')],[(tube([(90,46+24*J),(132,48+34*J),(158+18*z,60+44*J+34*z+6*sin(t*1.1))],[3,3,2]),'#D9486A')])
    P=[(-96,34),(-96,-46),(-40,-102),(38,-92),(84,-46),(150,-34),(184,0),(164,34),(96,48),(40,62),(-40,74)];G.group([(blob(P),WA)],[(blob([(-140,-140,0),(-60,-140),(-62,-40),(-30,20),(60,40),(200,32),(200,120,0),(-140,120,0)]),WAD),(blob([(70,-40),(130,-32),(168,-6),(130,-16),(84,-24)]),WAH)])
    G.group([(ell(166,-16,26,20),NAS)]);G.fill(ell(172,-24,8,5),'#8FA0F0')
    if m in('zu','smile'): G.line([(166,14),(120,34),(74,30),(56,12 if m=='smile' else 24)],7.,NAS,(.5,.5))
    elif m=='traurig': G.line([(166,20),(128,22),(92,34),(78,50)],7.,NAS,(.5,.5))
    elif m=='ball': ball(G,150,46,46,t*0.+.4);G.group([(blob([(56,18,0),(120,26),(168,12),(172,24),(120,44),(70,40)]),WA)])
    G.group([(ell(x,y,r,r*.92),FO) for x,y,r in((-52,-92,19),(-22,-108,22),(12,-108,23),(42,-94,16),(-2,-94,20))],[(ell(-10,-80,60,14),FOD)])
    a,b=22,29
    for i,(ex,ey) in enumerate(((66,-44),(14,-42))):
        l=q['lid'][1-i]
        if l>=.95 or q['froh']: G.line([(ex-20,ey+8),(ex,ey-12),(ex+20,ey+8)] if q['froh'] else [(ex-20,ey),(ex,ey+9),(ex+20,ey)],8.,NAS,(.5,.5))
        else: E=ell(ex,ey,a,b);G.fill(E,'#FFFFFF');u,v=ex+q['px']*9,ey+q['py']*12;G.clip(E,lambda:(G.fill(ell(u,v,12*q['pr'],15*q['pr']),NAS),G.fill(ell(u+4,v-6,4.6,5),'#FFFFFF'),G.fill(poly([(ex-40,ey-90),(ex+40,ey-90),(ex+40,ey-b+2*b*l+q['w']*(12 if i else -12)),(ex-40,ey-b+2*b*l-q['w']*(12 if i else -12))]),WAD)))
        br=q['brow'];(br or q['w']) and G.line([(ex-18,ey-38-br-q['w']*(9 if i else -9)),(ex+18,ey-38-br+q['w']*(9 if i else -9))],9.,'#1560AA',(.6,.6),sm=False)
    ohr(0,0,True);c.restore()
def meer(c,q,t=0,S=1.,tint=None,tk=0.):
    q={**M0,**q};G=Fl(c,S,tint,tk);k=q['k']
    if q['L'] is None:                                           # it sits
        hx,hy=q['head'];q['L']=[(-330,-30),(-250,-84),(-130,-120),(-10+hx*.3,-190),(-10+hx*.75,hy*.62),(hx-20*k,hy+30*k)];q['R']=[40,96,126,112,86,64*k]
    if q['R'] is None: q['R']=[40,96,126,112,90,68*k]
    L,R=q['L'],q['R'];s=q['schw']
    if s:
        a=s[2]+q['wedel']*.55*sin(t*q['wf']);l=s[3];P=[(s[0],s[1])]+[add((s[0],s[1]),rot((x*l,y*l),a)) for x,y in((70,14),(130,0),(170,-44),(150,-86))];G.group([(tube(P,[44*l,40*l,34*l,26*l,15*l]),WA)],[(tube([add(p,(-10,12)) for p in P],[34*l,30*l,24*l,18*l,9*l]),WAD)]);e=P[-1];G.group([(ell(*polar(e,b,17*l),r*l,r*l),FO) for b,r in((0,17),(1.2,18),(2.4,19),(3.6,17),(4.8,16))]+[(ell(*e,18*l,18*l),FO)],[(ell(e[0]-12*l,e[1]+14*l,24*l,18*l),FOD)])
    def pfote(p,near):
        x,y=p[:2];h=p[2] if len(p)>2 else -150;cl=WA if near else WAD;G.group([(tube([(x-34,y+h),(x-6,y-60),(x,y-20)],[46,36,30]),cl)],[(tube([(x-54,y+h),(x-24,y-60),(x-20,y-10)],[34,24,18]),WAD)] if near else ());G.group([(ell(x-22+i*22,y-11,17,14),FO) for i in range(3)],[(R4(x-60,y-8,120,20),FOD)])
    pf=q['pf'];pf and pfote(pf[0],False)
    Q=spline(L,16.);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];r=np.interp(d/(d[-1]+1e-9),np.linspace(0,1,len(R)),R);T_=np.gradient(Q,axis=0);T_/=np.hypot(*T_.T)[:,None]+1e-9;N_=np.stack([T_[:,1],-T_[:,0]],1);B=tube(L,R);G.group([(B,WA)],[(tube([(p[0]-.34*x,p[1]+.52*x) for p,x in zip(L,R)],[x*.78 for x in R]),WAD)])
    up=Q+N_*(r*.72)[:,None];len(up)>8 and G.line([tuple(p) for p in up[4:-6:3]],13.,WAH,(.2,.2))
    if q['fisch']:
        def f():
            for i in range(q['fisch']): u=(t*.0032*(1+.3*(i%3))+i/q['fisch'])%1.;j=int(u*(len(Q)-1));p=Q[j]+N_[j]*r[j]*(.45*sin(i*2.4+t*.05));fischchen(G,p[0],p[1],.72,'#7FDCF4','#5AC2EA',atan2(T_[j][1],T_[j][0]),t,False)
        G.clip(B,f)
    if q['schaum']: schaumlinie(G,[tuple(p) for p in (Q+N_*(r*.98)[:,None])[2:-9]],13.*q['schaum'],t)
    len(pf or ())>1 and pfote(pf[1],True);j=max(0,len(Q)-1-int(q.get('hbo',62)*k/16.));p=Q[j];h0,h1=add(p,N_[j]*r[j]*.98),add(p,-N_[j]*r[j]*.98)
    if q['hb']: G.line([h0,add(p,T_[j]*22*k),h1],20.*k,'#FFC72E',(1,1));G.group([(ell(p[0]+T_[j][0]*30*k-N_[j][0]*r[j]*.45,p[1]+T_[j][1]*30*k-N_[j][1]*r[j]*.45+16*k,17*k,17*k),'#FFE88A')])          # its collar. there's a small moon on it
    meerkopf(G,q,t);return (float(p[0]),float(p[1]))
def flach(c,x0,x1,y,t=0,S=1.,tint=None,tk=0.,y1=1500,h=0.,cl=(WA,WAD),r=13.,amp=6.):
    """the sea when it lies there and you'd think nothing of it. h: a swelling somewhere"""
    G=Fl(c,S,tint,tk);X=np.arange(x0,x1+30,30);Y=[y+amp*sin(x*.012+t*.10)+amp*.6*sin(x*.031-t*.07) for x in X];G.fill(poly([(x0,y1)]+list(zip(X,Y))+[(X[-1],y1)]),cl[0]);G.fill(poly([(x0,y1)]+[(x,v+54+10*sin(x*.02+t*.06)) for x,v in zip(X,Y)]+[(X[-1],y1)]),mixc(cl[0],cl[1],.45));G.fill(poly([(x0,y1)]+[(x,v+130+12*sin(x*.014-t*.05)) for x,v in zip(X,Y)]+[(X[-1],y1)]),cl[1]);r and schaumlinie(G,list(zip(X,Y)),r,t);return lambda x:float(np.interp(x,X,Y))
def spritz(c,x,y,d,n=16,v=22.,seed=1,s=1.,cl=(FO,WAH),a0=-pi+.3,a1=-.3,S=1.,tint=None,tk=0.):
    """water that flies. d: pictures since"""
    if not 0<=d<30: return
    G=Fl(c,S,tint,tk);R=random.Random(seed)
    for i in range(n): a=R.uniform(a0,a1);w=v*R.uniform(.5,1.2);X,Y=x+cos(a)*w*d,y+sin(a)*w*d+.95*d*d;r=R.uniform(7,20)*s*(1-d/34.);G.fill(ell(X,Y,r*.8,r),cl[i%2])
def leine(G,P,t=0,w=10.):
    """the leash. it's what the moonlight on the water is, when you look at it properly"""
    G.line(P,w,'#FFE9A0',(1,1));Q=spline(P,24.);[G.fill(move(ell(0,0,13,4.5),float(Q[i][0]),float(Q[i][1]),atan2(Q[min(len(Q)-1,i+1)][1]-Q[i-1][1],Q[min(len(Q)-1,i+1)][0]-Q[i-1][0])),'#FFFFFF') for i in range(1,len(Q)-1) if (i*3+t//3)%7<2]
def pfahl(G,x,y,s=1.,knoten=1,gross=0.):
    """the post on the beach"""
    G.group([(R4(x-20*s,y-230*s,40*s,230*s),'#FFFFFF')],[(R4(x-30*s,y-(230-k*62)*s,60*s,31*s),'#F22E4E') for k in range(4)]+[(R4(x-22*s,y-240*s,14*s,260*s),mixc('#7A5FC8','#FFFFFF',.35),.45)]);G.group([(ell(x,y-232*s,28*s,15*s),'#FFC72E')])
    if knoten: g=1+gross*1.6;[G.group([(ell(x+u*s*g,y-(150+v*g)*s,a*s*g,b*s*g,an),'#FFE9A0')],[(ell(x+(u-6)*s*g,y-(150+v*g-8)*s,a*s*g,b*s*g,an),'#E8C060')]) for u,v,a,b,an in((0,0,34,12,.1),(0,16,33,11,-.1),(24,4,24,14,.9),(26,20,20,12,-.7))]
UF=lambda wl:[(3000,612),(wl+980,640),(wl+470,690),(wl+190,760),(wl,860),(wl-130,980),(wl-210,1200)]
def strand(c,t,wl=800.,S=1.,h=0.,nacht=0.,leer=0.,tint=None,tk=0.,hinten=None,boote=True,k0=-1100):
    """the beach. wl: where the water ends, in front. leer: 1 it's gone"""
    G=Fl(c,S,tint,tk);himmel(G,h,k0,3100)
    if nacht>0: c.drawRect(skia.Rect.MakeLTRB(k0,-900,3100,1400),G.pt('#1A2A78',nacht));R=random.Random(6);[Pic(c).fill(ell(R.uniform(-300,2300),R.uniform(-300,560),z,z),'#FFFFFF',nacht*(.5+.5*sin(t*.15+i))) for i in range(70) for z in(R.choice((2.4,3.2,4.4)),)]
    hinten and hinten(c);N=lambda a:mixc(a,'#2A3496' if a in('#FFE6B4','#FFDDA0') else '#1B2F86',nacht*(.74 if a in('#FFE6B4','#FFDDA0') else .62));G.fill(R4(k0,600,4200,900),N('#FFE6B4'));G.fill(blob([(k0,1500,0),(k0,930),(500,980),(1300,900),(2100,960),(3100,900),(3100,1500,0)]),N('#FFDDA0'))
    if leer>0:                                                   # what's usually under it
        G.fill(poly([(k0,600),(3100,600)]+[(float(p[0]),float(p[1])) for p in spline(UF(max(wl,800.)),30.)]+[(k0,1200)]),N('#D9AE7A'));[G.fill(ell(x,y,a,a*.16),N('#C2905E')) for x,y,a in((-200,720,160),(260,680,130),(90,850,180),(600,760,150),(520,930,170),(900,672,110),(-300,960,190),(1250,644,90))];[G.fill(ell(x,y,a,a*.2),N('#7FD4F2')) for x,y,a in((330,820,90),(-60,780,60),(720,700,50))]
    if leer<1:
        P=[(p[0],p[1]) for p in UF(wl)];E=spline(P,26.);e=[(float(x),float(y)+4*sin(x*.03+t*.12)) for x,y in E];G.fill(poly([(k0,600),(3100,600)]+e+[(k0,1200)]),N(WA));G.fill(poly([(k0,600),(3100,600)]+[(x-90-(y-600)*.12,y-14) for x,y in e]+[(k0,1200)]),N(mixc(WA,WAD,.45)));G.fill(poly([(k0,600),(2300,600)]+[(x-420-(y-600)*.3,y-20) for x,y in e[6:]]+[(k0,1200)]),N(WAD));R=random.Random(2)
        [G.fill(R4(x_,606+i*6.,b_,4+i*.06),N('#7FD6F0'),.8) for i in range(34) for x_,b_ in((R.uniform(k0,1700)+8*sin(t*.06+i),R.uniform(40,170)),) if x_+b_<np.interp(606+i*6.,[p[1] for p in UF(wl)],[p[0] for p in UF(wl)])-60];schaumlinie(G,e[4:],12.,t,N('#FFFFFF'))
    G.fill(R4(k0,597,4200,7),N('#BFEFFA'))
if __name__=='__main__':
    def a(c):
        G=Fl(c);G.fill(R4(0,0,1920,1080),'#7FD4F2');G.fill(R4(0,860,1920,300),'#FFE6B4')
        for x,s,q in((420,.9,dict(mund='hechel',wedel=1.)),(1040,.9,dict(mund='traurig',ohr=1.,lid=(.2,.2),py=.3,head=(20.,-300.),pr=1.3)),(1640,.9,dict(mund='ball',ohr=-.6,head=(20.,-350.),wedel=1.))): c.save();c.translate(x,900);c.scale(s,s);meer(c,q,8);c.restore()
        c.save();c.translate(1290,940);c.scale(1.2,1.2);pip(c,dict(yaw=-.6,px=-.6,mouth='offen'),3);c.restore()
    def b(c):
        G=Fl(c);G.fill(R4(0,0,1920,1080),'#7FD4F2');G.fill(R4(0,860,1920,300),'#FFE6B4');flach(c,-20,800,840,5)
        c.save();c.translate(900,0);c.scale(.9,.9);meer(c,dict(L=[(-700,900),(-420,760),(-160,640),(120,560),(360,560),(560,470)],R=[120,130,118,104,88,64],head=(610.,430.),mund='hechel',ohr=.2,z=1.,pf=((420.,800.,-170),(620.,740.,-200)),schw=None,tilt=-.1),4);c.restore()
        c.save();c.translate(300,560);c.scale(.8,.8);meerkopf(Fl(c),{**M0,'head':(0.,0.),'mund':'bell','ohr':-1.},3);c.restore();c.save();c.translate(1560,330);c.scale(.8,.8);meerkopf(Fl(c),{**M0,'head':(0.,0.),'mund':'zu','ohr':1.,'froh':1},3);c.restore()
        c.save();c.translate(1500,930);c.scale(.30,.30);meer(c,dict(mund='hechel',wedel=1.,fisch=0),8);c.restore();ball(Fl(c),1700,880,46)
    def d(c): strand(c,5,900,nacht=.85);pfahl(Fl(c),1180,900);mond(c,1400,300,170,5,lid=(.4,.4),mouth='smile');c.save();c.translate(620,900);h=meer(c,dict(mund='hechel'),5);c.restore();leine(Fl(c),[(620+h[0],900+h[1]),(900,900),(1180,750)],5)
    def e(c): strand(c,5,900,leer=1.);pfahl(Fl(c),1180,900)
    cv2.imwrite('/tmp/meer.jpg',np.vstack([np.hstack([board(a),board(b)]),np.hstack([board(d),board(e)])])[::2,::2],[1,92])
