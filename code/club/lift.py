"""lift.py: an elevator, four floors of the same hall, the street outside. People in the car stand on y 1040, people in the hall on 1180.
python3 lift.py -> /tmp/lift.jpg"""
from kids import *
from kitchen import line_,edge,F,box,INKB,WD,WDL,WDD
GC,GH=1040.,1186.                       # where people stand: in the car, in the hall
OX0,OX1,OY0,OY1=1080.,1920.,250.,1100.  # the opening
BR,BRD,BRL='#E2B45A','#B07F35','#F7DE9A'
CW_,CWL,CWD,CWK='#A07A8C','#B791A0','#7C5870','#5D3F58'
def digit(c,ch,x,y,s,w,cl):
    D={'1':[(-.34,-.52),(.04,-.86),(.04,.86)],'2':[(-.46,-.46),(-.30,-.80),(.10,-.88),(.44,-.62),(.36,-.20),(-.46,.84),(.50,.84)],'7':[(-.46,-.84),(.46,-.84),(-.12,.86)],'3':[(-.42,-.62),(-.05,-.88),(.38,-.62),(.30,-.18),(-.06,-.04),(.40,.18),(.42,.62),(-.02,.88),(-.46,.60)],'0':[(0,-.88),(.42,-.45),(.42,.45),(0,.88),(-.42,.45),(-.42,-.45),(0,-.88)]}[ch];P=[(x+a*s,y+b*s) for a,b in D];Q=P if ch in '17' else spline(P,4.);line_(c,Q,w+7,INKB);line_(c,Q,w,cl)
def dialf(c,x,y,r,v,lw=4.):
    """v: 0 (street) .. 14 (roof). The thirteenth mark is missing"""
    p=blob([(x-r-10,y+12,0),(x-r-10,y-4),(x-r*.72,y-r*.78),(x,y-r-12),(x+r*.72,y-r*.78),(x+r+10,y-4),(x+r+10,y+12,0)]);F(c,p,BR);edge(c,p,lw);q=blob([(x-r+4,y+2,0),(x-r*.70,y-r*.66),(x,y-r+2),(x+r*.70,y-r*.66),(x+r-4,y+2,0)]);F(c,q,'#F6EBD3');edge(c,q,lw*.7)
    for i in range(15):
        if i==13: continue
        a=pi+pi*(.04+.92*i/14.);line_(c,[polar((x,y),a,r*.70),polar((x,y),a,r*.86)],r*.055,INKB)
    a=pi+pi*(.04+.92*v/14.);line_(c,[polar((x,y),a+pi,r*.10),polar((x,y),a,r*.72)],r*.13,INKB);line_(c,[(x,y),polar((x,y),a,r*.68)],r*.065,'#D9573F');F(c,ell(x,y,r*.13,r*.13),BR);edge(c,ell(x,y,r*.13,r*.13),lw*.7)
