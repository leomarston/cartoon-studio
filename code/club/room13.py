"""room13.py: the club's room, where the elevator doesn't stop. A table for four, a cake, a peacock's feather that can't bear to see anybody liked but itself, and a blue glass bead.
python3 room13.py -> /tmp/room13.jpg"""
from kids import *
from kitchen import line_,edge,F,box,INKB
GT=1200.;TB,TF=940.,1026.;TX0,TX1=950.,2130.;WL=1080.
INKR='#241B3E'
W1,W2,W3='#4B4F86','#5D629C','#7378B0';PL,PLD,PLL='#4A3A68','#35294F','#5E4C80';FL_,FLL,FLD='#7A5266','#94687A','#5A3A54'
HON,HOND,HONL='#D99A52','#A96B3C','#EFBC77';BRS,BRSD,BRSL='#E2B45A','#A9762F','#F7DE9A'
def ln(c,P,w,cl=INKR,a=1.): line_(c,P,w,cl,a)
def eg(c,p,w=4.,cl=INKR): edge(c,p,w,cl)
def bx(c,x,y,w,h,cl,r=4,lw=4.): box(c,x,y,w,h,cl,r,lw,INKR)
def inside(c,p,f): c.save();c.clipPath(p,True);f();c.restore()
LX,LY=1500.,214.
DRX,DRY,DRW,DRH=2470.,404.,300.,WL-404.+8
def knob(c,x,y,i,r=15.):
    """what came off in Bartek's hand"""
    k=i%6;cl=('#E2B45A','#CFE3E4','#C9655A','#8FB9A0','#E2B45A','#B9C3CE')[(i*5)%6]
    ln(c,[(x,y-r*2.1),(x,y-r)],3.2,INKR)
    if k in(0,3): p=ell(x,y,r,r);F(c,p,cl);F(c,ell(x-r*.3,y-r*.35,r*.35,r*.28),'#FFFFFF',.55);eg(c,p,3.2)
    elif k==1: G_(c,3.,INKR).group([(tube([(x-r*.3,y-r*.7),(x+r*1.1,y-r*.5),(x+r*1.1,y+r*.6),(x-r*.3,y+r*.7)],[4.5,4.5,4.5,4.5]),cl)])
    elif k==2: p=rrect(x-r*.6,y-r,r*1.2,r*2,6);F(c,p,cl);eg(c,p,3.2);F(c,ell(x,y+r*.3,3,4),INKR)
    elif k==4: p=blob([(x-r,y-r*.4),(x,y-r),(x+r,y-r*.4),(x+r*.5,y+r*.7),(x,y+r),(x-r*.5,y+r*.7)]);F(c,p,cl);eg(c,p,3.2)
    else: G_(c,3.,INKR).group([(tube([(x,y-r),(x,y+r*1.2)],[5,5]),cl)]);p=ell(x,y-r*.8,r*.7,r*.7);F(c,p,cl);eg(c,p,3)
def port(c,x,y,r):
    """the window came off a ship"""
    F(c,ell(x,y,r+26,r+26),BRS);inside(c,ell(x,y,r+26,r+26),lambda:F(c,ell(x+22,y+22,r+26,r+26),BRSD,.55));eg(c,ell(x,y,r+26,r+26),4.4);[(F(c,ell(*polar((x,y),i*pi/4+.2,r+13),5,5),BRSL),eg(c,ell(*polar((x,y),i*pi/4+.2,r+13),5,5),2.4)) for i in range(8)]
    def sea_():
        F(c,rrect(x-r,y-r,2*r,2*r,0),'#1F2C5E');F(c,ell(x+r*.3,y-r*.34,r*.42,r*.42),'#2C3C76');F(c,ell(x+r*.3,y-r*.34,r*.25,r*.25),'#F6EBC4');F(c,rrect(x-r,y+r*.30,2*r,r,0),'#28407E')
        [F(c,rrect(x+r*.3-w/2,y+r*(.38+i*.12),w,5,2),'#F6EBC4',.8) for i,w in enumerate((60,42,54,26))]
        # a ship asleep, a lighthouse
        p=blob([(x-r*.86,y+r*.28,0),(x-r*.16,y+r*.28,0),(x-r*.26,y+r*.46),(x-r*.74,y+r*.46)]);F(c,p,'#131A3C');[ln(c,[(x-r*u,y+r*.28),(x-r*u,y-r*.42)],3.4,'#131A3C') for u in(.66,.40)];ln(c,[(x-r*.86,y+r*.2),(x-r*.66,y-r*.42),(x-r*.40,y-r*.42),(x-r*.16,y+r*.2)],2,'#131A3C');F(c,ell(x-r*.5,y+r*.34,3,3),'#F2C46B')
        [F(c,ell(x+r*a_,y+r*b_,2.4,2.4),'#F6EBC4') for a_,b_ in((-.6,-.66),(-.2,-.8),(-.75,-.2),(.72,.02),(.0,-.5),(.62,-.7))]
        F(c,poly([(x-r*.5,y-r),(x-r*.2,y-r),(x-r*.9,y+r),(x-r*1.2,y+r)]),'#FFFFFF',.10)
    inside(c,ell(x,y,r,r),sea_);eg(c,ell(x,y,r,r),4)
def board(c,a=0.,gone=0):
    c.save();c.translate(1026,318);c.rotate(math.degrees(a));c.translate(-1026,-318);bx(c,1010,300,430,190,'#8A5A4A',6,4.4);F(c,rrect(1016,306,418,20,4),'#A8705A');F(c,rrect(1016,466,418,20,4),'#6B4238')
    for j in range(2):
        for i in range(7):
            if (i*5+j*3)%14<gone: ln(c,[(1048+i*59,334+j*78),(1048+i*59,342+j*78)],3.2);continue
            knob(c,1048+i*59,366+j*78,i+j*7+(j*i)%3)
    c.restore()
