"""bag_set.py: a bus stop on a pink afternoon, and what's in the bag. python3 bag_set.py -> /tmp/bagset.jpg"""
from bag_cast import *
FY=900.
def Rr(c,x,y,w,h,cl,r=0,a=1.): F(c,rrect(x,y,w,h,r),cl,a)
def Pg(c,P,cl,a=1.): F(c,poly(P),cl,a)
# ------------------------------------------------------------------ outside
BX,SX_,WX=760.,420.,1330.                    # the bench, the sign, the cabin
def draussen(c,t=0):
    Rr(c,-1200,-1400,4600,2700,'#FFD3C9');Rr(c,-1200,-1400,4600,1300,'#FFC2C4');q=ell(1500,250,210,210);F(c,q,'#FFEFC9');dots(c,q,1290,40,1710,470,'#FFC36B',26,0,11)
    [(F(c,q2,'#FFF6EE'),dots(c,q2,x-200,y-60,x+200,y+70,'#FFC2C4',20,0,7)) for x,y,s in((300,120,1.),(1000,-60,1.3),(1950,60,.9)) for q2 in[skia.Op(skia.Op(ell(x-90*s,y,90*s,50*s),ell(x+10*s,y-28*s,100*s,70*s),skia.PathOp.kUnion_PathOp),ell(x+110*s,y+6*s,80*s,46*s),skia.PathOp.kUnion_PathOp)]]
    h=blob([(-1200,FY-60,0),(-700,FY-330),(-100,FY-210),(500,FY-380),(1200,FY-190),(1800,FY-340),(2500,FY-200),(3400,FY-300),(3400,FY,0),(-1200,FY,0)]);F(c,h,'#9FD8C0');dots(c,h,-1200,FY-380,3400,FY-20,'#6FBFA6',30,0,13)
    Rr(c,-1200,FY-70,4600,900,'#FFCB52');Rr(c,-1200,FY-70,4600,14,'#E8A82E');Rr(c,-1200,FY+110,4600,14,'#E8A82E');Rr(c,-1200,FY+124,4600,900,'#8E6BB8');[Rr(c,-1100+i*330,FY+210,190,20,'#FFE9C9',8) for i in range(14)];g=rrect(-1200,FY-56,4600,166,0);dots(c,g,-1200,FY-40,3400,FY+110,'#F2B23A',26,0,8)
def baum(c,x,t,s=1.): c.save();c.translate(x,FY-60);c.scale(s,s);W=Wob(c,t+11,7.);W.gr([(one([(0,0),(-4,-190)],[17,12]),'#A8583C')]);p=W.sh(ell(0,-300,130,138),'#3FA88C');dots(c,p,-130,-440,130,-160,'#2C8872',24,0,11);c.restore()
def bank(c,x,t,part='all'):
    W=Wob(c,t+2,7.)
    if part in('all','back'): [W.gr([(rrect(x-190,FY-236+i*46,380,32,8),'#38B0A6')],[(rrect(x-190,FY-216+i*46,380,20,0),'#268C86')]) for i in(0,1)];[W.gr([(rrect(x+k*160-9,FY-240,18,150,4),'#E8472E')]) for k in(-1,1)];W.gr([(rrect(x-206,FY-112,412,30,9),'#38B0A6')],[(rrect(x-206,FY-94,412,20,0),'#268C86')]);[W.gr([(rrect(x+k*160-11,FY-84,22,86,4),'#E8472E')]) for k in(-1,1)]
