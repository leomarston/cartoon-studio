"""paw.py: "It wants to play". Night, a marble, somebody big. python3 paw.py paint; python3 paw.py 480 0 24 60 -> /tmp/pw.jpg; 'all' -> /home/claude/test/paw.mp4"""
from chase import *
from cat import *
from slip import marble
from night import poly,GRN
MOON,AMB=np.array([1.42,1.10,.80],np.float32),np.array([.37,.26,.215],np.float32)
# ================================================================== the two places, painted by day; the moon comes afterwards
def inside(A):
    R=random.Random(5);A.wash([(-20,-20,0),(1940,-20,0),(1940,520,0),(-20,520,0)],'#CDBE98',.9,.35,0,size=380);A.flat([(-20,470,0),(1940,470,0),(1940,522,0),(-20,522,0)],'#EDE6D2',.9);A.wash([(-20,520,0),(1940,520,0),(1940,1100,0),(-20,1100,0)],'#D2A67C',.95,.3,.2,size=260)
    A.wash([(1180,120,0),(1400,120,0),(1400,500,0),(1180,500,0)],'#8A6A50',.8,.3,.3)
    E=[]
    for i in range(-14,18): E.append(((960+i*66,522),(960+i*300,1100)));R.random()<.5 and A.wash([(960+i*66,522,0),(1026+i*66,522,0),(1260+i*300,1100,0),(960+i*300,1100,0)],R.choice(('#B98C64','#DDB287','#A87C58')),.5,.4,.3,size=100)
    def ln(L):
        for a,b in E: L([a,b],2.6,.8)
        for i in range(26): x=R.uniform(-200,2100);y=R.choice((560,610,680,770,900,1020));k=(y-VY_)/600;L([(x,y),(x+66+230*(y-522)/578,y)],2.4,.7)
        L([(-10,470),(1940,470)],2.6);L([(-10,522),(1940,522)],3.);L([(1180,-10),(1180,470)],3.);L([(1400,-10),(1400,470)],3.);L([(1206,300),(1206,440),(1374,440),(1374,300)],2.2,.6)
        for x in(300,430,560): L([(x,-10),(x,470)],2.,.4)
    return ln
VY_=440
def outside(A):
    R=random.Random(8);A.wash([(-20,-20,0),(1940,-20,0),(1940,610,0),(-20,610,0)],'#CDBE98',.9,.4,0,size=380);A.flat([(-20,540,0),(1940,540,0),(1940,612,0),(-20,612,0)],'#EDE6D2',.9);A.wash([(-20,610,0),(1940,610,0),(1940,1100,0),(-20,1100,0)],'#D2A67C',.95,.3,.2,size=260);J=[]
    for a,b in zip((610,640,682,736,804,890,996),(640,682,736,804,890,996,1110)):
        x=-R.uniform(0,400)
        while x<1940: n=x+R.uniform(360,900);J.append((x,a,b));R.random()<.6 and A.wash([(x,a,0),(n,a,0),(n,b,0),(x,b,0)],R.choice(('#B98C64','#DDB287','#A87C58')),.5,.4,.3,size=110);x=n
    def ln(L):
        for y in(640,682,736,804,890,996): L([(-10,y),(960,y+1),(1940,y)],2.4+(y-600)/260,.8)
        for x,a,b in J: L([(x,a),(x-6,b)],2.4+(a-600)/300,.8)
        L([(-10,540),(1940,540)],2.6);L([(-10,610),(1940,610)],3.)
        for i in range(6):
            for k in range(18): x=30+k*112+(i%2)*56;y=30+i*88;L([(x-7,y+12),(x-2,y+3),(x+2,y-8)],1.8,.4);L([(x-1,y),(x+9,y-3)],1.7,.4)
    return ln
def paint():
    from night import pnt
    cv2.imwrite(T_+'p_in.png',pnt(inside,61));cv2.imwrite(T_+'p_out.png',pnt(outside,62))
PI_=[[(330+a*520-b*90,548+b*66,0),(780+a*520-b*90,548+b*66,0),(690+a*520-b*90,604+b*66,0),(240+a*520-b*90,604+b*66,0)] for a in(0,1) for b in(0,1)]     # the window on the floor, seen from under there
PO=[[(610+a*410-b*110,650+b*150,0),(970+a*410-b*110,650+b*150,0),(870+a*410-b*110,782+b*150,0),(510+a*410-b*110,782+b*150,0)] for a in(0,1) for b in(0,1)]
def lite(b,m,k=MOON,amb=AMB): m=m[...,None];o=b.astype(np.float32)*(amb*(1-m)+k*m);return np.clip(o+GRN[...,None]*5.*(.3+o/255.),0,255).astype(np.uint8)
def ready_():
    global BI,BO,MI,MO
    load();MI=poly(PI_);MO=poly(PO);a=cv2.imread(T_+'p_in.png');b=cv2.imread(T_+'p_out.png')
    far=poly([[(-20,250,0),(1940,250,0),(1940,700,0),(-20,700,0)]]);BI=lite(a,MI,MOON*1.05,AMB*(.55+.75*far[...,None]));wl=poly([[(1010,-20,0),(1500,-20,0),(1400,540,0),(920,540,0)]])*.0;BO=lite(b,MO+wl,MOON*1.05,AMB*.80)
# ================================================================== one picture out of layers
def lay(f,cam,sk=(0,0)):
    k,cx,cy=cam;ZOOM[0]=k;S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.translate(960-cx*k+sk[0],540-cy*k+sk[1]);c.scale(k,k);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);ZOOM[0]=1.;return a