def room(c,brd=True):
    F(c,rrect(-600,-400,4200,2200,0),W1)
    inside(c,rrect(-600,-400,4200,WL+400,0),lambda:(F(c,poly([(LX-90,-20),(LX+90,-20),(LX+1240,WL),(LX-1240,WL)]),W2),F(c,poly([(LX-70,60),(LX+70,60),(LX+860,WL),(LX-860,WL)]),W3)))
    # paper on the wall: little anchors that got lost
    for i in range(-6,40):
        for j in range(0,9):
            X,Y=i*96+(48 if j%2 else 0),60+j*92
            if Y<720: F(c,poly([(X,Y-10),(X+7,Y),(X,Y+10),(X-7,Y)]),'#FFFFFF',.10);F(c,ell(X,Y-18,3,3),'#FFFFFF',.10);F(c,ell(X,Y+18,3,3),'#FFFFFF',.10)
    # a beam, pipes that come from the floor above and go to the one below
    box(c,-600,-60,4200,150,PLD,0,4.4,INKR);F(c,rrect(-600,62,4200,26,0),'#291F40');[ln(c,[(x,-60),(x+30,60)],3,'#291F40') for x in range(-500,3600,260)]
    for y,r,cl,cd in((150,15,'#6F8F9C','#4C6878'),(196,9,BRS,BRSD)):
        p=rrect(-600,y-r,4200,2*r,0);F(c,p,cl);F(c,rrect(-600,y+r*.25,4200,r*.75,0),cd);eg(c,p,3.6)
        for x in(360,1010,1890,2380,2960): q=rrect(x,y-r-5,26,2*r+10,4);F(c,q,cl);F(c,rrect(x+15,y-r-5,11,2*r+10,2),cd);eg(c,q,3.4)
    p=rrect(2221,190,18,WL-190,6);F(c,p,BRS);F(c,rrect(2231,196,8,WL-196,2),BRSD);eg(c,p,3.6);[bx(c,2215,y_,30,18,BRS,3,3.4) for y_ in(186,540,900)]
    # planks below
    F(c,rrect(-600,760,4200,WL-760,0),PL);inside(c,rrect(-600,760,4200,WL-760,0),lambda:F(c,poly([(LX-620,760),(LX+620,760),(LX+1000,WL),(LX-1000,WL)]),PLL))
    [ln(c,[(x,772),(x,WL-22)],3,PLD) for x in range(-560,3600,74)];bx(c,-600,744,4200,22,'#6B5890',2,3.8);bx(c,-600,WL-26,4200,28,PLD,2,3.8)
    # the floor
    F(c,rrect(-600,WL,4200,900,0),FL_);F(c,ell(LX,1290,1240,230),FLL);[ln(c,[(-600,y),(3600,y)],3,FLD) for y in(1124,1186,1270,1386,1540)];[ln(c,[(x+(i%2)*170,a),(x+(i%2)*170-14*(1 if x<LX else -1),b)],3,FLD) for i,(a,b) in enumerate(((1080,1124),(1124,1186),(1186,1270),(1270,1386))) for x in range(-560,3600,380)];ln(c,[(-600,WL+1),(3600,WL+1)],4.6)
    # a rug somebody knitted
    for r,cl in((1.,'#B3473F'),(.86,'#E4A24A'),(.74,'#B3473F'),(.60,'#4E8C94'),(.46,'#F0D9A8'),(.30,'#B3473F')): F(c,ell(1540,1292,760*r,150*r),cl)
    eg(c,ell(1540,1292,760,150),4.4);[ln(c,[polar((1540,1292),a,0) if False else (1540+760*cos(a),1292+150*sin(a)),(1540+786*cos(a),1292+160*sin(a))],4,'#8A3340') for a in [i*pi/40 for i in range(80)]]
    # the board with all the things that came off
    if brd: board(c)
    # shelf with charms, and the cup nobody wanted
    for x in(1640,1930): p=blob([(x,520,0),(x+9,566,0),(x-7,566,0),(x-12,520,0)]);F(c,p,PLD);eg(c,p,3.4)
    bx(c,1590,502,400,20,HOND,3,4);F(c,rrect(1594,504,392,6,2),HON)
    cup(c,1660,502,0.,.78,1.,3.6,(.5,.2),.42)
    p=blob([(1742,502,0),(1734,460),(1752,424),(1784,424),(1802,460),(1794,502,0)]);F(c,p,'#8FC0B0');inside(c,p,lambda:(F(c,rrect(1730,462,80,50,0),'#F0E4C0'),[F(c,ell(1746+i*13,488-(i%2)*14,7,7),'#F6F0DC') for i in range(5)],[eg(c,ell(1746+i*13,488-(i%2)*14,7,7),2) for i in range(5)]));eg(c,p,3.8);bx(c,1744,412,48,16,'#C9655A',4,3.6)
    p=blob([(1850,502,0),(1838,470),(1846,440),(1838,416),(1862,436),(1884,434),(1900,414),(1900,446),(1912,474),(1902,502,0)]);F(c,p,'#F4F1E4');[F(c,ell(x_,460,5,7),'#D9A63E') or F(c,ell(x_,461,2.4,4),INKR) for x_ in(1862,1887)];F(c,ell(1875,474,4,3),'#C9655A');F(c,rrect(1858,484,32,7,3),'#C9655A');eg(c,p,3.8);G_(c,3.6,INKR).group([(tube([(1906,470),(1924,440),(1918,420)],[7,7,7]),'#F4F1E4')])
    port(c,640,470,132.)
    # a chair with a blanket, crates off the ships
    for x,y,w,h in((300,870,250,212),(330,700,190,172)):
        bx(c,x,y,w,h,'#B07A4E',3,4.4);F(c,rrect(x+w*.62,y+4,w*.36,h-8,2),'#8A5638',.6);[ln(c,[(x,y+h*k),(x+w,y+h*k)],3,'#6B4230') for k in(.34,.67)];[bx(c,x+w*k-13,y,26,h,'#C98F5C',2,3.4) for k in(.12,.88)]
    p=ell(425,662,40,40);F(c,p,'#4E8C94');inside(c,p,lambda:[ln(c,[(385,640+i*16),(465,626+i*16)],5,'#3A6E78') for i in range(5)]);eg(c,p,4)
    # an umbrella that has had a hard day, in a milk churn
    G=G_(c,4.4,INKR);G.group([(tube([(2392,1010),(2366,850),(2360,812),(2338,800),(2326,820)],[5,5,5,5,5]),'#A8433C')]);G.group([(blob([(2352,900,0),(2376,866),(2392,884,0),(2424,1060,0),(2380,1060,0)]),UM)],[(blob([(2380,860,0),(2396,980),(2400,1070,0),(2450,1070,0),(2430,860,0)]),UMD)])
    [ln(c,[(x,934),(x+7,940),(x+14,934)],3.4,'#FFFDF6') for x in(2364,2386)]
    p=blob([(2336,1112,0),(2330,1020),(2344,984,0),(2436,984,0),(2450,1020),(2444,1112,0)]);G.group([(p,'#B9C3CE')],[(blob([(2410,970,0),(2420,1040),(2412,1120,0),(2470,1120,0),(2470,970,0)]),'#8894A6'),(tube([(2320,1040),(2460,1040)],[4,4]),'#8894A6')])
