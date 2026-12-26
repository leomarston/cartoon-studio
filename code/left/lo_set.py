"""lo_set.py: a flat on the ninth floor, a city that needs saving (or a wipe), and the washing-up. python3 lo_set.py -> /tmp/loset.jpg"""
from lo_cast import *
FY=900.                                     # the floor, the street
def R_(c,x,y,w,h,cl,r=0,a=1.): F(c,rrect(x,y,w,h,r),cl,a)
def Pg(c,P,cl,a=1.): F(c,poly(P),cl,a)
# ------------------------------------------------------------------ the flat: sofa on the left, sink on the right
SKX=2230.;SKY_=560.                         # the middle of the sink, the edge of the worktop
def room(c,clean=False,night=False,t=0):
    W1,W2,FL,FL2=('#8FE3D2','#7AD3C1','#F3C98B','#E3B06C') if clean else ('#8DB9A0','#7CA891','#C79E68','#B1884F')
    if night: W1,W2,FL,FL2=[mixc(x,'#2A1E5E',.45) for x in(W1,W2,FL,FL2)]
    R_(c,-400,-400,4200,1400,W1)
    for i in range(-3,28): i%2 and R_(c,i*140,-400,140,1400,W2)
    R_(c,-400,FY-120,4200,900,FL);[Pg(c,[(1600+(i-14)*210,FY-120),(1600+(i-14)*210+100,FY-120),(1600+(i-14)*330+160,1800),(1600+(i-14)*330,1800)],FL2) for i in range(0,29,2)];R_(c,-400,FY-136,4200,20,'#F7F0E0' if clean else '#C9BFA6')
    # the window over the sink
    wx=SKX-190;R_(c,wx-20,90,420,330,'#F7F0E0' if clean else '#D4C8A8',8);SK=('#FFB36B','#FF8A7A') if not night else ('#2C2466','#3C2F80');R_(c,wx,110,380,290,SK[0]);R_(c,wx,300,380,100,SK[1]);[R_(c,wx+18+i*62,400-h,48,h,mixc('#6E4FA8',SK[1],.25 if i%2 else 0.)) for i,h in enumerate((120,170,90,200,140,100))];R_(c,wx+182,110,16,290,'#F7F0E0' if clean else '#D4C8A8')
    # cupboards, worktop, sink
    for i,x in enumerate((1480,1700,2540,2760)): R_(c,x,110,206,300,'#FF7E6B' if clean else '#C9705F',8);R_(c,x+14,124,178,272,'#FF9583' if clean else '#D6826F',6);F(c,ell(x+(170 if i%2==0 else 36),270,9,9),'#FFE9C4')
    R_(c,1440,SKY_,1560,FY-SKY_-70,'#FF7E6B' if clean else '#C9705F');[R_(c,1460+i*192,SKY_+50,176,FY-SKY_-150,'#FF9583' if clean else '#D6826F',6) for i in range(8)];[F(c,ell(1460+i*192+(150 if i%2==0 else 26),SKY_+130,9,9),'#FFE9C4') for i in range(8)];R_(c,1440,FY-90,1560,26,'#5B2B46')
    R_(c,1410,SKY_-14,1620,36,'#FFF6E6' if clean else '#D8CBB0',8);R_(c,1410,SKY_+12,1620,10,'#E3D2B4' if clean else '#B7A787');R_(c,SKX-150,SKY_-8,300,26,'#C9D6E8',8);R_(c,SKX-130,SKY_-2,260,20,'#8B9BB8',6);[R_(c,SKX-9,SKY_-150,18,140,'#C9D6E8',6),F(c,(lambda p:(p.addArc(skia.Rect.MakeLTRB(SKX-9,SKY_-196,SKX+81,SKY_-106),180,180),p)[1])(skia.Path()),'#C9D6E8') if 0 else rd(c,(lambda p:(p.addArc(skia.Rect.MakeLTRB(SKX,SKY_-186,SKX+72,SKY_-114),180,180),p)[1])(skia.Path()),18,'#C9D6E8'),R_(c,SKX+63,SKY_-150,18,26,'#C9D6E8',4)]
    # the fridge
    R_(c,3060,130,300,FY-190,'#E9F4FF' if clean else '#B8C2C8',18);R_(c,3060,400,300,10,'#A8BBD0');R_(c,3090,190,14,150,'#A8BBD0',6);R_(c,3090,460,14,220,'#A8BBD0',6);R_(c,3300,130,60,FY-190,'#CFE0F2' if clean else '#A2ADB5',18)
    # the sofa, the lamp, the picture of themselves (a little crooked)
    c.save();c.translate(470,210);c.rotate(0 if clean else -7);R_(c,-150,-110,300,220,'#5B2B46',6);R_(c,-132,-92,264,184,'#FFE9A8');[F(c,q,cl) for q,cl in((ell(-86,30,32,32),'#FF7A3C'),(ell(-26,14,26,40),'#B9A7F2'),(rrect(14,-6,56,56,8),'#8FD36B'),(poly([(98,-20),(74,56),(122,56)]),'#8A3BE8'))];R_(c,-132,60,264,32,'#F2B64A');c.restore()
    R_(c,1060,250,18,FY-330,'#5B2B46');Pg(c,[(990,250),(1148,250),(1112,140),(1026,140)],'#FFD23C');R_(c,1010,FY-96,118,18,'#5B2B46',8)
    if not clean:
        R=random.Random(4)
        for x,y,s,cl in((1290,340,1.,'#7C9A3E'),(1590,470,.7,'#A8573A'),(2900,60,1.2,'#7C9A3E'),(760,120,.8,'#A8573A'),(2060,470,.6,'#8C5A9A')): F(c,blob([polar((x,y),i*pi/6,(58 if i%2 else 34)*s*R.uniform(.8,1.2)) for i in range(12)]),cl,.55);R_(c,x-6*s,y,14*s,110*s,cl,6,.55)
        for x,y,a in((120,-20,0),(3340,60,pi/2)): [ln(c,[(x,y),polar((x,y),a+.2+i*.3,190)],3,'#FFFFFF',.35) for i in range(5)];[ln(c,[polar((x,y),a+.2+i*.3,r) for i in range(5)],3,'#FFFFFF',.35) for r in(60,110,160)]
        for i in range(26): x=R.uniform(1300,3000);y=R.uniform(FY-90,1240);F(c,ell(x,y,R.uniform(6,20),R.uniform(3,7)),R.choice(('#8C5A3A','#7C9A3E','#A8573A')),.6)
    if clean: [Pg(c,[(x,y-26*s),(x+6*s,y-6*s),(x+26*s,y),(x+6*s,y+6*s),(x,y+26*s),(x-6*s,y+6*s),(x-26*s,y),(x-6*s,y-6*s)],'#FFFFFF',.9) for x,y,s in((1500,160,1.),(2520,470,.8),(3120,240,1.2),(1180,300,.7),(700,FY-40,1.),(2050,FY-30,.9))]