def warp(a,cam,sk=(0,0),fl=cv2.INTER_LINEAR): k,cx,cy=cam;return a if k==1. and sk==(0,0) else cv2.warpAffine(a,np.float32([[k,0,960-cx*k+sk[0]],[0,k,540-cy*k+sk[1]]]),(W,H),flags=fl,borderMode=cv2.BORDER_REPLICATE)
def put(o,a,rim=(0,14),k=MOON,amb=AMB*1.75,m=None,full=0.):
    """a layer into the night. rim: which way the light goes on; where it hits there is an edge. m: a mask of light. full: shines by itself"""
    al=a[...,3];ys=np.where(al.any(1))[0]
    if not len(ys): return o
    xs=np.where(al.any(0))[0];y0,y1,x0,x1=max(0,ys[0]-4),min(H,ys[-1]+5),max(0,xs[0]-4),min(W,xs[-1]+5);s=np.s_[y0:y1,x0:x1];A=al[s].astype(np.float32)/255.
    if m is not None: l=m[s] if isinstance(m,np.ndarray) else np.full_like(A,m)
    else: sh_=cv2.warpAffine(al,np.float32([[1,0,rim[0]],[0,1,rim[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE)[s].astype(np.float32)/255.;l=np.clip(A-sh_,0,1)
    l=l[...,None];col_=a[...,:3][s].astype(np.float32)*((amb*(1-l)+k*l)*(1-full)+full);o=o if o.flags.writeable else o.copy();o[s]=np.clip(col_*A[...,None]+o[s]*(1-A[...,None]),0,255).astype(np.uint8);return o
def shade(o,a,base,m,dx=-.8,dy=.30,k=.72):
    """its shadow on the moon's floor: from the feet (base) towards us"""
    bx,by=base;al=a[...,3];M=np.float32([[1,-dx,dx*by],[0,-dy,by+dy*by]]);s=cv2.warpAffine(al,M,(W,H)).astype(np.float32)/255.;return (o*(1-(k*s*m)[...,None])).astype(np.uint8)
BLK=lambda P:(lambda c:c.drawPath(path(spl(P,True)),skia.Paint(AntiAlias=True,Color=0xFF0E0B10)))
def sofa_in(c):
    """what's over them: the front edge of the sofa, its two feet"""
    for P in([(-300,-300,0),(2300,-300,0),(2300,262),(1700,270),(1560,276,0),(1548,330),(1530,372,0),(1512,320),(1500,274,0),(1100,268),(700,276),(640,300,0),(616,274,0),(200,268),(-300,276,0)],[(96,240,0),(236,240,0),(226,520),(214,742,0),(116,744,0),(106,520)],[(1722,240,0),(1862,240,0),(1850,520),(1838,742,0),(1742,742,0),(1734,520)]): BLK(P)(c)
def sofa_top(c): BLK([(-300,-300,0),(2300,-300,0),(2300,262),(1700,270),(1560,276,0),(1548,330),(1530,372,0),(1512,320),(1500,274,0),(1100,268),(700,276),(640,300,0),(616,274,0),(200,268),(-300,276,0)])(c)
def sofa_out(c):
    for P in([(-500,-500,0),(330,-500,0),(336,200),(326,420,0),(180,432),(-100,440),(-500,452,0)],[(150,420,0),(262,420,0),(252,640),(240,760,0),(168,762,0),(158,600)]): BLK(P)(c)
def fromdark(o,c0,r=(250,520)):
    """on the left, under the sofa, it's black"""
    return o
def flip(c,x,f): c.save();c.translate(2*x,0);c.scale(-1,1);f(c);c.restore()
def mrb(c,x,y,r=0.,s=1.): c.save();c.translate(x,y);c.scale(s,s);marble(c,Pen(c,4.,2),0,0,r);c.restore()
# ================================================================== A  they roll it (0-134)
SA,FA,GA=.66,430,934
SITZ=dict(b='crouch',neck=(44,-362),rot=4,h=dict(lid=(.10,.05),px=20,py=16,mouth='smug',brow=(0,0),ear='arch'),la=((-10,-340),(-90,-290),(-70,-190),'fist',80.),ra=((10,-330),(120,-240),(210,-110),'grab',30.),rf=((-60,-120),(-70,-90),(-104,-48),0.),lf=((60,-110),(120,-90),(110,-48),0.))
ROLLT=dict(SITZ,neck=(84,-344),rot=10,ra=((30,-320),(190,-190),(330,-70),'splay',10.))
HOLTA=dict(SITZ,neck=(-30,-380),rot=-14,b='stand',ra=((-20,-420),(-150,-420),(-230,-540),'fist',-100.),la=((0,-420),(110,-360),(200,-380),'splay',-10.),h=dict(lid=(-.1,-.1),px=26,py=14,mouth='grit',brow=(12,12),ear='arch'))
SCHL=dict(SITZ,neck=(110,-330),rot=18,ra=((50,-320),(220,-240),(390,-130),'fist',30.),h=dict(lid=(-.3,-.3),px=26,py=8,mouth='yell',jaw=8.,brow=(-6,-6),ear='low'))
OHA=dict(SITZ,b='stand',neck=(10,-470),rot=-4,h=dict(lid=(-1.2,-1.2),px=22,py=-14,pr=5.4,mouth='ajar',brow=(-20,-18),ear='up'),la=((-6,-440),(-60,-330),(-96,-240),'splay',100.),ra=((10,-436),(30,-330),(110,-330),'grab',-30.))
GUCK=dict(OHA,rot=2,h=dict(lid=(-.5,-.5),px=26,py=-4,mouth='wob',brow=(-12,-12),ear='low'))
FAa=Fluff([(0,SITZ),(8,ROLLT,5,'snap'),(18,SITZ,12,'soft'),(50,dict(SITZ,ra=((10,-330),(130,-230),(250,-86),'splay',40.)),5,'snap'),(60,HOLTA,16,'soft'),(78,SCHL,4,'lin'),(90,OHA,9,'pop'),(118,GUCK,10,'soft')],x=lambda t:0.,y=lambda t:0.)
MWait=dict(btn=(-44,0,0.),l=1.1,r=1.1,sp=1.1,la=((-74,-60),(-112,-40),(-120,-6),120.),ra=((74,-90),(118,-60),(120,-10),80.))
MStop=dict(MWait,h=.9,bend=18,wb=1.1,la=((-76,-60),(-120,-60),(-138,10),90.))
MPush=dict(MWait,h=.94,bend=-50,la=((-76,-60),(-130,-50),(-176,6),170.),ra=((40,-90),(-60,-80),(-160,-20),170.),legs=(((-38,-14),(-10,20),(10,62)),((40,-14),(90,20),(120,60))),ft=(0.,30.))
MHit=dict(h=1.1,wb=.84,wm=.9,sp=2.3,l=1.5,r=1.5,btn=(-20,-20,-20.),bend=60,up=30.,ear=1.,la=((-60,-120),(-120,-170),(-150,-220),-110.),ra=((74,-120),(130,-170),(170,-210),-60.),legs=(((-38,-14),(-80,10),(-110,-14)),((40,-14),(90,0),(120,-30))),ft=(-40.,30.))
MSee=dict(MWait,btn=(-14,-26,0.),l=1.3,r=1.3,ear=.5,bend=0,sp=1.4)
MAa=Mote([(0,MWait),(22,MStop,4,'snap'),(31,MPush,5,'snap'),(40,MWait,10,'soft'),(84,MHit,3,'lin'),(94,dict(MSee,h=.76,wb=1.3),4,'fall'),(98,MSee,12,'pop')],x=lambda t:1360+kv([(84,0),(94,96)],t),y=lambda t:GA-66-(110*sin(pi*lin(84,95,t)) if 84<t<95 else 0))
def mblA(t):
    X0,X1=690,1206
    if t<11: return X0,GA-22,0.,1.
    if t<24: u=lin(11,24,t);u=1-(1-u)**1.6;return X0+(X1-X0)*u,GA-22,u*17,1.
    if t<34: return X1+6*sin((t-24)*2)*(t<28),GA-22,17.,1.
    if t<52: u=1-(1-lin(34,52,t))**1.5;return X1-(X1-X0)*u,GA-22,17-u*17,1.
    if t<80: return X0,GA-22,0.,1.
    if t<85: u=lin(80,85,t);return X0+(X1+20-X0)*u,GA-22-30*u,u*17,1.
    if t<100: u=lin(85,100,t);return 1226-150*u,GA-52+(700-GA+52)*u-330*4*u*(1-u),17-u*9,1-.42*u
    if t<112: u=lin(100,112,t);return 1076-60*u,700-46*u-40*4*u*(1-u),8-4*u,.58-.10*u
    u=1-(1-lin(112,130,t))**2;return 1016-40*u,654-40*u,4-3*u,.48-.06*u
CA_=Cam([(0,(1.18,920,680)),(1,(1.24,930,690),70,'soft'),(84,(1.10,985,600),14,'soft'),(106,(1.5,1000,560),30,'soft')])
def sA(t):
    d=t if 56<t<112 else t-t%2;cam=CA_.at(t);sk=(0,0) if not 85<=t<88 else ((9,-6,3)[t-85],0);o=warp(BI,cam,sk).copy();x,y,r,s=mblA(t)
    M=lambda c:mrb(c,x,y,r,s);far=t>=92
    if far: o=put(o,lay(M,cam,sk),(5,8) if y>640 else (0,3),m=None if y>680 else 1.)
    o=put(o,lay(sofa_in,cam,sk))
    for f in(lambda c:FAa.draw(c,d,SA,at=(FA,GA)),lambda c:MAa.draw(c,d,1.)): o=put(o,lay(f,cam,sk),(6,int(17*cam[0])))
    if not far: o=put(o,lay(M,cam,sk),(3,9))
    if 85<=t<90: o=put(o,lay(lambda c:[Pen(c,6.,t).line([(1270+cos(a)*50,GA-150+sin(a)*50),(1270+cos(a)*(90+9*(t-85)),GA-150+sin(a)*(90+9*(t-85)))],7.,(.9,.1),'#EDE6D2') for a in(2.4,2.9,3.5,4.1)],cam),m=1.)
    return o
# ================================================================== B  she fetches it. Something opens its eyes (0-78)
GB=900
def msneak(ph,**k):
    a,b=MR(ph),MR(ph+.5);y=16*cos(4*pi*(ph-.2));L=lambda hx,q:((hx,-14),((hx+q[0])/2+18,(q[1]+y-14)/2+4),(q[0]*1.1,q[1]))
    return {**dict(h=.86-.12*cos(4*pi*(ph-.2)),wb=1.06,wm=1.08,bend=22.+10*cos(4*pi*(ph-.3)),sp=1.1,up=10.-y*.5,btn=(36.,4.,4.),rim=-11.,l=1.,r=1.,ear=-.3,legs=(L(-22,a),L(26,b)),ft=(a[2],b[2]),la=((-60,-90),(-90,-130),(-50,-160),-70.),ra=((66,-90),(116,-120),(110,-170),-80.)),**k}
MNimm=dict(h=.84,wb=1.1,bend=20,btn=(34,12,6.),rim=-11.,l=.0,r=.0,ear=-.2,la=((-50,-70),(30,-20),(110,-30),20.),ra=((74,-80),(150,-70),(172,-30),110.))
MHalt=dict(MNimm,h=1.04,bend=0,btn=(20,-8,0.),la=((-50,-90),(10,-20),(84,-40),10.),ra=((74,-90),(150,-90),(150,-56),120.))
MStarr=dict(MHalt,h=1.12,wb=.86,wm=.9,wt=.88,sp=1.5,l=1.4,r=1.4,ear=1.)
MDreh=dict(MStarr,btn=(30,-34,14.),sp=2.2,l=1.55,r=1.55,h=1.16)
MBb=Mote([(0,lambda t:msneak(t/13.)),(40,MNimm,7,'soft'),(48,MHalt,8,'pop'),(59,MStarr,4,'snap'),(68,MDreh,10,'soft')],x=lambda t:kv([(0,360),(1,372),(38,900),(41,905)],t) if t>1 else 360,y=lambda t:GB-72)
def eyes(c,x,y,s,q,sep=150):
    I=Pen(c,5.,6)
    for sg in(-1,1): eye(c,I,x+sg*sep*s,y,104*s,84*s,q.get('lid',0.),q.get('low',0.),q.get('pw',.3),q.get('px',0)*s,q.get('py',0)*s,sg*-.12)
CB=Cam([(0,(1.75,640,800)),(1,(1.75,900,780),40,'soft'),(52,(1.0,960,540),20,'soft')])
def sB(t):
    d=t-t%2 if t<56 else t;cam=CB.at(t);o=warp(BO,cam).copy();mm=warp(MO,cam);a=lay(lambda c:(mrb(c,1010,GB-30,0.) if t<45 else None,MBb.draw(c,d,1.),mrb(c,*mB(d)) if t>=45 else None),cam);k,cx,cy=cam;x=MBb.pose(d)['at'][0];o=shade(o,a,(960+(x-cx)*k,540+(GB+4-cy)*k),mm)
    lit=np.clip(poly([[(560,0,0),(1940,0,0),(1940,1080,0),(500,1080,0)]]),0,1) if cam[0]==1 else warp(LB,cam);o=put(o,a,(-int(26*k),6),m=None if x<520 else None)
    if t>=58:
        L=kv([(58,1.),(64,.30),(70,.30),(73,.9),(76,.14)],t);o=put(o,lay(lambda c:eyes(c,1330,250,1.25,dict(lid=L,low=max(0,.4*(L-.3)),pw=.14,px=-26,py=22)),cam),full=.92)
    o=put(o,lay(sofa_out,cam));return o
def mB(d):
    q=MBb.pose(d);x,y=q['at'];w=q['ra'][2];return x+w[0]-20+q['bend']*.1,y+w[1]-6-q['up'],.2
# ================================================================== C  no, no, no (0-26)
def sC(t):
    w=.8*sin((t-4)*.80)*(4<t<20);q=dict(ear='up',lid=(-1.2,-1.2),pop=1.+.18*min(1,t/3),pr=4.6,mouth='wob' if t<17 else 'yell',jaw=26*lin(17,20,t),brow=(-20,-20),ba=(-.8,-.8),rot=9*w,px=-14*w,py=0);s=2.7+.25*lin(0,26,t);x,y=930+60*w,1010
    b=np.clip(np.array([30,20,17],np.float32)*(.8+.4*NOI[...,None])+GRN[...,None]*2.4,0,255).astype(np.uint8)
    def g(c):
        I=Pen(c,4.1,5);c.translate(x,y);c.scale(s,s);sb=[(-66,-20,0),(-112,30),(-150,100),(-170,240,0),(180,240,0),(156,100),(112,34),(70,-18,0)];I.fill(sb,G);I.line(sb);front(c,q)
        h=T_h=[(150+26*w,-10+10*sin(t*1.35+1)),(-150+26*w,-10-10*sin(t*1.35+1))]
        for i,(hx,hy) in enumerate(h): limb(I,[(130 if i==0 else -120,120),((hx*1.45),80),(hx*1.25,hy+40)],(50,44,40),G if i else GS);P=place(HN['splay'],hx*1.25,hy+40,-1.57,1.25,1 if i==0 else -1);I.fill(P,G if i else GS);I.line(P)
    ZOOM[0]=s;S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);g(c);ZOOM[0]=1.;m=poly([[(-40,300,0),(1960,220,0),(1960,520,0),(-40,640,0)],[(-40,760,0),(1960,640,0),(1960,1100,0),(-40,1100,0)]]);return put(b,S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType),m=m)
# ================================================================== D  the paw (0-112)
PX=[(0,1010),(22,1010),(34,1010),(46,1380),(58,1380),(66,1500)]
def pawat(t):
    """(x, height over the floor, angle, squash, claws)"""
    if t<18: return 1000+6*sin(t),620-60*sm(0,12,t)+(30*sm(12,17,t)),-14.,1.,lin(6,12,t)
    if t<21: u=(t-17)/3.;return 1000,590*(1-u**1.6),-14*(1-u),1.+.12*u,1.
    if t<27: return 1000,0,0.,[.74,.86,1.04,1.,1.,1.][int(t-21)],1.
    if t<40: u=sm(27,37,t);return 1000+330*u,560*u,-10*u,1.,1.
    if t<43: u=(t-39)/3.;return 1330,560*(1-u**1.6),-10*(1-u),1.1,1.
    if t<48: return 1330,0,0.,[.74,.88,1.04,1.,1.][int(t-43)],1.
    if t<60: u=sm(48,58,t);return 1330+330*u,150*u,26*u,1.,1.
    if t<71: u=lin(60,70,t);return 1660-800*u,8+30*sin(pi*u),40-66*u,1.,1.                 # along the floor
    if t<84: u=sm(71,82,t);return 860-180*u,470*u,-26*u,1.,1.
    if t<87: u=(t-83)/3.;return 680-60*u,470*(1-u**1.6),-20*(1-u),1.1,1.
    if t<94: return 620,0,0.,[.74,.88,1.04,1.,1.,1.,1.][int(t-87)],1.
    u=sm(94,108,t);return 620+500*u,700*u,-10*u,1.,1-u
def catarm(c,t):
    x,h_,a,sq,cl=pawat(t);x0,h0,_,_,_=pawat(t-1);y=GB+14-h_;v=(x-x0,-(h_-h0));w=(x+math.sin(math.radians(a))*220,y-226*sq);sx=1500+.35*(x-1000);fy=GB+14;z=1.32;c.save();c.translate(x,fy);c.scale(z,z);c.translate(-x,-fy);h2=h_/z;y=fy-h2;w=(x+math.sin(math.radians(a))*220,y-226*sq);arm(c,[(sx,-300),((sx+w[0])/2+60+.12*h_,(w[1]-300)/2+10),w],a,sq,cl,v=v);c.restore()
MZit=dict(MDreh,btn=(10,-38,0.),h=.86,wb=1.1,sp=2.3)
def mrM(t): return {**mrun(t/4.,bend=40.,l=1.4,r=1.4,sp=1.7,ear=.3),'bis':None}
def mrL(t): p=mrM(t);return p
MSpr=dict(h=1.2,wb=.8,wm=.9,sp=2.2,l=1.5,r=1.5,btn=(20,-10,0.),up=0.,ear=1.,la=((-66,-120),(-110,-190),(-60,-262),-60.),ra=((66,-120),(128,-190),(96,-262),-120.),legs=(((-38,-14),(-90,20),(-120,-20)),((40,-14),(90,10),(120,-30))),ft=(-40.,30.),bend=0)
MDd=Mote([(0,MDreh),(4,MZit,8,'soft'),(17,mrM,2,'lin'),(32,MZit,6,'snap'),(39,mrM,2,'lin'),(54,MZit,5,'snap'),(63,MSpr,3,'snap')],x=lambda t:kv([(0,905),(16,905)],t) if t<17 else kv([(17,905),(26,1330),(32,1340)],t) if t<39 else kv([(39,1340),(52,800),(62,800),(76,690)],t),y=lambda t:GB-72-(250*sin(pi*lin(62,78,t)) if 62<t<78 else 0))
flD=lambda t:39<=t<54
def frunC(t): return frun(t/9.,lean=20.,h=dict(px=26.,py=-6.,mouth='yell',jaw=20.,lid=(-1.2,-1.2),brow=(6.,6.),ear='up'))
def frunH(t): p=frun(t/8.,lean=14.,h=dict(px=26.,py=0.,mouth='grit',lid=(-1.2,-1.2),brow=(-16.,-16.),ear='up'));p['ra']=((20,-470),(110,-560),(30,-700),'splay',-90.);p['la']=((0,-470),(-120,-560),(-40,-700),'splay',-90.);return p
FDd=Fluff([(0,frunC),(76,frunH,3,'lin')],x=lambda t:0.,y=lambda t:0.,wind=-.5)
def fxD(t): return kv([(58,60),(76,640)],t) if t<76 else 640-(t-76)*8-1.9*(t-76)**2
CD_=Cam([(0,(1.,960,540)),(1,(1.08,960,600),16,'soft'),(28,(1.12,1080,600),12,'soft'),(50,(1.04,900,570),14,'soft')])
def hld(p,mx,my):
    a,b=p['la'][2],p['ra'][2];up=min(a[1],b[1])<-215;return (mx+(a[0]+b[0])/2+p['bend']*.2,my-p['up']+(min(a[1],b[1])-34 if up else (a[1]+b[1])/2+6))
def sD(t):
    cam=CD_.at(t);sk=(0,0)
    for b_ in(21,43,87):
        if b_<=t<b_+5: sk=((6,-9,5,-3,1)[t-b_],(26,-17,11,-6,2)[t-b_])
    o=warp(BO,cam,sk).copy();mm=warp(MO,cam,sk);k,cx,cy=cam;x,h_,a,sq,cl=pawat(t)
    # its shadow first: it says where
    P=(x-90,GB+34);r=(250-h_*.10);S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.translate(960-cx*k+sk[0],540-cy*k+sk[1]);c.scale(k,k);c.drawPath(path(spl([(P[0]-h_*.42+r*cos(q)*1.05,P[1]+h_*.02+r*.27*sin(q)) for q in np.linspace(0,2*pi,14,endpoint=False)]+[],True)),skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));s=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,3].astype(np.float32)/255.;o=(o*(1-(.75*s*np.maximum(mm,.45))[...,None])).astype(np.uint8)
    ey=dict(lid=.10,pw=.10 if t<70 else .2,px=(x-1100)*.05,py=30);bob=-14*sin(t*.3);o=put(o,lay(lambda c:eyes(c,1380+.12*(x-1000),205+bob,1.05,ey),cam,sk),full=.92)
    mp=MDd.pose(t);mx,my=mp['at'];hold=t>=76;fx=fxD(t)
    if hold: mx,my=fx-40,GB-690*.66-40+26*cos(t*1.5)
    def fm(c):
        g=lambda c:(MDd.draw(c,t,1.,at=(mx,my)),mrb(c,*hld(mp,mx,my),t*.2,.95))
        flip(c,mx,g) if flD(t) or hold else g(c)
    fl_=lambda c:flip(c,fx,lambda c:FDd.draw(c,t,.66,at=(fx,GB+30))) if hold else FDd.draw(c,t,.66,at=(fx,GB+30))
    A=[]
    if t>=58 and fx>-300: A.append((lay(fl_,cam,sk),(fx,GB+34)))
    if not hold or fx>-300: A.append((lay(fm,cam,sk),(mx,GB+8)))
    for q,(bx,by) in A: o=shade(o,q,(960+(bx-cx)*k+sk[0],540+(by-cy)*k+sk[1]),mm)
    ar=lay(lambda c:catarm(c,t),cam,sk)
    front_=not 60<=t<71
    if not front_: o=put(o,ar,(-int(30*k),0))
    for q,_ in A: o=put(o,q,(-int(20*k),6))
    if front_: o=put(o,ar,(-int(30*k),0))
    def dd(c):
        for b_,xx in((21,1000),(43,1330),(87,620)): [dust(c,xx+v*34,GB+16,t-b_,62,v*2.2,i,13.) for i,v in enumerate((-7,-4.6,4.6,7))]
        if 60<=t<82: [dust(c,1660-80*(q-60),GB+20,t-q,44,-6,q,9.) for q in(62,65,68)]
    o=put(o,lay(dd,cam,sk),(-16,4));return put(o,lay(sofa_out,cam,sk))