def door_(c,u,lw=4.6):
    """u: how far it's open"""
    x,y,w,h=DRX,DRY,DRW,DRH;bx(c,x-26,y-26,w+52,h+26,PLD,4,lw);F(c,rrect(x,y,w,h,0),'#F2C46B' if u>0 else '#1C1530')
    if u>0: F(c,poly([(x,y),(x+w*.6,y),(x+w*.35,y+h),(x,y+h)]),'#F8DB92');[ln(c,[(x+20+i*60,y+h*.62),(x+20+i*60,y+h)],3,'#D9A24E') for i in range(5)]
    v=1-u*.84;p=poly([(x+w,y),(x+w-w*v,y-u*12),(x+w-w*v,y+h+u*36),(x+w,y+h)]);F(c,p,'#3E8478')
    if v>.3:
        for yy,hh in((44,240),(330,300)): bx(c,x+w-w*v+34*v,y+yy,w*v-68*v,hh,'#2F6A64',4,3.4)
        kx=x+w-w*v+20*v;F(c,ell(kx,y+306,11,11),BRS);eg(c,ell(kx,y+306,11,11),3.2)
    eg(c,p,lw)
def charm(c,x,y,sw=0.,bead_=True,lw=4.):
    """a string of things that keep bad luck out: key, horseshoe, bead. (x,y): where it hangs from the lintel"""
    c.save();c.translate(x,y);c.rotate(math.degrees(sw));G=G_(c,lw,INKR);ln(c,[(0,0),(0,150)],4.4,INKR);ln(c,[(0,0),(0,150)],2,'#E9D9B0')
    G.group([(tube([(-20,20),(-23,-2+20),(-15,-16+20),(0,-22+20),(15,-16+20),(23,-2+20),(20,20)],[6,6,6,6,6,6,6]),'#B9C3CE')],lw=3.4)if False else None
    G.group([(tube([(-19,54),(-24,32),(-13,16),(0,12),(13,16),(24,32),(19,54)],[7,7,7,7,7,7,7]),'#B9C3CE')],[(tube([(12,14),(26,32),(22,56)],[4,4,4]),'#8894A6')],lw=3.4)
    G.group([(tube([(0,80),(0,112)],[4,4]),BRS),(ell(0,76,11,11),BRS),(rrect(0,100,13,6,1),BRS),(rrect(0,109,10,5,1),BRS)],lw=3.2);F(c,ell(0,76,4,4),INKR)
    if bead_: bead(c,0,150,20.,lw=3.4)
    c.restore()
def bead(c,x,y,r=26.,look=(0.,0.),crack=0.,lw=4.,roll=0.,lid=0.,refl=None,glint=1.):
    """white in blue, and a dot. An eye that never closes"""
    G=G_(c,lw,INKR);B=ell(x,y,r,r);u,v=look;d=math.hypot(u,v);d=max(1,d);u,v=u/d*r*.34,v/d*r*.34
    if roll: u,v=r*.55*sin(roll),r*.55*(1-cos(roll))*.5 if False else r*.12*sin(roll*2)
    G.group([(B,'#2446B8')],[(blob([(x+r*.2,y-r*1.4,0),(x+r*.74,y-r*.2),(x+r*.3,y+r*.8),(x-r*.6,y+r*1.1,0),(x+r*1.6,y+r*1.6,0),(x+r*1.6,y-r*1.4,0)]),'#1A2F86')])
    def in_():
        F(c,ell(x+u,y+v,r*.64*(1-abs(u)/r*.4),r*.64),'#FFFDF6');F(c,ell(x+u*1.25,y+v*1.25,r*.43*(1-abs(u)/r*.4),r*.43),'#6FC3E6');F(c,ell(x+u*1.45,y+v*1.45,r*.23*(1-abs(u)/r*.4),r*.23),INKR)
        if refl: refl(c,x+u*1.25,y+v*1.25,r)
        if lid: F(c,rrect(x-r*1.1,y-r*1.1,r*2.2,r*2.2*lid,0),'#2446B8');ln(c,[(x-r*1.1,y-r*1.1+r*2.2*lid),(x+r*1.1,y-r*1.1+r*2.2*lid)],lw*.8,INKR)
        if crack: n=[(-.72,-.66),(-.50,-.40),(-.60,-.22),(-.30,-.06),(-.36,.18),(-.06,.34)];k=max(2,int(round(6*crack)));ln(c,[(x+a*r,y+b*r) for a,b in n[:k]],max(2.4,r*.045),INKR);k>=4 and ln(c,[(x-.30*r,y-.06*r),(x-.08*r,y-.16*r)],max(2,r*.035),INKR)
        if glint: F(c,ell(x-r*.42,y-r*.46,r*.20,r*.13),'#FFFFFF',.95);F(c,ell(x-r*.20,y-r*.66,r*.06,r*.05),'#FFFFFF',.95)
    inside(c,B,in_);eg(c,B,lw)