def sofa(c,back=True,t=0):
    x,y=560.,FY-30
    if back: G=Pic(c,8,(1,1.4),INK);G.group([(rrect(x-430,y-300,860,220,50),'#E24B8E')],[(rrect(x-430,y-150,860,90,10),'#B82F6F')]);[ln(c,[(x+k*280-140,y-270),(x+k*280-140,y-120)],6,'#B82F6F') for k in(0,1)]
    else: G=Pic(c,8,(1,1.4),INK);G.group([(rrect(x-440,y-120,880,110,30),'#FF6FA8')],[(rrect(x-440,y-50,880,60,10),'#D24A86')]);[G.group([(rrect(x+sg*430-52,y-190,104,190,44),'#FF6FA8')],[(rrect(x+sg*430+4,y-190,60,200,0),'#D24A86')]) for sg in(-1,1)];[G.group([(rrect(x+k-14,y-12,28,34,6),'#5B2B46')]) for k in(-380,380)]
def alarm(c,x,y,on,t):
    G=Pic(c,7,(1,1.3),INK);G.group([(rrect(x-60,y-16,120,20,6),'#3A3560')]);G.group([(blob([(x-44,y+4,0),(x-44,y+44),(x,y+78),(x+44,y+44),(x+44,y+4,0)]),'#FF3B4E' if on else '#9C3A4A')],[(blob([(x+10,y,0),(x+16,y+50),(x+6,y+90,0),(x+80,y+90,0),(x+80,y,0)]),'#C91F38' if on else '#7A2A3A')])
    if on:
        a=t*.42
        for k in(0,pi): Pg(c,[(x,y+36),(x+2600*cos(a+k-.16),y+36+2600*sin(a+k-.16)*.6),(x+2600*cos(a+k+.16),y+36+2600*sin(a+k+.16)*.6)],'#FF3B4E',.20)