# ------------------------------------------------------------------ the car
def car(c,on=1.):
    bx0,bx1,by0,by1=1000.,2000.,196.,962.;fx0,fx1,fy0,fy1=560.,2440.,-4.,1182.
    F(c,rrect(-400,-600,3800,2600,0),'#1B1426')
    L=poly([(fx0,fy0),(bx0,by0),(bx0,by1),(fx0,fy1)]);R=poly([(fx1,fy0),(bx1,by0),(bx1,by1),(fx1,fy1)]);T=poly([(fx0,fy0),(fx1,fy0),(bx1,by0),(bx0,by0)]);G_=poly([(fx0,fy1),(fx1,fy1),(bx1,by1),(bx0,by1)])
    F(c,L,CWD);F(c,R,CWK);F(c,T,'#C9AEB4');F(c,G_,'#C9A27A')
    # floor: tiles running to the back
    c.save();c.clipPath(G_,True)
    for j in range(4):
        y0=by1+(fy1-by1)*(j/4.)**1.25;y1=by1+(fy1-by1)*((j+1)/4.)**1.25
        for i in range(8):
            if (i+j)%2: continue
            u0=(y0-by1)/(fy1-by1);u1=(y1-by1)/(fy1-by1);X=lambda i,u:lerp(bx0+i*125,fx0+i*235,u);F(c,poly([(X(i,u0),y0),(X(i+1,u0),y0),(X(i+1,u1),y1),(X(i,u1),y1)]),'#7E5148')
    c.restore()
    # back wall: three panels, the lamp's light in two steps
    F(c,rrect(bx0,by0,bx1-bx0,by1-by0,0),CW_);c.save();c.clipRect(skia.Rect.MakeLTRB(bx0,by0,bx1,by1));F(c,poly([(1420,by0),(1580,by0),(2060,by1),(940,by1)]),CWL);c.restore()
    for i in range(3):
        x=bx0+26+i*320;p=rrect(x,by0+128,308,340,8);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(CWD),Style=skia.Paint.kStroke_Style,StrokeWidth=5));p=rrect(x,by1-190,308,150,8);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(CWD),Style=skia.Paint.kStroke_Style,StrokeWidth=5))
        # a fan in each panel
        cx,cy=x+154,by0+452
        for k in range(7): a=pi+pi*(k+.0)/6.;line_(c,[polar((cx,cy),a,46),polar((cx,cy),a,126)],4,CWD,.65)
        c.save();c.clipRect(skia.Rect.MakeLTRB(x,by0,x+308,cy));[c.drawPath(ell(cx,cy,r,r),skia.Paint(AntiAlias=True,Color=col(CWD,.65),Style=skia.Paint.kStroke_Style,StrokeWidth=4)) for r in(46,126)];c.restore()
    for P in([(fx0,fy0),(bx0,by0)],[(fx1,fy0),(bx1,by0)],[(fx0,fy1),(bx0,by1)],[(fx1,fy1),(bx1,by1)],[(bx0,by0),(bx1,by0),(bx1,by1),(bx0,by1),(bx0,by0)]): line_(c,P,5,INKB)
    # rail all round
    for w,cl in((22,INKB),(13,BR)): line_(c,[(fx0,882),(bx0,748),(bx1,748),(fx1,882)],w,cl)
    line_(c,[(bx0,744),(bx1,744)],3.4,BRL)
    for x in(1040,1346,1654,1960): F(c,ell(x,748,11,14),BRD);edge(c,ell(x,748,11,14),3.6)
    line_(c,[(bx0,by1-16),(bx1,by1-16)],5,CWK)
    # lamp
    p=ell(1500,118,190,46);F(c,p,BRD);edge(c,p,4.6);p=ell(1500,124,158,34);F(c,p,'#FFF4CF' if on else '#8C7A72');edge(c,p,3.6)