def schild(c,x,t): W=Wob(c,t+4,7.);W.gr([(rrect(x-8,FY-440,16,442,4),'#FFF6EE')],[(rrect(x+2,FY-440,10,442,0),'#E0C8D8')]);W.gr([(ell(x,FY-480,74,74),'#4A78D8')],[(blob([(x+20,FY-570,0),(x+34,FY-480),(x+10,FY-390,0),(x+90,FY-390,0),(x+90,FY-570,0)]),'#3560B8')]);W.gr([(rrect(x-44,FY-512,88,52,12),WHI)],lw=5);[F(c,rrect(x-36+i*25,FY-504,20,20,3),'#4A78D8') for i in range(3)];[F(c,ell(x+k*24,FY-458,9,9),INK) for k in(-1,1)]
def klo(c,x,t,do=0.,rot=0.,busy=False):
    """for when one has to. do: how far the door is open"""
    c.save();c.translate(x,FY-30);c.rotate(rot*57.3);W=Wob(c,t+6,7.);W.gr([(rrect(-130,-500,260,500,12),'#4A86E8')],[(rrect(60,-500,90,500,0),'#3467C4')]);W.gr([(blob([(-150,-496,0),(-120,-548),(0,-566),(120,-548),(150,-496,0)]),'#FF7E9E')],[(rrect(50,-600,120,120,0),'#D9547A')])
    F(c,rrect(-96,-440,192,428,6),'#2A1B52');w=192*(1-do*.86);p=poly([(-96,-440),(-96+w,-440+20*do),(-96+w,-12+26*do),(-96,-12)]);W.gr([(p,'#6BA4F8')],[(rrect(-96+w-40*(1-do),-460,80,500,0),'#4A86E8')]);k=1-do*.86;hx=-96+w*.5;W.gr([(blob([(hx,-300,0),(hx-34*k,-340),(hx-24*k,-366),(hx,-350,0),(hx+24*k,-366),(hx+34*k,-340)]),'#2A1B52')],lw=5);W.gr([(ell(-96+w*.84,-210,13*k+2,13),'#E8364A' if busy else '#8FD36B')],lw=5,dev=.6);c.restore()
# ------------------------------------------------------------------ inside
def quilt(c,x0,y0,x1,y1,ox=0.,oy=0.,cl='#4B2488',li='#5F36A6',kn='#9A6CE0',sp=170.):
    Rr(c,x0,y0,x1-x0,y1-y0,cl);n=int((x1-x0+y1-y0)/sp)+4
    for i in range(-n,n): a=i*sp+ox%sp;[c.drawLine(a+x0+k*0,y0,a+x0+k*(y1-y0),y1,skia.Paint(AntiAlias=True,Color=col(li),StrokeWidth=9)) for k in(1,)];c.drawLine(a+x0+(y1-y0),y0,a+x0,y1,skia.Paint(AntiAlias=True,Color=col(li),StrokeWidth=9))
    # where the lines cross there's a button
    H_=y1-y0;j=0
    while j*sp/2<H_:
        i=0
        while i*sp<x1-x0+2*sp:
            x=x0+(ox%sp)+(i-1)*sp+(sp/2 if j%2 else 0)+(((H_/ (sp/2))%2)*0);y=y0+j*sp/2;F(c,ell(x,y,12,12),kn);F(c,ell(x-3,y-4,4,4),'#D9BFFF');i+=1
        j+=1
def rim(c,t,o=0.,x=960.,y=-150.,w=2300.,lw=46.,face=None,W_=None):
    """the way out, high up. o: how far it's open"""
    W=W_ or Wob(c,t,9.,dev=2.4,seg=80.);d=430*o;up=[(x-w/2,y-60),(x-w*.28,y-d*.22),(x,y-d*.32),(x+w*.28,y-d*.22),(x+w/2,y-60)];dn=[(x-w/2,y-60),(x-w*.28,y+d*.74),(x,y+d),(x+w*.28,y+d*.74),(x+w/2,y-60)]
    if o>.02:
        A_=spline(up,14.);B_=spline(dn,14.);p=skia.Path();p.moveTo(*map(float,A_[0]));[p.lineTo(*map(float,q)) for q in A_[1:]];[p.lineTo(*map(float,q)) for q in B_[::-1]];p.close();F(c,p,'#FFD3C9');c.save();c.clipPath(p,True);F(c,ell(x+500,y+40,170,170),'#FFEFC9');face and face(c);c.restore()
    for P,k in((up,1),(dn,-1)): q=W.wo(P);W.rd(q,lw);W.rd(q,lw-16,GOL);W.rd(q,8,'#FFE9A0',.7)
    [W.gr([(ell(x+k*(34+16*o),y-20+(d if k<0 else -d*.32),50,50),GOL)],[(ell(x+k*(34+16*o)+16,y-2+(d if k<0 else -d*.32),40,40),GOD),(ell(x+k*(34+16*o)-18,y-40+(d if k<0 else -d*.32),12,9),'#FFF3C4')]) for k in(-1,1)]