# ------------------------------------------------------------------ the washing-up
def dish(c,kind,s=1.,cl='#FFFFFF',dirt='#A8573A',lw=6.,clean=0.):
    """(0,0) is what it stands on"""
    G=Pic(c,lw,(.8,1.2),INK);d=mixc(cl,'#7A6A8A',.30);c.save();c.scale(s,s);D=(lambda P:[(blob(P),dirt)]) if clean<1 else (lambda P:[])
    if kind=='teller': G.group([(blob([(-78,-22,0),(-74,-12),(-34,0,0),(34,0,0),(74,-12),(78,-22,0),(0,-18)]),cl)],[(blob([(0,-10),(80,-18,0),(60,10,0),(0,10,0)]),d)]+D([(-60,-26,0),(-52,-8),(-40,-14),(-28,4),(-14,-12),(0,-26,0)]))
    if kind=='schale': G.group([(blob([(-60,-54,0),(-52,-18),(-24,0,0),(24,0,0),(52,-18),(60,-54,0),(0,-50)]),cl)],[(blob([(14,-60,0),(30,-20),(8,10,0),(80,10,0),(80,-60,0)]),d),(rrect(-70,-40,140,8,0),'#FF9AB5')]+D([(-62,-60,0),(-50,-30),(-38,-44),(-20,-14),(-4,-60,0)]))
    if kind=='tasse': G.group([(ell(38,-32,20,20),cl)]);F(c,ell(40,-32,9,9),INK);G.group([(blob([(-34,-62,0),(-32,-8),(-22,0,0),(22,0,0),(32,-8),(34,-62,0)]),cl)],[(rrect(8,-70,40,80,0),d)]+D([(-40,-66,0),(-22,-40),(-12,-52),(0,-24),(12,-66,0)]))
    if kind=='topf': [G.group([(rrect(sg*92-18,-62,36,16,6),'#3A3560')]) for sg in(-1,1)];G.group([(blob([(-84,-84,0),(-80,-10),(-66,0,0),(66,0,0),(80,-10),(84,-84,0)]),cl)],[(rrect(30,-90,80,100,0),d)]+D([(-90,-90,0),(-60,-50),(-44,-66),(-20,-20),(4,-60),(20,-90,0)]));G.group([(rrect(-92,-92,184,18,8),cl)],[(rrect(30,-92,80,20,0),d)])
    if kind=='pfanne': G.group([(rrect(60,-34,140,18,8),'#5B2B46')]);G.group([(blob([(-84,-36,0),(-74,-6),(-50,0,0),(50,0,0),(74,-6),(84,-36,0)]),'#4A4768')],[(rrect(20,-40,80,50,0),'#35324E')]+D([(-90,-40,0),(-60,-16),(-44,-26),(-26,-6),(0,-40,0)]))
    if kind=='glas': G.group([(blob([(-26,-78,0),(-20,0,0),(20,0,0),(26,-78,0)]),'#BFEFFF')],[(blob([(4,-80,0),(2,10,0),(40,10,0),(40,-80,0)]),'#8FD3EC')]+([(blob([(-30,-28,0),(30,-34,0),(30,10,0),(-30,10,0)]),'#8C5A3A')] if clean<1 else []))
    if kind=='kanne': G.group([(blob([(48,-60),(84,-84),(92,-76),(66,-34)]),cl),(ell(-56,-48,26,28),cl)]);F(c,ell(-58,-48,13,15),INK);G.group([(blob([(-50,-60),(-54,-20),(-30,0,0),(30,0,0),(54,-20),(50,-60),(0,-88)]),cl)],[(blob([(14,-90,0),(30,-40),(6,10,0),(80,10,0),(80,-90,0)]),d)]+D([(-60,-70),(-30,-40),(-10,-58),(10,-30),(26,-80)]));G.group([(ell(0,-92,11,9),'#FF9AB5')])
    c.restore()
