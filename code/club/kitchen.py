"""kitchen.py: a kitchen on the eleventh floor, evening. World 3000 x 1500. The counter is in front of everybody. python3 kitchen.py -> /tmp/kitchen.jpg"""
from club_cast import *
WW,WH=3000,1500;CT=868.;CF=932.;GY=1130.;WL=1040.       # counter top (back edge, front edge), where people stand, where the wall ends
INKB='#1D2A3C'
WA,WAL,WAD='#3C7C7C','#5BA09A','#2B5F66';TI,TIL,TID='#D9CDB0','#F1E6C8','#A99F8E';WD,WDL,WDD='#8C5236','#B27145','#5F3429';FLO,FLL,FLD='#A5643F','#C98654','#7A4632'
LAMP=(1020.,150.)
def line_(c,P,w,cl,a=1.): c.drawPath(poly(P,False),skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def edge(c,p,w,cl=INKB): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join))
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def box(c,x,y,w,h,cl,r=4,lw=4.,ink=INKB): p=rrect(x,y,w,h,r);F(c,p,cl);lw and edge(c,p,lw,ink)
def plate(c,x,y,r,a=0.,lw=3.,sx=1.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(sx,1.);F(c,ell(0,0,r,r),PO);c.save();c.clipPath(ell(0,0,r,r),True);F(c,ell(r*.3,r*.35,r,r),POD,.8);c.restore()
    for k,w,cl in((.80,.11,POB),(.64,.04,POB2)): c.drawPath(ell(0,0,r*k,r*k),skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=r*w))
    for i in range(5): F(c,ell(*polar((0,0),i*2*pi/5-pi/2,r*.20),r*.14,r*.14),POB)
    F(c,ell(0,0,r*.09,r*.09),PO);edge(c,ell(0,0,r,r),lw,'#1C2350');c.restore()
def tcup(c,x,y,s=1.,a=0.,lw=3.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);h=tube([(20,-32),(40,-34),(38,-16),(18,-12)],[4,4,4,4]);k=skia.Paint(AntiAlias=True,Color=col('#1C2350'),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=2*lw/s);b=blob([(-26,-44,0),(-22,-16),(-10,0,0),(10,0,0),(22,-16),(26,-44,0)]);c.drawPath(h,k);c.drawPath(b,k);F(c,h,PO);F(c,b,PO);c.save();c.clipPath(b,True);F(c,blob([(6,-60,0),(12,-20),(0,10,0),(60,10,0),(60,-60,0)]),POD);line_(c,[(-40,-36),(40,-36)],5,POB);line_(c,[(-40,-28),(40,-28)],2,POB2);[F(c,ell(i*13,-15,3.4,3.4),POB) for i in(-1,0,1)];c.restore();c.restore()
def tpot(c,x,y,s=1.,a=0.,lw=3.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);k=skia.Paint(AntiAlias=True,Color=col('#1C2350'),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=2*lw/s);b=blob([(-44,-34),(-34,-66),(0,-76),(34,-66),(44,-34),(30,-4),(0,0),(-30,-4)]);sp=blob([(24,-44,0),(48,-42),(60,-70,0),(74,-66,0),(68,-28),(30,-12,0)]);h=tube([(-38,-18),(-66,-24),(-68,-52),(-38,-58)],[6,6,6,6]);kn=ell(0,-84,8,8)
    for p in(h,sp,b,kn): c.drawPath(p,k)
    for p in(h,sp,b,kn): F(c,p,PO)
    c.save();c.clipPath(b,True);F(c,blob([(14,-90,0),(24,-30),(6,10,0),(70,10,0),(70,-90,0)]),POD);line_(c,[(-60,-60),(60,-60)],5,POB);c.restore();[F(c,ell(*polar((-4,-32),i*2*pi/5-pi/2,10),7,7),POB) for i in range(5)];F(c,ell(-4,-32,4,4),PO);c.restore()