# ------------------------------------------------------------------ the table
def stools(c):
    for x,w in((1120,44),(1400,96),(1684,40),(1870,42)):
        for sg in(-1,1): p=poly([(x+sg*w*.7-6,1040),(x+sg*w*.7+6,1040),(x+sg*w+5,GT+4),(x+sg*w-7,GT+4)]);F(c,p,'#8C5236');eg(c,p,3.4)
        ln(c,[(x-w*.86,1140),(x+w*.86,1140)],11,INKR);ln(c,[(x-w*.86,1140),(x+w*.86,1140)],5,'#8C5236')
def tlegs(c,back):
    for x in((TX0+70,TX1-70) if back else (TX0+6,TX1-6)):
        y1=GT+16 if back else 1322;p=blob([(x-19,1040,0),(x+19,1040,0),(x+15,1090),(x+9,y1-30),(x+13,y1,0),(x-13,y1,0),(x-9,y1-30),(x-15,1090)]);F(c,p,HOND if back else HON);back or inside(c,p,lambda:F(c,rrect(x+3,1030,30,320,0),HOND));eg(c,p,4)
def table(c,lw=4.6):
    G=G_(c,lw,INKR);top=blob([(TX0+14,TB,0),(TX1-14,TB,0),(TX1+24,TF,0),(TX0-24,TF,0)]);edge_=blob([(TX0-24,TF,0),(TX1+24,TF,0),(TX1+22,TF+26,0),(TX0-22,TF+26,0)])
    F(c,edge_,HOND);eg(c,edge_,lw);F(c,top,HON);inside(c,top,lambda:(F(c,poly([(1180,TB),(1900,TB),(1990,TF),(1090,TF)]),HONL),[ln(c,[(x,TB),(x+(x-1540)*.045,TF)],3,HOND,.7) for x in(1130,1340,1560,1770,1960)],[ln(c,[(a,y),(a+70,y+1)],2.6,HOND,.6) for a,y in((1010,975),(1210,1004),(1420,962),(1640,998),(1850,966),(2010,1000),(1500,1012))]));eg(c,top,lw)
def shd(c,x,y,w,h=9.,a=.30): F(c,ell(x,y,w,h),'#6B3A3A',a)
def pl(c,x,y,r=62.,lw=3.6):
    shd(c,x+8,y+7,r*1.04,r*.22);p=ell(x,y,r,r*.24);F(c,p,'#F4F6FB');eg(c,p,lw);c.drawPath(ell(x,y-1,r*.70,r*.15),skia.Paint(AntiAlias=True,Color=col('#8FB9E0'),Style=skia.Paint.kStroke_Style,StrokeWidth=3))
IC,ICD,CR,CRD,SP,SPD,JAM,CH='#FBE3E4','#E9B9C6','#F49BAE','#D96F8E','#F3C878','#D9A050','#C9344A','#D8283F'
def cherry(c,x,y,r=13.,lw=3.4): G=G_(c,lw,INKR);ln(c,[(x,y-r*.6),(x+r*.5,y-r*1.7),(x+r*1.1,y-r*2.1)],3.6,INKR);G.group([(ell(x,y,r,r*.96),CH)],[(ell(x+r*.5,y+r*.6,r*.9,r*.8),'#A01D38')]);F(c,ell(x-r*.35,y-r*.38,r*.26,r*.2),'#FFFFFF')
def tier(c,G,x,y,w,h,n,ph=0.):
    """one floor of the cake: (x,y) the middle of its bottom"""
    ry=w*.10;b=blob([(x-w,y-h,0),(x+w,y-h,0),(x+w,y-ry*.4),(x+w*.5,y+ry*.7),(x,y+ry),(x-w*.5,y+ry*.7),(x-w,y-ry*.4)])
    dr=[(x-w-4,y-h-6,0),(x+w+4,y-h-6,0)];N=n*2
    for i in range(N+1): u=1-2.*i/N;z=(1-u*u)**.5;dr.append((x+u*(w+2),y-h+ry*z+(h*(.46+.14*sin(i*2.1+ph)) if i%2==0 else h*.14)))
    G.group([(b,CR)],[(blob([(x+w*.45,y-h-9,0),(x+w*.55,y+40,0),(x+w*1.4,y+40,0),(x+w*1.4,y-h-9,0)]),CRD),(blob(dr),IC),(blob([(x+w*.45,y-h-9,0),(x+w*.55,y-h*.35,0),(x+w*1.4,y-h*.35,0),(x+w*1.4,y-h-9,0)]),ICD,.7)])
    G.group([(ell(x,y-h,w+3,ry+3),IC)],[(ell(x+w*.2,y-h+ry*.7,w*.9,ry*.5),ICD,.6)],lw=3.8)
CKH=214.
ZC=[(6,-250),(-10,-206),(16,-180),(-12,-146),(18,-118),(-14,-84),(12,-56),(-8,-22),(6,34)]     # where it will break
def cake_(c,G,cut=0.):
    tier(c,G,0,0,150,96,7);[G.group([(ell(x_,y_,13,11),'#FFFDF6')],[(ell(x_+4,y_+5,12,9),ICD)],lw=3.2) for x_,y_ in((-140,-6),(-104,8),(-62,16),(-20,20),(24,20),(66,16),(106,8),(141,-6))]
    tier(c,G,0,-92,98,80,5,1.7);[cherry(c,u*78,-176+9*(1-abs(u)**2)-(4 if i%2 else 0),12.5) for i,u in enumerate((-1.,-.55,.55,1.))];G.group([(blob([(-28,-176),(-20,-200),(0,-214),(20,-200),(28,-176),(0,-168)]),'#FFFDF6')],[(blob([(6,-216,0),(14,-190),(4,-164,0),(50,-164,0),(50,-216,0)]),ICD)],lw=3.4);cherry(c,0,-222,16.)
