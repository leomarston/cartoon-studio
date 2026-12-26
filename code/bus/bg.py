"""bg.py: the bus from inside and from outside, the city it drives through, the stop. Flat colour, hard light, one thick line. python3 bg.py -> /home/claude/test/bus_*.png"""
from cast import *
OUT='/home/claude/test/';IK='#17142A';IT='#1C3B4C'
def surf(w,h,f,bg=None): S=skia.Surface(w,h);c=S.getCanvas();c.clear(col(bg) if bg else 0);f(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
R4=lambda x,y,w,h:poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
WL=3600;FLO=930                                                # the floor people stand on
FEN=[(x,232,440,318) for x in range(130,3000,510)]              # the windows
SITZ=[620,1130,1640,2150]                                      # seats: x of the place one sits on, y 742
def innen(c):
    G=Pic(c,4.2,ink=IT)
    G.fill(R4(0,0,WL,1080),'#2F6F78')
    G.fill(R4(0,0,WL,150),'#E8D9A8');G.fill(R4(0,112,WL,38),'#C9A96E');G.fill(R4(0,150,WL,60),'#24555F')             # ceiling, shade under it
    G.fill(R4(0,592,WL,26),'#F2C14E');G.fill(R4(0,618,WL,16),'#A9702F');G.fill(R4(0,634,WL,260),'#3B8A8C');G.fill(R4(0,634,WL,34),'#2A6670')
    for x in range(-60,WL,170): G.fill(poly([(x,668),(x+74,668),(x+30,894),(x-44,894)]),'#47999A',.55)
    # the floor: wooden slats, light from the lamps in hard pools
    G.fill(R4(0,860,WL,220),'#7A4A3E');G.fill(R4(0,860,WL,20),'#4B2C35')
    for i,y in enumerate((880,908,944,990,1046)): G.fill(R4(0,y,WL,(908,944,990,1046,1090)[i]-y-(3+i)),('#96604A','#8B5745')[i%2])
    for x in range(300,WL,510): G.fill(poly([(x-150,880),(x+190,880),(x+290,1080),(x-290,1080)]),'#C98F5C',.45)
    G.line([(0,860),(WL,860)],6.,IT,(1,1),sm=False);G.line([(0,592),(WL,592)],5.,IT,(1,1),sm=False);G.line([(0,634),(WL,634)],4.,IT,(1,1),sm=False);G.line([(0,150),(WL,150)],5.,IT,(1,1),sm=False)
    # lamps
    for x in range(300,WL,510): G.group([(rrect(x-105,104,210,34,14),'#FFF3C2')],[(rrect(x-105,124,210,20,4),'#F0C878')]);G.fill(poly([(x-96,146),(x+96,146),(x+150,210),(x-150,210)]),'#3F838A')
    # window frames; the glass is a hole
    for x,y,w,h in FEN:
        G.group([(rrect(x-20,y-20,w+40,h+40,34),'#E8D9A8')],[(rrect(x-20,y+h-4,w+40,40,2),'#B98B55'),(rrect(x-30,y-30,26,h+60,2),'#C9A96E')]);p=rrect(x,y,w,h,22);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(IT),Style=skia.Paint.kStroke_Style,StrokeWidth=7));c.drawPath(p,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear))
        G.line([(x,y+92),(x+w,y+92)],7.,IT,(1,1),sm=False);G.line([(x,y+88),(x+w,y+88)],3.,'#E8D9A8',(1,1),sm=False)
    # little pictures between the windows, crooked
    # the rack for bags
    G.line([(80,214),(2960,214)],12.,IT,(1,1),sm=False);G.line([(80,212),(2960,212)],6.,'#F2C14E',(1,1),sm=False)
    for x in range(120,2960,170): G.line([(x,212),(x-6,170),(x,150)],5.,IT,(1,1))
    # the driver's place
    G.group([(R4(3020,150,44,712),'#E8D9A8')],[(R4(3020,150,14,712),'#B98B55')]);p=rrect(3130,250,420,300,26);G.group([(rrect(3108,228,520,344,34),'#E8D9A8')],[(rrect(3108,540,520,40,2),'#B98B55')]);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(IT),Style=skia.Paint.kStroke_Style,StrokeWidth=7));c.drawPath(p,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear))
