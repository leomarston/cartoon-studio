"""VRUMM, second drawing: an old upright vacuum cleaner. Enamel hood = upper jaw, two headlamps = eyes with metal lids, rubber bumper = lips, bristle roller = tongue, ribbed rubber neck, cloth bag = lungs and belly, bendy pole, cable = tail.
Origin on the ground under the big wheel, looks to the right. The head is placed with hx,hy (hinge of the jaw), hr."""
from ink import *
EN,ENL,END='#5F9E95','#8CC4B8','#3F756E';GU,GUL,GUD='#55515F','#7C7889','#37333F';RU,RUL='#2B2732','#4A4553';BA,BAD,BAL='#8F3B3F','#6C2A31','#B25A55';CR,CRD='#EBDDBE','#C2AE86';LA='#F3D14F';BR,BRD='#E9D7A6','#B7995C';MO='#2A1020'
VB=dict(hx=70.,hy=-62.,hr=0.,jaw=.06,look=(.4,.2),pup=1.,lid=(.36,.36),lida=(.30,.30),low=0.,lamp=1.,bag=1.,bagx=0.,bagsway=0.,pole=0.,wheel=0.,sx=1.,sy=1.,lean=0.,tail=None,plug=True,spin=0.,dizzy=0.,roll=0.,inside=(),nk=1.,nd=0.,tongue=0.,snarl=0.,rear=0.)
HS=1.16                                                      # the head is the biggest thing about him
BSC=.84
LASTIN=[None]                                                # where the last thing in the bag was drawn (own coordinates)
def rot(L,a,ox=0,oy=0,s=1.): ca,sa=cos(a),sin(a);return [(ox+(q[0]*ca-q[1]*sa)*s,oy+(q[0]*sa+q[1]*ca)*s,*q[2:]) for q in L]
def ell(x,y,rx,ry=None,n=12,a=0.): ry=rx if ry is None else ry;return rot([(rx*cos(t),ry*sin(t)) for t in np.linspace(0,2*pi,n,endpoint=False)],a,x,y)
def wheel(P,x,y,r,a):
    P.shape(ell(x,y,r),RU);P.shape(ell(x,y,r*.60),CR,P.w*.8);P.shape(ell(x,y,r*.20),GU,P.w*.7)
    for i in range(3): t=a+i*2*pi/3;P.line([(x+cos(t)*r*.26,y+sin(t)*r*.26),(x+cos(t)*r*.52,y+sin(t)*r*.52)],P.w*.8,(0,0))
def plug(P,x,y,a,s=1.):
    T=lambda L:rot(L,a,x,y,s);[P.shape(T([(30,q-4,0),(54,q-4,0),(54,q+4,0),(30,q+4,0)]),GUL,P.w*.7) for q in(-10,11)];P.shape(T([(-16,-8),(6,-20),(32,-21,0),(32,21,0),(6,20),(-16,8)]),CR)
def cablep(P,L,w=11.): X=cr(L,False);P.stroke(X,w+P.w*1.7,False);P.stroke(X,w,False,col=GU)
def eye(P,p,x,y,r,i,far):
    P.shape(ell(x,y,r+8),GUL,P.w);X=P.shape(ell(x,y,r),LA if p['lamp']>.5 else '#77717E',P.w*.85);lk=p['look']
    def ins():
        if p['dizzy']: P.fill(ell(x,y,r),'#FBEFC0');P.stroke(np.array([(x+cos(t+p['spin'])*t*r/11.,y+sin(t+p['spin'])*t*r/11.) for t in np.linspace(.4,11,46)]),P.w*.9,False);return
        if p['lamp']<=.5: P.line([(x-r*.5,y-r*.1),(x-r*.1,y-r*.55)],P.w*1.2,(.3,.3),GUL);return
        pr=r*.30*p['pup'];px,py=x+lk[0]*(r-pr),y+lk[1]*(r-pr*1.2)
        if pr>.8: P.fill(ell(px,py,pr*.85,pr*1.35),INK);0
        l,la=p['lid'][i],p['lida'][i]
        if l: yy=y-r+2*r*l;q=[(x-r*1.6,y-r*1.8,0),(x+r*1.6,y-r*1.8,0),(x+r*1.6,yy+la*r*1.6,0),(x,yy-3),(x-r*1.6,yy-la*r*1.6,0)];P.fill(q,END);P.line([q[4][:2],q[3],q[2][:2]],P.w*1.15,(0,0))
        if p['low']: yy=y+r-2*r*p['low'];q=[(x-r*1.6,y+r*1.8,0),(x+r*1.6,y+r*1.8,0),(x+r*1.6,yy+4,0),(x,yy-6),(x-r*1.6,yy+4,0)];P.fill(q,END);P.line([q[4][:2],q[3],q[2][:2]],P.w,(0,0))
    P.clip(X,ins)