CLS=('#FFF6E6','#9BE0FF','#FFD66B','#FF9AB5','#C6B5FF','#8FE3B0')
def _pile():
    R=random.Random(11);L=[]
    lev=[(0,(-330,-200,-60,80,210,340)),(1,(-270,-130,10,150,280)),(2,(-200,-70,70,200)),(3,(-140,0,130)),(4,(-90,60)),(5,(-30,)),(6,(10,)),(7,(-12,)),(8,(6,))]
    H_=[0,84,160,240,316,392,452,500,560]
    for r,X in lev:
        for x in X: L.append((R.choice(('topf','schale','tasse','kanne','pfanne','schale','tasse','topf') if r<5 else ('tasse','schale','glas')),x+R.uniform(-14,14),-H_[r]+R.uniform(-5,5),R.uniform(-.16,.16),R.choice(CLS),R.choice(('#A8573A','#7C9A3E','#8C5A3A','#B9742E')),r))
        for x in X:
            if r<6 and R.random()<.75: L.append(('teller',x+R.uniform(-30,30),-H_[r]-68+R.uniform(-4,4),R.uniform(-.14,.14),R.choice(CLS),R.choice(('#A8573A','#7C9A3E','#8C5A3A')),r+.5))
    return sorted(L,key=lambda v:v[6])
PILE=_pile()
def pile(c,x,y,t,s=1.,sway=0.,hop=0.,upto=99,lw=6.,shake=0.):
    """it has been there for a while. it leans"""
    for i,(k,dx,dy,a,cl,di,r) in enumerate(PILE):
        if r>upto: continue
        q=-dy/560.;X=x+s*(dx+sway*q*q*150+shake*sin(t*2.1+i*1.7)*4);Y=y+s*(dy-hop*(10+60*q)*(1+.3*sin(i*2.1)));c.save();c.translate(X,Y);c.rotate((a+sway*q*.35+hop*.2*sin(i*3.3))*57.3);dish(c,k,s*(1.+.0*i),cl,di,lw/s**.3);c.restore()
def egg(c,x,y,r,px=0.,py=0.,lid=0.,ang=0.,lw=7.,wob=0.):
    G=Pic(c,lw,(1,1.3),INK);G.group([(blob([polar((x,y),i*pi/5+.2,r*(1.5+.18*sin(i*2.3+wob))) for i in range(10)]),'#FFFDF6')],[(blob([(x+r*.5,y-r*2,0),(x+r*.9,y),(x+r*.3,y+r*2,0),(x+r*2.2,y+r*2,0),(x+r*2.2,y-r*2,0)]),'#DDD8E8')]);e=ell(x,y,r*.9,r*.9);G.group([(e,'#FFB81F')],[(ell(x+r*.3,y+r*.35,r*.8,r*.75),'#F08F12')]);c.save();c.clipPath(e,True);F(c,ell(x+px*r*.45,y+py*r*.45,r*.26,r*.36),INK);lid and F(c,rrect(x-r*2,y-r*3,r*4,r*2.1+lid*1.8*r,0),'#C9705F');c.restore();ln(c,[(x-r*1.1,y-r*1.5+ang*r*.7),(x+r*1.1,y-r*1.5-ang*r*.7)],lw*2,'#4A4768')