# ------------------------------------------------------------------ from below: what she sees (inside D)
def sS(t):
    u=lin(0,9,t);s=.34*(4.4/.34)**(u**1.35);b=np.clip(np.array([34,23,19],np.float32)*(.7+.6*NOI[...,None])+GRN[...,None]*2.4,0,255).astype(np.uint8);o=put(b,lay(lambda c:eyes(c,1180,190,.95,dict(lid=.1,pw=.1,px=-20,py=30)),(1.,960,540)),full=.92)
    def f(c): ZOOM[0]=max(1.,s);limb(Pen(c,5.,8),[(1420,-300),(1240-160*u,60+40*u),(960+34*s,560-190*s)],(170*s+90,210*s+30,246*s),CA,(CS,-1));sole(c,960,560,s,lin(1,5,t),168+16*u)
    a=lay(f,(1.,960,540));return put(o,a,(-34,-20),amb=AMB*1.6)
# ================================================================== E  under there. It comes after them (0-150)
SE,GE=.66,950
RUTS=dict(BAUCH,h=dict(lid=(-1.2,-1.2),mouth='yell',jaw=10.,brow=(-14,-14),ear='low',px=20,py=0));AUF=dict(b='crouch',neck=(-30,-370),rot=-10,h=dict(lid=(-1.2,-1.2),px=26,py=-10,pr=5.,mouth='wob',brow=(-22,-20),ear='low'),la=((-50,-330),(-150,-260),(-210,-110),'splay',130.),ra=((-30,-330),(70,-300),(150,-360),'splay',-50.),rf=((-60,-120),(-70,-90),(-104,-48),0.),lf=((60,-110),(110,-90),(80,-48),0.))
RUCK=dict(AUF,neck=(-70,-372),rot=-18,h=dict(AUF['h'],mouth='yell',jaw=16.,pop=1.12),rf=((-60,-120),(-120,-90),(-170,-48),0.));KLEB=dict(AUF,b='reach',neck=(-40,-492),rot=-14,h=dict(AUF['h'],mouth='grit',pop=1.1),la=((-60,-450),(-150,-420),(-200,-330),'splay',130.),ra=((-40,-450),(-130,-330),(-190,-240),'splay',120.),lf=((34,-140),(40,-80),(30,-48),0.),rf=((-34,-140),(-60,-80),(-66,-48),0.))
STILL=dict(KLEB,h=dict(lid=(-1.2,-1.2),px=26,py=-6,pr=4.4,mouth='wob',brow=(-24,-22),ear='low'))
def fxE(t): return kv([(0,1700),(16,760)],t) if t<16 else kv([(16,760),(31,760),(35,640),(47,640),(51,500),(63,500),(67,350)],t)
FE=Fluff([(0,RUTS),(16,AUF,8,'pop'),(31,RUCK,4,'snap'),(37,AUF,7,'soft'),(47,RUCK,4,'snap'),(53,AUF,7,'soft'),(63,KLEB,5,'snap'),(80,STILL,8,'soft')],x=lambda t:0.,y=lambda t:0.)
MEa=Mote([(0,dict(MSpr,h=.9,btn=(20,0,0.))),(14,dict(MSpr,h=.8,btn=(34,-10,6.)),4,'snap'),(24,dict(MHalt,l=1.4,r=1.4,ear=1.,sp=2.),7,'pop'),(63,dict(MHalt,h=1.14,wb=.80,wm=.86,wt=.84,bend=-14,l=1.5,r=1.5,ear=1.,sp=1.7),5,'snap')],x=lambda t:0.,y=lambda t:0.)
def patE(t):
    """(x, height, squash) of the paw that looks for them"""
    for a,x0,x1 in((20,1480,1180),(36,1180,960),(52,960,800)):
        if a<=t<a+11: u=sm(a,a+8,t);return x0+(x1-x0)*u,230*sin(pi*min(1,u*.98+.02))**.8+20,1.
        if a+11<=t<a+16: return x1,0,[.72,.88,1.05,1.,1.][int(t-a-11)]
    return 1480,400*(1-lin(12,20,t))+20,1.
