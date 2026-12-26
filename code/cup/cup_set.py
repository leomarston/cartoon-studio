"""cup_set.py: a steep street in the sun, a drain, and the biggest pitch there is. python3 cup_set.py -> /tmp/cupset.jpg"""
from cup_cast import *
import random
SL=.14                                   # how steep
gy=lambda x:760.+SL*(x-1400.)
DRX=4420.                                # the drain
SKY,SKY2='#6CC9D8','#BFE7D8';COB,COBL,COBD='#E3C08E','#F1D7AA','#BE9468';WALK='#D9A273'
HOU=[('#F2B134','#D98F25'),('#E8637A','#C44763'),('#3FA7A0','#2B8286'),('#F3E3C2','#D6BE98'),('#6B7FD0','#4F61AE'),('#EF8A4C','#CC6A34'),('#8CC26A','#69A052'),('#E2558F','#B73D74')]
def house(c,x,w,h,i,R):
    cl,cd=HOU[i%len(HOU)];y0,y1=gy(x),gy(x+w);top=min(y0,y1)-h;F(c,poly([(x,top),(x+w,top),(x+w,y1),(x,y0)]),cl);F(c,poly([(x+w*.80,top),(x+w,top),(x+w,y1),(x+w*.80,gy(x+w*.8))]),cd);F(c,poly([(x,y0-54),(x+w,y1-54),(x+w,y1),(x,y0)]),cd);line_(c,[(x,y0-54),(x+w,y1-54)],4)
    F(c,rrect(x-10,top-20,w+20,26,3),'#F6EAD0');edge(c,rrect(x-10,top-20,w+20,26,3),5);edge(c,poly([(x,top),(x+w,top),(x+w,y1),(x,y0)]),6)
    n=max(1,int(w//210));dx=w/n;dr=R.randrange(n)
    for k in range(n):
        cx=x+dx*(k+.5);g=gy(cx);d2=HOU[(i+3)%len(HOU)][1]
        if k==dr:
            F(c,poly([(cx-52,g-250),(cx+52,g-250),(cx+52,gy(cx+52)-6),(cx-52,gy(cx-52)-6)]),d2);edge(c,poly([(cx-52,g-250),(cx+52,g-250),(cx+52,gy(cx+52)-6),(cx-52,gy(cx-52)-6)]),6);line_(c,[(cx,g-250),(cx,g-6)],4);[edge(c,rrect(cx+a,g-232,36,b,3),4) for a in(-44,8) for b in(90,)];F(c,ell(cx+10,g-118,5,5),'#F7DE9A');F(c,rrect(cx-66,g-272,132,22,3),'#F6EAD0');edge(c,rrect(cx-66,g-272,132,22,3),5)
        else: win(c,cx,g-250,d2,R)
        if h>430: win(c,cx,g-h+90,d2,R,bal=R.random()<.6)
def win(c,cx,y,cd,R,bal=False):
    F(c,rrect(cx-44,y,88,118,3),'#35456F');F(c,poly([(cx-44,y),(cx+4,y),(cx-30,y+118),(cx-44,y+118)]),'#5C78AE');edge(c,rrect(cx-44,y,88,118,3),6);line_(c,[(cx,y),(cx,y+118)],4);line_(c,[(cx-44,y+50),(cx+44,y+50)],4)
    for sg in(-1,1): p=rrect(cx+sg*44+(-34 if sg<0 else 0),y-2,34,122,2);F(c,p,cd);edge(c,p,5);[line_(c,[(cx+sg*44+(-28 if sg<0 else 6),y+14+j*16),(cx+sg*44+(-6 if sg<0 else 28),y+14+j*16)],3) for j in range(7)]
    if bal: F(c,rrect(cx-86,y+122,172,12,2),'#F6EAD0');edge(c,rrect(cx-86,y+122,172,12,2),4.5);[line_(c,[(cx-80+j*20,y+84),(cx-80+j*20,y+122)],4) for j in range(9)];line_(c,[(cx-84,y+84),(cx+84,y+84)],6);[(F(c,ell(cx-60+j*40,y+78,16,13),'#5E9E4C'),F(c,ell(cx-60+j*40,y+70,7,7),('#E8483F','#F7D36B','#E2558F')[j%3])) for j in range(4)]
    else: F(c,rrect(cx-54,y+118,108,14,3),'#F6EAD0');edge(c,rrect(cx-54,y+118,108,14,3),5)
def bunting(c,x0,y0,x1,y1,sag,n,R):
    P=[(lerp(x0,x1,u),lerp(y0,y1,u)+sag*4*u*(1-u)) for u in np.linspace(0,1,n+1)];line_(c,P,4)
    for i in range(n):
        a,b=P[i],P[i+1];cl=('#E8483F','#F7D36B','#3FA7A0','#E2558F','#FFFDF6')[i%5];m=((a[0]+b[0])/2,(a[1]+b[1])/2);w=(b[0]-a[0])*.40;p=poly([(m[0]-w,m[1]+2),(m[0]+w,m[1]+4),(m[0]+w,m[1]+42)]+[(m[0]+w-w*2*(j+.5)/5.,m[1]+(54 if j%2==0 else 42)) for j in range(5)]+[(m[0]-w,m[1]+42)]);F(c,p,cl);edge(c,p,4);[F(c,ell(m[0]+j*w*.45,m[1]+24,4,4),mixc(cl,DARK,.6)) for j in(-1,0,1)]
def street(c,grate=True):
    W_(1.);F(c,rrect(-400,-1200,7000,3600,0),SKY);F(c,poly([(-400,300),(6600,300),(6600,1600),(-400,1600)]),SKY2)
    for x,y,s in((700,-40,1.),(2300,120,1.3),(3500,40,.9),(5000,220,1.2)): [F(c,ell(x+a*s,y+b*s,r*s,r*.62*s),'#F4FBF2') for a,b,r in((-110,10,70),(-30,-16,90),(70,-4,84),(150,16,56))]
    F(c,blob([(3300,1500,0),(4100,560),(4700,130),(4820,100,0),(4960,104,0),(5080,130),(5700,620),(6700,1500,0)]),'#5E8FA8');F(c,blob([(4560,300),(4700,130),(4820,100,0),(4960,104,0),(5080,130),(5220,290),(5080,250),(4990,330),(4880,240),(4760,330)]),'#F4FBF2')
    F(c,blob([(-400,900),(600,430),(1700,520),(2900,700),(4000,900),(5400,1010),(6700,1100),(6700,2000,0),(-400,2000,0)]),'#7DAE86')
    R=random.Random(5);x=-300;i=0
    while x<6400:
        w=R.choice((330,430,250,520));h=R.choice((360,520,560,420,600))
        if i in(5,11): x+=190
        house(c,x,w,h,i*3+i//4,R);x+=w+4;i+=1
    # pavement, kerb, cobbles
    P=lambda a,b:poly([(-400,gy(-400)+a),(6600,gy(6600)+a),(6600,gy(6600)+b),(-400,gy(-400)+b)]);F(c,P(0,86),WALK);F(c,P(86,112),'#F1DDB4');F(c,P(112,1400),COB);[line_(c,[(-400,gy(-400)+a),(6600,gy(6600)+a)],5) for a in(0,86,112)];[line_(c,[(-400+j*170,gy(-400+j*170)),(-440+j*170,gy(-440+j*170)+86)],3.4,COBD) for j in range(42)]
    R=random.Random(8)
    for k in range(1500):
        x=R.uniform(-380,6500);d=R.uniform(0,1)**1.2;y=gy(x)+130+d*700;s=.6+d*.9;F(c,ell(x,y,26*s,9*s,math.atan(SL)),COBL if R.random()<.55 else COBD,.55)
    bunting(c,900,170,2300,330,130,17,R);bunting(c,2300,330,3700,560,130,17,R);bunting(c,3700,560,5200,740,130,18,R)
    # flower stall behind the little one
    x,y=1900.,gy(1900.);F(c,poly([(x-20,y-60),(x+400,y-60+SL*400),(x+400,y+SL*400+30),(x-20,y+24)]),'#8C5236');edge(c,poly([(x-20,y-60),(x+400,y-60+SL*400),(x+400,y+SL*400+30),(x-20,y+24)]),6)
    for j in range(5): cx=x+36+j*82;cy=y-60+SL*(36+j*82);F(c,poly([(cx-28,cy-54),(cx+28,cy-54),(cx+21,cy+4),(cx-21,cy+4)]),'#6C7FA8');edge(c,poly([(cx-28,cy-54),(cx+28,cy-54),(cx+21,cy+4),(cx-21,cy+4)]),5);[(line_(c,[(cx,cy-50),(cx+a,cy-96-b)],5,'#4F8B52'),F(c,ell(cx+a,cy-100-b,14,14),cl),edge(c,ell(cx+a,cy-100-b,14,14),4),F(c,ell(cx+a,cy-100-b,5,5),'#F7D36B' if cl!='#F7D36B' else '#8C5236')) for a,b,cl in((-26,4,HOU[j%8][0]),(0,24,HOU[j%8][0]),(26,2,HOU[(j+1)%8][0]))]
    aw=poly([(x-60,y-330),(x+440,y-330+40),(x+470,y-230+40),(x-90,y-230)]);[line_(c,[(a,y-240+(a-x)*.08),(a,gy(a)+10)],11) or line_(c,[(a,y-240+(a-x)*.08),(a,gy(a)+10)],5,'#F6EAD0') for a in(x-60,x+440)];F(c,aw,'#E8483F');c.save();c.clipPath(aw,True);[F(c,poly([(x-60+j*100,y-340),(x-10+j*100,y-340),(x-34+j*112,y-180),(x-90+j*112,y-180)]),'#FFF6E0') for j in range(6)];c.restore();edge(c,aw,6)
    if grate: drain(c)
def drain(c,x=DRX,front=False):
    y=gy(x)+250;a=math.degrees(math.atan(SL));c.save();c.translate(x,y);c.rotate(a);F(c,ell(0,0,170,56),'#8E7360');edge(c,ell(0,0,170,56),6);F(c,ell(0,2,142,44),'#160A22')
    if not front: [line_(c,[(k,-46*(1-(k/142.)**2)**.5),(k,48*(1-(k/142.)**2)**.5)],16) or line_(c,[(k,-44*(1-(k/142.)**2)**.5),(k,46*(1-(k/142.)**2)**.5)],7,'#6E6A78') for k in(-118,-88,-58,58,88,118)]
    c.restore()
# ------------------------------------------------------------------ below
PY=1000.                                  # where they play
PI0,PI1,PI2,CHK='#2B1457','#35196A','#1F0E42','#F3DDB8';GLX=5300.
def smallskull(c,x,y,r,R,look=0,al=1.):
    k=R.randrange(3);w=(1.,1.14,.9)[k]*r;cl=mixc(BO,'#6A4FA0',1-al);F(c,blob([(x-w,y-.2*r),(x-.8*w,y-.95*r),(x,y-1.2*r),(x+.8*w,y-.95*r),(x+w,y-.2*r),(x+.62*w,y+.55*r),(x+.5*w,y+1.05*r),(x-.5*w,y+1.05*r),(x-.62*w,y+.55*r)]),cl)
    for sg in(-1,1): F(c,ell(x+sg*.42*w,y-.12*r+look*.14*r,.27*r,.30*r),SKI)
    F(c,ell(x,y+.36*r+look*.1*r,.09*r,.13*r),SKI);line_(c,[(x-.36*w,y+.72*r+look*.06*r),(x+.36*w,y+.72*r+look*.06*r)],r*.10,SKI);q=R.random()
    if q<.16: F(c,blob([(x-.8*w,y-.7*r,0),(x-.6*w,y-1.4*r),(x+.6*w,y-1.4*r),(x+.8*w,y-.7*r,0)]),mixc(R.choice(('#E0418C','#2BC4B6','#F7A325','#8A4FD6')),'#6A4FA0',(1-al)*.6))
    elif q<.27: [F(c,ell(x+a*r,y-1.1*r+b*r,.3*r,.3*r),mixc(('#E0418C','#F7A325')[j%2],'#6A4FA0',(1-al)*.6)) for j,(a,b) in enumerate(((-.5,.1),(0,-.15),(.5,.1)))]
    elif q<.33: line_(c,[(x-.2*w,y-1.15*r),(x-.4*w,y-1.8*r)],r*.14,'#2BC4B6')
def crowd(c,x0,x1,look=0,seed=3):
    """the stands: rows of heads, the further up the bluer"""
    R=random.Random(seed);F(c,rrect(x0,-900,x1-x0,1700,0),'#120726')
    # the town hangs from the ceiling, upside down
    x=x0;Q=random.Random(6)
    while x<x1: w=Q.choice((90,130,170));h=Q.uniform(120,330);F(c,rrect(x,-900,w,520+h,0),'#1C0D38');F(c,poly([(x,-380+h),(x+w,-380+h),(x+w/2,-330+h)]),'#1C0D38');[F(c,rrect(x+16+j*34,-420+h-i*52,14,20,1),ORA,.55) for i in range(4) for j in range(int(w//40)) if Q.random()<.35];x+=w+Q.uniform(10,60)
    for r_ in range(10):
        y=250+r_*52.;al=lerp(.30,1.,r_/9.);F(c,rrect(x0,y+16,x1-x0,60,0),mixc('#120726','#3A1C6E',r_/9.*.8));n=int((x1-x0)/58.);[smallskull(c,x0+(i+.5+(.5 if r_%2 else 0))*58+R.uniform(-7,7),y+R.uniform(-5,5)+look*3,22,R,look,al) for i in range(n)]
    for i in range(int((x1-x0)/420.)+1): X=x0+i*420;line_(c,[(X,236),(X+210,300),(X+420,236)],3,'#8A6A4A');[(F(c,ell(X+a,y,30,34),ORA,.22),F(c,ell(X+a,y,16,20),ORAL),F(c,ell(X+a,y+2,9,13),'#FFF0CE')) for a,y in((70,290),(210,330),(350,290))]
def pitch(c,x0=-600,x1=6200,look=0,goal=True):
    W_(0.);crowd(c,x0,x1,look)
    # the wall in front of them, painted
    F(c,rrect(x0,770,x1-x0,70,0),'#5A2A8C');line_(c,[(x0,770),(x1,770)],5,CREAM);line_(c,[(x0,840),(x1,840)],5,CREAM)
    for i in range(int((x1-x0)/120)): X=x0+60+i*120;[F(c,poly([(X-34,836),(X,776),(X+34,836)]),('#E0418C','#2BC4B6','#F7A325')[i%3]),F(c,ell(X+60,806,13,13),CREAM)]
    F(c,rrect(x0,842,x1-x0,1400,0),PI0)
    for i in range(int((x1-x0)/300)+1):
        if i%2: X=x0+i*300;F(c,poly([(X,842),(X+300,842),(X+300+(X+300-2700)*.5,1700),(X+(X-2700)*.5,1700)]),PI1)
    line_(c,[(x0,872),(x1,872)],6,CHK);line_(c,[(x0,1290),(x1,1290)],8,CHK)
    # the middle
    X=1500.;line_(c,[(X,872),(X-40,1290)],7,CHK);c.drawPath(ell(X-16,1040,330,104),skia.Paint(AntiAlias=True,Color=col(CHK),Style=skia.Paint.kStroke_Style,StrokeWidth=7));F(c,ell(X-16,1040,16,6),CHK)
    if goal: goal_(c,'back')
def web(c,P,Q,n,m):
    for i in range(n+1): u=i/float(n);a,b=lerpp(P[0],P[1],u),lerpp(Q[0],Q[1],u);line_(c,[a,lerpp(a,b,.5),b],2.4,'#CDB8E8',.75)
    for j in range(m+1): v=j/float(m);line_(c,[add(lerpp(lerpp(P[0],Q[0],v),lerpp(P[1],Q[1],v),u),(0,(9*sin(u*n*pi)**2)*1.)) for u in np.linspace(0,1,n*4+1)],2.4,'#CDB8E8',.75)
def goal_(c,part,x=GLX,push=0.):
    """bones for posts, a spider for a net maker. seen from the side a little. push: the net bulges"""
    NL,NR=(x,880.),(x-70,1130.);BL,BR_=(x+230+push,890.),(x+180+push,1140.);H_=430.
    if part=='back':
        web(c,[(NL[0],NL[1]-H_),(NL[0],NL[1])],[(BL[0]-40,BL[1]-H_*.86),BL],8,5);web(c,[(BL[0]-40,BL[1]-H_*.86),BL],[(BR_[0]-40,BR_[1]-H_*.92),BR_],8,7);web(c,[(NL[0],NL[1]-H_),(BL[0]-40,BL[1]-H_*.86)],[(NR[0],NR[1]-H_-40),(BR_[0]-40,BR_[1]-H_*.92)],5,7);bone(c,NL,(NL[0],NL[1]-H_),20,lw=5)
    else: bone(c,(NL[0],NL[1]-H_),(NR[0],NR[1]-H_-40),20,lw=5);bone(c,NR,(NR[0],NR[1]-H_-40),23,lw=5.5);web(c,[(NR[0],NR[1]-H_-40),NR],[(BR_[0]-40,BR_[1]-H_*.92),BR_],8,5) if part=='net' else None
if __name__=='__main__':
    R=[]
    def shot(f,k,cx,cy): S=skia.Surface(1920,1080);c=S.getCanvas();c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    def a(c): street(c);x=1500;kid(c,'tona',dict(at=(x,gy(x)+60)));kid(c,'goyo',dict(at=(x-240,gy(x-240)+60)));dog(c,dict(at=(x-460,gy(x-460)+70)));kid(c,'mirna',dict(at=(1760,gy(1760)+50)));ball(c,1660,gy(1660)+30)
    shot(a,1.0,1560,640);shot(a,.62,2300,700);shot(lambda c:(a(c),ball(c,DRX,gy(DRX)+230)),1.,DRX,1180)
    def b(c): pitch(c);[skel(c,n,dict(at=(1300+i*230.,PY+40))) for i,n in enumerate(('lang','kurz','dame'))];kid(c,'tona',dict(at=(2080,PY+50)));kid(c,'goyo',dict(at=(2260,PY+50)));dog(c,dict(at=(2460,PY+60)))
    shot(b,.9,1800,760);shot(b,.45,2400,500);shot(lambda c:(pitch(c),skel(c,'tor',dict(at=(GLX-60,PY+30))),goal_(c,'net')),.95,GLX-200,760)
    cv2.imwrite('/tmp/cupset.jpg',np.vstack([np.hstack([cv2.resize(q,(1150,647),interpolation=cv2.INTER_AREA) for q in R[i:i+2]]) for i in range(0,6,2)]),[1,92])