def head(P,p,x,y,a):
    """hinge at (x,y); the hood reaches 300 to the right"""
    j=p['jaw'];op=-.62*j;hz=lambda L:[(q[0]*HS,q[1]*HS,*q[2:]) for q in L];U=lambda L:rot(hz(L),a+op*.62,x,y);D=lambda L:rot(hz(L),a-op*.55,x,y);c=P.c;sn=p['snarl']
    # inside of the mouth
    ub,db=U([(286,4)])[0],D([(280,16)])[0]
    I_=P.shape([(*U([(-6,8)])[0],0),(*U([(120,10)])[0],),(*U([(282,6)])[0],0),((ub[0]+db[0])/2-26*min(1,j*2),(ub[1]+db[1])/2),(*D([(276,14)])[0],0),(*D([(120,14)])[0],),(*D([(-6,12)])[0],0)],MO)
    def ins():
        if j>.12:                                            # the roller with its spiral of bristles: a tongue
            m=((U([(118,10)])[0][0]+D([(118,14)])[0][0])/2,(U([(118,10)])[0][1]*.35+D([(118,14)])[0][1]*.65));r=(16+34*min(1,j))*HS;P.shape(ell(m[0],m[1],r*1.9,r*.86,a=a+.05),'#A5323F',P.w*.8)
            for i in range(7): t=(i/7.+p['roll'])%1;q=-r*1.8+t*r*3.6;hh=r*.80*math.sqrt(max(0,1-(q/(r*1.9))**2));P.stroke(np.array(rot([(q-7,-hh),(q+3,0),(q+9,hh)],a+.05,*m)),P.w*1.1,False,col=BR)
    P.clip(I_,ins)
    # comb teeth
    for i in range(9): X=36+i*28;h=(30+6*(i%2))*(.45+.55*min(1,j*2.5))*(1+.2*sn);P.shape(U([(X-11,-2,0),(X+11,-2,0),(X+7,h*.75),(X+1,h,0),(X-6,h*.75)]),CR,P.w*.75)
    for i in range(8): X=48+i*28;h=(24+6*((i+1)%2))*(.30+.70*min(1,j*2.5));P.shape(D([(X-10,20,0),(X+10,20,0),(X+6,18-h*.7),(X,14-h,0),(X-6,18-h*.7)]),CR,P.w*.75)
    # lower lip: rubber bumper
    P.shape(D([(-22,2),(8,14),(140,18),(262,12),(292,10),(302,26),(290,42),(150,50),(10,46),(-22,32)]),RU);P.line(D([(20,36),(140,39),(270,32)]),P.w*.8,(.2,.3),RUL)
    # hood
    H=P.shape(U([(-34,-6),(-46,-52),(-16,-104),(44,-130),(112,-128),(180,-102),(244,-58),(290,-20),(300,2),(284,14),(140,14),(-10,20)]),EN)
    P.clip(H,lambda:(P.fill(U([(-60,-14),(60,-22),(180,-16),(320,-14,0),(320,40,0),(-60,40,0)]),END),P.shape(U([(206,-96),(222,-86),(178,-26),(150,-14),(150,-30),(176,-52)]),CR,P.w*.7) if 0 else None))
    P.stroke(P.pts(U([(-42,-14),(60,-22),(180,-16),(294,-12)]),False),P.w*.8,False,(.05,.1));P.line(U([(196,-70),(226,-52),(250,-34)]),P.w*.9,(.3,.4));P.line(U([(182,-58),(212,-40),(236,-24)]),P.w*.9,(.3,.4))
    P.stroke(P.pts(U([(-34,-6),(-46,-52),(-16,-104),(44,-130),(112,-128),(180,-102),(244,-58),(290,-20),(300,2),(284,14)]),False),P.w,False,(0,0))
    if sn: [P.line(U([(176+i*26,-92+i*15),(190+i*26,-100+i*17),(206+i*26,-92+i*18)]),P.w*.95,(.4,.4)) for i in range(3)]
    # hinge
    P.shape(ell(x,y+4,25),GUL,P.w*.9);P.line([(x-10,y-2),(x+10,y+11)],P.w*.9,(0,0))
    # lamps on stalks
    for i,(ex,ey,r) in ((1,(132,-164,33)),(0,(66,-172,42))): q=U([(ex,ey)])[0];b=U([(ex+2,ey+r+22)])[0];P.shape([(q[0]-12,q[1]),(q[0]+12,q[1]),(b[0]+18,b[1]+3),(b[0],b[1]+10),(b[0]-18,b[1]+3)],GU,P.w*.9);eye(P,p,q[0],q[1],r*HS,i,i==1)
    return U,D