def eyeE(t):
    """she looks for herself"""
    pw=kv([(90,.55),(104,.5),(108,.02),(132,.04),(136,.05),(146,1.)],t);px=kv([(88,130),(98,-20),(108,-150),(132,-150),(146,-40)],t);lid=0. if t<108 else kv([(108,.0),(111,.30),(134,.30),(140,.02)],t);bl=1. if t in(103,104) else 0.;return max(lid,bl),pw,px
def bigeye(c,t,dx=0.):
    I=Pen(c,6.,4);c.drawRect(skia.Rect.MakeLTRB(-400,100,2400,640),skia.Paint(Color=col(CA)));[I.fill([(620+k*330,60,0),(700+k*330,60,0),(720+k*320,190),(690+k*318,300-abs(k-1)*20,0),(650+k*325,180)],CS) for k in range(3)];I.fill([(1500,60,0),(1420,300),(1480,520),(1600,640,0),(2400,640,0),(2400,60,0)],CS);l,pw,px=eyeE(t);x=1040+dx;eye(c,I,x,455,400,166,l,l*.3,pw,px,10,.05)
    [I.line([(x-620-k*20,330+k*70),(x-520,336+k*62),(x-450,350+k*50)],7.,(.1,.7)) for k in range(3)];[I.line([(x+440+k*30,560+k*24),(x+700,600+k*50),(x+1000,590+k*90)],5.,(.8,.05),'#EFEADB') for k in range(3)]