# ------------------------------------------------------------------ things that move
CX,CW,CH_=2075.,440.,690.     # the cabinet: its middle, how wide, how tall
def cabinet(c,ang=0.,open_=0.,full=1.,lw=4.6,jit=0.,sh=0.):
    """ang: leans round its left foot (minus = to the left) or round its right one (plus: the left one is in the air). open_: the doors. full: how much is still in it. sh: things on the shelves have slid (px)"""
    x0=CX-CW/2;y0=GY-13;W_=CW;H_=CH_;c.save();pv=W_ if ang>0 else 0.;c.translate(x0+pv,y0);c.rotate(math.degrees(ang));c.translate(jit-pv,0)
    k=skia.Paint(AntiAlias=True,Color=col(INKB),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=2*lw,StrokeJoin=skia.Paint.kRound_Join)
    cr=blob([(-22,-H_+34,0),(-22,-H_,0),(40,-H_-14),(120,-H_-26),(W_/2,-H_-74),(W_-120,-H_-26),(W_-40,-H_-14),(W_+22,-H_,0),(W_+22,-H_+34,0)]);bd=rrect(0,-H_+20,W_,H_-34,6);ft=[rrect(8,-20,54,22,4),rrect(W_-62,-20,54,22,4)];bs=rrect(-14,-206,W_+28,186,6)
    for p in(cr,bd,bs,*ft): c.drawPath(p,k)
    for p in ft: F(c,p,WDD)
    F(c,bd,WD);F(c,cr,WDL);c.save();c.clipPath(cr,True);F(c,rrect(-40,-H_+14,W_+80,40,0),WD);F(c,poly([(W_*.7,-H_-90),(W_+40,-H_-90),(W_+40,-H_+60),(W_*.78,-H_+60)]),WD);c.restore();F(c,ell(W_/2,-H_-28,20,20),WD);edge(c,ell(W_/2,-H_-28,20,20),3);F(c,ell(W_/2,-H_-28,8,8),'#E2B45A')
    F(c,bs,WDL);c.save();c.clipPath(bs,True);F(c,poly([(W_*.72,-230),(W_+40,-230),(W_+40,0),(W_*.80,0)]),WD);c.restore();line_(c,[(-14,-206),(W_+14,-206)],7,INKB);line_(c,[(-12,-200),(W_+12,-200)],5,'#D08C58')
    for i in(0,1): box(c,16+i*(W_/2-8),-180,W_/2-24,66,WD if i else '#A2633F',5,3.2);F(c,ell(16+i*(W_/2-8)+W_/4-12,-147,9,9),'#E2B45A');edge(c,ell(16+i*(W_/2-8)+W_/4-12,-147,9,9),3);box(c,16+i*(W_/2-8),-100,W_/2-24,66,WD if i else '#A2633F',5,3.2);F(c,ell(16+i*(W_/2-8)+W_/4-12,-67,9,9),'#E2B45A');edge(c,ell(16+i*(W_/2-8)+W_/4-12,-67,9,9),3)
    # inside
    ix,iy,iw,ih=26.,-H_+50,W_-52.,H_-276.;p=rrect(ix,iy,iw,ih,4);F(c,p,'#3E2430');c.save();c.clipPath(p,True)
    F(c,poly([(ix,iy),(ix+iw*.62,iy),(ix+iw*.34,iy+ih),(ix,iy+ih)]),'#533043')
    ys=[iy+ih*k_ for k_ in(.335,.665,1.)]
    n=[0]
    def put(i,f):
        if i/21.<full: f()
    j=0
    for r_,yy in enumerate(ys):
        items=[('p',.13,46),('p',.36,46),('p',.60,46),('p',.85,46)] if r_==0 else [('c',.10,1.),('t',.36,1.),('c',.62,1.),('c',.80,1.)] if r_==1 else [('p',.13,42),('c',.33,1.05),('c',.52,1.05),('t',.80,1.)]
        for kd,u,v in items:
            j+=1
            if (j*5)%12/12.>=full: continue
            X=ix+iw*u+sh
            if kd=='p': plate(c,X,yy-8-v,v,sh*.004)
            elif kd=='c': tcup(c,X,yy-6,v)
            else: tpot(c,X,yy-6,v)
        F(c,rrect(ix-4,yy-8,iw+8,12,0),WDL);line_(c,[(ix,yy-8),(ix+iw,yy-8)],3,INKB);line_(c,[(ix,yy+4),(ix+iw,yy+4)],3,INKB)
    c.restore();edge(c,p,4)
    # doors with glass
    for sg in(0,1):
        w=iw/2;u=1-open_*1.36;hx=ix if sg==0 else ix+iw;d=(1 if sg==0 else -1)*w*u;sk=open_*(26 if u<0 else 14)
        q=poly([(hx,iy),(hx+d,iy+sk),(hx+d,iy+ih+sk),(hx,iy+ih)]);t_=15*max(.35,abs(u));in_=poly([(hx+(t_ if d>0 else -t_),iy+15+sk*.1),(hx+d-(t_ if d>0 else -t_),iy+15+sk*.9),(hx+d-(t_ if d>0 else -t_),iy+ih-15+sk*.9),(hx+(t_ if d>0 else -t_),iy+ih-15+sk*.1)])
        fr=skia.Op(q,in_,skia.PathOp.kDifference_PathOp);F(c,in_,'#BFE3E8',.16);c.save();c.clipPath(in_,True);mx=hx+d*.5;F(c,poly([(mx-40*u,iy-10),(mx+0*u,iy-10),(mx-60*u,iy+ih+30),(mx-100*u,iy+ih+30)]),'#E8FAFA',.20);F(c,poly([(mx+16*u,iy-10),(mx+30*u,iy-10),(mx-30*u,iy+ih+30),(mx-44*u,iy+ih+30)]),'#E8FAFA',.20);c.restore();F(c,fr,WDL if u>0 else WD);edge(c,q,3.6);edge(c,in_,3.2);kx=hx+d*.93;F(c,ell(kx,iy+ih*.52+sk,6,6),'#E2B45A');edge(c,ell(kx,iy+ih*.52+sk,6,6),2.6)
    c.restore()