PX=1012.
def carpanel(c,buttons=True,off=None):
    """the brass plate with buttons, on the back wall at the right. off: this button is gone"""
    box(c,PX,470,112,232,BR,12,4.6);F(c,rrect(PX+88,476,18,220,6),BRD)
    if buttons:
        for i in range(10):
            x,y=PX+32+(i%2)*46,506+(i//2)*40
            if i==off: F(c,ell(x,y,13,13),'#2B1730');line_(c,[(x,y),(x+6,y+14),(x-2,y+26)],3,'#C9653F');continue
            F(c,ell(x,y,14,14),'#F6EBD3' if i!=9 else '#D9573F');edge(c,ell(x,y,14,14),3.6)
# ------------------------------------------------------------------ the halls
HAL={'12':('#93AE8C','#A9C29F','#6F8C6E','#5E7A63'),'7':('#D9A65A','#E8BC74','#B5803F','#96672F'),'3':('#C98A8A','#DBA29C','#A56A70','#87525C'),'0':('#86AFB0','#A2C6C2','#5F8A90','#466F78')}
AX0,AX1,AY0=470.,860.,380.                # the arch to the stairs
ARCH=lambda:blob([(AX0,1100,0),(AX0,AY0+170),(AX0+40,AY0+50),((AX0+AX1)/2,AY0),(AX1-40,AY0+50),(AX1,AY0+170),(AX1,1100,0)])
def hall(c,kind):
    """the wall, with a hole where the car is seen"""
    a,al,ad,ak=HAL[kind];WW=3000
    whole=skia.Path();whole.addRect(skia.Rect.MakeLTRB(-300,-500,WW+300,1100));hole=skia.Path();hole.addRect(skia.Rect.MakeLTRB(OX0,OY0,OX1,OY1));w=skia.Op(whole,hole,skia.PathOp.kDifference_PathOp)
    F(c,w,a);c.save();c.clipPath(w,True);F(c,poly([(1330,-500),(1670,-500),(2560,1100),(440,1100)]),al)
    if kind=='12': [F(c,poly([(X,Y-11),(X+8,Y),(X,Y+11),(X-8,Y)]),'#FFFFFF',.14) for i in range(40) for j in range(14) for X,Y in[(-200+i*90+(45 if j%2 else 0),-200+j*70)]]
    if kind=='7': [line_(c,[(-200+i*76,-500),(-200+i*76,900)],10,'#FFFFFF',.11) for i in range(46)]
    if kind=='3': [flower(Pic(c,1),-200+i*150+(75 if j%2 else 0),-160+j*110,13,'#E7B7AD') for i in range(24) for j in range(10)]
    # wainscot
    F(c,rrect(-300,840,WW+600,260,0),ad);F(c,poly([(1100-660,840),(1900+660,840),(2560,1100),(440,1100)]),mixc(ad,al,.35));[line_(c,[(-300+i*92,852),(-300+i*92,1070)],4,ak) for i in range(40)];F(c,rrect(-300,1066,WW+600,36,0),ak);line_(c,[(-300,1066),(WW+300,1066)],4,INKB);F(c,rrect(-300,826,WW+600,22,0),'#F1E6C8');line_(c,[(-300,826),(WW+300,826)],4.2,INKB);line_(c,[(-300,848),(WW+300,848)],4.2,INKB);c.restore()
    # floor
    F(c,rrect(-300,1100,WW+600,700,0),'#CBB58F' if kind!='0' else '#E9E2D2')
    if kind=='0':
        for j in range(5):
            y0,y1=1100+700*(j/5.)**1.3,1100+700*((j+1)/5.)**1.3
            for i in range(-8,30):
                if (i+j)%2: continue
                X=lambda i,y:1500+(i-10)*150*(1+(y-1100)/900.);F(c,poly([(X(i,y0),y0),(X(i+1,y0),y0),(X(i+1,y1),y1),(X(i,y1),y1)]),'#4A5A6C')
    else:
        [line_(c,[(1500+i*150,1100),(1500+i*150*1.7,1800)],3.2,'#A88F68') for i in range(-14,15)];[line_(c,[(-300,y),(WW+300,y)],3.2,'#A88F68') for y in(1160,1250,1380)]
    line_(c,[(-300,1100),(OX0-30,1100)],5,INKB);line_(c,[(OX1+30,1100),(WW+300,1100)],5,INKB)
    # stairs
    ar=blob([(AX0,1100,0),(AX0,AY0+170),(AX0+40,AY0+50),((AX0+AX1)/2,AY0),(AX1-40,AY0+50),(AX1,AY0+170),(AX1,1100,0)]);k=skia.Paint(AntiAlias=True,Color=col('#F1E6C8'),Style=skia.Paint.kStroke_Style,StrokeWidth=34);kk=skia.Paint(AntiAlias=True,Color=col(INKB),Style=skia.Paint.kStroke_Style,StrokeWidth=43);c.save();c.clipRect(skia.Rect.MakeLTRB(-300,-500,3300,1100));c.drawPath(ar,kk);c.drawPath(ar,k);c.restore();F(c,ar,'#3A2A48');c.save();c.clipPath(ar,True);F(c,poly([(AX0,300),(AX0+200,300),(AX1+40,1100),(AX0+90,1100)]),'#4C3A5E')
    if kind!='0':
        for i in range(8): x,y=AX0-10+i*46,AY0+90+i*52;0
    for i in range(12): x,y=AX1-250-i*52+200,1100-i*56;p=rrect(x-200,y-56,200,60,0);F(c,p,'#6B5478' if i%2 else '#5E486C');line_(c,[(x,y),(x,y-56),(x-52,y-56)],4,INKB)
    line_(c,[(AX1+40,868),(AX0-40,868-(AX1-AX0+80)*1.077)],19,INKB);line_(c,[(AX1+40,868),(AX0-40,868-(AX1-AX0+80)*1.077)],10,WDL)
    c.restore();edge(c,ar,4.6)
    # frame of the elevator
    for x,y,w_,h in((OX0-46,OY0-46,46,OY1-OY0+46),(OX1,OY0-46,46,OY1-OY0+46),(OX0-46,OY0-46,OX1-OX0+92,46)): F(c,rrect(x,y,w_,h,0),BR)
    F(c,rrect(OX1+28,OY0-46,18,OY1-OY0+46,0),BRD);F(c,rrect(OX0-46,OY0-14,OX1-OX0+92,14,0),BRD);line_(c,[(OX0-46,OY1),(OX0-46,OY0-46),(OX1+46,OY0-46),(OX1+46,OY1)],5,INKB);line_(c,[(OX0,OY1),(OX0,OY0),(OX1,OY0),(OX1,OY1)],5,INKB);F(c,rrect(OX0-46,OY1-2,OX1-OX0+92,18,3),BRD);edge(c,rrect(OX0-46,OY1-2,OX1-OX0+92,18,3),4)
    # button to call it, number of the floor
    box(c,962,700,46,88,BR,8,4);F(c,ell(985,724,12,12),'#F6EBD3');edge(c,ell(985,724,12,12),3.4);F(c,ell(985,762,12,12),'#F6EBD3');edge(c,ell(985,762,12,12),3.4)
    if kind!='0': [digit(c,ch,(2050 if len(kind)==1 else 2030+i*62),420,58,17,'#F6EBD3') for i,ch in enumerate(kind)]
    # what stands about
    if kind=='12':
        aptdoor(c,2230.,'#B2553D');mat(c,2370.);plant(c,2120.,1108.,1.)
    if kind=='7':
        nwindow(c,2180.,330.,300.,360.);box(c,2150,712,360,20,'#F1E6C8',3,4);cat(c,2370,712);plant(c,2600.,1108.,1.3)
    if kind=='3':
        aptdoor(c,2330.,'#3F7774');mat(c,2470.)
        for w_,cl in((7,INKB),(3,'#F1E6C8')): line_(c,[(2130,250),(2330,300),(2660,262)],w_,cl)
        for i,(x,cl) in enumerate(((2210,'#5F86DB'),(2310,'#E9A23C'),(2410,'#F3DDB3'),(2520,'#7DAF7A'))): y_=(280,298,297,284)[i];p=blob([(x-14,y_,0),(x+14,y_,0),(x+13,y_+48),(x+34,y_+72),(x+20,y_+88),(x-8,y_+76),(x-14,y_+48)]);F(c,p,cl);edge(c,p,4)
    if kind=='0':
        frontdoor(c);boxes(c);stand(c,2130.,1112.)
def aptdoor(c,x,cl,w=280.):
    y,h=400.,700.;box(c,x-24,y-24,w+48,h+24,'#F1E6C8',4,4.6);box(c,x,y,w,h,cl,2,4.6);[box(c,x+38,yy,w-76,hh,mixc(cl,'#2B1730',.22),4,3.4) for yy,hh in((y+44,220),(y+310,330))];F(c,ell(x+32,y+380,12,12),BR);edge(c,ell(x+32,y+380,12,12),3.6);F(c,ell(x+w/2,y+20+140,0,0),BR)
def mat(c,x): p=poly([(x-170,1118),(x+150,1118),(x+190,1158),(x-190,1158)]);F(c,p,'#A5643F');edge(c,p,4);line_(c,[(x-150,1138),(x+150,1138)],4,'#C98654')
def plant(c,x,y,s=1.):
    c.save();c.translate(x,y);c.scale(s,s);G=G_(c,4.6/s,INKB)
    G.group([(tube([(0,-70),(k*26,-150),(k*70,-196+abs(k)*50)],[7,13,2]),'#4F8B52' if i%2 else '#6BA35E') for i,k in enumerate((-1,-.5,.05,.55,1.))]);G.group([(blob([(-42,-84,0),(42,-84,0),(30,0,0),(-30,0,0)]),'#C9653F')],[(blob([(12,-90,0),(18,-40),(8,10,0),(60,10,0),(60,-90,0)]),'#A44B33')]);G.group([(rrect(-48,-92,96,20,4),'#D9764F')]);c.restore()
def nwindow(c,x,y,w,h):
    p=rrect(x,y,w,h,2);F(c,p,'#26365F');c.save();c.clipPath(p,True);R=random.Random(9);X=x
    while X<x+w:
        bw=R.randrange(40,80);bh=R.randrange(80,200);F(c,rrect(X,y+h-bh,bw,bh+4,0),'#1A2547');[F(c,rrect(X+8+i*20,y+h-bh+12+j*28,9,12,1),'#F2C46B') for i in range(int(bw//22)) for j in range(int(bh//30)) if R.random()<.4];X+=bw+4
    c.restore()
    for q in((x-14,y-14,w+28,14),(x-14,y+h,w+28,14),(x-14,y,14,h),(x+w,y,14,h),(x+w/2-6,y,12,h),(x,y+h*.45,w,12)): F(c,rrect(*q,0),'#F1E6C8')
    edge(c,rrect(x-14,y-14,w+28,h+28,3),4.4);edge(c,p,3.4)
def cat(c,x,y,look=0.):
    G=G_(c,4.4,INKB);G.group([(blob([(x-64,y-2,0),(x-70,y-40),(x-20,y-62),(x+34,y-46),(x+48,y-2,0)]),'#3A2A48'),(ell(x-58,y-52,30,26),'#3A2A48'),(poly([(x-84,y-62),(x-82,y-96),(x-60,y-76)]),'#3A2A48'),(poly([(x-54,y-76),(x-34,y-96),(x-32,y-62)]),'#3A2A48'),(tube([(x+36,y-14),(x+72,y-4),(x+74,y+44),(x+60,y+66)],[10,10,9,7]),'#3A2A48')]);[G.line([(x-74+i*26,y-50),(x-67+i*26,y-45),(x-60+i*26,y-50)],3.6,'#E2B45A',(1,1)) for i in(0,1)]
FD=(2290.,400.,320.,700.)
def frontdoor(c,open_=0.):
    x,y,w,h=FD;box(c,x-28,y-120,w+56,h+120,'#F1E6C8',4,4.8);p=blob([(x,y-14,0),(x+20,y-76),(x+w/2,y-98),(x+w-20,y-76),(x+w,y-14,0)]);F(c,p,'#6F88B8');edge(c,p,4);[line_(c,[(x+w/2,y-14),(x+w/2+k*110,y-88)],5,INKB) for k in(-1,0,1)]
    for i in(0,1):
        X=x+i*w/2;box(c,X,y,w/2,h,'#8C5236',2,4.6);box(c,X+22,y+34,w/2-44,330,'#5C78AE',4,4);c.save();c.clipRect(skia.Rect.MakeXYWH(X+22,y+34,w/2-44,330));F(c,rrect(X,y+240,w,200,0),'#3E5588');F(c,rrect(X+(30 if i else 60),y+170,70,200,0),'#4A639A');c.restore();box(c,X+22,y+420,w/2-44,230,'#6F3F2C',4,3.6);F(c,ell(x+w/2+(16 if i else -16),y+392,10,10),BR);edge(c,ell(x+w/2+(16 if i else -16),y+392,10,10),3.4)
def boxes(c):
    x0,y0=2010.,470.;box(c,x0-12,y0-12,228,220,BRD,6,4.4)
    for i in range(3):
        for j in range(3): box(c,x0+i*70,y0+j*68,64,60,BR,4,3.4);line_(c,[(x0+i*70+14,y0+j*68+20),(x0+i*70+50,y0+j*68+20)],5,INKB)
def stand(c,x,y):
    G=G_(c,4.6,INKB)
    for dx,cl,a in((-22,'#C9653F',-.06),(14,'#7DAF7A',.05),(34,'#E2B45A',.12)): p=move(tube([(0,0),(0,-190)],[15,6]),x+dx,y-40,a);G.group([(p,cl)]);q=move(tube([(0,-190),(0,-226),(14,-240),(26,-228)],[5,5,5,5]),x+dx,y-40,a);G.group([(q,WDL)],lw=3.6)
    G.group([(blob([(x-50,y-128,0),(x+50,y-128,0),(x+42,y,0),(x-42,y,0)]),'#5F657C')],[(blob([(x+16,y-140,0),(x+20,y,0),(x+80,y,0),(x+80,y-140,0)]),'#434860')]);line_(c,[(x-47,y-100),(x+47,y-100)],5,BR);line_(c,[(x-44,y-24),(x+44,y-24)],5,BR)
def doors(c,u,lw=4.8,glow=None):
    """u: 0 shut, 1 open"""
    c.save();c.clipRect(skia.Rect.MakeLTRB(OX0,OY0,OX1,OY1));w=(OX1-OX0)/2
    for sg in(-1,1):
        x=(OX0 if sg<0 else OX0+w)+sg*w*.985*u;p=skia.Path();p.addRect(skia.Rect.MakeXYWH(x,OY0,w,OY1-OY0));hx,hy=x+w/2,600.;h=ell(hx,hy,92,92);q=skia.Op(p,h,skia.PathOp.kDifference_PathOp);F(c,h,'#BFE3E8',.22);c.save();c.clipPath(h,True);F(c,poly([(hx-10,hy-100),(hx+30,hy-100),(hx-50,hy+100),(hx-90,hy+100)]),'#FFFFFF',.22);c.restore();F(c,q,'#2F6B63');c.save();c.clipPath(q,True);F(c,rrect(x+w*.70,OY0,w,OY1,0),'#24544F');c.restore()
        for r_ in((x+28,OY0+30,w-56,178),(x+28,744,w-56,322)): c.drawPath(rrect(*r_,8),skia.Paint(AntiAlias=True,Color=col('#24544F'),Style=skia.Paint.kStroke_Style,StrokeWidth=6))
        c.drawPath(h,skia.Paint(AntiAlias=True,Color=col(INKB),Style=skia.Paint.kStroke_Style,StrokeWidth=34));c.drawPath(h,skia.Paint(AntiAlias=True,Color=col(BR),Style=skia.Paint.kStroke_Style,StrokeWidth=24));[F(c,ell(*polar((hx,hy),k*pi/4+.4,92),5,5),BRD) for k in range(8)];edge(c,p,lw)
    c.restore()
# ------------------------------------------------------------------ outside
STR={'rain':dict(sky='#4A5C84',sky2='#5E739C',br='#3E3B58',brl='#4B4869',brd='#312E48',win='#F2C46B',win2='#2A2B46',st='#8A94AE',std='#69738F',road='#4B5470',trim='#A9B3C8',door='#7A4632',far='#3D4C74'),
     'sun':dict(sky='#8FD0E0',sky2='#C9EBDD',br='#A85A4A',brl='#C4735B',brd='#874339',win='#8FC4D6',win2='#5E8FAE',st='#EBD9AE',std='#CDB488',road='#A89B8C',trim='#FBF0D6',door='#C27A45',far='#6FAFC4')}
def street(c,k):
    P=STR[k];F(c,rrect(-600,-900,6400,2600,0),P['sky']);F(c,rrect(-600,-100,6400,600,0),P['sky2'])
    for i in range(16): F(c,rrect(-500+i*400,200-(i*97)%170,300,1200,0),P['far'])
    F(c,rrect(-600,1040,6400,900,0),P['st']);F(c,rrect(-600,1270,6400,900,0),P['road']);F(c,rrect(-600,1236,6400,36,0),P['std']);[line_(c,L,5,INKB) for L in([(-600,1040),(5800,1040)],[(-600,1236),(5800,1236)],[(-600,1272),(5800,1272)])]
    [line_(c,[(-600+i*210,1040),(-660+i*210,1236)],3.4,P['std']) for i in range(32)]
    # our block, black brick, and its neighbours
    R=random.Random(2)
    for n,(x0,w,top,cl,cll,cld) in enumerate(((-600,1000,-900,P['brd'],P['br'],P['brd']),(400,1500,-900,P['br'],P['brl'],P['brd']),(1980,900,-100,mixc(P['br'],P['trim'],.30),mixc(P['brl'],P['trim'],.34),mixc(P['brd'],P['trim'],.2)),(3080,1100,-900,mixc(P['br'],'#3F8E8A',.45),mixc(P['brl'],'#4FA39A',.45),mixc(P['brd'],'#2B5F66',.45)),(4300,1500,-900,P['br'],P['brl'],P['brd']))):
        F(c,rrect(x0,top,w,1040-top,0),cl);line_(c,[(x0,1040),(x0,top),(x0+w,top),(x0+w,1040)],5,INKB)
        for i in range(int(w*1.0/9)): bx,by=x0+20+R.random()*(w-90),R.uniform(max(top+20,-560),1000);F(c,rrect(bx,by,R.choice((34,52)),15,2),cll if R.random()<.5 else cld,.8)
        for j in range(5):
            for i in range(int(w//230)):
                X,Y=x0+70+i*230,-640+j*230
                if Y<top+30 or Y>480: continue
                lit=R.random()<.5;box(c,X-9,Y-9,118,168,P['trim'],2,4);box(c,X,Y,100,150,P['win'] if lit else P['win2'],2,3.4);line_(c,[(X+50,Y),(X+50,Y+150)],6,P['trim']);line_(c,[(X,Y+66),(X+100,Y+66)],6,P['trim']);box(c,X-18,Y+158,136,16,P['trim'],2,3.6)
    # the front door with steps and an awning
    x,y,w,h=900.,400.,330.,640.;box(c,x-40,y-40,w+80,h+40,P['trim'],4,4.8)
    for i in(0,1): X=x+i*w/2;box(c,X,y,w/2,h,P['door'],2,4.6);box(c,X+20,y+30,w/2-40,320,'#F6D98C' if k=='rain' else '#BFE3E8',4,4);box(c,X+20,y+400,w/2-40,190,mixc(P['door'],INKB,.3),4,3.6)
    aw=poly([(x-90,y-60),(x+w+90,y-60),(x+w+130,y+40),(x-130,y+40)]);F(c,aw,'#B2453D' if k=='rain' else '#E0634B');c.save();c.clipPath(aw,True);[F(c,poly([(x-90+i*102,y-60),(x-39+i*102,y-60),(x-65+i*118,y+40),(x-130+i*118,y+40)]),P['trim']) for i in range(5)];c.restore();edge(c,aw,4.6);box(c,x-80,1006,w+160,36,P['trim'],3,4.6)
    # a shop, a lamp, a letter box
    X=2080;box(c,X-20,520,700,520,P['trim'],4,4.8);box(c,X,560,440,400,P['win'],3,4.4);box(c,X+480,560,170,480,P['door'],3,4.4);box(c,X+505,590,120,240,P['win'],3,3.6);aw=poly([(X-30,500),(X+690,500),(X+730,590),(X-70,590)]);F(c,aw,'#3F7774');c.save();c.clipPath(aw,True);[F(c,poly([(X-30+i*120,500),(X+30+i*120,500),(X-3+i*133,590),(X-70+i*133,590)]),P['trim']) for i in range(7)];c.restore();edge(c,aw,4.6)
    for i,(dx,cl) in enumerate(((60,'#D9573F'),(150,'#E2B45A'),(240,'#7DAF7A'),(340,'#E98A8F'))): F(c,ell(X+dx,930,34,30),cl);edge(c,ell(X+dx,930,34,30),4)
    X=3200;[ (box(c,X+i*330,540,250,500,P['trim'],4,4.6),box(c,X+22+i*330,566,206,300,P['win'] if i!=1 else P['win2'],3,4)) for i in range(3)]
    for lx in(1640.,3000.,4250.):
        line_(c,[(lx,1110),(lx,340)],22,INKB);line_(c,[(lx,1110),(lx,340)],13,'#5F657C');F(c,poly([(lx-46,340),(lx+46,340),(lx+34,250),(lx-34,250)]),'#FFF2C4' if k=='rain' else '#E4F0EA');edge(c,poly([(lx-46,340),(lx+46,340),(lx+34,250),(lx-34,250)]),4.6);box(c,lx-44,232,88,20,'#5F657C',4,4.4);box(c,lx-28,1080,56,34,'#5F657C',4,4.4)
    if k=='rain': [F(c,ell(x_,y_,a_,a_*.12),'#A9BCDA',.55) for x_,y_,a_ in((420,1120,150),(1380,1190,190),(1960,1100,120),(2560,1180,210),(3300,1130,160),(3900,1195,180))]
    else: [F(c,ell(x_,y_,a_,a_*.12),'#C9EBF0',.8) for x_,y_,a_ in((420,1120,150),(1380,1190,190),(1960,1100,120),(2560,1180,210),(3300,1130,160),(3900,1195,180))]
if __name__=='__main__':
    import sys
    R=[]
    for kind,u,v in(('12',1.,12.),('7',0.,7.),('3',.3,3.),('0',.0,0.)):
        S=skia.Surface(1920,1080);c=S.getCanvas();c.scale(.76,.76);c.translate(-240,0);car(c);carpanel(c)
        if kind=='12': bartek(c,dict(B0,at=(1260.,GC),apron=False));kid(c,'tove',dict(at=(1510.,GC)));kid(c,'esi',dict(at=(1720.,GC)))
        c.save();c.clipRect(skia.Rect.MakeLTRB(-400,-600,3400,2000));hall(c,kind);c.restore();doors(c,u);dialf(c,1500,176,118,v);kid(c,'ketut',dict(at=(1000.,GH+30)));R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    S=skia.Surface(1920,1080);c=S.getCanvas();c.scale(1.2,1.2);c.translate(-700,-190);car(c);dialf(c,1500,300,76,9.);carpanel(c,off=4);bartek(c,dict(B0,at=(1260.,GC),apron=False));kid(c,'tove',dict(at=(1510.,GC)));kid(c,'esi',dict(at=(1720.,GC)));R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    for k in('rain','sun'):
        S=skia.Surface(1920,1080);c=S.getCanvas();c.scale(.6,.6);c.translate(-500,300);street(c,k);[kid(c,w,dict(at=(1400+i*240.,1190.))) for i,w in enumerate(('esi','ketut','tove'))];bartek(c,dict(B0,at=(2160.,1190.),apron=False));R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    R.append(R[0]*0);cv2.imwrite('/tmp/lift.jpg',np.vstack([np.hstack([cv2.resize(q,(1150,647),interpolation=cv2.INTER_AREA) for q in R[i:i+2]]) for i in range(0,8,2)]),[1,92])