CE=Cam([(0,(1.06,1010,600)),(1,(1.06,900,600),18,'soft'),(62,(1.16,860,620),10,'soft'),(92,(1.0,960,540),10,'soft'),(112,(1.25,760,560),34,'soft')])
def sE(t):
    d=t if t<72 or 108<=t<112 or t>=130 else t-t%2;cam=CE.at(t);sk=(0,0)
    for b_ in(31,47,63):
        if b_<=t<b_+4: sk=((5,-7,4,-2)[t-b_],(20,-13,8,-3)[t-b_])
    o=warp(BI,cam,sk).copy();ex=0.
    if t>=84:
        ex=kv([(84,1500),(94,0)],t) if t<150 else 0;o=put(o,lay(lambda c:bigeye(c,t,ex) if ex<30 else (c.translate(ex,0),bigeye(c,t,0)),cam,sk),m=.0,full=.42)
    o=put(o,lay(sofa_in,cam,sk));x=fxE(t);tr=1.6*sin(t*2.6)*(1 if 108<=t<146 else 0)
    mp=MEa.pose(d);ride=t<20;mx,my=(x-40+(1-lin(0,20,t))*0,GE-200) if ride else (kv([(20,x-50),(27,x-190)],t),GE-66)
    if t>=27: mx=x-190+330*sm(62,68,t)
    if 20<=t<27: my=GE-66-134*(1-lin(20,27,t))-60*sin(pi*lin(20,27,t))
    def mar(c):
        if t<132: mrb(c,*hld(mp,mx+tr,my),t*.1,.95)
        else:
            u=t-132;X0=mx+70
            if u<8: mrb(c,X0+u*4,my+20+(46-20)*0+min(26,u*u*.9)-0,u*.2,.95)
            else: v=lin(8,34,u);v=1-(1-v)**1.3;mrb(c,X0+32+(1010-X0-32)*v,my+46-(my+46-650)*v,1.6+v*14,.95-.47*v)
    fl=lambda c:FE.draw(c,d,SE,at=(x+tr,GE)) if t>=16 else flip(c,x+120,lambda c:FE.draw(c,d,SE,at=(x+120-60,GE)))
    if t<84 and t>=8:
        ax,ah,sq=patE(t);b=lay(lambda c:pawin(c,ax,ah,sq,t),cam,sk)
        if t>=70: b=lay(lambda c:(c.translate(500*sm(70,80,t),-420*sm(70,80,t)),pawin(c,800,20,1.,t)),cam,sk)
        o=put(put(o,b,(-10,16)),lay(sofa_top,cam,sk))
    m1=lay(lambda c:MEa.draw(c,d,.95,at=(mx+tr,my)),cam,sk);f1=lay(fl,cam,sk)
    for q in((m1,f1) if 20<=t<64 else (f1,m1)): o=put(o,q,(-10,int(17*cam[0])))
    o=put(o,lay(mar,cam,sk),(3,9),m=1. if t>=150 else None)
    def dd(c):
        for b_,xx in((31,1180),(47,960),(63,800)): [dust(c,xx+v*30,GE-30,t-b_,50,v*2.,i,11.) for i,v in enumerate((-7,-4,4,7))]
        if t<20: [dust(c,fxE(q)+200,GE,t-q,48,5,q,9.) for q in range(0,16,3)]
        if 108<=t<146:                                          # sweat
            I=Pen(c,3.4,2);u=((t-108)%19)/19.;hx,hy=x+60,GE-560;z=[(hx+40*u,hy+240*u*u),(hx+9+40*u,hy+22+240*u*u),(hx+40*u,hy+32+240*u*u),(hx-9+40*u,hy+22+240*u*u)];I.fill(z,'#C5D8D6');I.line(z,3.,closed=True)
    return put(o,lay(dd,cam,sk),(-8,8))
