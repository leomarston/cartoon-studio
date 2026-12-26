"""gu_cast.py: Gull! One rock, one lunch a day, one gull. Printed in five colours, and the colours never quite sit where the line does.
(0,0) is the ground between the feet. python3 gu_cast.py -> /tmp/gu_cast.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/gull2']
from toon import *
INKG='#14213A';RED='#E2412C';REDD='#B02A2A';CRM='#FBF3DF';CRD='#E3D3B0';YEL='#F4B52E';YED='#CF8A22';SKN='#F7C6A2';SKD='#E59A7E';GRY='#A9B9BE';GRD='#7F949E'
SEED=[0]                               # which print of the line this is: three of them, for ever
def boil(t): SEED[0]=(t//4)%3
def rough(w,cl,a=1.,dev=1.2,seg=10.): return skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap,PathEffect=skia.DiscretePathEffect.Make(seg,dev,11+SEED[0]*7))
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def eg(c,p,w=5.,cl=INKG,a=1.,dev=1.15):
    b=p.getBounds();s=max(b.width(),b.height())*.6;c.drawPath(p,rough(w,cl,a,dev*clamp(s/60.,.35,1.),clamp(s*.14,4.,11.)))
def rd(c,p,w,cl=INKG): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
def one(P,R):
    for i in range(12):
        try: return skia.Simplify(tube([(x+.37*i,y+.23*i*(k%2)) for k,(x,y) in enumerate(P)],R))
        except RuntimeError: pass
    return tube(P,R,False)
def ln(c,P,w=5.,cl=INKG,a=1.): eg(c,poly(P,False),w,cl,a)
def crv(c,P,w=5.,cl=INKG,a=1.): eg(c,blob(P,False),w,cl,a)
def inside(c,p,f): c.save();c.clipPath(p,True);f();c.restore()
def band(P,R):
    """a bent strip with open ends, both of them inside something else"""
    Q=spline(P,8.);d=np.gradient(Q,axis=0);d/=np.hypot(*d.T)[:,None]+1e-9;n=np.stack([-d[:,1],d[:,0]],1);r=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(R)),R)[:,None];return poly([tuple(map(float,q)) for q in np.vstack([Q+n*r,(Q-n*r)[::-1]])])
def un(L): 
    U=skia.Path()
    for p in L:
        for i in range(8):
            try: q=skia.Path(p);q.offset(.31*i,.17*i);U=skia.Op(U,q,skia.PathOp.kUnion_PathOp) or U;break
            except RuntimeError: pass
    return U
OFF=(-5.,4.)
def pr(c,parts,shade=(),lw=5.5,off=OFF,line=True,ink=INKG):
    """colour first, a little beside; then the line of the whole thing"""
    c.save();c.translate(*off);B=un([p for p,_ in parts])
    for p,cl in parts: F(c,p,cl)
    if shade: c.save();c.clipPath(B,True);[F(c,s[0],s[1],s[2] if len(s)>2 else 1.) for s in shade];c.restore()
    c.restore();line and eg(c,B,lw,ink);return B
def lp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
# ------------------------------------------------------------------ the keeper
K0=dict(at=(0.,0.),face=1,p=(0.,0.),c=(0.,0.),h=(0.,0.),tilt=0.,yaw=.4,nod=0.,sq=1.,lid=0.,px=.4,py=0.,pr=1.,eye=1.,brow=0.,ang=0.,mo=0.,puff=0.,half=False,cap=1.,hl=None,hr=None,kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,fl=None,fr=None,arms=None,blush=0.,o=0.,tear=0.,sit=False,mw=0.)
HIP,CHS,HDY=-150.,-292.,-428.
def keeper(c,q,t=0,lw=5.5,hand=None,front=None):
    """a long man. What the mouth would say the moustache says. mo: up or down. o: how far open under it"""
    q={**K0,**q}
    for k,v in dict(hl=(-86,-168),hr=(86,-168),fl=(-30,0,0),fr=(30,0,0)).items():
        if q[k] is None: q[k]=v
    c.save();c.translate(*q['at']);c.scale(q['face'],1);P=(q['p'][0],HIP+q['p'][1]);C0=(q['c'][0],CHS+q['c'][1]);ax=atan2(C0[1]-P[1],C0[0]-P[0])+pi/2;C=lambda x,y:add(C0,rot((x,y),ax));V=lambda x,y:add(P,rot((x,y),ax*.4));out={}
    def leg(sg):
        f=q['fl'] if sg<0 else q['fr'];A=V(sg*28,4);an=add((f[0],f[1]),rot((-4,-30),f[2]));k,e,_=ik(A,an,64,60,-sg,1.5);pr(c,[(tube([A,k,e],[27,25,23]),YEL)],[(tube([add(A,(15,0)),add(k,(15,0)),add(e,(14,0))],[14,13,12]),YED)],lw);pr(c,[(move(blob([(-24,-46,0),(-26,-10),(-22,0,0),(40,0,0),(46,-12),(26,-24),(18,-46,0)]),f[0],f[1],f[2]),INKG)],(),lw)
    if q['arms']!='only': leg(-1);leg(1)
    SH={-1:C(-46,-34),1:C(46,-34)}
    def arm(sg):
        h,k_,a,b=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);e,w,_=ik(SH[sg],h,92,88,b,1.4);an=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[sg]=(w,an);pr(c,[(p,SKN) for p in handp(w,an,k_,1.15,-1 if sg>0 else 1)],(),lw);T=one([SH[sg],e,lp(e,w,.94)],[22,20,18]);d=atan2(w[1]-e[1],w[0]-e[0])
        c.save();c.translate(*OFF);F(c,T,'#24385E');inside(c,T,lambda:F(c,tube([add(SH[sg],(0,15)),add(e,rot((0,13),d)),add(w,rot((0,13),d))],[12,11,10]),'#182848'));cf=tube([lp(e,w,.80),lp(e,w,.95)],[20,20],False);F(c,cf,CRM);c.restore();c.save();q_=skia.Path();q_.addCircle(float(SH[sg][0]-sg*4),float(SH[sg][1]),24.);c.clipPath(q_,skia.ClipOp.kDifference,True);eg(c,T,lw);c.restore()
    if q['arms']=='only': arm(-1);arm(1);hand and hand(c,out);c.restore();return out
    b=blob([C(-34,-58),C(0,-64),C(34,-58),C(58,-16),V(70,-34),V(62,16),V(0,26),V(-62,16),V(-70,-34),C(-58,-16)]);tr=blob([V(-80,-10),V(0,0),V(80,-10),V(70,30),V(0,36),V(-70,30)]);pr(c,[(b,'#24385E')],[(blob([C(22,-90)+(0,),C(34,10),V(40,60)+(0,),V(170,60)+(0,),C(170,-90)+(0,)]),'#182848'),(tr,YEL)]+[(tube([V(-90,-46+i*-26),V(0,-38+i*-26),V(90,-46+i*-26)],[3,3,3]),'#3A527E') for i in range(3)],lw)
    # head: long, and most of it is face
    H0=add(C(0,0),(q['h'][0],HDY-CHS+q['h'][1]));nk=blob([C(-36,-44),C(-30,-74),C(0,-80),C(30,-74),C(36,-44),C(0,-34)]);pr(c,[(nk,CRM)],[(blob([C(8,-90)+(0,),C(12,-30)+(0,),C(60,-30)+(0,),C(60,-90)+(0,)]),CRD)],lw)
    c.save();c.translate(*H0);c.rotate(math.degrees(q['tilt']));c.scale(1/q['sq']**.5,q['sq']);X=q['yaw']*26;Y=q['nod']*14
    er=lambda sg:ell(sg*50-X*.5,8,11,17);pr(c,[(er(-1),SKN),(er(1),SKN)],(),lw)
    hd=blob([(-46,-20),(-40,-74),(0,-98),(40,-74),(46,-20),(46,36),(30,72),(0,82),(-30,72),(-46,36)]);pr(c,[(hd,SKN)],[(blob([(22+X*.4,-120,0),(30+X*.4,0),(14,100,0),(90,100,0),(90,-120,0)]),SKD,.75)]+([(ell(X+sg*30,26+Y,13,9),RED,.35*q['blush']) for sg in(-1,1)] if q['blush'] else []),lw)
    if q['cap']>0: k=q['cap'];cy=-44;pr(c,[(blob([(-50,cy+10,0),(-46,cy-34),(-20,cy-62),(20,cy-62),(46,cy-34),(50,cy+10,0),(0,cy+18)]),RED)],[(blob([(18,cy-90,0),(24,cy+30,0),(90,cy+30,0),(90,cy-90,0)]),REDD)],lw);pr(c,[(blob([(-54,cy-6),(0,cy+4),(54,cy-6),(53,cy+16),(0,cy+26),(-53,cy+16)]),RED)],[(blob([(18,cy-30,0),(24,cy+40,0),(90,cy+40,0),(90,cy-30,0)]),REDD)],lw)
    else: crv(c,[(-20+X*.3,-84),(-10+X*.3,-90),(4+X*.3,-91)],4.,'#FFFFFF');[crv(c,[(X*.5+i*9-9,-96),(X*.5+i*13-13,-112)],3.4) for i in range(3)]
    ey=-8+Y
    for i,sg in enumerate((-1,1)):
        x=X*1.15+sg*15;a,b_=13*q['eye']*(1-.12*max(0,sg*q['yaw'])),20*q['eye'];E=ell(x,ey,a,b_);L=q['lid']
        if L>=.95: crv(c,[(x-12,ey),(x,ey+7),(x+12,ey)],lw)
        else: F(c,E,'#FFFFFF');inside(c,E,lambda:(F(c,ell(x+q['px']*6,ey+q['py']*10,4.6*q['pr'],5.6*q['pr']),INKG),L>.02 and F(c,rrect(x-30,ey-60,60,60-b_+L*2*b_,0),SKD)));rd(c,E,lw*.8);L>.02 and ln(c,[(x-a,ey-b_+L*2*b_),(x+a,ey-b_+L*2*b_)],lw*.8)
        by=ey-31-q['brow']*10;g=q['ang']*sg*9;ln(c,[(x-14,by+g),(x+14,by-g)],8.)
    if q['tear']>0: u=q['tear'];p=blob([(X*1.15+32,ey+18+30*u-9,0),(X*1.15+39,ey+18+30*u+4),(X*1.15+32,ey+18+30*u+10),(X*1.15+25,ey+18+30*u+4)]);F(c,p,'#BFE8F2');eg(c,p,3.)
    mx,my=X*1.35,48+Y
    if q['o']>.05: m=ell(mx,my+16+14*q['o'],14+8*q['o'],6+20*q['o']);F(c,m,'#5A1626');eg(c,m,lw*.8)
    # the broom
    m=q['mo'];pf=1+.25*q['puff'];w=q['mw'];L=[]
    for sg in(-1,1):
        if q['half']==2 or q['half'] and sg<0: continue
        L.append(blob([(mx-sg*2,my-14),(mx+sg*30,my-18*pf-m*4),(mx+sg*62*pf,my-4-m*20+w*sg*4),(mx+sg*58*pf,my+16-m*22+w*sg*4),(mx+sg*28,my+22*pf-m*6),(mx-sg*2,my+10)]))
    L and pr(c,[(p,'#5A3420') for p in L],[(tube([(mx+sg*(12+i*14),my-20-m*3*i),(mx+sg*(14+i*15),my+26-m*3*i)],[1.8,1.8]),'#8A5A34') for sg in(-1,1) for i in range(4)],lw)
    if q['half']==2: [ln(c,[(mx+12+i*13,my+2),(mx+14+i*13,my-6)],3.) for i in range(3)]
    if q['half']: [ln(c,[(mx-12-i*13,my+2),(mx-14-i*13,my-6)],3.) for i in range(3)]
    pr(c,[(ell(X*1.9+2,22+Y,23,20),'#F08E72')],[(ell(X*1.9+10,30+Y,18,14),'#D8644E',.7)],lw);F(c,ell(X*1.9-8,14+Y,6,4),'#FFFFFF')
    c.restore();out['h']=H0
    if front: front(c,out)
    if q['arms']!='no': arm(-1);arm(1);hand and hand(c,out)
    c.restore();return out
# ------------------------------------------------------------------ the gull
G0=dict(at=(0.,0.),face=1,sit=0.,h=(0.,0.),yaw=.7,tilt=0.,sq=1.,open_=0.,wing=0.,fl=(-16.,0.,0.),fr=(22.,0.,0.),lean=0.,bob=0.,lump=None,puff=0.,sleep=0.,px=0.,wg=0.)
def gull(c,q,t=0,lw=5.5,mouthful=None):
    """white, round, and nobody in. She never blinks. sit: 1 on her belly. lump: how far down the throat something is"""
    q={**G0,**q};c.save();c.translate(*q['at']);c.scale(q['face'],1);s=q['sit'];by=-104*(1-s)-46*s+q['bob'];wd=1+.10*s+.08*q['puff'];c.rotate(math.degrees(q['lean']))
    for sg,f in((-1,q['fl']),(1,q['fr'])):
        if s<.9: A=(sg*17+4,by+44);k=(lerp(A[0],f[0],.5)-7,lerp(A[1],f[1],.5));eg(c,poly([A,k,(f[0],f[1]-6)],False),13);eg(c,poly([A,k,(f[0],f[1]-6)],False),6.5,YEL,1.,.6);p=move(blob([(-10,-3,0),(4,-9),(28,-2,0),(16,0),(24,4,0),(0,3)]),f[0],f[1],f[2]);pr(c,[(p,YEL)],(),lw*.8,(-2,2))
    tl=blob([(-62*wd,by-10),(-128,by-26,0),(-120,by-6,0),(-132,by+8,0),(-60*wd,by+24)]);pr(c,[(tl,INKG)],(),lw)
    # the throat: a thick bent brush, so that things can go down it
    hx,hy=34+q['h'][0],by-84+q['h'][1];N=[(26,by-10),(lerp(26,hx,.45)+4,lerp(by-10,hy,.5)),(hx,hy)];nk=band(N,[42,33,35]);bd=blob([(-72*wd,by-6),(-56*wd,by-40),(-6,by-56),(48,by-44),(74*wd,by-2),(56*wd,by+38),(0,by+52),(-52*wd,by+38)]);hd=ell(hx,hy,42,40);parts=[(bd,'#FFFFFF'),(nk,'#FFFFFF'),(hd,'#FFFFFF')]
    if q['lump'] is not None: u=q['lump'];p=lp(N[2],N[1],u*2) if u<.5 else lp(N[1],N[0],u*2-1);parts.append((ell(p[0]+4,p[1],40+6*sin(u*pi),30),'#FFFFFF'))
    pr(c,parts,[(blob([(-90,by+16),(0,by+30),(90,by+10),(90,by+80,0),(-90,by+80,0)]),'#D6E4E0'),(ell(hx-34,hy+26,24,40),'#D6E4E0')],lw)
    w=q['wing'];wy=by-10;T=[(-6,wy-24),(-50-20*w,wy-30-70*w),(-104-10*w,wy+6-150*w)];W_=blob([(30,wy-20),(-20,wy-38-20*w),(-80-20*w,wy-22-90*w),(-128-10*w,wy+10-190*w,0),(-70,wy+22-60*w),(-6,wy+24)]);pr(c,[(W_,GRY)],[(blob([(-84,wy-60-120*w,0),(-92,wy+40-80*w,0),(-190,wy+40-200*w,0),(-190,wy-60-260*w,0)]),INKG),(blob([(-60,wy+4),(20,wy+4),(20,wy+40,0),(-90,wy+40,0)]),GRD,.7)],lw)
    c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));c.scale(1/q['sq']**.5,q['sq']);X=q['yaw']*20;o=q['open_']*17
    bx=X*1.1+20*q['yaw'];d=1 if q['yaw']>=0 else -1;L=30+34*abs(q['yaw'])
    if o>1: F(c,poly([(bx,6),(bx+d*L*.8,8),(bx+d*L*.6,14+o)]),'#5A1626')
    pr(c,[(blob([(bx-d*8,8,0),(bx+d*L*.5,12+o*.5),(bx+d*L*.82,13+o,0),(bx+d*L*.4,20+o*.8),(bx-d*6,18)]),YEL)],[(ell(bx+d*L*.55,17+o*.8,7,5),RED)],lw*.85,(-3,3));pr(c,[(blob([(bx-d*10,8,0),(bx-d*6,-8),(bx+d*L*.45,-8),(bx+d*L,6,0),(bx+d*L*.94,14,0),(bx+d*L*.4,9)]),YEL)],(),lw*.85,(-3,3))
    for sg in(-1,1):
        x=X*.9+sg*19*(1-.22*abs(q['yaw']));r=12.5*(1-.16*max(0,-sg*q['yaw']*1.))
        if q['sleep']>.5: crv(c,[(x-11,-10),(x,-4),(x+11,-10)],lw)
        else: F(c,ell(x,-12,r,13),'#FFF3B8');rd(c,ell(x,-12,r,13),lw*.8);F(c,ell(x+q['px']*4,-12,3.1,3.3),INKG)
    c.restore();mouthful and mouthful(c,(hx+bx+d*L*.8,hy+12+o*.6));c.restore();return hx,hy
def egg(c,x,y,s=1.,a=0.,crack=0.,cap=False,peeled=False,lw=5.5):
    """(x,y): where it stands"""
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(math.degrees(a));E=blob([(-27,-24),(-20,-54),(0,-70),(20,-54),(27,-24),(0,0)]);pr(c,[(E,'#FFFFFF' if peeled else '#F6D9B0')],[(blob([(8,-80,0),(12,-30),(2,4,0),(50,4,0),(50,-80,0)]),'#DDEAE6' if peeled else '#E2B684')],lw/s**.5);F(c,ell(-10,-46,5,8,.3),'#FFFFFF')
    if crack>0: P=[(-27,-34),(-16,-28),(-8,-38),(2,-28),(10,-37),(18,-29),(27,-36)];n=max(2,int(1+crack*6));ln(c,P[:n],4.4)
    if cap: pr(c,[(blob([(-25,-50,0),(-20,-74),(0,-86),(20,-74),(25,-50,0),(0,-44)]),RED)],[(blob([(8,-90,0),(10,-40,0),(40,-40,0),(40,-90,0)]),REDD)],lw/s**.5)
    c.restore()
def cup(c,x,y,s=1.,lw=5.5): c.save();c.translate(x,y);c.scale(s,s);pr(c,[(blob([(-26,-34,0),(26,-34,0),(20,-12),(5,-6),(16,0,0),(-16,0,0),(-5,-6),(-20,-12)]),RED)],[(blob([(6,-40,0),(6,4,0),(40,4,0),(40,-40,0)]),REDD)],lw/s**.5);c.restore()
def spoon(c,x,y,a,s=1.,lw=5.): c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);pr(c,[(rrect(-6,-4,64,8,4),'#D6E4E0'),(ell(76,0,22,14),'#D6E4E0')],[(ell(78,3,14,7),GRY)],lw,(-3,3));c.restore()
if __name__=='__main__':
    S=skia.Surface(2400,1400);c=S.getCanvas();c.clear(col('#8CCBB6'))
    keeper(c,dict(at=(200,640)));keeper(c,dict(at=(480,640),yaw=-.5,px=-.6,ang=.8,brow=-.4,mo=-.6,hl=(-120,-330),kl='zeig',bl=-1));keeper(c,dict(at=(780,640),yaw=.1,px=0,eye=1.25,pr=.6,brow=1.4,mo=.2,o=.8,hl=(-110,-440),hr=(110,-440),kl='offen',kr='offen',bl=-1,br=1));keeper(c,dict(at=(1080,640),yaw=.5,mo=1.,lid=.4,brow=.6,blush=1.,cap=0));keeper(c,dict(at=(1380,640),yaw=.4,half=True,brow=.2,lid=.3,mo=-.5));gull(c,dict(at=(1700,640)));gull(c,dict(at=(1980,640),sit=1.,yaw=0.));gull(c,dict(at=(2230,640),yaw=-.6,wing=.6,open_=1.,h=(6,-30)))
    cup(c,200,1200,1.6);egg(c,200,1160,1.6);egg(c,420,1200,1.6,.2,.8);egg(c,640,1200,1.6,cap=True);egg(c,860,1200,1.6,peeled=True);spoon(c,980,1160,-.5,1.4);gull(c,dict(at=(1350,1200),sit=1.,yaw=0.,puff=1.),0,7.);gull(c,dict(at=(1700,1200),lump=.5,yaw=.5));gull(c,dict(at=(2040,1200),sit=1.,yaw=.4,sleep=1.,h=(-8,40),tilt=.2))
    cv2.imwrite('/tmp/gu_cast.jpg',S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,90])