HEADS={'side':head}                                         # heads.py adds '34' and 'low'
def cub(a,b,c,d,n=11): return [tuple((1-t)**3*a[k]+3*t*(1-t)**2*b[k]+3*t*t*(1-t)*c[k]+t**3*d[k] for k in(0,1)) for t in (i/(n-1) for i in range(n))]
def neck(P,A,B,a,k=1.,nd=0.,bulge=None):
    """ribbed rubber from the motor to the back of the hood"""
    D=hypot(B[0]-A[0],B[1]-A[1]);L=max(34.,D*.42)*k;Q=cub(A,(A[0]+L*.7,A[1]-L*.55),(B[0]-cos(a+nd)*L,B[1]-sin(a+nd)*L),B);n=len(Q);W=[78-12*sin(pi*i/(n-1)) for i in range(n)]
    if bulge is not None: W=[w*(1+.9*math.exp(-((i/(n-1)-bulge)/.10)**2)) for i,w in enumerate(W)]
    X=P.pts(Q,False,6);Y,l=even(X,5.,False);m=len(Y);P.tube(Q,W,RU,ends=(True,True));d=np.gradient(Y,axis=0);ln=np.hypot(d[:,0],d[:,1])+1e-9;nx,ny=d[:,1]/ln,-d[:,0]/ln;w=np.interp(np.linspace(0,1,m),np.linspace(0,1,n),W)*.5;c_=max(3,int(l/25))
    for i in range(1,c_): j=int(m*i/c_);q=[(Y[j][0]+nx[j]*w[j],Y[j][1]+ny[j]*w[j]),(Y[j][0]+d[j][0]/ln[j]*9,Y[j][1]+d[j][1]/ln[j]*9),(Y[j][0]-nx[j]*w[j],Y[j][1]-ny[j]*w[j])];P.stroke(cr(q,False),P.w*.8,False,(.1,.1),RUL)