def pawin(c,x,h_,sq,t):
    """the arm comes through the gap, from far to near"""
    fy=GE-34;y=fy-h_;z=1.25;c.save();c.translate(x,fy);c.scale(z,z);c.translate(-x,-fy);y=fy-h_/z;w=(x+10,y-226*sq);arm(c,[(1130+.2*(x-1000),250),((1130+w[0])/2+30,440+.2*(w[1]-440)),w],0.,sq,1. if t<70 else 0.,w=(150,180,206));c.restore()
# ================================================================== F  it rolls. She sees it. It comes back (0-168)
FST=dict(STILL);FHOR=dict(STILL,rot=-4,neck=(-6,-486),h=dict(lid=(-.8,-.8),px=26,py=-10,pr=5.4,mouth='wob',brow=(-14,-14),ear='up'));FRUN=dict(SCHAUT,rot=22,neck=(16,-464),h=dict(lid=(-.5,-.5),px=16,py=30,mouth='flat',brow=(-14,-12),ear='low'),ra=((14,-430),(50,-330),(80,-240),'splay',80.));FSEH=dict(SCHAUT,rot=-6,neck=(-6,-476),h=dict(lid=(-1.,-1.),px=26,py=-16,mouth='ajar',brow=(-22,-20),ear='up'),ra=((14,-430),(50,-330),(80,-240),'splay',80.));FZU=dict(SCHAUT,rot=12,neck=(6,-470),h=dict(lid=(-.2,-.25),px=-18,py=20,mouth='flat',brow=(-10,2),ear='arch'),ra=((14,-430),(50,-330),(80,-240),'splay',80.))
FACH=dict(FZU,rot=2,neck=(0,-456),sq=(1.02,.97),h=dict(lid=(.2,.2),px=20,py=-6,mouth='smug',brow=(-14,-10),ear='arch'),la=((-20,-444),(-110,-390),(-190,-470),'tray',-160.),ra=((14,-440),(110,-390),(190,-470),'tray',-20.))
FSTU=dict(ROLLT,h=dict(lid=(-.25,-.3),px=26,py=6,mouth='smug',brow=(-8,-8),ear='arch'))
FF=Fluff([(0,FST),(22,FHOR,10,'soft'),(58,FRUN,8,'snap'),(74,FSEH,9,'pop'),(104,FZU,9,'snap'),(118,FACH,9,'pop'),(134,dict(SITZ,ra=((10,-330),(130,-230),(250,-86),'splay',40.)),9,'soft'),(147,FSTU,5,'snap')],x=lambda t:0.,y=lambda t:0.)
MFa=Mote([(0,dict(MHalt,h=1.14,wb=.8,bend=-14,l=1.4,r=1.4,ear=1.,sp=1.6)),(24,dict(MWait,btn=(30,-14,4.),rim=-11.,l=1.2,r=1.2,ear=.4,sp=1.4),10,'soft'),(59,dict(MWait,btn=(34,18,8.),rim=-11.,l=1.1,r=1.1,ear=.2,h=.96),7,'snap'),(76,dict(MWait,btn=(28,-20,2.),rim=-11.,l=1.3,r=1.3,ear=.9,sp=1.6,h=1.08),7,'pop'),(106,dict(MWait,btn=(30,-34,14.),rim=-11.,l=1.,r=1.,ear=.2),8,'snap'),(122,dict(MWait,btn=(26,-20,4.),rim=-11.,l=0.,r=0.,h=1.1,bend=14,ear=.1),6,'pop'),(136,dict(MWait,btn=(34,4,6.),rim=-11.,l=1.1,r=1.1,ear=.2),7,'soft')],x=lambda t:0.,y=lambda t:0.)
CF_=Cam([(0,(1.12,900,560)),(1,(1.0,960,540),24,'soft'),(56,(1.30,760,680),14,'soft'),(74,(1.12,900,590),12,'soft'),(100,(1.22,880,590),30,'soft')])
FXF,MXF=350,190
mxF=lambda t:490-300*sm(22,34,t)
def mF(t):
    if t<10: return 1010+3*sin(t*2.),650,15.+t*.1,.48
    if t<22: u=lin(10,22,t);return 1010+1300*u**.8,650-10*u,16+u*26,.48
    if t<34: return None
    if t<60: u=1-(1-lin(34,60,t))**1.5;return 1400-(1400-500)*u,640+(GE-22-640)*u,-20*u,.48+.47*u
    if t<150: return 500-4*sin((t-60)*1.6)*(t<66),GE-22,-20.,.95
    u=1-(1-lin(150,168,t))**1.4;return 500+470*u,GE-22-(GE-22-668)*u,-20+16*u,.95-.45*u