WX,WY=1893.,GY+2.          # the little block under the left foot
def wedge(c,x=WX,y=WY,a=0.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));p=poly([(-30,0),(30,0),(24,-15),(-24,-15)]);F(c,p,'#E2B45A');F(c,poly([(6,-15),(24,-15),(30,0),(10,0)]),'#B8863A');edge(c,p,3.6);c.restore()
SX0,SX1,SY=1540.,1760.,520.   # the shelf
def shelf(c,ang=0.,drop=0.,lw=4.4):
    """holds on at its left end, the right one comes down"""
    c.save();c.translate(SX0+26,SY);c.rotate(math.degrees(ang));c.translate(-SX0-26,-SY)
    for x in(SX0+26,SX1-34):
        p=blob([(x,SY+6,0),(x+8,SY+58,0),(x-6,SY+58,0),(x-10,SY+6,0)]);F(c,p,WDD);edge(c,p,lw*.8)
    box(c,SX0,SY-14,SX1-SX0,20,WDL,4,lw);F(c,rrect(SX0+130,SY-12,SX1-SX0-132,16,2),WD);c.restore()
def clock(c,x,y,h_,m_):
    F(c,ell(x,y,52,52),'#E2A23C');edge(c,ell(x,y,52,52),4.4);F(c,ell(x,y,40,40),TIL);edge(c,ell(x,y,40,40),3)
    for i in range(12): line_(c,[polar((x,y),i*pi/6,30),polar((x,y),i*pi/6,35)],3.2,INKB)
    line_(c,[(x,y),polar((x,y),h_/12.*2*pi-pi/2,17)],6,INKB);line_(c,[(x,y),polar((x,y),m_/60.*2*pi-pi/2,27)],4,INKB);F(c,ell(x,y,4.5,4.5),INKB)
