"""Episode 2, "The Cord". Scenes S (second half) and T: smaller, smaller, and nobody says anything (beats 22, 23). By B. python3 knot2.py s5:0-44 ... -> /tmp/acts_s5.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from knot import *
def tube_(c,pts,wd,w=8.,rib=46.,pinch=None):
    """a hose. wd = how thick; pinch=(index 0..1, how thin)"""
    N=cr(pts,False,10);m=len(N);u=np.linspace(0,1,m);W_=np.full(m,float(wd))
    if pinch: W_*=1-(1-pinch[1])*np.exp(-((u-pinch[0])/.05)**2)
    d=np.gradient(N,axis=0);l=np.hypot(d[:,0],d[:,1])+1e-9;n=np.c_[-d[:,1],d[:,0]]/l[:,None];A,B=N+n*W_[:,None]*.5,N-n*W_[:,None]*.5;P=Pen(c,w);c.drawPath(topath(np.vstack([A,B[::-1]])),fillp(RU));P.stroke(A,w,False);P.stroke(B,w,False);g=0.
    for i in range(2,m-2):
        g+=l[i]
        if g>rib: g=0.;q=N[i]+d[i]/l[i]*W_[i]*.16;P.stroke(cr([tuple(A[i]),tuple(q),tuple(B[i])],False),w*.8,False,(.08,.08),col='#575064')
    return N
def headL(c,x,y,s,w,rot=0.,**k): c.save();c.translate(x,y);c.scale(-s,s);c.rotate(rot);HEADS['34'](Pen(c,w/s,None,1),{**VB,'pup':1.,'lida':(0,0),'low':0.,'snarl':0.,**k},0,0,0.);c.restore()
def s5(v):
    """v 0..48. Near, from the side. His mouth on his own hose. The hum goes up. One bend less. One bend less. One bend less"""
    cam3=Cam((900,170,-1500),(1500,330,-700),1010,2);fr,c=low3(cam3,things=(('lamp',900,-260,1.1),('pot',2620,-340,1.)));n=step(v,[(0,0),(12,1),(22,2),(32,3),(42,3)]);d=max([0]+[(1.,.5,.2)[(v-a)//2] for a in(12,22,32) if 0<=v-a<6]);q=hum(v,3.+2.*n)
    H=(760.,560.,400.,290.)[n]*(1+.08*d);W_=(1500.,1240.,1060.,930.)[n];Y0=890.;c.drawPath(topath(ellp(860,Y0+80,620,44,30)),fillp('#3A1D14',.45))
    P=Pen(c,9.);P.shape([(170,Y0+40,0),(150,Y0-160),(210,Y0-420),(290,Y0-500),(330,Y0-470),(380,Y0-520),(430,Y0-440),(480,Y0-240),(470,Y0+40,0)],'#8F3B3F')
    x=W_-240.+q;y=Y0-104
    pts=[(560,Y0-30),(690,Y0-10),(800,Y0-24),(870,Y0-120-.10*H),(840,Y0-.55*H),(900,Y0-.86*H),(.5*(900+W_),Y0-H),(W_-10,Y0-.84*H),(W_+70,Y0-.50*H),(W_+20,Y0-min(140.,.30*H)),(W_-110,Y0-62),(W_-215,Y0-60)]
    tube_(c,pts,132,9.,40.,(.16,.55-.10*n))
    P.shape([(400,Y0+64,0),(390,Y0-90),(440,Y0-150),(560,Y0-150),(630,Y0-90),(640,Y0+64,0)],GU);[P.line([(470+i*30,Y0-90),(470+i*30,Y0-50)],7.,(.2,.2)) for i in range(4)];[(P.shape(ell(g,Y0+62,54,54,n=20),RU),P.shape(ell(g,Y0+62,26,26,n=14),'#EBDDBE')) for g in(450,590)]
    headL(c,x-60*n*.0,y+10,1.62*(1-.03*n),9.,rot=-4,jaw=.30-.05*n,look=(.55,.75) if v<30 else (-.9,-.1),lid=(.34+.10*n,.30+.10*n) if v not in(40,41) else (1.,1.),lida=(.25,-.25),pup=.8)
    if n>=1: [drop(c,x+40+90*i,y-430+60*i+200*(((v+i*7)%18)/18.)**2,2.4) for i in range(n)]
    if d>=.5: hits(c,760,Y0-20,90,170,(1.0,1.6,2.2,2.8),12)
    vignette(c,WARM,.6);return fr.arr()
def s6(v):
    """v 0..88. From the front, over his own neck. The cheeks go in, the lamps move together. One rivet looks round for help. Nearly! Nearly - and then he has to breathe. Once more. The rivet has had enough. Ping"""
    cam3=Cam((1500,150,-1500),(-1100,360,-1330),1050,-2);fr,c=low3(cam3);T=[(0,0.),(6,.25),(12,.45),(20,.66),(30,.86),(38,.97),(40,1.02),(42,-.55),(44,-.80),(50,-.70),(52,.80),(54,1.12),(56,1.0),(66,1.10),(80,1.16)];u=step(v,T);br=42<=v<52;q=hum(v,2.+5.*max(0.,u));x,y,s=960.,880.,1.50
    lk=(0.,.75) if v<14 else (0.,.2) if v<38 else (0.,-.4) if br else (0.,.3) if v<62 else (.95,.1) if v<76 else (0.,.2);o=1. if br else max(.20,1.-.72*max(0.,u))
    c.drawPath(topath(ellp(x,y+110,460-60*u,44,30)),fillp('#3A1D14',.5))
    face(c,x+q,y+30,s,.40 if br else -.2,((o,lk,.6),(o,lk,.6)),puff=-1.25*max(0.,u) if not br else .6,squash=1.-.05*u if not br else 1.14,rivet=0.,rr=(1.-.10*max(0.,u),1.-.10*max(0.,u)))
    # his own neck, right across the picture, and his teeth in it
    if not br:
        Y=y-250*s*.98+20*s+34;tube_(c,[(-120,Y+190),(200,Y+150),(560,Y+40),(960+q,Y+12),(1360,Y+40),(1720,Y+150),(2040,Y+190)],150,9.,44.,(.5,max(.28,.80-.45*u)));P=Pen(c,7.)
        for i in range(9): X=x+q+(i-4)*46*(1-.16*max(0.,u));h=(48+14*(i%2));P.shape([(X-20,Y-54,0),(X+20,Y-54,0),(X+12,Y-54+h*.7),(X,Y-54+h,0),(X-12,Y-54+h*.7)],'#EBDDBE')
    else:                                                        # hhhhhh
        tube_(c,[(-120,1120),(300,1090),(960,1150),(1620,1090),(2040,1120)],170,9.,44.);[dash(c,x+cos(a)*560,y-240+sin(a)*330,x+cos(a)*330,y-240+sin(a)*200,12,WIND,.85) for a in(-2.9,-2.5,.4,.0,-.3,2.7,3.1)]
    # the rivet, the right one. It turns its slot: to the left, to the right. Then it leaves
    P=Pen(c,8.);RX,RY=x+300*s*(1-.12*max(0.,u))+q,y+30-258*s*(1-.05*u);r=38.
    sl=step(v,[(0,.7),(22,-.5),(26,1.5),(30,.7),(56,-.6),(60,1.6),(63,.7)]);out=step(v,[(0,0.),(20,4.),(30,10.),(40,0.),(54,12.),(60,20.),(64,28.)])
    if v<66: P.shape(ell(RX+out,RY,r,r,n=18),'#8E899C');P.line([(RX+out-cos(sl)*24,RY-sin(sl)*24),(RX+out+cos(sl)*24,RY+sin(sl)*24)],8.,(0,0))
    else:
        W=[(RX,RY),(1880,300),(1100,30),(60,420),(420,1000),(620,900),(760,1000)];k=(v-66)/2.;i=min(5,int(k));pa,pb=W[i],W[i+1]
        c.drawPath(topath(ellp(RX,RY,24,24,14)),fillp('#1A0E16'))
        if k<6: f=.75;px,py=pa[0]+(pb[0]-pa[0])*f,pa[1]+(pb[1]-pa[1])*f;dash(c,pa[0],pa[1],px,py,12,'#FFF1D0',.9);P.shape(ell(px,py,r*1.1,r*1.1,n=16),'#8E899C');P.line([(px-20,py-12+8*(i%2)),(px+20,py+12-8*(i%2))],8.,(0,0));i<4 and hits(c,pb[0],pb[1],30,80,np.linspace(.3,2*pi+.3,7)[:-1],10)
        else: ti=(.35,.8,.5,.95,1.)[min(4,int(k)-6)];P.shape(ell(760,1010,r*1.2,r*1.2*(1.2-ti),n=18),'#8E899C');P.line([(740,1008),(780,1012)],8.,(0,0))
    if u>.6 and not br: [drop(c,x+(-420,440)[i],470+40*i+260*(((v+i*9)%20)/20.)**2,3.) for i in range(2)]
    vignette(c,WARM,.65);return fr.arr()
def knotball(c,x,y,s,v=0,look=(0,0),o=(1.,1.),pup=.8,wheels=(1,1,1,1),sq=1.,w=6.,bagk=1.,steam=False,rr=(1.,1.)):
    """what he has made of himself: a ring of hose, his own teeth in it, two lamps that touch each other, and a bag like a rucksack. About 300 wide at s=1"""
    c.save();c.translate(x,y);c.scale(s*(2-sq),s*sq);P=Pen(c,w/s)
    for i,(a,b) in enumerate(((-96,0),(-34,8),(40,8),(98,0))):
        if wheels[i]: P.shape(ell(a,-10+b,19,19,n=14),RU);P.shape(ell(a,-10+b,8,8,n=10),'#EBDDBE')
    X=P.shape([(-150,-150),(-176,-220),(-150,-290*bagk),(-118,-300*bagk),(-104,-324*bagk),(-86,-300*bagk),(-68,-326*bagk),(-50,-300*bagk),(-20,-300*bagk),(20,-250),(10,-150)],'#8F3B3F');P.fill([(-60,-140,0),(-30,-220),(-50,-310),(40,-310,0),(40,-140,0)],'#6C2A31',.8,X);P.stroke(X,None,True)
    A=np.linspace(0,2*pi,30,endpoint=False);P.shape([(158*cos(a),-104+100*sin(a)) for a in A],RU);[P.line([(112*cos(a),-104+62*sin(a)),(136*cos(a+.05),-104+82*sin(a+.05)),(156*cos(a),-104+98*sin(a))],w/s*.7,(.1,.1),'#575064') for a in np.linspace(.2,2*pi+.2,17)[:-1]]
    H=P.shape([(-112,-66,0),(-122,-120),(-104,-178),(-54,-208),(0,-214),(54,-208),(104,-178),(122,-120),(112,-66,0),(56,-76),(0,-80),(-56,-76)],EN);P.clip(H,lambda:P.fill([(-140,-92),(-56,-100),(0,-104),(56,-100),(140,-92),(140,-40,0),(-140,-40,0)],END));P.stroke(H,None,True)
    for i in range(7): X=-78+i*26;P.shape([(X-11,-78-2*(3-abs(i-3)),0),(X+11,-78-2*(3-abs(i-3)),0),(X+6,-60),(X,-50-4*(i%2),0),(X-6,-60)],'#EBDDBE')
    for sg in(-1,1): P.shape(ell(sg*116,-74,13,13,n=12),GUL) if sg<0 else P.fill(ell(sg*116,-74,8,8,n=10),'#1A0E16')     # one rivet is missing
    for i,(a,r) in enumerate(((-41,42),(40,37))): r*=rr[i];P.shape([(a-12,-214+0,0),(a+12,-214,0),(a+16,-196,0),(a-16,-196,0)],GU);lampf(P,c,a,-214-r,r,o[i],look,pup)
    c.restore()
    if steam:
        for i in range(4): u=((v+i*4)%16)/16.;puffy(c,x+(-176,160,-200,180)[i]*s+30*u*s*(1 if i%2 else -1),y-(240+150*u)*s,(16+26*u)*s,u,i,col='#F4F0EA',sh='#CFC8C4',w=5.)
def s7(v):
    """v 0..44. Far. Large. Medium. Small. And behind him somebody goes on pushing something that doesn't go any more"""
    cam3=Cam((700,210,-2500),(1500,330,-900),1050,-3);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));q=hum(v,4.);Y=960.;n=0 if v<10 else 1 if v<20 else 2 if v<30 else 3
    push_(c,360,Y+30,1.35,v)
    # the pole: his hand is somewhere up there and pushes; the pole bends
    b=step(v,[(0,20.),(10,60.),(20,110.),(30,150.)]);P=Pen(c,9.);X0=760.
    top=(X0-30,-40);bot=((820,560),(820,640),(850,720),(880,790))[n];L=[top,((top[0]+bot[0])/2-b+q,(top[1]+bot[1])/2),bot];P.stroke(cr(L,False),34.,False);P.stroke(cr(L,False),20.,False,col='#575064')
    z=max([0]+[(1.,.4)[(v-a)//2] for a in(10,20,30) if 0<=v-a<4])
    if n==0: mon(c,900+q,Y,1.45,1,0,w=6.,**{**EMPTY,'tail':[(-430,-440),(-560,-600),(-640,-900)],'hd':'34','hx':150,'hy':-150,'hr':.4,'jaw':.05,'bag':1.2,'pole':-.1,'look':(-.3,.8),'pup':.8,'lid':(.3,.3),'lida':(.2,-.2),'sx':.94,'sy':1.04,'lips':('clench',1.)})
    else: S=(0,2.55,1.85,1.2)[n]*(1+.10*z);c.drawPath(topath(ellp(1000,Y+10,190*S,18*S,26)),fillp('#3A1D14',.5));knotball(c,1000+q,Y+4,S,v,(-.4,.4) if v<38 else (0.,.2),((.55,.55),(.45,.45),(.4,.4),(.62,.62))[n],.8,sq=1-.14*z,w=6.5,steam=n>=2)
    if z>=.4: hits(c,1000,Y-150*(0,2.55,1.85,1.2)[max(1,n)],240,360,np.linspace(.2,2*pi+.2,11)[:-1],13)
    vignette(c,WARM,.6);return fr.arr()
def s8(v):
    """v 0..34. The floor, near. The wheels go in. One. One. One. The last one doesn't want to. It looks to the left. It looks to the right. All right"""
    fr=Frame('#9A6440');c=fr.c;c.drawRect(skia.Rect(-10,-10,1930,300),fillp('#5F7180'));[c.drawRect(skia.Rect(i*300-80,-10,i*300+70,300),fillp('#6A7D8C')) for i in range(8)];c.drawRect(skia.Rect(-10,230,1930,330),fillp('#4F6070'));Pen(c,8.).stroke(np.array([(-10.,330.),(1930.,330.)]),8.,False)
    for i in range(9): c.drawPath(topath(np.array([(960+(i-4)*250,334),(966+(i-4)*250,334),(966+(i-4)*560,1090),(956+(i-4)*560,1090)],float)),fillp('#6B4028'))
    q=hum(v,4.);G=900.;T=(4,8,12,24);dn=sum(v>=a for a in T);sink=(0,8,16,24,86)[dn];c.drawPath(topath(ellp(960,G+30,720,50,30)),fillp('#3A1D14',.5));c.save();c.translate(q,0)
    P=Pen(c,11.)
    for i,(x,t) in enumerate(((420,4),(780,8),(1140,12),(1500,24))):
        k=0. if v<t else (.45,.9,1.)[min(2,(v-t)//2)];a=math.radians(100*k)*(-1 if x<960 else 1)
        if i==3 and v<t: a=(0.,-.22,.22,-.05)[0 if v<14 else 1 if v<18 else 2 if v<22 else 3]
        if k<1.:
            ox,oy=x,G-150+sink;wx,wy=ox+sin(a)*150,oy+cos(a)*150;P.tube([(ox,oy-20),((ox+wx)/2,(oy+wy)/2),(wx,wy-20)],(54,46,44),GU,ends=(False,False));P.shape(ell(wx,wy-2,84,84,n=24),RU);P.shape(ell(wx,wy-2,40,40,n=16),'#EBDDBE')
            if i==3 and 12<=v<24: lx=(0,-14,14,0)[0 if v<14 else 1 if v<18 else 2 if v<22 else 3];[P.fill(ell(wx+g*14+lx,wy-6,7,9,n=8),INK) for g in(-1,1)]              # the hub looks round. Two screws are enough for that
            else: [P.fill(ell(wx+g*14,wy-2,6,6,n=8),'#575064') for g in(-1,1)]
        if t<=v<t+4: hits(c,x,G-90+sink,90,160,(-2.7,-2.1,-1.0,-.4),12)
    # the underside: hose, enamel, teeth from below
    Y=G-150+sink;X=P.shape([(-60,-60,0),(1980,-60,0),(1900,Y-120),(1700,Y-20),(1300,Y+22),(960,Y+30),(620,Y+22),(220,Y-20),(20,Y-120)],RU);[P.line([(160+i*180,Y-190-10*(4-abs(4.5-i))),(180+i*180,Y-80),(160+i*180,Y+8+4*(4-abs(4.5-i)))],9.,(.1,.1),'#575064') for i in range(10)]
    P.shape([(300,-60,0),(1620,-60,0),(1580,Y-300),(1200,Y-250),(960,Y-240),(720,Y-250),(340,Y-300)],EN)
    c.restore();vignette(c,WARM,.6);return fr.arr()
def s9(v):
    """v 0..60. From the ceiling. A very small round thing on a very large floor. It hums like a wasp in a glass. The two come. Fluff would like to touch it. Better not"""
    fr,c=topfloor();q=hum(v,4.);k=.46;x,y=980.,540.;P=Pen(c,6.);j=hum(v+1,2.)
    Pen(c,5.).stroke(np.array([(-60.,y+30+j),(x-190,y+10-j)]),17.,False);Pen(c,5.).stroke(np.array([(-60.,y+30+j),(x-190,y+10-j)]),8.,False,col='#4B4757')
    P.shape([(x-200+q,y-40),(x-170+q,y-92),(x-90+q,y-100),(x-40+q,y-40),(x-40+q,y+40),(x-90+q,y+100),(x-170+q,y+92),(x-206+q,y+40)],'#8F3B3F');a,b,th=ringtop(c,1.,k,x=x+q,y=y,wd=170.);hoodat(c,x+6+q,y+4,.25,.42,((.6 if v>=20 else 0.,.3),),pup=.6,o=1.,w=6.)
    [Pen(c,4.).stroke(np.array([(x+cos(g)*(236+16*((v//2+i)%2))+dx,y+sin(g)*(214+16*((v//2+i)%2))+dy) for dx,dy in((-sin(g)*-34,cos(g)*-34),(cos(g)*14,sin(g)*14),(-sin(g)*34,cos(g)*34))]),5.,False,(.2,.2),col='#5C3622') for i,g in enumerate(np.linspace(.3,2*pi+.3,9)[:-1])]
    fx,fy=step(v,[(0,(1980.,900.)),(4,(1840.,860.)),(8,(1700.,810.)),(12,(1560.,760.)),(40,(1590.,772.))]);mx,my=step(v,[(0,(2040.,560.)),(6,(1880.,560.)),(10,(1720.,552.)),(14,(1560.,548.)),(18,(1450.,544.)),(42,(1500.,548.))]);ra=math.atan2(y-fy,x-fx)-pi/2
    c.drawPath(topath(ellp(fx+36,fy+46,140,112,20)),fillp('#3A1D14',.35))
    arm_=step(v,[(0,0.),(24,.4),(28,.72),(34,.80),(38,.25),(40,0.)])
    if arm_: hx,hy=fx+(x+210-fx)*arm_,fy+(y+70-fy)*arm_;P.tube([(fx-60,fy-40),((fx+hx)/2,(fy+hy)/2-20),(hx,hy)],(34,28,24),FU,ends=(False,False));P.shape(ell(hx,hy,24,22,n=12),FU);[P.shape(ell(hx-22+6*abs(i),hy+i*15,13,8,n=8),FU) for i in(-1,0,1)]
    fluff_top(c,fx,fy,7.,rot=ra,s=1.3,earsd=step(v,[(0,.2),(12,-.5),(38,-1.1),(44,-.3)]),sw=0.)
    c.save();c.translate(mx,my);Q=Pen(c,6.);__import__('above').fuzz(Q,0,0,60,54,11,5,(1,4,7),FU,.3);Q.shape([(20,-10),(66,-22,0),(26,14)],FU);Q.shape(ell(-46,4,17,34,n=14),'#D0A24A');[Q.fill(ell(-50,4+g,4,5,n=8),INK) for g in(-10,10)];c.restore()
    vignette(c,WARM,.6);return fr.arr()
SHOTS=[('s5',48),('s6',88),('s7',44),('s8',34),('s9',60)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