def sF(t):
    d=t if t<24 or 34<=t<62 or t>146 else t-t%2;cam=CF_.at(t);o=warp(BI,cam).copy()
    if t<14:                                                     # a very careful finger
        u=kv([(0,0),(6,0),(8,-60),(10,26),(14,-300)],t);ex=1400*sm(8,16,t);o=put(o,lay(lambda c:(c.translate(ex,0),bigeye(c,150,0)),cam),m=0.,full=.42);o=put(o,lay(lambda c:pawfar(c,900+u,660),cam),(6,8))
    if t>=68:
        u=EASE['pop'](lin(68,82,t));up=-(1-u)*470;tl=kv([(86,0),(94,-13),(134,-13),(142,5)],t);q=dict(lid=1. if t in(98,99) else .02,pw=.95,px=kv([(84,-30),(104,-30),(110,-36),(150,-34),(166,-6)],t),py=20,ear=0.,mouth='mew' if 88<=t<98 else 'shut',wh=.6*sin(t*.5));dm=np.array([.80,.67,.58],np.float32)
        pu=sm(78,88,t);o=put(o,lay(lambda c:pawfar(c,880+(1-pu)*900+(12*sin(t*.8) if 110<t<134 else 0),664-(16*abs(sin(t*.5)) if 104<t<140 else 0)),cam),(6,8),amb=dm);o=put(o,lay(lambda c:face(c,1190,512+up,.80,q,tl),cam),(-8,8),amb=dm)
    b=mF(t);far=b is not None and b[3]<.7
    if far: o=put(o,lay(lambda c:mrb(c,*b),cam),m=1.)
    o=put(o,lay(sofa_in,cam))
    for f in(lambda c:MFa.draw(c,d,.95,at=(mxF(t),GE-66)),lambda c:FF.draw(c,d,SE,at=(FXF,GE)))[::(-1 if t<28 else 1)]: o=put(o,lay(f,cam),(-8,int(17*cam[0])))
    if b is not None and not far: o=put(o,lay(lambda c:mrb(c,*b),cam),(3,9))
    return o
