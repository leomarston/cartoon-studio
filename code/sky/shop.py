"""shop.py: the barber's. A chair, a mirror, a jar one isn't allowed to touch, and a fan that looks to and fro. python3 shop.py -> /tmp/shop.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/sky']
from sky_set import *
CT=640.;JX,TX,CHR,BX=1290.,1700.,790.,1010.             # top of the counter; jar, towels, chair, barber
MX0,MY0,MX1,MY1=540.,196.,1040.,596.
CANDY=('#F2494F','#F5B82E','#7CCB4A','#FF9CC4','#FFFFFF','#8A5BC8','#5FB4EE')
def shop(c):
    x0,x1=-700.,3100.
    grad(c,x0,-500,x1-x0,1400,('#F2D9A6','#FFEFC8','#FFF3D6'));F(c,rrect(x0,520,x1-x0,360,0),'#8FD3C4')
    for i in range(int((x1-x0)/60)+1): F(c,rrect(x0+i*60,520,3,350,0),'#6CB8AE',.8)
    for j in range(6): F(c,rrect(x0,520+j*60,x1-x0,3,0),'#6CB8AE',.8)
    R=random.Random(4);[F(c,rrect(x0+60*int(R.random()*63)+3,523+60*int(R.random()*6),57,57,0),'#A8E2D4' if R.random()<.6 else '#78C4B8',.8) for _ in range(90)]
    F(c,rrect(x0,506,x1-x0,16,0),'#C8553D');F(c,rrect(x0,520,x1-x0,6,0),'#8A3444',.5);[F(c,rrect(x0+i*120,-500,60,1006,0),'#F0D39A',.38) for i in range(32)]
    # the window, and the noon that comes in
    F(c,rrect(1452,120,420,350,4),'#FFFFFF');F(c,rrect(1452,456,420,20,2),'#D8C4A0');c.save();c.clipRect(skia.Rect.MakeXYWH(1470,138,384,316));c.save();c.translate(560,-300);c.scale(.9,.9);sky(c);sea(c);town(c,far=.35,base=790,seed=9);c.restore()
    for i in range(7): F(c,rrect(1470,138+i*20,384,13,0),'#F6E7C4');F(c,rrect(1470,149+i*20,384,3,0),'#B89A7A')
    c.restore();F(c,rrect(1656,276,12,180,0),'#FFFFFF');F(c,rrect(1470,276,384,9,0),'#FFFFFF')
    F(c,poly([(1470,520),(1854,520),(1500,1300),(960,1300)]),'#FFF6C8',.20)
    # the mirror
    F(c,rrect(MX0+10,MY0+14,MX1-MX0,MY1-MY0,14),'#9A6A4A',.35);F(c,rrect(MX0-24,MY0-24,MX1-MX0+48,MY1-MY0+48,16),'#B8703E');F(c,rrect(MX0-24,MY0-24,MX1-MX0+48,14,7),'#E0A05E');F(c,rrect(MX0-8,MY0-8,MX1-MX0+16,MY1-MY0+16,8),'#7E4430');grad(c,MX0,MY0,MX1-MX0,MY1-MY0,('#BFE6EA','#9CD2DE','#8AC4D6'));c.save();c.clipRect(skia.Rect.MakeXYWH(MX0,MY0,MX1-MX0,MY1-MY0))
    F(c,rrect(MX0,520,900,200,0),'#7CC0BC');F(c,rrect(MX0+300,MY0+40,130,190,2),'#E8F6F2',.8);[F(c,poly([(X,MY0-10),(X+w,MY0-10),(X+w-330,MY1+10),(X-330,MY1+10)]),'#FFFFFF',.34) for X,w in((820,60),(910,22),(1180,90))];c.restore()
    # shelves of bottles to the left
    for y in(250,430):
        F(c,rrect(80,y,360,18,2),'#B8703E');F(c,rrect(80,y+14,360,8,0),'#7E4430');X=100
        for i in range(8): w=22+16*R.random();h=50+56*R.random();cl=['#E8543A','#3FB08F','#F2C14E','#5F8FD0','#C86A92','#7E6AB8'][R.randrange(6)];F(c,rrect(X,y-h,w,h,5),cl);F(c,rrect(X+w*.62,y-h,w*.38,h,4),mixc(cl,'#3A2A5A',.4));F(c,rrect(X+w*.3,y-h-14,w*.4,16,2),'#F6F1E0');F(c,rrect(X+4,y-h+8,4,h-18,2),'#FFFFFF',.55);X+=w+10
    # the counter
    F(c,rrect(470,CT,1420,26,4),'#FBF3E0');F(c,rrect(470,CT+20,1420,10,0),'#B89A8A');F(c,rrect(490,CT+30,1380,232,0),'#C8553D');F(c,rrect(490,CT+30,1380,18,0),'#8A3444',.55)
    for i in range(6): X=510+i*228;F(c,rrect(X,CT+58,208,188,6),'#DC6A4A');F(c,rrect(X,CT+58,208,8,4),'#F0916A');F(c,rrect(X+150,CT+66,58,180,4),'#A8443C',.6);F(c,rrect(X+80,CT+92,48,10,5),'#F2C14E')
    # floor
    F(c,rrect(x0,872,x1-x0,1200,0),'#F4E8D0');ys=[872+520*(i/8.)**1.5 for i in range(9)];e=lambda X,y:X+(X-1250)*(y-872)/700.
    for j in range(8):
        for i in range(32):
            if (i+j)%2: X=x0+i*120;F(c,poly([(e(X,ys[j]),ys[j]),(e(X+120,ys[j]),ys[j]),(e(X+120,ys[j+1]),ys[j+1]),(e(X,ys[j+1]),ys[j+1])]),'#4E8FA0')
    F(c,rrect(x0,866,x1-x0,10,0),'#8A3444',.6);F(c,poly([(1240,930),(1640,930),(1420,1300),(860,1300)]),'#FFF6C8',.26)
    # the door, with strings of beads
    F(c,rrect(2080,190,300,690,4),'#FFFFFF');F(c,rrect(2100,212,260,668,0),'#3E7FB0');grad(c,2100,212,260,668,('#7CC8E8','#CDEBEA','#F2D9A6'))
def beads(c,t,sw=0.):
    for i in range(15): X=2106+i*18;P=[(X+sw*(j/9.)**1.5*(26+8*sin(i*2.+t*.4)),212+j*72) for j in range(10)];line_(c,spline(P,20).tolist(),3,'#8A3444');[F(c,ell(*p,6,8),('#E8543A','#F2C14E','#3FB08F')[(i+j)%3]) for j,p in enumerate(P[1:])]
def chair(c,x,y,part,t=0):
    c.save();c.translate(x,y);G=Gp(c,5.4);RD1,RD2,CR,CR2='#D63E3E','#94283A','#DCE6EE','#8E9AB8'
    if part=='back':
        G.group([(blob([(-26,-70,0),(26,-70,0),(20,-22),(56,-8),(60,4,0),(-60,4,0),(-56,-8),(-20,-22)]),CR)],[(blob([(8,-80,0),(8,-20),(70,10,0),(90,-80,0)]),CR2)])
        G.group([(blob([(-60,-110,0),(-66,-240),(-52,-282),(52,-282),(66,-240),(60,-110,0)]),RD1)],[(blob([(20,-300,0),(28,-200),(20,-100,0),(90,-100,0),(90,-300,0)]),RD2),(rrect(-52,-226,104,5,2),RD2)])
        G.group([(blob([(-78,-124,0),(78,-124,0),(84,-82),(70,-66,0),(-70,-66,0),(-84,-82)]),RD1)],[(blob([(-90,-92,0),(90,-96,0),(90,-50,0),(-90,-50,0)]),RD2)])
    else:
        for sg in(-1,1): G.group([(blob([(sg*66,-180),(sg*104,-184),(sg*108,-162),(sg*70,-158)]),RD1),(rrect(sg*88-7,-164,14,70,3),CR)],[(rrect(sg*88+1,-160,8,70,2),CR2),(blob([(sg*66,-166),(sg*108,-168),(sg*110,-150),(sg*66,-150)]),RD2)])
        G.group([(poly([(-54,-14),(54,-14),(66,8),(-66,8)]),CR)],[(poly([(-70,0),(70,0),(70,12),(-70,12)]),CR2)])
    c.restore()
def fan(c,x,y,s,ph,t,on=1.,w=5.4,rib=1.,broken=0.):
    """from behind. ph -1 looks left, 1 looks right. the ribbons say where the wind goes"""
    c.save();c.translate(x,y);c.scale(s,s);G=Gp(c,w);G.group([(blob([(-70,176,0),(-60,150),(-16,140),(-13,20,0),(13,20,0),(16,140),(60,150),(70,176,0)]),'#3FA7A0')],[(blob([(4,10,0),(6,146),(40,156),(74,180,0),(100,180,0),(100,10,0)]),'#23736E')])
    c.rotate(math.degrees(broken));sx=max(.42,cos(ph*1.05));d=sin(ph*1.05);r=112
    if on>.05 and rib:
        for i,cl in enumerate(('#F2494F','#F5B82E','#FFFFFF')):
            b=(d*20+(i-1)*34*sx,-80+abs(i-1)*10);P=[(b[0]+(d*38*on+(i-1)*9*(1-abs(d)))*j+7*sin(t*1.1-j*.9+i*2)*min(1,j*.5)*(.4+abs(d)),b[1]-(26-14*abs(d))*on*j+7*cos(t*1.2-j+i)*min(1,j*.5)+(1-on)*30*j) for j in range(7)];G.group([(tube(P,[6,6.5,6.5,6,5,4,2.5]),cl)],lw=3.6)
    e=ell(0,0,r*sx,r);F(c,e,'#DFF2F0',.30);c.save();c.clipPath(e,True);c.scale(sx,1.);a0=t*1.35*on+t*.0
    for i in range(4): a=a0+i*pi/2;F(c,blob([polar((0,0),a-.2,16),polar((0,0),a-.42,70),polar((0,0),a-.12,104),polar((0,0),a+.36,96),polar((0,0),a+.3,40)]),'#F2C14E',.92 if on<.3 else .60);on>.3 and F(c,blob([polar((0,0),a+.3,16),polar((0,0),a+.36,96),polar((0,0),a+.75,92),polar((0,0),a+.7,30)]),'#F2C14E',.30)
    c.restore();[edge(c,ell(0,0,r*k*sx,r*k),3.4 if k<1 else 8.5) for k in(.38,.70,1.)];[line_(c,[(r*.2*cos(a)*sx,r*.2*sin(a)),(r*cos(a)*sx,r*sin(a))],2.8) for a in np.linspace(0,2*pi,15)[:-1]];edge(c,ell(-1,-1.5,r*sx,r),4.,'#7FD0C8')
    G.group([(ell(d*-14,4,36,34),'#3FA7A0'),(rrect(-9,20,18,24,4),'#3FA7A0')],[(ell(d*-14+12,16,32,30),'#23736E'),(ell(d*-14-10,-9,10,6,-.5),'#A8E8DE')]);c.restore()
def candy(c,x,y,i,r=15.,lw=3.6): G=Gp(c,lw);cl=CANDY[i%7];G.group([(ell(x,y,r,r*.94),cl)],[(ell(x+r*.4,y+r*.5,r*.95,r*.9),mixc(cl,'#5A2A6E',.32)),(ell(x-r*.36,y-r*.4,r*.28,r*.2,-.5),'#FFFFFF')])
def jar(c,x,y,n=20,lid=True,part='all',lx=0.,ly=0.,la=0.):
    """y: where it stands"""
    if part in('all','in'):
        F(c,blob([(x-62,y-4),(x-66,y-112),(x-44,y-138),(x+44,y-138),(x+66,y-112),(x+62,y-4)]),'#E4F6F6',.42);R=random.Random(5);k=0
        for j in range(6):
            for i in range(4-(j%2)): 
                if k<n: candy(c,x-42+(14 if j%2 else 0)+i*28+R.random()*4,y-19-j*22,k*3+j);k+=1
    if part in('all','glass'):
        p=blob([(x-62,y-4,0),(x-68,y-108),(x-46,y-140,0),(x+46,y-140,0),(x+68,y-108),(x+62,y-4,0)]);F(c,p,'#BFE6F2',.20);c.save();c.clipPath(p,True);F(c,rrect(x-52,y-120,11,96,5),'#FFFFFF',.75);F(c,rrect(x-35,y-112,5,60,3),'#FFFFFF',.55);F(c,rrect(x+38,y-120,20,120,5),'#6A9AC0',.25);c.restore();edge(c,p,5.4)
    if lid: lidd(c,x+lx,y-140+ly,la)
def lidd(c,x,y,a=0.): c.save();c.translate(x,y);c.rotate(math.degrees(a));G=Gp(c,5.);G.group([(blob([(-54,2,0),(-50,-14),(-20,-22),(20,-22),(50,-14),(54,2,0)]),'#D63E3E'),(ell(0,-29,13,11),'#D63E3E')],[(blob([(10,-46,0),(20,-10),(16,6,0),(60,6,0),(60,-46,0)]),'#94283A'),(ell(-5,-33,4,3),'#FFB0A0')]);c.restore()
def towels(c,x,y,fl=0.,t=0,n=4):
    G=Gp(c,4.6)
    for i in range(n):
        Y=y-i*32;cl,cd=(('#FFFFFF','#C2CCE4'),('#7FD0C0','#4A9A9A'),('#FFD9A0','#D8A46A'),('#F28FA8','#C85A84'))[i%4];top=i==n-1;dx=(-2,3,-4,1)[i%4];lift=fl*(14+7*sin(t*1.1+i)) if i>=n-2 else 0.
        G.group([(blob([(x-92+dx,Y-30),(x+70+dx,Y-31,0),(x+96+dx+lift*.8,Y-32-lift*1.4,0),(x+94+dx+lift*.5,Y-20-lift,0),(x+88+dx,Y-15),(x+94+dx,Y-2,0),(x-90+dx,Y-1),(x-99+dx,Y-15)]),cl)],[(rrect(x-120,Y-9,240,12,0),cd),(tube([(x-86+dx,Y-16),(x+84+dx,Y-16)],[1.6,1.6],False),cd)])
def bowl(c,x,y,f=1.,part='all'):
    G=Gp(c,4.8)
    if part in('all','foam') and f>0: G.group([(ell(x-22,y-52,23*f,18*f),'#FFFFFF'),(ell(x+6,y-60,28*f,23*f),'#FFFFFF'),(ell(x+28,y-50,19*f,15*f),'#FFFFFF')],[(ell(x+20,y-44,30*f,16*f),'#C9D6EA')])
    if part in('all','bowl'): G.group([(blob([(x-50,y-50,0),(x+50,y-50,0),(x+38,y-14),(x+20,y,0),(x-20,y,0),(x-38,y-14)]),'#5F8FD0')],[(blob([(x+8,y-60,0),(x+16,y+6,0),(x+70,y+6,0),(x+70,y-60,0)]),'#3A5E9E'),(tube([(x-50,y-40),(x+50,y-40)],[3.4,3.4],False),'#FFFFFF')])
def curl(c,x,y,s=1.,a=0.,lw=4.6): c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Gp(c,lw/s**.5);P=[polar((0,0),k*.75,5+k*3.1) for k in range(9)];G.group([(tube(P,[8,9,9.5,10,10,9.5,8.5,7,4]),'#8C2F39')],[(tube([add(p,(-2,-3)) for p in P[3:8]],[2,3,3.4,3,2]),'#D65A50')]);c.restore()
def heap(c,x,y,n=9): R=random.Random(2);L=sorted([(x+(R.random()-.5)*230,y+(R.random()-.6)*34) for _ in range(n)],key=lambda p:p[1]);[curl(c,p[0],p[1]-12,.8+.3*R.random(),R.random()*6) for p in L]
def scissors(G,p,a,o=.4):
    m=lambda P,b:[add(p,rot(q,a+b)) for q in P]
    for sg in(-1,1): G.group([(poly(m([(-6,-4),(64,-1),(66,3),(-4,6)],sg*o*.5)),'#DCE6EE')],[(poly(m([(-6,2),(66,2),(66,8),(-6,8)],sg*o*.5)),'#8E9AB8')],lw=3.4);q=add(p,rot((-24,sg*(9+8*o)),a));edge(G.c,ell(*q,11,11),10,INKS);edge(G.c,ell(*q,11,11),4.6,'#D63E3E')
# ------------------------------------------------------------------ the green one, upright. he thinks he's a gentleman
L0=dict(at=(0.,0.),s=1.,face=1,rot=0.,sq=1.,head=(0.,0.),tilt=0.,hl=(-70.,40.),hr=(84.,34.),fl=(-34.,170.),fr=(36.,170.),lean=0.,tail=0.,stage=3,jaw=0.,px=.4,py=0.,pr=1.,lid=.12,crest=0.,belly=0.)
def lizs(c,q,lw=6.5,t=0):
    """at: the middle of his chest"""
    q={**L0,**q};c.save();c.translate(*map(float,q['at']));c.scale(q['face']*q['s']/q['sq']**.5,q['s']*q['sq']);c.rotate(math.degrees(q['rot']));f=Fold(c,lw,q['stage']);ln=q['lean'];R=lambda x,y:(x+ln*(80-y)*.35,y)
    P=[R(-22,78)]
    for i in range(9): a=2.75+.18*i+q['tail']*.35*sin(t*.3-i*.6)-(.10*i*i*.22);P.append((P[-1][0]+(31-i*1.6)*cos(a),min(168.,P[-1][1]+(31-i*1.6)*sin(a)*(1. if i<3 else -.9))))
    for i in range(8,-1,-1): A=strip(P[i],P[i+1],19-i*1.8,18-i*1.8);f.part(A,[(A,GN if i%2 else YL,0),(strip(add(P[i],(0,10)),add(P[i+1],(0,10)),12-i,12-i),GM if i%2 else '#D09A2E',.6)],lw=lw*.85)
    def limb(P_,h,l1,l2,bd,w,foot,far):
        e,g,k=ik(P_,h,l1,l2,bd,1.5);c1,c2=(GM,GX) if far else (GN,GM);A,B_=strip(P_,e,w,w*.8),strip(e,g,w*.8,w*.66);f.part(A,[(A,c1,0),(strip(add(P_,(w*.5,3)),add(e,(w*.5,3)),w*.5,w*.5),c2,.6)]);f.part(B_,[(B_,c1,0)],root=[(*e,w*.76)]);d=atan2(g[1]-e[1],g[0]-e[0])
        T_=[(g[0]-18,g[1]-8),(g[0]+14,g[1]-10),(g[0]+40,g[1]+2),(g[0]+30,g[1]+6),(g[0]+38,g[1]+14),(g[0]-18,g[1]+14)] if foot else [add(g,rot(p,d)) for p in((-6,-12),(18,-22),(20,-8),(36,-6),(22,2),(34,14),(14,12),(-6,12))];f.part(T_,[(T_,YL,0)],lw=lw*.85)
    limb(R(16,72),q['fr'],54,50,-1,17,1,1);limb(R(26,-34),q['hr'],58,56,-1,13,0,1) if not q.get('rf') else None
    b=[R(-40,-58),R(30,-62),R(52,10),R(38,86),R(0,104),R(-40,88),R(-54,10)];f.part(b,[(b,GN,0),([R(4,-62),R(30,-62),R(52,10),R(38,86),R(6,104),R(-6,20)],YL,0),([R(-54,10),R(-40,88),R(0,104),R(-20,20)],GM,.7)]+[([R(4,-40+i*34),R(60,-46+i*34),R(60,-40+i*34),R(4,-34+i*34)],'#D09A2E',0) for i in range(4)],[[R(-40,-58),R(-6,20),R(-40,88)]])
    if q['belly']: z=ell(*R(18,46),34*q['belly'],36*q['belly']);f.part(z,[(z,YL,0),([R(24,0),R(90,0),R(90,120),R(24,120)],'#D09A2E',.4)],lw=lw*.7)
    limb(R(-20,74),q['fl'],54,50,-1,18,1,0)
    hx,hy=q['head'];n_=[R(-30,-50),R(24,-56),(20+hx+ln*70,-112+hy),(-22+hx+ln*70,-108+hy)];f.part(n_,[(n_,GN,0),([R(4,-54),R(24,-56),(20+hx+ln*70,-112+hy),(6+hx+ln*70,-110+hy)],YL,0)],root=[(*R(-3,-48),22)])
    c.save();c.translate(hx+ln*76,-132+hy);c.rotate(math.degrees(q['tilt']));j=q['jaw'];cr=q['crest']
    for i in range(4): x=-46+i*18;z=[(x-9,-26-i*5),(x+13,-30-i*5),(x-8-cr*4,-56-i*4-cr*16)];f.part(z,[(z,YL,0)],lw=lw*.8)
    if j: J=[(-10,20),(104,20+j*18),(112,30+j*20),(10,36+j*10)];f.part(J,[(J,YL,0),([(-10,20),(104,20+j*18),(90,26+j*18),(0,30)],'#8C1838',0)])
    h_=[(-54,-22),(-20,-46),(34,-44),(74,-22),(122,2),(118,18),(40,30),(-30,30),(-54,8)];f.part(h_,[(h_,GN,0),([(-54,8),(122,2),(118,18),(40,30),(-30,30)],YL,0),([(-54,-22),(-20,-46),(-14,0),(-54,8)],GM,.6)],[[(-14,0),(122,2)],[(-14,0),(34,-44)]])
    if not j: line_(c,[(114,14),(56,20),(30,14)],5)
    F(c,ell(106,-2,4,3),INKS);ex,ey=24,-30;F(c,ell(ex+1,ey+1,32,32),INKS);e=ell(ex,ey,26,26);F(c,e,LBL);c.save();c.clipPath(e,True);L=q['lid'];pr=q['pr'];u,v=ex+q['px']*13,ey+q['py']*12
    if L<.95: F(c,ell(u,v,7.5*pr,14*pr),INKS);F(c,ell(u-2.4,v-6*pr,2.8,3.6),'#FFFFFF')
    if L>.02: F(c,rrect(ex-40,ey-30-20,80,20+4+L*52,0),GM);line_(c,[(ex-34,ey-26+L*52),(ex+34,ey-26+L*52)],6)
    c.restore();c.restore()
    if q.get('rf'): limb(R(26,-34),q['hr'],58,56,-1,13,0,0)
    limb(R(-26,-30),q['hl'],58,56,1,14,0,0);c.restore()
def plane(c,x,y,a,s,t=0,alive=0,face=1,stage=3,lw=6.):
    """what one can make of him"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*face,s);f=Fold(c,lw,stage);fl=6*sin(t*1.4) if alive else 0.
    w1=[(-86,-30-fl),(104,-2),(-60,4)];w2=[(-86,20),(104,-2),(-70,46+fl)];k=[(-70,4),(104,-2),(-40,34)]
    if alive:
        P=[(-70,4)]
        for i in range(6): P.append((P[-1][0]-24,P[-1][1]+9*sin(t*.8-i)))
        for i in range(5,-1,-1): A=strip(P[i],P[i+1],10-i*1.2,9-i*1.2);f.part(A,[(A,GN if i%2 else YL,0)],lw=lw*.8)
    f.part(w1,[(w1,GM,.7)]);f.part(k,[(k,GX,.5)]);f.part(w2,[(w2,GN,0),([(-86,20),(104,-2),(-78,32)],YL,0)],[[(-78,32),(104,-2)]])
    if alive: h_=[(40,-24),(84,-22),(130,0),(84,20),(44,16)];f.part(h_,[(h_,GN,0),([(40,2),(130,0),(84,20),(44,16)],YL,0)]);F(c,ell(73,-19,23,23),INKS);F(c,ell(72,-20,18,18),LBL);F(c,ell(78,-19,5,9),INKS)
    c.restore()