def door(c,open_=0.,lw=4.6):
    x,y,w,h=2500.,430.,270.,WL-430.
    box(c,x-22,y-22,w+44,h+22,WDD,4,lw);F(c,rrect(x,y,w,h,2),'#F2C46B' if open_>0 else '#2A1B2A')
    if open_>0: F(c,poly([(x,y),(x+w*.55,y),(x+w*.35,y+h),(x,y+h)]),'#F8DB92')
    u=1-open_*.86;p=poly([(x+w,y),(x+w-w*u,y+open_*-10),(x+w-w*u,y+h+open_*34),(x+w,y+h)]);F(c,p,'#4F8E8A');edge(c,p,lw)
    if u>.3:
        for yy,hh in((40,210),(290,270)): box(c,x+w-w*u+34*u,y+yy,w*u-68*u,hh,'#3F7774',4,3.2)
        F(c,ell(x+w-w*u+18*u,y+300,9,9),'#E2B45A');edge(c,ell(x+w-w*u+18*u,y+300,9,9),3)
# ------------------------------------------------------------------ what stays
def window(c,late=0.):
    x,y,w,h=300.,250.,470.,330.;p=rrect(x,y,w,h,2);F(c,p,'#22315C');c.save();c.clipPath(p,True);F(c,poly([(x,y+h),(x,y+190),(x+w,y+150),(x+w,y+h)]),'#2F4377')
    mx,my=x+110+late*230,y+110-late*36;F(c,ell(mx,my,58,58),'#32467A');F(c,ell(mx,my,34,34),'#F6EBC4');F(c,ell(mx+9,my+8,7,6),'#DCCB9C');F(c,ell(mx-12,my-6,5,5),'#DCCB9C')
    R=random.Random(4);X=x-10
    while X<x+w:
        bw=R.randrange(44,86);bh=R.randrange(70,170);F(c,rrect(X,y+h-bh,bw,bh+4,0),'#1A2547')
        if R.random()<.5: F(c,poly([(X-4,y+h-bh),(X+bw/2,y+h-bh-26),(X+bw+4,y+h-bh)]),'#1A2547')
        for i in range(int(bw//20)):
            for j in range(int(bh//26)):
                if R.random()<(.55-.38*late): F(c,rrect(X+7+i*20,y+h-bh+10+j*26,9,12,1),R.choice(('#F2C46B','#F6D98C','#E99B54')))
        X+=bw+3
    c.restore()
    for a in((x-16,y-16,w+32,16),(x-16,y+h,w+32,16),(x-16,y-16,16,h+32),(x+w,y-16,16,h+32),(x+w/2-7,y,14,h),(x,y+h*.42-6,w,12)): F(c,rrect(*a,0),TIL)
    edge(c,rrect(x-16,y-16,w+32,h+32,3),4);[edge(c,rrect(*a,2),3) for a in((x,y,w/2-7,h*.42-6),(x+w/2+7,y,w/2-7,h*.42-6),(x,y+h*.42+6,w/2-7,h*.58-6),(x+w/2+7,y+h*.42+6,w/2-7,h*.58-6))]
    box(c,x-36,y+h+14,w+72,22,TI,3,4)
    # a pot with something green, a curtain
    box(c,x+w-92,y+h-46,64,60,'#C9653F',5,4);[line_(c,[(x+w-60,y+h-46),(x+w-60+k*30,y+h-84),(x+w-60+k*52,y+h-108+abs(k)*18)],9,'#4F8B52') for k in(-1,-.3,.4,1)]
    for sg,xx in((1,x-34),(-1,x+w+34)):
        q=blob([(xx,y-44,0),(xx+sg*118,y-44,0),(xx+sg*104,y+60),(xx+sg*34,y+190),(xx+sg*26,y+250,0),(xx-sg*10,y+250,0),(xx-sg*4,y+100)]);F(c,q,'#D9764F');c.save();c.clipPath(q,True);[line_(c,[(xx+sg*(24+k*30),y-50),(xx+sg*(20+k*20),y+90),(xx+sg*(8+k*7),y+240)],5,'#B2553D') for k in range(3)];[F(c,ell(xx+sg*(16+34*(i%3)),y-10+i*30,8,8),TIL) for i in range(8)];c.restore();edge(c,q,4)
    line_(c,[(x-60,y-46),(x+w+60,y-46)],11,INKB);line_(c,[(x-60,y-46),(x+w+60,y-46)],5,'#E2B45A')
def back(c,late=0.):
    F(c,rrect(0,0,WW,WH,0),WA)
    # the lamp's light on the wall: two steps, hard edges
    lx,ly=LAMP;F(c,poly([(lx-70,0),(lx+70,0),(lx+1180,WL),(lx-1180,WL)]),'#4A8E8A');F(c,poly([(lx-60,60),(lx+60,60),(lx+820,WL),(lx-820,WL)]),WAL)
    c.save();c.clipPath(rrect(0,0,WW,WL,0),True)
    for i in range(44):
        for j in range(12):
            X,Y=i*70+(35 if j%2 else 0),20+j*56;F(c,poly([(X,Y-9),(X+7,Y),(X,Y+9),(X-7,Y)]),'#FFFFFF',.10)
    c.restore()
    # tiles
    ty=640.;F(c,rrect(0,ty,1500,WL-ty,0),TI);F(c,poly([(max(0,lx-(ty-60)*.835),ty),(lx+(ty-60)*.835-40,ty),(1500,ty),(1500,WL),(200,WL)]),TIL)
    for i in range(24):
        for j in range(5):
            X,Y=i*64,ty+j*64
            if X<1500 and (i*7+j*3)%11==0: F(c,rrect(X+3,Y+3,58,58,3),'#8FB9BE');flower(Pic(c,1),X+32,Y+32,12,'#F1E6C8')
    for i in range(24): i*64<1500 and line_(c,[(i*64,ty),(i*64,WL)],2.6,TID)
    for j in range(6): line_(c,[(0,ty+j*64),(1500,ty+j*64)],2.6,TID)
    box(c,-10,ty-16,1514,18,'#8FB9BE',2,3.6);box(c,1494,ty-16,12,WL-ty+16,'#8FB9BE',2,3.6)
    # wainscot and floor
    box(c,1506,WL-26,WW,26,'#2B5F66',0,3.6)
    F(c,rrect(0,WL,WW,WH-WL,0),FLO);F(c,poly([(lx-900,WL),(lx+960,WL),(lx+1500,WH),(lx-1500,WH)]),FLL)
    for i in range(-14,28): line_(c,[(1100+i*150,WL),(1100+i*150+(i*150)*.45,WH)],3,FLD)
    for y in(1096,1180,1300): line_(c,[(0,y),(WW,y)],2.4,FLD,.7)
    line_(c,[(0,WL),(WW,WL)],5,INKB)
    window(c,late)
    # hooks with a ladle and a pan
    line_(c,[(860,560),(1130,560)],10,INKB);line_(c,[(860,560),(1130,560)],5,'#E2B45A')
    for x,k in((895,0),(985,1),(1080,2)):
        line_(c,[(x,560),(x,578)],4,INKB)
        if k==0: line_(c,[(x,578),(x,660)],12,INKB);line_(c,[(x,578),(x,660)],6,'#AEB9C4');p=ell(x,674,24,20);F(c,p,'#AEB9C4');edge(c,p,4)
        if k==1: line_(c,[(x,578),(x,628)],17,INKB);line_(c,[(x,578),(x,628)],9,WD);p=ell(x,676,46,46);F(c,p,'#4A4F63');edge(c,p,4.4);F(c,ell(x-4,672,33,33),'#5F657C')
        if k==2: line_(c,[(x,578),(x,640)],12,INKB);line_(c,[(x,578),(x,640)],6,WDL);p=rrect(x-19,636,38,56,8);F(c,p,WDL);edge(c,p,4);[line_(c,[(x-9+i*9,646),(x-9+i*9,676)],4.5,WDD) for i in range(3)]
    # the lamp
    line_(c,[(lx,0),(lx,86)],6,INKB);p=blob([(lx-110,152,0),(lx-86,104),(lx-30,82,0),(lx+30,82,0),(lx+86,104),(lx+110,152,0)]);F(c,ell(lx,152,46,22),'#FFF4C8');F(c,p,'#D9573F');c.save();c.clipPath(p,True);F(c,poly([(lx+30,60),(lx+140,60),(lx+140,170),(lx+56,170)]),'#A93A3A');c.restore();edge(c,p,4.6)
def counter(c,wet=1.):
    """in front of everybody"""
    x1=1486.
    F(c,poly([(0,CT),(x1-26,CT),(x1,CF),(0,CF)]),'#E9D9B4');F(c,poly([(LAMP[0]+260,CT),(x1-26,CT),(x1,CF),(LAMP[0]+420,CF)]),'#CDBB98')
    line_(c,[(0,CT),(x1-26,CT),(x1,CF)],4.4,INKB)
    # sink
    p=poly([(340,CT+10),(720,CT+10),(742,CF-10),(322,CF-10)]);F(c,p,'#8C9CAB');edge(c,p,4);F(c,poly([(352,CT+16),(712,CT+16),(720,CF-22),(344,CF-22)]),'#5D6D80')
    F(c,rrect(0,CF,x1,30,0),'#D7C49C');F(c,rrect(0,CF+30,x1,WH,0),'#3E7F86');line_(c,[(0,CF),(x1,CF)],4.4,INKB);line_(c,[(0,CF+30),(x1,CF+30)],4.4,INKB)
    for i in range(6):
        X=24+i*244;box(c,X,CF+58,214,330,'#4C949A',6,4);F(c,poly([(X+4,CF+62),(X+210,CF+62),(X+210,CF+80),(X+4,CF+80)]),'#5FA9AC');F(c,rrect(X+176 if i%2==0 else X+22,CF+170,14,60,7),'#E2B45A');edge(c,rrect(X+176 if i%2==0 else X+22,CF+170,14,60,7),3.4)
    F(c,rrect(x1-16,CF+30,16,WH,0),'#2C626A');line_(c,[(x1,CF),(x1,WH)],4.6,INKB)
def tap(c):
    for w,cl in((26,INKB),(17,'#AEB9C4')): line_(c,[(470,CT+14),(470,CT-86),(482,CT-112),(510,CT-122),(540,CT-112),(548,CT-84)],w,cl)
    for x in(424,516): F(c,ell(x,CT+4,15,11),'#C9653F' if x>470 else '#4C78B0');edge(c,ell(x,CT+4,15,11),3.6)
def rack(c,n=4,x=800.):
    """the dish rack with n plates in it"""
    F(c,ell(x+110,CT+34,150,12),'#A8946E',.55)
    for i in range(n): plate(c,x+44+i*42,CT-34,50,0,3.2,.42)
    for w,cl in((9,INKB),(4.4,'#C9D2DA')):
        for i in range(6): line_(c,[(x+10+i*40,CT+26),(x+14+i*40,CT-34)],w,cl)
        line_(c,[(x-6,CT+26),(x+226,CT+26)],w,cl);line_(c,[(x-2,CT-6),(x+230,CT-6)],w,cl)
_C={}
def bg(s,late=0.):
    k=(s,late)
    if k not in _C: S=skia.Surface(int(WW*s),int(WH*s));c=S.getCanvas();c.scale(s,s);back(c,late);_C[k]=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
    return _C[k]
if __name__=='__main__':
    S=skia.Surface(3000,1500);c=S.getCanvas();back(c);clock(c,1230,360,8.,10.);shelf(c);cup(c,1640,SY-14,0,.95);wedge(c);cabinet(c);door(c);bartek(c,dict(B0,at=(700.,GY),yaw=.3,hl=(-60.,-290.),hr=(90.,-290.)));tap(c);counter(c);tap(c);rack(c);jinx(c,dict(J0,at=(1260.,CT+34)),3.6);babcia(c,dict(M0,at=(2640.,GY)))
    im=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];cv2.imwrite('/tmp/kitchen.jpg',cv2.resize(im,(2400,1200),interpolation=cv2.INTER_AREA),[1,92])