def zilla(c,x,y,q,t,lw=7.):
    """if you leave it long enough it gets up"""
    q={**dict(s=1.,jaw=.5,px=0.,py=0.,ang=.7,lid=0.,L=(-420.,-200.),R=(420.,-200.),sway=0.,hop=0.,tilt=0.,Lf=0),**q};c.save();c.translate(x,y);c.scale(q['s'],q['s']);c.rotate(q['tilt']*57.3)
    def arm(P,hand,sg):
        S=(sg*230,-330.);m=(lerp(S[0],hand[0],.5)+sg*60,lerp(S[1],hand[1],.5)-60);Q=spline([S,m,hand],8.);n=len(Q);K=[Q[int(i)] for i in np.linspace(0,n-1,6)]
        for i,p in enumerate(K[:-1]): c.save();c.translate(float(p[0]),float(p[1])+26);d=atan2(K[i+1][1]-p[1],K[i+1][0]-p[0]);c.rotate((d-pi/2)*57.3*.6);dish(c,('tasse','schale','tasse','topf','tasse')[i],.72,CLS[(i+(0 if sg<0 else 3))%6],'#7C9A3E',lw);c.restore()
        c.save();c.translate(*hand);d=atan2(K[-1][1]-K[-2][1],K[-1][0]-K[-2][0]);c.rotate(d*57.3+90);G=Pic(c,lw,(1,1.3),INK);[(c.save(),c.rotate(a),c.translate(0,-52),spoonlike(c,1,1.5,lw),c.restore()) for a in(-42,-14,14,42)];c.restore();c.save();c.translate(*hand);dish(c,'schale',.9,'#9BE0FF','#A8573A',lw);c.restore()
    q['Lf'] or arm(None,q['L'],-1);pile(c,0,0,t,1.,q['sway'],q['hop'],4.4,lw,1.)
    # its mouth is the big pot, its teeth are knives
    j=q['jaw'];G=Pic(c,lw,(1,1.3),INK);my=-250.;p=blob([(-190,my-20,0),(-120,my-46-j*10),(0,my-54-j*14),(120,my-46-j*10),(190,my-20,0),(150,my+40+j*110),(0,my+70+j*150),(-150,my+40+j*110)]);G.group([(p,'#4A0F2E')],[(ell(0,my+100+j*150,110,50+j*40),'#7C9A3E')]);c.save();c.clipPath(p,True)
    for i in range(7): xx=-150+i*50;G.group([(blob([(xx-17,my-70,0),(xx-15,my+4+j*26),(xx,my+22+j*40,0),(xx+15,my+4+j*26),(xx+17,my-70,0)]),'#E3EAF5')],[(rrect(xx+2,my-80,20,140,0),'#A9B6CF')])
    c.restore();rd(c,p,lw);h=-430.;egg(c,-100,h,58,q['px'],q['py'],q['lid'],q['ang'],lw,t*.5);egg(c,100,h+6,64,q['px'],q['py'],q['lid'],-q['ang'],lw,t*.5+2)
    c.save();c.translate(0,h-60);c.rotate(q['sway']*14);dish(c,'topf',1.15,'#C6B5FF','#A8573A',lw);c.restore();c.save();c.translate(-10,h-160);dish(c,'kanne',.9,'#FFF6E6','#8C5A3A',lw);c.restore();arm(None,q['R'],1);q['Lf'] and arm(None,q['L'],-1);c.restore()