def stift(c,x,y,h,t,cl='#E8364A',cd='#B0203C',s=1.,W=None,cap='#FFC93C',capd='#E39A1C',lw=7.,a=0.):
    """a lipstick. from down here it's a tower"""
    c.save();c.translate(x,y);c.rotate(a*57.3);c.scale(s,s);W=W or Wob(c,t+int(x)%5,lw);W.gr([(blob([(-44,-h+60,0),(-44,-h-40),(-20,-h-86),(30,-h-120),(44,-h-90),(44,-h+60,0)]),cl)],[(rrect(12,-h-140,60,240,0),cd)]);W.gr([(rrect(-56,-h+44,112,h*.46,5),cap)],[(rrect(18,-h+30,60,h*.6,0),capd)]);W.gr([(rrect(-70,-h*.54+30,140,h*.54-30,6),'#3A2A6A')],[(rrect(22,-h*.54,80,h,0),'#2A1C50')]);c.restore()
def flakon(c,x,y,s,t,cl='#8FE3E0',cd='#5CBBC4',lw=7.): c.save();c.translate(x,y);c.scale(s,s);W=Wob(c,t+2,lw);W.gr([(rrect(-22,-330,44,60,5),'#FFC93C')]);W.gr([(ell(0,-350,36,30),'#FF7E9E')]);W.gr([(blob([(-100,-10,0),(-110,-160),(-60,-262),(60,-262),(110,-160),(100,-10,0)]),'#D8F6F2')],[(rrect(-120,-150,240,160,0),cl),(rrect(50,-280,90,290,0),cd,)]);W.ln([(-70,-190),(-76,-120)],9,'#FFFFFF');c.restore()
def key(c,x,y,s,t,a=0.,lw=7.): c.save();c.translate(x,y);c.rotate(a*57.3);c.scale(s,s);W=Wob(c,t+int(x)%4,lw);p=skia.Op(ell(0,-330,74,74),ell(0,-330,34,34),skia.PathOp.kDifference_PathOp);W.gr([(rrect(-14,-270,28,272,5),GOL),(rrect(10,-70,46,20,3),GOL),(rrect(10,-32,34,20,3),GOL),(p,GOL)],[(rrect(3,-272,16,280,0),GOD),(blob([(20,-420,0),(40,-330),(10,-240,0),(100,-240,0),(100,-420,0)]),GOD)]);c.restore()
def hut_(c,x,y,s,t,lw=7.): # a thimble
    c.save();c.translate(x,y);c.scale(s,s);W=Wob(c,t+3,lw);p=W.gr([(blob([(-90,0,0),(-76,-120),(-50,-176),(0,-190),(50,-176),(76,-120),(90,0,0)]),'#C9D3E8')],[(blob([(30,-200,0),(44,-100),(50,10,0),(120,10,0),(120,-200,0)]),'#9AA8C8')]);[F(c,ell(-60+i*26+(j%2)*13,-150+j*24,5,5),'#8593B8') for i in range(6) for j in range(4) if abs(-60+i*26+(j%2)*13)<62];W.gr([(rrect(-98,-20,196,24,8),'#FFC93C')]);W.gr([(blob([(-26,-20,0),(-26,-66),(0,-84),(26,-66),(26,-20,0)]),'#3A1E5E')],lw=lw*.8);c.restore()