def cake(c,x,y,s=1.,a=0.,crack=0.,gap=0.,tip=0.,eaten=0.,wedge=0.,lw=4.4,sq=1.,plate_=True):
    """(x,y): the middle of its plate. crack 0..1 runs down; gap: how far the halves have moved apart; tip: they lean; eaten 0..1"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s/sq**.5,s*sq);G=G_(c,lw,INKR)
    if plate_: G.group([(ell(0,6,196,30),'#F4F6FB')],[(ell(10,20,190,24),'#C6D2EA')]);c.drawPath(ell(0,3,176,24),skia.Paint(AntiAlias=True,Color=col('#8FB9E0'),Style=skia.Paint.kStroke_Style,StrokeWidth=3.4))
    if gap<=.5:
        cake_(c,G)
        if wedge:
            w_=wedge;q=blob([(-44*w_,-92,0),(4,-104,0),(52*w_,-92,0),(50*w_,17,0),(4,10,0),(-42*w_,17,0)]);F(c,q,SP);inside(c,q,lambda:(F(c,poly([(4,-120),(80,-120),(80,40),(4,40)]),SPD),[ln(c,[(-60,-60+i*34),(4,-68+i*34),(70,-60+i*34)],9,JAM) for i in range(2)],F(c,rrect(-60,-104,130,16,0),IC)));eg(c,q,3.8);ln(c,[(4,-100),(4,10)],3.4)
        if crack>0:
            n=2+crack*7;P=ZC[1:2+int(n)] if n<8 else ZC[1:];k=int(n);fr=n-k;P=[(p[0],p[1]+30) for p in ZC[:k]];k<9 and P.append((lerp(ZC[k-1][0],ZC[k][0],fr),lerp(ZC[k-1][1],ZC[k][1],fr)+30))
            ln(c,P,7.5);ln(c,P,2.6,SPD)
            for i,(u,v) in enumerate(((2,34),(4,-30),(6,30))):
                if k>u+1: ln(c,[(ZC[u][0],ZC[u][1]+30),(ZC[u][0]+v,ZC[u][1]+30+16*(1 if i%2 else -1))],4.4)
    else:
        for sg in(-1,1):
            c.save();c.translate(sg*gap/2.,0);c.rotate(sg*tip,sg*150,10);far=[(sg*400,60),(sg*400,-330)];H_=poly([(p[0],p[1]) for p in ZC]+([(6,60)] if True else [])+far+[(6,-330)])
            # what it's made of shows at the break
            ZE=ZC if eaten<.05 else [p for p in ZC if p[1]>-190+120*eaten];off=-sg*17;S_=poly([(p[0],p[1]) for p in ZE]+[(p[0]+off,p[1]+3) for p in ZE[::-1]]);body=skia.Op(skia.Op(rrect(-152,-94,304,116,6),rrect(-100,-172,200,90,4),skia.PathOp.kUnion_PathOp),skia.Path(),skia.PathOp.kUnion_PathOp)
            q=skia.Op(S_,body,skia.PathOp.kIntersect_PathOp);F(c,q,SPD if sg<0 else SP);inside(c,q,lambda:[ln(c,[(-60,y_),(60,y_)],9,JAM) for y_ in(-128,-58,-24)]);eg(c,q,3.6)
            c.save();c.clipPath(H_,True)
            if eaten:
                E=skia.Path()
                for i,(u,v,r) in enumerate(((4,-226,62),(100,-168,44),(52,-172,44),(146,-92,42),(24,-140,50),(92,-112,44),(150,-40,36),(60,-86,40),(112,-66,40),(20,-84,40))):
                    if eaten*10>i: E=skia.Op(E,ell(sg*u,v,r*min(1,eaten*10-i),r*min(1,eaten*10-i)),skia.PathOp.kUnion_PathOp)
                rest_=skia.Op(H_,E,skia.PathOp.kDifference_PathOp);c.save();c.clipPath(rest_,True);cake_(c,G);c.clipPath(body,True);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(SP),Style=skia.Paint.kStroke_Style,StrokeWidth=30));c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(SPD),Style=skia.Paint.kStroke_Style,StrokeWidth=11));c.restore();inside(c,body,lambda:c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INKR),Style=skia.Paint.kStroke_Style,StrokeWidth=5)))
                Z_=[p for p in ZC[1:] if not E.contains(p[0],p[1])];len(Z_)>1 and ln(c,Z_,5);c.restore();c.restore();continue
            else: cake_(c,G)
            ln(c,[(p[0],p[1]) for p in ZC[1:]],5);c.restore();c.restore()
    c.restore()
def slice_(c,x,y,b=0.,s=1.,lw=3.6,fl=1):
    """a piece on a plate; b 0..1 how much of it is gone"""
    c.save();c.translate(x,y);c.scale(s*fl,s);G=G_(c,lw,INKR);p=blob([(-46,-6,0),(44,2,0),(46,-52,0),(-46,-50,0)]);E=skia.Path()
    for i,(u,v,r) in enumerate(((-46,-44,22),(-40,-14,22),(-22,-40,22),(-14,-10,22),(4,-44,22),(10,-14,22),(30,-40,24),(36,-8,24))):
        if b*8>i: k=min(1,b*8-i);E.addPath(ell(u,v,r*k,r*k))
    q=skia.Op(p,E,skia.PathOp.kDifference_PathOp) if b>0 else p
    if b<.99: G.group([(q,SP)],[(tube([(-60,-26),(60,-22)],[5,5]),JAM),(poly([(-60,-60),(60,-60),(60,-38),(-60,-40)]),IC),(poly([(30,-60),(60,-60),(60,20),(30,20)]),SPD,.45)])
    if b<.62: cherry(c,28,-58,11.,3.)
    c.restore()
def boot(c,x,y,a,s=1.,lw=4.2):
    """a rubber boot; (x,y): its heel, a: 0 = standing"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,lw,INKR);sh='#3A3550';sd='#29253C';G.group([(tube([(-3,-74),(-3,-20)],[17,17],False),sh),(blob([(-17,-20,0),(-19,-6),(-16,0,0),(30,0,0),(33,-9),(24,-19),(14,-22,0)]),sh)],[(tube([(6,-76),(6,-18),(30,-6)],[8,8,5]),sd),(tube([(-24,-68),(20,-68)],[4,4]),RCL)]);c.restore()