def vac(c,x,y,s=1.,w=4.6,flip=1,rotb=0.,seed=0,**k):
    p={**VB,**k};c.save();c.translate(x,y);c.rotate(math.degrees(rotb));c.scale(s*flip,s);P=Pen(c,w/s,None,seed);sx,sy,ln=p['sx'],p['sy'],p['lean'];B=lambda L:[(q[0]*sx*BSC-ln*q[1]*BSC,q[1]*sy*BSC,*q[2:]) for q in L]
    # pole and grip
    pb=p['pole'];S=[];a0=-pi/2-.30;px,py=B([(-70,-150)])[0]
    for i in range(9): S.append((px,py));a_=a0-pb*(i/8.)**1.2;px+=cos(a_)*45;py+=sin(a_)*45
    top=S[-1];ta=atan2(S[-1][1]-S[-2][1],S[-1][0]-S[-2][0])
    if p['tail'] is not None: cablep(P,[top]+[tuple(q) for q in p['tail']]);p['plug'] and plug(P,*p['tail'][-1][:2],atan2(p['tail'][-1][1]-p['tail'][-2][1],p['tail'][-1][0]-p['tail'][-2][0]))
    # bag: hangs from the pole, breathes
    g=p['bag'];u,v=S[6],S[0];mx,my=(u[0]+v[0])/2,(u[1]+v[1])/2;dx,dy=v[0]-u[0],v[1]-u[1];L=hypot(dx,dy);ux,uy=dx/L,dy/L;nx,ny=-uy,ux
    if nx>0: nx,ny=-nx,-ny
    G=lambda t,o:(u[0]+ux*L*t+nx*o,u[1]+uy*L*t+ny*o+p['bagsway']*o*.4);b=lambda o:o*(.30+.85*g)
    bag=[(*G(-.04,10),0),G(.06,b(38)),G(.26,b(84)),G(.50,b(128)),G(.72,b(142)),G(.92,b(118)),G(1.05,b(66)),(*G(1.10,4),0),G(.86,-b(20)-4),G(.55,-b(26)-4),G(.22,-b(16)-4)]
    P.stroke(cr(S,False),15+P.w*1.8,False);P.stroke(cr(S,False),15,False,col=GUL)
    X=P.shape(bag,BA);light2(c,X,BAD,'#B8615A',.55,.55,(16,-14),(-7,6));P.stroke(X,None,True)
    def ins():
        for o in(.30,.62): P.stroke(cr([G(-.02,8),G(.25,b(84)*o),G(.55,b(136)*o),G(.85,b(130)*o),G(1.08,b(30)*o)],False),P.w*.8,False,(.1,.1),BAD)
        for kind,t,o,r in p['inside']:
            q=G(t,b(o));LASTIN[0]=q;
            if kind=='him': m_=math.sin(t*40);[P.shape(rot([(-10,4),(-15,-30),(-4,-66),(8,-32),(9,4)],sg*.26+.10*m_,q[0]+sg*r*.36,q[1]-r*.66,r/44.),BAL,P.w*.7) for sg in(-1,1)]                 # somebody with ears, from inside against the cloth
            P.shape(ell(q[0],q[1],r,r*.86,a=ta),BAL,P.w*.7,line=False);P.stroke(cr(ell(q[0],q[1],r,r*.86,a=ta),True),P.w*.7,True)
            if kind=='btn': P.stroke(cr(ell(q[0],q[1],r*.70,r*.60,a=ta),True),P.w*.6,True,col=BAD);[P.fill(ell(q[0]+sg*r*.22,q[1]+sg*r*.16,r*.12,r*.12,8),BAD) for sg in(-1,1)];P.line([(q[0]-r*1.1,q[1]+r*.3),(q[0]-r*1.7,q[1]+r*1.0)],P.w*.7,(.2,.6),BAD);P.line([(q[0]+r*1.0,q[1]+r*.5),(q[0]+r*1.5,q[1]+r*1.2)],P.w*.7,(.2,.6),BAD)
    P.clip(X,ins);P.shape(rot([(-13,-13),(3,-13),(7,-2),(7,9),(-13,11)],0,*G(.50,b(76))),BAL,P.w*.7);[P.line([(G(.50,b(76))[0]+q,G(.50,b(76))[1]-13),(G(.50,b(76))[0]+q-1,G(.50,b(76))[1]-19)],P.w*.6,(0,0)) for q in(-9,-2,4)]
    q=S[6];P.tube([(q[0]-nx*14,q[1]-ny*14),(q[0]+nx*20,q[1]+ny*20)],(13,13),GU);P.tube([S[7],top,(top[0]+cos(ta)*34,top[1]+sin(ta)*34),(top[0]+cos(ta-.5)*72,top[1]+sin(ta-.5)*72)],(22,26,26,22),RU)
    # motor
    wheel(P,*B([(46,-22)])[0],22*BSC,p['wheel']*1.8)
    hx,hy,hr=p['hx'],p['hy'],p['hr'];p.get('nohead') or neck(P,B([(38,-104)])[0],(hx-22*cos(hr)+44*sin(hr),hy-22*sin(hr)-44*cos(hr)),hr,p['nk'],p['nd'],p.get('bulge'))
    M=P.shape(B([(-128,-48),(-138,-104),(-108,-158),(-48,-182),(18,-170),(56,-130),(66,-78),(58,-40),(-40,-30)]),GU);light2(c,M,GUD,GUL,.45,.6,(14,-16),(-2,6));P.stroke(M,None,True);P.clip(M,lambda:P.fill(B([(-150,-66),(80,-66),(80,-10),(-150,-10)]),GUD))
    for i in range(4): P.line(B([(-22+i*17,-138),(-16+i*17,-112)]),P.w*1.1,(.2,.2))
    P.stroke(cr(B([(-137,-72),(-40,-64),(64,-70)]),False),P.w*.8,False,(.05,.05));
    if p.get('nowheel'): q_=B([(-74,-46)])[0];P.shape(ell(*q_,13),GUD,P.w*.9);P.tube([(q_[0]-2,q_[1]),(q_[0]-20,q_[1]+5)],(11,10),GUL)
    else: wheel(P,*B([(-74,-46)])[0],47*BSC,p['wheel'])
    U,D=(None,None) if p.get('nohead') else HEADS[p.get('hd','side')](P,p,hx,hy,hr);c.restore();return U,D
if __name__=='__main__':
    T=[(-330,-380),(-420,-160),(-520,-24),(-800,-14)]
    POS=[dict(tail=T,lamp=0,lid=(0,0),jaw=.0,bag=.45),dict(tail=T,hx=150,hy=-330,hr=.42,jaw=.75,bag=1.15,pole=-.25,look=(.6,.5),snarl=1.,lean=.10),
     dict(tail=[(-560,-420),(-760,-300),(-1000,-200)],plug=False,hx=170,hy=-130,hr=-.05,jaw=1.1,bag=.9,pole=.55,lean=.22,look=(.8,.1),snarl=1.,wheel=1.,bagsway=.2,nk=1.),dict(tail=T,hx=150,hy=-70,hr=.18,jaw=.55,dizzy=1.,lid=(0,0),bag=.5,pole=.9,inside=(('d',.75,60,34),))]
    F=[]
    for i,q in enumerate(POS): fr=Frame('#C9B27C');fr.c.drawPath(circle(900,985,520,44),fillp('#A48D5A'));vac(fr.c,820,985,1.42,6.,seed=i,**q);F.append(fr.arr())
    sheet(F,'vrumm2.png',2,960)