def road(c,x0,x1,y,t):
    """somebody measured it"""
    Rr(c,x0,y-14,x1-x0,96,'#FFD84A');Rr(c,x0,y+66,x1-x0,16,'#E3AE22');W=Wob(c,t,7.,seg=90.);W.ln([(x0,y-14),(x1,y-14)]);W.ln([(x0,y+82),(x1,y+82)]);i=int(x0//40)
    while i*40<x1: h=44 if i%5==0 else 24;Rr(c,i*40-3,y-10,6,h,INK);i+=1
def innen(c,cx,t,o=0.,face=None,ry=-150.,sky=True,near=True,cy=520.):
    """cx: where the camera is. things far away hardly move"""
    if sky: L=cx-1700;quilt(c,L,-1500,L+3400,1000,ox=-cx*.10);rim(c,t,o,cx,ry,3400.,face=face)
    def lay(d,f): c.save();c.translate(cx*(1-d),0);f();c.restore()
    F1_,F2_,F3_='#6A3FB4','#7C50C8','#9468DC'
    def far():
        R=random.Random(12);x=-900
        while x<3600:
            k=R.randrange(4);h=R.uniform(230,520);cl=F1_
            if k==0: F(c,blob([(x-40,FY,0),(x-40,FY-h),(x-16,FY-h-50),(x+30,FY-h-80),(x+40,FY-h-50),(x+40,FY,0)]),cl);Rr(c,x-54,FY-h*.62,108,h,cl)
            elif k==1: [Rr(c,x-90+i*22,FY-h*.8,13,h,cl,5) for i in range(9)];Rr(c,x-100,FY-h*.8-60,204,80,cl,20)
            elif k==2: F(c,blob([(x-80,FY,0),(x-90,FY-h*.5),(x-40,FY-h*.8),(x+40,FY-h*.8),(x+90,FY-h*.5),(x+80,FY,0)]),cl);Rr(c,x-20,FY-h*.96,40,90,cl,6)
            else: F(c,skia.Op(ell(x,FY-h*.7,70,70),ell(x,FY-h*.7,32,32),skia.PathOp.kDifference_PathOp),cl);Rr(c,x-13,FY-h*.6,26,h,cl)
            x+=R.uniform(150,260)
    lay(.30,far)
    def mid():
        p=blob([(-1500,FY+40,0),(-1100,FY-170),(-600,FY-60),(-100,FY-230),(500,FY-80),(1000,FY-250),(1700,FY-90),(2300,FY-240),(3000,FY-90),(3700,FY-220),(4600,FY-90),(4600,FY+40,0)]);F(c,p,F2_);c.save();c.clipPath(p,True);[Rr(c,-1500+i*90,FY-300,45,400,F3_,0,.5) for i in range(70)];[Rr(c,-1500,FY-300+i*70,6200,35,F3_,0,.5) for i in range(6)];c.restore()
    lay(.55,mid);Rr(c,cx-2400,FY-20,4800,1400,'#8A5AD6');g=rrect(cx-2400,FY-20,4800,900,0);c.save();c.translate((cx*0)%26,0);dots(c,None,(cx-1700)//26*26,FY+90,cx+1700,FY+620,'#6F42BC',26,0,12);c.restore()
def spiegel(c,x,y,rx,ry,t): W=Wob(c,t,9.,seg=60.);W.gr([(ell(x,y+10,rx+34,ry+22),GOL)],[(ell(x,y+34,rx+34,ry+22),GOD)]);p=W.sh(ell(x,y,rx,ry),'#C9F0F4');return p
def lids(c,u,t):
    """the picture is a bag as well"""
    if u<=0: return
    W=Wob(c,t,9.,dev=2.,seg=80.)
    for k in(-1,1):
        yc=lerp(-190,548,u) if k<0 else lerp(1270,532,u);bul=lerp(150,0,u);P=[(-60,yc+k*bul*-1*0+(-k)*-bul*(-1)*0),(480,yc),(960,yc),(1440,yc),(1980,yc)];P=[(x,yc-k*-1*bul*(1-((x-960)/1020.)**2)*-1*(1)) for x,_ in P];p=skia.Path();Q=spline([(float(a),float(b)) for a,b in P],16.);p.moveTo(float(Q[0][0]),float(Q[0][1]));[p.lineTo(float(a),float(b)) for a,b in Q[1:]];p.lineTo(2100,-400 if k<0 else 1500);p.lineTo(-200,-400 if k<0 else 1500);p.close();c.save();c.clipPath(p,True);quilt(c,-100,-420,2050,1500,cl='#2E1458',li='#3E2070',kn='#6A45A8');c.restore();q=W.wo(P);W.rd(q,50);W.rd(q,34,GOL);W.rd(q,8,'#FFE9A0',.7)
    [W.gr([(ell(960+k*36,(lerp(-190,548,u)+lerp(150,0,u) if k<0 else lerp(1270,532,u)-lerp(150,0,u))+(-8 if k<0 else 8),54,54),GOL)],[(ell(960+k*36+16,(lerp(-190,548,u)+lerp(150,0,u) if k<0 else lerp(1270,532,u)-lerp(150,0,u))+(12 if k<0 else 28),44,44),GOD)]) for k in(-1,1)]
def pic(f,m=None):
    S_=skia.Surface(W,H);c=S_.getCanvas();c.clear(col('#2E1458'));m is not None and c.setMatrix(m);f(c);return S_.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
def mtx(k,cx,cy,sk=(0,0),r=0.): m=skia.Matrix();m.setAll(k,0,960-cx*k+sk[0],0,k,540-cy*k+sk[1],0,0,1);r and m.postRotate(r,960,540);return m
if __name__=='__main__':
    R=[];A=lambda f,m:R.append(pic(f,m))
    def a(c): draussen(c);baum(c,1080,0);baum(c,120,0,.8);klo(c,WX,0);schild(c,SX_,0);bank(c,BX,0);timo(c,dict(at=(BX,FY),p=(0,-34),kn=-1,fl=(44,-36,.2),fr=(76,-32,.2),hr=(56,-150),kr='griff',ar=-.5,br=1,m=M(14,0,1)),0,hand=lambda c_,o:lolly(c_,o[1][0][0]+14,o[1][0][1]-16,.8,.2))
    def b(c): draussen(c);klo(c,WX,0,.8);bank(c,BX,0);olga(c,dict(at=(500,FY+10),m=M(14,.7,0),brow=1.,fl=(-6,0,0),fr=(10,0,0),hl=(-40,-160),hr=(170,-250),kr='griff'),0,hand=lambda c_,o:bag(c_,o[1][0][0]+10,o[1][0][1]+230,{},0))
    A(a,mtx(.92,900,560));A(b,mtx(.92,800,560));A(lambda c:(innen(c,900,0),stift(c,300,FY+10,520,0),flakon(c,700,FY+10,1.,0),key(c,1000,FY+10,1.2,0),hut_(c,1300,FY+10,1.2,0),road(c,-600,2600,FY+20,0),timo(c,dict(at=(560,FY+60),s=.6),0),glove(c,900,FY+60,dict(s=.8,lol=True),0)),mtx(.80,900,430));A(lambda c:(innen(c,900,0,1.,lambda c_:timo(c_,dict(at=(900,520),s=3.2,arms=0,legs=0,py=.9,lid=.3),0),ry=-120),road(c,-600,2600,FY+20,0),bank(c,900,0)),mtx(.80,900,430))
    A(lambda c:(draussen(c),lids(c,.45,0)),mtx(1.,960,540));A(lambda c:(innen(c,900,0),(lambda p:None)(spiegel(c,900,FY+90,700,110,0))),mtx(.8,900,430))
    cv2.imwrite('/tmp/bagset.jpg',np.vstack([np.hstack([cv2.resize(q,(1100,619),interpolation=cv2.INTER_AREA) for q in R[i:i+2]]) for i in range(0,6,2)]),[1,92])