def fork(c,x,y,a,s=1.,bit=0.,lw=3.):
    """(x,y): where the hand is, a: where it points"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,lw,INKR);G.group([(tube([(-26,0),(40,0)],[4.4,3.4]),'#C9D3DE'),(blob([(38,-4,0),(48,-11),(54,-11,0),(54,11,0),(48,11),(38,4,0)]),'#C9D3DE')]+[(tube([(52,v),(76,v)],[2.6,2.2]),'#C9D3DE') for v in(-8.5,0,8.5)],lw=3.)
    if bit: G.group([(blob([(56,-16,0),(88,-15,0),(90,14,0),(58,16,0)]),SP)],[(poly([(50,-20),(66,-20),(66,20),(50,20)]),IC),(tube([(78,-20),(78,20)],[3,3]),JAM)],lw=3.)
    c.restore()
def bread(c,x,y,a=0.,fur=0.,bite=0.,s=1.,t=0,lw=4.):
    """bread and jam, and what became of it"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=G_(c,lw,INKR);b=blob([(-44,34,0),(-46,-14),(-54,-30),(-30,-46),(0,-42),(30,-46),(54,-30),(46,-14),(44,34,0)]);j=blob([(-34,22),(-38,-14),(-24,-34),(4,-30),(30,-34),(38,-12),(34,20),(10,28),(-12,20)])
    if bite: E=skia.Path();[E.addPath(ell(-50+u*6,-26+u*19,17,17)) for u in range(3)];b=skia.Op(b,E,skia.PathOp.kDifference_PathOp);j=skia.Op(j,E,skia.PathOp.kDifference_PathOp)
    G.group([(b,'#EFC98A')],[(blob([(20,-60,0),(34,0),(30,50,0),(90,50,0),(90,-60,0)]),'#D49E5C')]);G.group([(j,JAM)],[(ell(6,24,40,12),'#96203A')],lw=3.);F(c,ell(-16,-18,7,4,-.5),'#F2909A')
    if fur>.02:
        P=[];n=26
        for i in range(2*n): a_=i*pi/n;r=(40 if i%2 else 58+7*sin(i*1.7+t*.25))*(.35+.65*fur);P.append((r*1.0*cos(a_)+2*sin(t*.2+i),r*.84*sin(a_)-4))
        G.group([(poly(P),'#8FB56A')],[(poly([(p[0]*.72+9,p[1]*.72+12) for p in P]),'#6B9152')],lw=3.4);[ln(c,[(u,v),(u+4*sin(t*.2+u),v-11)],3,'#4C7040') for u,v in((-20,-6),(-4,10),(12,-12),(22,8),(-8,-20),(2,-2))]
    c.restore()
# ------------------------------------------------------------------ the feather
FG_,FGD,FGL='#2F9A72','#1F6E5C','#63C08A';GO,GOD='#E0AE3F','#A97A24';TQ,TQD='#2AA7B0','#1B7C92';EY,EYD='#F2FBEE','#BFE0D6';CB='#2446B8';QU,QUD='#F1E2B8','#CDB57E'
JX,JY=2030.,992.
FE0=dict(jar=(JX,JY),head=(JX,560.),ang=0.,lid=0.,low=0.,px=0.,py=0.,pr=1.,eye=1.,brow=0.,wide=1.,hl=None,hr=None,kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,bald=0.,happy=0.,cuff=1.,tear=0.,via=None,arm=(112.,108.),sleep=0.,s=1.,wob=0.,er=.72)
def fan(w,t=0,bald=0.):
    """the barbs round the eye, each bends down a little at its end. w: how puffed up. bald: how many have gone"""
    P=[];n=27
    for i in range(n):
        if bald and ((i*7)%n)/float(n)<bald: continue
        a=pi/2+(i+.5)*2*pi/n;ca,sa=cos(a),sin(a);top=max(0,-sa);L=1.+.20*top+.04*sin(i*2.3);X=92*w*ca*L;Y=116*w*sa*L
        if Y>0: X*=1-.34*sa*sa;Y*=1.02
        b=.020*sin(t*.17+i*.9);dr=(.10+.14*abs(ca))*(1 if ca>0 else -1);P.append(((ca*30,sa*40-4),(X*.72,Y*.72-6),(X*cos(dr+b)-Y*sin(dr+b)*.35,Y+abs(X)*.12-6+6*w),i))
    return P