# ------------------------------------------------------------------ the city
TWX=1900.                                   # the tower
def city(c,hour='tag',half=1.):
    """half: how far down he has got with the cleaning (0..1)"""
    A=dict(tag=('#5AC8F2','#9BE3F7','#F9E27A','#6FA8E8','#5088D6','#B9A0E8','#7E62C9','#4E5A8C','#5D6BA3'),abend=('#FF8A5C','#FFC36B','#FFF0B0','#B0528F','#8E3E84','#7A3A8E','#5A2A78','#4A2F6B','#5A3A7C'))[hour]
    R_(c,-600,-1400,5200,2600,A[0]);R_(c,-600,300,5200,900,A[1]);F(c,ell(620,120 if hour=='tag' else 520,150,150),A[2])
    if hour=='tag': [[F(c,ell(x+a*s,y+b*s,r*s,r*.6*s),'#FFFFFF') for a,b,r in((-100,10,64),(-20,-14,84),(70,-4,74),(140,14,46))] for x,y,s in((1150,-60,1.),(2750,90,1.2),(3500,-180,1.))]
    R=random.Random(3);x=-600
    while x<4600: w=R.choice((150,210,260));h=R.choice((300,420,520,640));R_(c,x,FY-60-h,w,h,A[3]);[R_(c,x+22+i*44,FY-60-h+26+j*56,24,32,A[4]) for i in range(int((w-30)//44)) for j in range(int((h-40)//56))];x+=w+8
    x=-600
    while x<4600:
        w=R.choice((240,300,360));h=R.choice((240,300,380,460))
        if not(TWX-520<x+w/2<TWX+420): R_(c,x,FY-60-h,w,h,A[5]);R_(c,x+w-46,FY-60-h,46,h,A[6]);[R_(c,x+26+i*66,FY-60-h+34+j*78,40,46,'#FFE9A0' if (i*3+j*5+int(x))%4==0 else A[6]) for i in range(int((w-70)//66)) for j in range(int((h-60)//78))];R_(c,x-8,FY-72-h,w+16,18,A[6])
        x+=w+R.choice((6,40,90))
    # the tower: grey, up to where he has been
    TW,TH=520,1500;x0=TWX-TW/2;y0=FY-60-TH;yh=y0+TH*half;R_(c,x0,y0,TW,TH,'#7A7488' if hour=='tag' else '#6A4E78');R_(c,x0+TW-110,y0,110,TH,'#625C72' if hour=='tag' else '#573E68')
    c.save();c.clipRect(skia.Rect.MakeLTRB(x0,y0-200,x0+TW,yh));R_(c,x0,y0,TW,TH,'#FFF6FB');R_(c,x0+TW-110,y0,110,TH,'#DCE4FA');c.restore()
    for j in range(17):
        for i in range(5): y=y0+44+j*86;cl=y+50<yh;R_(c,x0+34+i*94,y,66,54,('#5CD6FF' if cl else '#4C4860') if i<4 else ('#38B4E8' if cl else '#403C54'),3);cl and Pg(c,[(x0+34+i*94,y),(x0+62+i*94,y),(x0+44+i*94,y+54),(x0+34+i*94,y+54)],'#C9F3FF')
    R_(c,x0-20,y0-30,TW+40,36,'#E24B8E');R_(c,TWX-8,y0-190,16,170,'#5B2B46')
    # the street
    R_(c,-600,FY-60,5200,34,'#F2D9B0' if hour=='tag' else '#C98A7A');R_(c,-600,FY-26,5200,900,A[7]);R_(c,-600,FY-26,5200,12,mixc(A[7],INK,.3));[R_(c,-560+i*300,FY+150,170,20,'#FFE9A0' if hour=='tag' else '#D9A05C',4) for i in range(18)];R_(c,-600,FY+330,5200,40,'#F2D9B0' if hour=='tag' else '#C98A7A')
    for x in(260,1180,2620,3340): R_(c,x-7,FY-330,14,290,'#3A3560');R_(c,x-7,FY-330,80,12,'#3A3560');F(c,ell(x+74,FY-312,20,16),'#FFE9A0');R_(c,x-18,FY-60,36,18,'#3A3560',4)
def burst(c,cl,cd,t,n=18,cx=960.,cy=560.): R_(c,-200,-200,2320,1480,cl);a=t*.03;[Pg(c,[(cx,cy),(cx+2400*cos(a+i*2*pi/n),cy+2400*sin(a+i*2*pi/n)),(cx+2400*cos(a+(i+.5)*2*pi/n),cy+2400*sin(a+(i+.5)*2*pi/n))],cd) for i in range(n)]
if __name__=='__main__':
    R=[]
    def shot(f,k,cx,cy): S=skia.Surface(1920,1080);c=S.getCanvas();c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    def a(c): room(c);sofa(c);[hero(c,w,dict(at=(240+i*210,FY-90),yaw=.6),7,0) for i,w in enumerate(('gus','paw','blip','mag'))];sofa(c,False);pile(c,SKX,SKY_-6,0,.9,.4);alarm(c,1340,-120,True,3)
    def b(c): room(c,True);[hero(c,w,dict(at=(1500+i*210,FY+40),yaw=.6,ex='star',m=M(24,.6,1.)),7,0) for i,w in enumerate(('gus','paw','blip','mag'))]
    shot(a,.62,1600,470);shot(b,.62,1600,470);shot(lambda c:(room(c,False,True),zilla(c,SKX-200,FY+60,{},0),hero(c,'paw',dict(at=(1300,FY+60),yaw=.7,ang=.8))),.75,1800,440);shot(lambda c:city(c,'tag',.5),.5,1900,160);shot(lambda c:city(c,'abend',.5),.8,1500,520);shot(lambda c:(room(c),pile(c,SKX,SKY_-6,0,.9,.4)),1.1,SKX,300)
    cv2.imwrite('/tmp/loset.jpg',np.vstack([np.hstack([cv2.resize(q,(1150,647),interpolation=cv2.INTER_AREA) for q in R[i:i+2]]) for i in range(0,6,2)]),[1,92])