def pawfar(c,x,y): c.save();c.translate(x,y);c.scale(.66,.66);arm(c,[(2100,-60),(700,-96),(70,-196)],0,1.,0.,w=(210,206,200));c.restore()
# ================================================================== G  all three (0-150)
FGa=Fluff([(0,SITZ),(34,dict(SITZ,ra=((10,-330),(130,-230),(250,-86),'splay',40.)),6,'soft'),(44,ROLLT,5,'snap'),(56,SITZ,10,'soft'),(96,dict(SITZ,ra=((10,-330),(130,-230),(250,-86),'splay',40.)),6,'soft'),(104,ROLLT,5,'snap'),(116,SITZ,10,'soft'),(138,dict(SITZ,rot=14,h=dict(lid=(.98,.98),mouth='smug',brow=(-6,-6),ear='low')),12,'soft')],x=lambda t:0.,y=lambda t:0.)
MGs=dict(MF3,btn=(-40.,6.,-4.),ear=.2,h=.9)
MGa=Mote([(0,MGs),(26,dict(MF1,btn=(-36.,-6.,0.),up=50.,h=1.0),5,'pop'),(36,dict(MGs,h=.74,wb=1.2),4,'fall'),(41,MGs,8,'pop'),(88,dict(MF1,btn=(-36.,-6.,0.),up=56.,h=1.0),5,'pop'),(98,dict(MGs,h=.74,wb=1.2),4,'fall'),(103,MGs,8,'pop'),(128,dict(MGs,h=.80,wb=1.16,l=0.,r=0.,ear=-.6,btn=(-36.,16.,-8.)),12,'soft')],x=lambda t:0.,y=lambda t:0.)
def mG(t):
    A,B=520,800;K=[(0,B),(6,B),(30,A),(46,A),(66,B),(70,B),(92,A),(106,A),(126,B),(170,B)];return kv(K,t)
CG=Cam([(0,(1.36,800,680)),(1,(1.0,960,540),118,'soft')])
def sG(t):
    d=t-t%2;cam=CG.at(t);o=warp(BO,cam).copy();mm=warp(MO,cam);k,cx,cy=cam;tap=max(sin(pi*lin(0,8,t)),sin(pi*lin(64,74,t)),0);bl=kv([(0,.05),(110,.05),(124,1.)],t) if t<150 else 1.
    q=dict(lid=1. if t in(40,41) else bl,pw=.9,px=-26,py=22,rot=-6+4*sin(t*.05),ear=.0,wh=.5*sin(t*.3))
    CX,CS_=1050,.72;hb=1.6*sin(t*.13);hop=lambda c:MGa.draw(c,d,.70,at=(CX-14,GB+20-196*CS_-236*.8*CS_-12+hb))
    L=[(lay(lambda c:lying(c,CX,GB+20,CS_,q,.7*sin(t*.09),-34*tap,sin(t*.13)),cam),(CX,GB+24)),(lay(hop,cam),(CX,GB+20)),(lay(lambda c:FGa.draw(c,d,.52,at=(352,GB+14)),cam),(352,GB+18)),(lay(lambda c:mrb(c,mG(t),GB-4,mG(t)/30.,.8),cam),(mG(t),GB+20))]
    for a,(bx,by) in L: o=shade(o,a,(960+(bx-cx)*k,540+(by-cy)*k),mm,k=.6)
    for i,(a,_) in enumerate(L): o=put(o,a,(-int((26 if i==0 else 14)*k),-int(4*k)) if i==0 else (-int(12*k),4),amb=np.array([.80,.67,.58],np.float32) if i else np.array([.84,.71,.62],np.float32))
    o=put(o,lay(sofa_out,cam));return cv2.convertScaleAbs(o,alpha=1-lin(150,168,t)) if t>150 else o
# ================================================================== the whole thing
SH2=[(sA,134),(sB,78),(sC,26)]
D1=30
def sDD(t):
    """the second blow is seen from where it lands"""
    if t<36: return sD(t)
    if t<46: return sS(t-36)
    return sD(t-3)
SH2+=[(sDD,99),(sE,166),(sF,168),(sG,172)]
def frame2(i):
    for f,n in SH2:
        if i<n: return f(i)
        i-=n
def ready2():
    global LB,NOI
    ready_();LB=np.ones((H,W),np.float32);NOI=fbm(66,420,3);FAa.run(0,136);MAa.run(0,136);MBb.run(0,80);FDd.run(50,116);MDd.run(0,116);FE.run(0,168);MEa.run(0,168);FF.run(0,170);MFa.run(0,170);FGa.run(0,174);MGa.run(0,174)
N2=sum(n for _,n in SH2)
def part2(a):
    o,k,n=a;ready2();p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','11','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(k,n): p.stdin.write(np.ascontiguousarray(frame2(i)).tobytes())
    p.stdin.close();p.wait();return o
if __name__=='__main__':
    if sys.argv[1]=='paint': paint();sys.exit()
    if sys.argv[1]=='all':
        from multiprocessing import Pool
        cuts=[0,200,420,630,N2];J=[(f'/tmp/pw{i}.mp4',a,b) for i,(a,b) in enumerate(zip(cuts,cuts[1:]))]
        with Pool(2) as P: L=P.map(part2,J,chunksize=1)
        open('/tmp/pw.txt','w').write(''.join(f"file '{l}'\n" for l in L));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/pw.txt','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',T_+'paw.mp4'],check=True);sys.exit()
    ready2();L=[int(x) for x in sys.argv[2:]];w=int(sys.argv[1]);R_=[];cs=1920//w
    for d in L: a=cv2.resize(np.ascontiguousarray(frame2(d)),(w,w*9//16),interpolation=3);cv2.putText(a,str(d),(8,22),0,.6,(80,80,255),2,16);R_.append(a)
    while len(R_)%cs: R_.append(R_[0]*0)
    cv2.imwrite('/tmp/pw.jpg',np.vstack([np.hstack(R_[i:i+cs]) for i in range(0,len(R_),cs)]),[1,90])