def feather(c,q,lw=4.6,lint=None,t=0,part='all'):
    """part: all, or stalk / head. Its hands belong to the stalk"""
    q={**FE0,**q};G=G_(c,lw,INKR);jx,jy=q['jar'];hx,hy=q['head'];an=q['ang'];s=q['s'];b=q['bald'];mo=q.get('root') or (jx,jy-128)
    H_=lambda x,y:add((hx,hy),rot((x*s,y*s),an));e=H_(0,112);d=math.hypot(e[0]-mo[0],e[1]-mo[1]);v=q['via'] or None;c1=(mo[0],mo[1]-min(330,d*.45+30));c2=H_(0,112+min(300,d*.42))
    if v: c1=v
    bz=lambda u:((1-u)**3*mo[0]+3*(1-u)**2*u*c1[0]+3*(1-u)*u*u*c2[0]+u**3*e[0],(1-u)**3*mo[1]+3*(1-u)**2*u*c1[1]+3*(1-u)*u*u*c2[1]+u**3*e[1])
    tn=lambda u:atan2(bz(min(1,u+.02))[1]-bz(max(0,u-.02))[1],bz(min(1,u+.02))[0]-bz(max(0,u-.02))[0])
    if part in('all','stalk'):
        # loose barbs along the stalk, they lag behind
        nb=int(max(5,d/46.));T=[]
        for i in range(nb):
            u=.10+.84*i/float(nb)
            for sg in(-1,1):
                if b*nb*2>2*i+(sg>0): continue
                p=bz(u);a=tn(u)+sg*(1.05+.10*sin(t*.16+i*.8));L_=(40+26*u)*(1+.10*sin(t*.2+i+sg));m=polar(p,a,L_*.6);z=polar(m,a+sg*-.42,L_*.55);T.append((tube([p,m,z],[4.4,6.6,1.6]),FG_ if (i+(sg>0))%2 else FGL))
        T and G.group(T,lw=3.4)
        st=[bz(u) for u in(0,.16,.33,.5,.67,.84,1.)]+[H_(0,60)];G.group([(tube([(mo[0],mo[1]+96)]+st,[7,7.5,7.5,7.5,7.5,7,7,6,5]),QU)],[(tube([(p[0]+4,p[1]+3) for p in st],[3]*8),QUD)],lw=lw*.85)
    if part in('all','head'):
        w=q['wide'];wb=q['wob'];c.save();c.translate(hx+wb*5*sin(t*2.4),hy);c.rotate(math.degrees(an));c.scale(s,s)
        if b<1:
            P=fan(w,t,b)
            G.group([(tube([p,m,z],[13,13.5,5]),FG_) for p,m,z,i in P]+[(ell(0,-4,70,82),FG_)],[(tube([add(p,(9,10)),add(m,(9,10)),add(z,(9,11))],[9,8,3]),FGD) for p,m,z,i in P if z[0]>-30]+[(tube([(p[0]*1.5,p[1]*1.5),m,(lerp(m[0],z[0],.75),lerp(m[1],z[1],.75))],[2.4,2.6,1.6]),FGL) for p,m,z,i in P])
            G.group([(ell(0,-4,72,83),GO)],[(ell(13,13,68,79),GOD,.75)],lw=lw*.7)
        else: G.group([(ell(0,-4,60,68),QU)],[(ell(16,12,56,64),QUD)],lw=lw*.8);[G.group([(tube([(x_,-66),(x_*1.5,-92),(x_*2.1+6,-106)],[3.4,4,2]),FG_)],lw=2.8) for x_ in(-9,3,14)]
        c.rotate(-math.degrees(an)*q['er']);ex,ey=0,-4;ew,eh=(54,60)if b<1 else(44,48);k=q['eye'];ew*=k;eh*=k;R=ell(ex,ey,ew*1.13,eh*1.13);E=ell(ex,ey,ew,eh);F(c,R,TQ);L=q['lid'];g=q['brow']
        F(c,E,EY)
        def in_():
            F(c,ell(ex+ew*.45,ey+eh*.55,ew*.95,eh*.8),EYD,.8);r=25*q['pr'];u,v_=ex+q['px']*(ew-r*.8),ey+q['py']*(eh-r*.8);F(c,ell(u,v_,r*1.12,r*1.2),CB);c.drawPath(ell(u,v_,r*1.12,r*1.2),skia.Paint(AntiAlias=True,Color=col(INKR),Style=skia.Paint.kStroke_Style,StrokeWidth=3.4));F(c,ell(u,v_,r*.62,r*.70),INKR);F(c,ell(u+r*.36,v_-r*.44,r*.26,r*.28),'#FFFFFF');F(c,ell(u-r*.34,v_+r*.42,r*.13,r*.13),'#FFFFFF')
        if q['sleep']>.5:
            F(c,R,TQ);F(c,ell(ex+10,ey+14,ew*.95,eh*.9),TQD,.6);F(c,ell(ex,ey+10,33,37),CB);F(c,ell(ex,ey-26,12,10),TQ);F(c,ell(ex-10,ey+2,9,7),'#6F8FE6');eg(c,R,lw);c.restore()
            return
        c.save();c.clipPath(E,True);in_();c.restore()
        LC=FG_ if b<1 else QUD;LD=FGD if b<1 else '#B49A62'
        def lids():
            yy=ey-eh*1.13+L*2.26*eh
            if L>.03: F(c,blob([(ex-90,ey-120,0),(ex+90,ey-120,0),(ex+90,yy-g*22,0),(ex,yy+(9 if L<.9 else 4)),(ex-90,yy+g*22,0)]),LC);ln(c,[(ex-90,yy+g*22),(ex,yy+(9 if L<.9 else 4)),(ex+90,yy-g*22)],4.6,INKR)
            if q['low']>.02: y2=ey+eh*1.13-q['low']*2.26*eh;F(c,blob([(ex-90,ey+130,0),(ex+90,ey+130,0),(ex+90,y2+10,0),(ex,y2-8),(ex-90,y2+10,0)]),LC);ln(c,[(ex-90,y2+10),(ex,y2-8),(ex+90,y2+10)],4.2,INKR)
        if q['happy']>.5: F(c,R,LC);ln(c,[(ex-34,ey+14),(ex-20,ey-6),(ex,ey-14),(ex+20,ey-6),(ex+34,ey+14)],8,INKR)
        elif L>=.97: F(c,R,LC);inside(c,R,lambda:F(c,ell(ex+16,ey+22,56,60),LD,.5));ln(c,[(ex-40,ey+8),(ex,ey+22),(ex+40,ey+8)],6.4,INKR);[ln(c,[(x_,ey+16+(6 if x_==0 else 0)),(x_*1.35,ey+36+(5 if x_==0 else 0))],4.4,INKR) for x_ in(-26,0,26)]
        else: c.save();c.clipPath(R,True);lids();c.restore()
        c.drawPath(R,skia.Paint(AntiAlias=True,Color=col(INKR),Style=skia.Paint.kStroke_Style,StrokeWidth=lw))
        # the lid, rolled up like a sleeve
        cu=q['cuff']*(1-min(1,L*1.0))
        if cu>.05 and q['happy']<=.5: yt=ey-eh*1.13*(1-.42*(1-cu*.2)) if False else ey-eh*(.86-.30*L);G.group([(tube([(ex-ew*.80,yt+13+g*10),(ex-ew*.4,yt-7+g*4),(ex,yt-13),(ex+ew*.4,yt-7-g*4),(ex+ew*.80,yt+13-g*10)],[8*cu+3,10*cu+3,11*cu+3,10*cu+3,8*cu+3]),FGL if b<1 else QU)],[(tube([(ex-ew*.8,yt+20),(ex,yt-4),(ex+ew*.8,yt+20)],[4,4,4]),FG_ if b<1 else QUD)],lw=3.8)
        if q['tear']: G.group([(blob([(38,40-14,0),(50,44),(38,58),(26,44)]),'#BFE6F2')],lw=3.2)
        c.restore()
    if part in('all','stalk','arms') and (q['hl'] or q['hr']):
        us=.80 if d>300 else .72
        for sg,h,kd,a_,bd in((-1,q['hl'],q['kl'],q['al'],q['bl']),(1,q['hr'],q['kr'],q['ar'],q['br'])):
            if h is None: continue
            S=H_(sg*4,150);h=H_(*h);e_,w_,gx=ik(S,h,q['arm'][0]*s,q['arm'][1]*s,bd);lint and lint.bone(t,'feather arm',gx,1.3);aa=a_ if a_ is not None else atan2(w_[1]-e_[1],w_[0]-e_[0]);u_=lambda k:lerpp(e_,w_,k)
            G.group([(pp,'#FBF3DC') for pp in handp(w_,aa,kd,1.05*s,-1 if sg>0 else 1)]+[(tube([S,e_,w_],[6*s,6*s,6*s]),QU)],lw=lw*.8,root=[(S[0],S[1],13)])
            # a cuff of down
            m=u_(.80);da=atan2(w_[1]-e_[1],w_[0]-e_[0]);G.group([(ell(*add(m,rot((dx_*s,dy_*s),da)),11*s,11*s),FG_ if i%2 else FGL) for i,(dx_,dy_) in enumerate(((-4,-9),(5,-10),(7,0),(5,10),(-4,9),(-6,0)))],lw=3.4)