def sitz(c,x,far=False):
    """a seat, facing right. somebody sits on it at (x,742)"""
    G=Pic(c,4.8,ink='#2A1C36');a,b,l=('#C8463F','#8C2A3E','#E8705A') if not far else ('#8C2A3E','#6A1F38','#8C2A3E')
    G.group([(tube([(x-70,800),(x-70,900)],[10,10],False),'#8894B0'),(tube([(x+80,800),(x+80,900)],[10,10],False),'#8894B0'),(rrect(x-96,890,54,16,6),'#5E6A8E'),(rrect(x+54,890,54,16,6),'#5E6A8E')],[(R4(x-60,790,6,120),'#5E6A8E'),(R4(x+90,790,6,120),'#5E6A8E')])
    bk=blob([(x-92,800,0),(x-134,640),(x-140,560),(x-120,528),(x-84,540),(x-76,640),(x-58,752,0)]);se=blob([(x-100,752),(x-60,738),(x+90,738),(x+126,756),(x+124,796),(x+90,808),(x-90,808),(x-108,790)])
    G.group([(bk,a),(se,a)],[(blob([(x-150,520,0),(x-124,560),(x-112,660),(x-80,800,0),(x-160,820,0)]),b),(rrect(x-120,784,260,40,2),b),(tube([(x-50,750),(x+96,750)],[4,4]),l)]);G.group([(tube([(x-134,532),(x-118,516),(x-88,524)],[9,9,9]),'#F2C14E')])
def stange(c,x,w=15.):
    G=Pic(c,4.8,ink='#2A1C36');G.group([(R4(x-w/2,120,w,790),'#F2C14E')],[(R4(x-w/2,100,w*.36,830),'#B9803A')]);G.group([(ell(x,906,22,8),'#B9803A')])
def griff(c,x,a,l=96.):
    """a strap. it swings when the bus does"""
    G=Pic(c,3.8,ink='#2A1C36');p=polar((x,132),a+pi/2,l);G.group([(tube([(x,128),p],[6,6],False),'#8A5638')]);q=ell(*polar((x,132),a+pi/2,l+22),23,26,a);k=skia.Paint(AntiAlias=True,Color=col('#2A1C36'),Style=skia.Paint.kStroke_Style,StrokeWidth=15);c.drawPath(q,k);k.setColor(col('#E9E2D6'));k.setStrokeWidth(8.);c.drawPath(q,k)