if __name__=='__main__':
    R=[]
    def shot(f,k=1.,cx=1300,cy=540):
        S=skia.Surface(1920,1080);c=S.getCanvas();c.clear(col('#FF00FF'));c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);R.append(brush(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]))
    def A(c):
        shop(c);beads(c,0);jar(c,JX,CT);towels(c,TX,CT,1,3);bowl(c,1120,CT);heap(c,800,930);chair(c,CHR,900,'back');person(c,'duda',dict(at=(CHR,900),cape=1.,arms='no',pel=(0,-150),chest=(0,-222),head=(0,-312),yaw=.1,m=ME(10,0,-.8),ang=.4,lid=(.3,.3)));chair(c,CHR,900,'front');person(c,'barb',dict(at=(BX,900),face=-1,yaw=.4,nod=.3,hr=(120.,-360.),hl=(60.,-330.),lid=(.3,.3),mp=.5,px=.6,py=.6));person(c,'oru',dict(at=(1960,900),yaw=-.4));lizs(c,dict(at=(1150,CT-84),s=.5));gula(c,dict(at=(1440,CT-84),s=.5));fan(c,1290,960,1.,-.8,5)
    shot(A,.8);shot(lambda c:(shop(c),jar(c,JX,CT),lizs(c,dict(at=(1120,CT-94),s=.55,hr=(100.,0.),jaw=.6),t=3),gula(c,dict(at=(1460,CT-94),s=.55,body=0,zh=190))),2.,1290,480)
    shot(lambda c:(F(c,rrect(0,0,3000,3000,0),'#8FD3C4'),person(c,'barb',dict(at=(500,1000),yaw=.3,mp=1.,m=ME(16,0,1))),person(c,'barb',dict(at=(900,1000),yaw=.3,mp=.2,foam=1.)),person(c,'barb',dict(at=(1350,1000),yaw=-.2,mp=1.,wig=.95)),plane(c,1700,300,0,1.),plane(c,1700,500,0,1.,0,1),curl(c,1700,700,2.),fan(c,1700,900,.8,.8,9)),1.,960,640);shot(lambda c:(F(c,rrect(0,0,3000,3000,0),'#8FD3C4'),lizs(c,dict(at=(400,540),s=1.3)),lizs(c,dict(at=(900,540),s=1.3,lean=.4,jaw=.8,hr=(100,-60),hl=(-60,-20)),t=8),gula(c,dict(at=(1400,540),s=1.3,body=0,zh=140))),1.,960,540)
    cv2.imwrite('/tmp/shop.jpg',np.vstack([np.hstack(R[:2]),np.hstack(R[2:])]),[1,90])