def jar(c,x=JX,y=JY,lw=4.):
    """stands on the table; the stalk goes in at the top"""
    G=G_(c,lw,INKR);shd(c,x+12,y+2,58,12);b=blob([(x-46,y-8),(x-52,y-60),(x-34,y-108),(x-26,y-130,0),(x+26,y-130,0),(x+34,y-108),(x+52,y-60),(x+46,y-8),(x,y+4)]);F(c,b,'#CFE9EE',.42);inside(c,b,lambda:(F(c,blob([(x-70,y-62,0),(x,y-56),(x+70,y-62,0),(x+70,y+20,0),(x-70,y+20,0)]),'#6FB6D0',.55),F(c,rrect(x+24,y-140,40,160,0),'#92C2D2',.5),F(c,blob([(x-34,y-92),(x-42,y-50),(x-34,y-20),(x-28,y-22),(x-33,y-50),(x-26,y-90)]),'#FFFFFF',.8)));eg(c,b,lw);p=rrect(x-33,y-136,66,12,6);F(c,p,'#CFE9EE',.7);eg(c,p,3.6)
RCOL=('#2446B8','#FFFDF6','#6FC3E6','#2446B8','#FFFDF6','#6FC3E6')
def rings(c,p,q,u,n=5,r0=10.,r1=58.,lw=11.,sp=.13):
    """the look itself: rings on their way from p to q"""
    a=atan2(q[1]-p[1],q[0]-p[0])
    for i in range(n):
        v=u*(1+sp*n)-i*sp
        if 0<v<1: r=lerp(r0,r1,v**.8);x,y=lerp(p[0],q[0],v),lerp(p[1],q[1],v);pp=move(ell(0,0,r*.42,r),x,y,a);c.drawPath(pp,skia.Paint(AntiAlias=True,Color=col(INKR),Style=skia.Paint.kStroke_Style,StrokeWidth=lw+5));c.drawPath(pp,skia.Paint(AntiAlias=True,Color=col(RCOL[i%6]),Style=skia.Paint.kStroke_Style,StrokeWidth=lw))
def lamp(c,sw=0.,on=1.):
    c.save();c.translate(LX,60);c.rotate(math.degrees(sw));c.translate(-LX,-60);ln(c,[(LX,60),(LX,LY-54)],6);p=blob([(LX-104,LY+18,0),(LX-88,LY-26),(LX-34,LY-54,0),(LX+34,LY-54,0),(LX+88,LY-26),(LX+104,LY+18,0)]);F(c,ell(LX,LY+18,42,24),'#FFF4C8' if on>.5 else '#C9B98A');eg(c,ell(LX,LY+18,42,24),3.6);F(c,p,BRS);inside(c,p,lambda:(F(c,poly([(LX+30,LY-80),(LX+140,LY-80),(LX+140,LY+40),(LX+54,LY+40)]),BRSD),[F(c,ell(LX-70+i*28+(j%2)*14,LY-34+j*18,4,4),'#FFF4C8') for i in range(6) for j in range(3)]));eg(c,p,4.6);bx(c,LX-16,LY-66,32,15,BRSD,3,3.6);c.restore()
if __name__=='__main__':
    S=skia.Surface(2400,1240);c=S.getCanvas();c.scale(.82,.82);c.translate(0,0);room(c);door_(c,0.);charm(c,2620,376);lamp(c)
    tlegs(c,True);stools(c);table(c);tlegs(c,False);cake(c,1400,985);jar(c);feather(c,dict(head=(1960,560),hl=(-90,190),hr=(110,200),px=-.6,py=.4));slice_(c,1120,990);bread(c,1700,900,.1,1.);bead(c,1600,990);cake(c,560,1340,gap=60,tip=9);slice_(c,860,1400,.4);feather(c,dict(jar=(2500,1500),head=(2480,1240),bald=1.,lid=.3))
    S.makeImageSnapshot().save('/tmp/room13.jpg',skia.kJPEG)