# ------------------------------------------------------------------ the city, in strips that go round
SW=4800
def stadt(c,seed,far):
    G=Pic(c,3.4,ink='#241B52');R=random.Random(seed);x=0
    while x<SW-60:
        w=min(SW-x,R.randrange(180,420));h=R.randrange(150,330) if far else R.randrange(330,640);y=(560 if far else 760)-h;cl=R.choice(('#3A2F74','#43358A','#352A68') if far else ('#5A2F7E','#3E3490','#6E3585','#2F3F8E'));G.group([(R4(x,y,w,900),cl)],[(R4(x,y,w*.3,900),mixc(cl,'#1C1546',.45))],lw=0 if far else 3.4)
        if not far and R.random()<.5: G.group([(poly([(x-8,y),(x+w+8,y),(x+w+8,y-22),(x-8,y-22)]),mixc(cl,'#FFFFFF',.14))])
        for i in range(int((w-30)//(46 if far else 74))):
            for j in range(int(h//(52 if far else 92))):
                if R.random()<(.45 if far else .5): G.fill(R4(x+24+i*(46 if far else 74),y+22+j*(52 if far else 92),20 if far else 38,26 if far else 50),R.choice(('#DDA954','#DDA954','#C9805C','#6FB4CC','#DCC88E')),.75 if far else 1.)
        if not far and R.random()<.62:                         # neon. shapes, no letters
            nx,ny=x+w*.5,y+h*.40;k=R.randrange(5);cl=R.choice(('#E0588F','#56CFC6','#E0BE4A','#E07048'));q=skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=11,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join);G.group([(rrect(nx-78,ny-74,156,148,18),'#1D1746')])
            pa=[lambda:ell(nx,ny,46,46),lambda:poly([(nx,ny-52),(nx+14,ny-14),(nx+52,ny-12),(nx+22,ny+12),(nx+32,ny+50),(nx,ny+26),(nx-32,ny+50),(nx-22,ny+12),(nx-52,ny-12),(nx-14,ny-14)]),lambda:poly([(nx-48,ny-22),(nx+20,ny-22),(nx+20,ny-50),(nx+54,ny),(nx+20,ny+50),(nx+20,ny+22),(nx-48,ny+22)]),lambda:blob([(nx-44,ny-30,0),(nx+44,ny-30,0),(nx+36,ny+30),(nx,ny+44),(nx-36,ny+30)]),lambda:blob([(nx+20,ny-50,0),(nx-36,ny-30),(nx-40,ny+24),(nx+20,ny+50,0),(nx-8,ny+20),(nx-8,ny-22)])][k]();c.drawPath(pa,q)
        x+=w
def laternen(c):
    G=Pic(c,6.,ink=IK)
    for x in range(300,SW,1200): G.group([(R4(x-8,160,16,700),'#2B2350'),(tube([(x,170),(x+30,120),(x+100,116)],[8,8,8]),'#2B2350')]);G.group([(rrect(x+66,112,76,24,10),'#FFF3C2')])
# ------------------------------------------------------------------ the stop, and the bus from outside
WS=3000;GS=900
def strasse(c,tag=False):
    G=Pic(c,6.,ink=IK);R=random.Random(5);sky,h1,h2=('#2A2160','#3A2F74','#4A3A8E') if not tag else ('#F9B98A','#D98A9E','#B9719A');G.fill(R4(0,0,WS,1080),sky)
    if tag: G.fill(R4(0,300,WS,500),'#FBD59A',.8);G.fill(ell(2300,560,170,170),'#FFF3C2')
    else: G.fill(ell(620,190,86,86),'#F6EBC4');G.fill(ell(656,172,80,80),sky);[G.fill(ell(R.uniform(0,WS),R.uniform(20,330),r,r),'#F6EBC4') for r in [R.uniform(2,4.4) for _ in range(46)]]
    for L,cl,b in((0,h1,520),(1,h2,640)):
        x=-20
        while x<WS:
            w=R.randrange(170,360);h=R.randrange(120,300) if L==0 else R.randrange(160,420);y=b+140-h;G.fill(R4(x,y,w+2,900),cl if R.random()<.6 else mixc(cl,'#FFFFFF' if tag else '#1C1546',.12))
            if L: [G.fill(R4(x+26+i*56,y+30+j*70,26,36),('#F7C65B' if R.random()<.75 else '#7ED6E8') if not tag else mixc(cl,'#5E3A6A',.4)) for i in range(int((w-40)//56)) for j in range(int(h//70)) if R.random()<(.4 if not tag else .7)]
            x+=w
    pv,pd,rd,re=('#6C5A9A','#4A3C7C','#2B2552','#3A3268') if not tag else ('#E0AE94','#B07A8E','#6E5078','#86648A')
    G.fill(R4(0,770,WS,16),mixc(rd,'#FFFFFF',.25));G.fill(R4(0,784,WS,110),rd)
    for x in range(-40,WS,240): G.fill(poly([(x,812),(x+130,812),(x+122,824),(x-8,824)]),mixc(rd,'#FFFFFF',.30))
    G.fill(R4(0,884,WS,34),mixc(pv,'#FFFFFF',.28));G.fill(R4(0,906,WS,14),pd);G.fill(R4(0,918,WS,170),pv)
    for x in range(-600,WS+600,260): G.line([(x+300,918),(x,1080)],3.5,pd,(1,1),sm=False)
    G.line([(0,984),(WS,984)],3.5,pd,(1,1),sm=False);G.line([(0,884),(WS,884)],6.,IK,(1,1),sm=False);G.line([(0,918),(WS,918)],5.,IK,(1,1),sm=False);G.line([(0,784),(WS,784)],5.,IK,(1,1),sm=False)
GY=966                                                          # where one stands and waits
def stopp(c,tag=False):
    """what stands between us and the bus: lamp, bench, the post with the moon"""
    G=Pic(c,6.,ink=IK);m='#4A3C7C' if not tag else '#6E5078';md='#2B2350' if not tag else '#54395E'
    if not tag: G.fill(poly([(1010,226),(1120,226),(1330,966),(800,966)]),'#F7E08A',.13);G.fill(ell(1066,968,276,34),'#F7E08A',.38)
    G.group([(R4(880,230,22,730),m),(rrect(858,936,66,28,6),m),(tube([(891,240),(902,184),(970,174),(1060,184)],[11,11,11,11]),m)],[(R4(880,210,8,760),md)]);G.group([(blob([(1004,226,0),(1018,176),(1112,176),(1126,226,0)]),'#8C68DC' if not tag else '#A8708A')]);G.group([(rrect(1022,224,86,17,6),'#FFF3C2' if not tag else '#D9C7B0')])
    G.group([(R4(1476,420,18,546),'#8894B0'),(rrect(1456,946,58,20,6),'#8894B0')],[(R4(1476,410,7,560),'#5E6A8E')]);G.group([(ell(1485,380,66,66),'#F2C14E')],[(ell(1485,380,51,51),'#2A2160'),(ell(1485,380,32,32),'#F6EBC4'),(ell(1500,369,29,29),'#2A2160')]);G.group([(rrect(1450,470,70,96,8),'#F6F1E6')],[(R4(1462,486+k*18,(46,32,40,26)[k],7),'#B9B6CE') for k in range(4)])
    for x in(470,770): G.group([(R4(x,820,15,146),m)],[(R4(x,820,5,146),md)])
    G.group([(rrect(420,812,410,26,8),'#C8463F')]);G.group([(rrect(420,772-0,410,24,8),'#C8463F')]) if 0 else None;G.group([(rrect(410,872,430,30,9),'#D9564A')],[(R4(400,890,460,20),'#8C2A3E')])
BW,BH=2000,820
PAL=dict(a='#F0DFB4',b='#C8333F',bd='#8C2440',st='#F2C14E',sh='#7A2A48',li='#FFE9A0',lid='#E8A85A',di='#FFF8E0',tb='#5E1F3A',ti='#FFE9A0',tf='#C98F5C',sg='#FFD84A',la='#FFF3C2',lad='#F0C878')
NACHT={**PAL,'a':'#3A3158','b':'#241C40','bd':'#17122C','st':'#6E3585','sh':'#120E26','li':'#1B1636','lid':'#120E26','di':'#5A4E84','tb':'#0E0A1E','ti':'#0E0A1E','tf':'#17122C','sg':'#FF4A5A','la':'#FF5A5A','lad':'#B8283E'}
NEU={**PAL,'b':'#3E9AD0','bd':'#25689E','sh':'#2A4E7E','tb':'#1E4468'}
def bus(c,tuer=0.,an=True,rad=0.,drin_=(),P=PAL,tuer_da=True):
    """2000 x 820, stands on y=790, drives to the right. tuer: how far the door is open. The windows are lit"""
    G=Pic(c,7.,ink=IK);bd=blob([(60,700,0),(48,300),(60,150),(130,92),(600,78),(1500,78),(1790,96),(1874,190),(1916,420),(1930,560),(1930,700,0)])
    G.group([(bd,P['a'])],[(poly([(0,430),(2000,430),(2000,800),(0,800)]),P['b']),(poly([(0,640),(2000,640),(2000,800),(0,800)]),P['bd']),(poly([(0,424),(2000,424),(2000,444),(0,444)]),P['st']),(blob([(0,60,0),(110,60,0),(100,300),(116,800,0),(0,800,0)]),P['sh'],.55),(tube([(120,112),(1780,108)],[9,9],False),P['di'])])
    li=P['li'] if an else '#8FB8C8';W_=[(130+i*232,160,196,210) for i in range(6)]
    for x,y,w,h in W_: G.group([(rrect(x,y,w,h,20),li)],[(poly([(x-20,y+h-46),(x+w+20,y+h-46),(x+w+20,y+h+20),(x-20,y+h+20)]),P['lid'] if an else '#6E94AE'),(poly([(x+20,y-10),(x+70,y-10),(x+10,y+h),(x-40,y+h)]),'#FFFFFF',.35 if P is not NACHT else .10)])
    # the door: two wings that fold away
    dx,dy,dw,dh=1530,150,190,548
    if tuer_da:
        G.group([(R4(dx-10,dy-10,dw+20,dh+10),P['tb'])]);G.fill(R4(dx,dy,dw,dh),P['ti'] if an else '#5E7A96');G.fill(poly([(dx,dy+dh-60),(dx+dw,dy+dh-60),(dx+dw,dy+dh),(dx,dy+dh)]),P['tf']);G.line([(dx,dy+dh-60),(dx+dw,dy+dh-60)],5.,IK,(1,1),sm=False)
        c.save();c.clipRect(skia.Rect.MakeLTRB(dx,dy,dx+dw,dy+dh+30));[f(c) for f in drin_];c.restore();ww=dw/2*(1-.80*tuer)
        for x in(dx,dx+dw-ww): G.group([(R4(x,dy,ww,dh),P['b'])],[(R4(x,dy,ww*.3,dh),P['bd'])],lw=5.);ww>30 and G.group([(rrect(x+ww*.18,dy+24,ww*.64,300,10),li)],lw=4.5)
    else: G.group([(rrect(1530,160,196,210,20),li)],[(poly([(1510,324),(1746,324),(1746,390),(1510,390)]),P['lid'] if an else '#6E94AE')])
    G.group([(rrect(1766,176,96,214,18),li)],[(poly([(1740,350),(1900,350),(1900,420),(1740,420)]),'#E8A85A')])
    G.group([(rrect(1620,30,250,64,16),'#1D1746')]);[c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(P['sg']))) for p in(ell(1700,62,19,19),)];G.fill(ell(1709,56,16,16),'#1D1746');[G.fill(ell(x,62,5,5),P['sg']) for x in(1750,1780,1810)]
    G.group([(ell(1896,560,26,34),P['la'])],[(ell(1886,568,26,34),P['lad'])]);G.group([(rrect(1850,668,106,40,12),'#8894B0'),(rrect(36,668,110,40,12),'#8894B0')],[(R4(20,690,1950,30),'#5E6A8E')]);G.group([(ell(70,560,14,26),'#FF5F5F')])
    for x in(400,1360):
        G.group([(ell(x,700,112,108),'#1D1746')],lw=6.);c.save();c.clipRect(skia.Rect.MakeLTRB(x-200,560,x+200,900));G.group([(ell(x,706,86,86),'#2B2350')]);G.group([(ell(x,706,50,50),'#C9D3E4')],[(ell(x-12,718,50,50),'#8894B0')],lw=5.);[G.fill(ell(*polar((x,706),rad+k*2*pi/5,30),7,7),IK) for k in range(5)];c.restore()
# ------------------------------------------------------------------ in front, where he sits
def scheibe(c,t,v=1.,hell=0.,kurve=0.):
    """the street comes towards us"""
    G=Pic(c,7.,ink=IK);G.fill(R4(0,0,1920,1080),'#2A2160');hx=960+kurve*420;hy=470;R=random.Random(4)
    G.fill(ell(1420+kurve*200,190,60,60),'#F6EBC4');G.fill(ell(1446+kurve*200,176,56,56),'#2A2160');G.fill(R4(0,hy,1920,700),'#4A3C7C');G.fill(poly([(hx-34,hy),(hx+34,hy),(2050,1080),(-130,1080)]),'#2B2552')
    P=lambda d:1/max(.06,d)                                       # d: how far away, 1 = here
    L=[]
    for i in range(26): d=((i-t*.115*v)%26)*.42+.30;L.append((d,i))
    for d,i in sorted(L,reverse=True):
        z=.42/d;cv=kurve*420*(1-z) if z<1 else 0
        for sg in(-1,1):
            x=hx+sg*(150+90*((i*7+sg)%3))*z*4.2-kurve*420*min(1.,z)*1.;w=(150+40*((i*5)%3))*z*4.2;h=(190+90*((i*11+sg)%4))*z*3.2;y=hy+z*150;cl=('#5A2F7E','#3E3490','#6E3585','#2F3F8E')[(i*3+(sg>0))%4];cl=mixc('#352A68',cl,min(1.,z*1.5));x0=x if sg>0 else x-w
            G.group([(R4(x0,y-h,w,h+40*z),cl)],lw=min(7.,8*z+1.5));[G.fill(R4(x0+w*(.14+.28*a),y-h+w*(.14+.30*b_),w*.16,w*.2),('#F7C65B','#7ED6E8','#FBE6A8')[(i+a+b_)%3]) for a in range(3) for b_ in range(max(1,int(h/w/.32))) if (i*13+a*5+b_*7+(sg>0))%5<3 and w>26]
    for i in range(9): d=((i-t*.115*v)%9)*.9+.34;z=.42/d;y=hy+z*560;w=13*z*2.4;h=70*z*z*1.5+3;x=hx+(960-hx)*min(1.,z*1.0);G.fill(poly([(x-w*.6,y),(x+w*.6,y),(x+w,y+h),(x-w,y+h)]),'#F6EBC4',.85)
def lehne(c):
    G=Pic(c,8.);G.group([(blob([(560,1120,0),(570,1000),(640,962),(960,950),(1280,962),(1350,1000),(1360,1120,0)]),'#C8463F')],[(blob([(500,1130,0),(500,940,0),(700,950),(680,1130,0)]),'#8C2A3E'),(tube([(660,984),(1260,984)],[7,7]),'#E8705A')])
def vorn(c,q=None):
    """he from behind: a wardrobe with a cap. q: lean, haende (angle of the wheel), brems"""
    q={**dict(a=0.,lean=0.,ducken=0.,hebel=0.),**(q or {})};G=Pic(c,8.);le,du=q['lean'],q['ducken']
    # the wheel lies in front of him, we see its upper half
    x0,y0=960+le*30,880+du*30;c.save();c.translate(960,760);c.scale(1,.42);k=skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=66);p=ell(0,0,470,470);c.drawPath(p,k);k.setColor(col('#3A2F5E'));k.setStrokeWidth(42);c.drawPath(p,k);c.restore()
    for sg in(-1,1):
        a=q['a']+(pi+.42 if sg<0 else -.42);h=(960+470*cos(a),760+470*.42*sin(a))
        if sg>0 and q['hebel']>0: h=(lerp(h[0],1560,q['hebel']),lerp(h[1],590+90*sm(.6,1.,q['hebel']),q['hebel']))
        s=(x0+sg*330,y0-60);e,w,_=ik(s,h,250,230,sg,1.3);G.group([(z,'#F0BC93') for z in handp(w,atan2(w[1]-e[1],w[0]-e[0]),'faust',2.7,sg)]+[(tube([s,e,w],[96,84,58]),'#2E7F86')],[(tube([add(s,(-sg*0-20,40)),add(e,(-16,46)),add(w,(-8,34))],[60,50,30]),'#1C5B6A'),(tube([polar(w,atan2(e[1]-w[1],e[0]-w[0]),34),polar(w,atan2(e[1]-w[1],e[0]-w[0]),46)],[70,70],False,(0,0)),'#F4C04A')])
    bk=blob([(x0-250,1200,0),(x0-400,1020),(x0-430,880),(x0-360,770),(x0-190,712),(x0,700),(x0+190,712),(x0+360,770),(x0+430,880),(x0+400,1020),(x0+250,1200,0)]);G.group([(bk,'#2E7F86')],[(blob([(x0-500,1250,0),(x0-500,650,0),(x0-250,730),(x0-300,900),(x0-180,1250,0)]),'#1C5B6A'),(blob([(x0+300,745),(x0+410,850),(x0+390,930),(x0+330,850)]),'#4FA8A8')]);G.line([(x0,y0-20),(x0+4,1080)],7.,'#1C5B6A',(.4,1))
    hy=y0-240+du*20;G.group([(tube([(x0,hy+40),(x0,y0-190)],[128,132]),'#F0BC93'),(ell(x0-150,hy-14,30,42),'#F0BC93'),(ell(x0+150,hy-14,30,42),'#F0BC93'),(blob([(x0-146,hy+60),(x0-150,hy-60),(x0-110,hy-150),(x0,hy-176),(x0+110,hy-150),(x0+150,hy-60),(x0+146,hy+60),(x0,hy+110)]),'#F0BC93')],[(blob([(x0-220,hy-220,0),(x0-70,hy-150),(x0-92,hy),(x0-60,y0,0),(x0-260,y0,0)]),'#C98A72'),(tube([(x0-90,y0-160),(x0,y0-146),(x0+92,y0-162)],[7,7,7]),'#C98A72'),(tube([(x0-96,y0-128),(x0,y0-112),(x0+98,y0-130)],[7,7,7]),'#C98A72')])
    G.group([(blob([(x0-140,hy-40,0),(x0-122,hy-128),(x0,hy-150),(x0+122,hy-128),(x0+140,hy-40,0),(x0+104,hy-22),(x0+60,hy+2),(x0,hy+8),(x0-60,hy+2),(x0-104,hy-22)]),'#4A3040')],[(blob([(x0-170,hy-10,0),(x0-150,hy-160,0),(x0-70,hy-160),(x0-84,hy+20,0)]),'#33202E')]);G.group([(blob([(x0-190,y0-118,0),(x0-120,y0-92),(x0,y0-82),(x0+120,y0-92),(x0+190,y0-118,0),(x0+216,y0-54),(x0+110,y0-26),(x0,y0-18),(x0-110,y0-26),(x0-216,y0-54)]),'#3A979A')],[(blob([(x0-240,y0-130,0),(x0-120,y0-92),(x0-126,y0-20,0),(x0-240,y0-20,0)]),'#1C5B6A')])
    G.group([(blob([(x0-104,hy-120,0),(x0-108,hy-168),(x0-120,hy-206),(x0,hy-232),(x0+120,hy-206),(x0+108,hy-168),(x0+104,hy-120,0),(x0,hy-108)]),'#2E7F86')],[(blob([(x0-140,hy-100,0),(x0-140,hy-250,0),(x0-50,hy-226),(x0-60,hy-110,0)]),'#1C5B6A'),(tube([(x0-120,hy-136),(x0,hy-122),(x0+120,hy-136)],[15,15,15]),'#1E1B33')])
    q.get('lehne',True) and lehne(c)
def cockpit(c):
    G=Pic(c,8.,ink=IK);G.group([(R4(-20,770,1960,330),'#24555F')],[(R4(-20,770,1960,26),'#3B8A8C')]);[G.group([(ell(x,850,34,34),'#F6F1E6')],[(ell(x-6,860,34,34),'#C9D3E4')],lw=6.) for x in(250,345,1600)];G.group([(R4(-20,-20,90,820),'#E8D9A8'),(R4(1850,-20,90,820),'#E8D9A8'),(R4(-20,-20,1960,66),'#E8D9A8')],[(R4(48,40,30,760),'#B98B55'),(R4(-20,30,1960,22),'#B98B55')])
    G.group([(R4(1540,610,22,190),'#8894B0'),(ell(1551,600,34,34),'#F2C14E')])
def spiegel(c,q=None):
    """his eyes, the only thing of him we ever see from the front"""
    q={**dict(lid=(.45,.45),px=0.,py=0.,ang=0.,pr=1.,low=.12,wink=0.),**(q or {})};G=Pic(c,8.);G.group([(R4(948,-20,24,90),'#3A2F5E')]);m=rrect(660,56,600,190,60);G.group([(m,'#8FC4D0')],lw=20,ink='#3A2F5E');G.group([(m,'#8FC4D0')],[(R4(640,40,700,240),'#F0BC93'),(R4(640,40,120,240),'#C98A72'),(blob([(640,240),(900,214),(1010,214),(1290,240),(1290,320,0),(640,320,0)]),'#C98A72')])
    def f():
        for i,sg in enumerate((-1,1)):
            x,y=960+sg*96,150;E=ell(x,y,70,56);G.fill(E,'#FFFDF4');L=max(q['lid'][i],q['wink'] if sg>0 else 0)
            def in_():
                G.fill(ell(x+q['px']*40,y+q['py']*30,17*q['pr'],19*q['pr']),INK);g=q['ang']*sg;yy=y-56+L*112;G.fill(poly([(x-110,-20),(x+110,-20),(x+110,yy-g*40),(x-110,yy+g*40)]),'#DDA283');G.line([(x-78,yy+g*28),(x+78,yy-g*28)],9.,taper=(1,1));lo=q['low'];G.fill(blob([(x-90,y+56-lo*112,0),(x,y+56-lo*112-14),(x+90,y+56-lo*112,0),(x+90,y+120,0),(x-90,y+120,0)]),'#F0BC93');G.line([(x-68,y+58-lo*112),(x,y+44-lo*112),(x+68,y+58-lo*112)],6.,taper=(1,1))
            G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=7));g=q['ang']*sg;G.line([(x-84,84+g*30),(x,70),(x+84,84-g*30)],26.,'#3A2F3E',(.7,.7))
        G.line([(940,216),(960,222),(982,216)],7.)
    G.clip(m,f);G.fill(poly([(1090,40),(1150,40),(1080,260),(1020,260)]),'#FFFFFF',.22);c.save();c.clipPath(m,skia.ClipOp.kDifference,True);c.restore()
if __name__=='__main__':
    im=surf(WL,1080,innen);cv2.imwrite(OUT+'bus_innen.png',im)
    for k,a in(('fern',(3,True)),('nah',(8,False))): cv2.imwrite(OUT+f'bus_{k}.png',surf(SW,1080,lambda c:stadt(c,*a)))
    cv2.imwrite(OUT+'bus_lat.png',surf(SW,1080,laternen));cv2.imwrite(OUT+'bus_nacht.png',surf(WS,1080,strasse)[...,:3]);cv2.imwrite(OUT+'bus_stopp_n.png',surf(WS,1080,stopp));cv2.imwrite(OUT+'bus_stopp_t.png',surf(WS,1080,lambda c:stopp(c,True)));cv2.imwrite(OUT+'bus_sitze.png',surf(WL,1080,lambda c:([sitz(c,x) for x in SITZ],[stange(c,x) for x in(380,1400,2420)])));cv2.imwrite(OUT+'bus_tag.png',surf(WS,1080,lambda c:strasse(c,True))[...,:3])
    def sh(c):
        c.drawImage(skia.Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGRA2RGBA)),0,0)
        for x in SITZ: sitz(c,x)
        for x in(380,1400,2420): stange(c,x)
        for x in range(200,2900,140): griff(c,x,.1*sin(x))
        c.save();c.translate(1130,742);c.scale(1.28,1.28);oma(c,{});c.restore();c.save();c.translate(1660,742);nobody(c,dict(face=-1));c.restore();c.save();c.translate(2000,FLO);c.scale(1.12,1.12);schaffner(c,dict(face=-1,yaw=.8));c.restore()
    A=surf(WL,1080,sh,'#3A2F74')[...,:3];n=cv2.imread(OUT+'bus_nacht.png');b=surf(BW,BH,lambda c:bus(c,.0));o=n.copy();a=b[...,3:]/255.;o[94:914,900:2900]=(b[...,:3]*a+o[94:914,900:2900]*(1-a))
    V=surf(1920,1080,lambda c:(vorn(c),spiegel(c)),'#3A2F74')[...,:3];ci=cv2.imread(OUT+'bus_nah.png',-1);z=lambda x,w:cv2.resize(x[...,:3],(w,int(x.shape[0]*w/x.shape[1])),interpolation=3)
    r2=np.hstack([z(o,1100),np.vstack([z(V,704),]) ]) if 0 else None;x1,x2,x3=z(A,1900),z(o,1100),z(V,704);h=max(x2.shape[0],x3.shape[0]);pad=lambda x:np.vstack([x,np.zeros((h-x.shape[0],x.shape[1],3),np.uint8)]);rr=np.hstack([pad(x2),pad(x3)]);rr=np.hstack([rr,np.zeros((h,1900-rr.shape[1],3),np.uint8)]);cv2.imwrite('/tmp/busbg.jpg',np.vstack([x1,rr,z(ci,1900)]),[1,90])
