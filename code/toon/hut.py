"""hut.py: one room, one lamp. World 0..2500 x 0..1200, floor from y=770. python3 hut.py -> /home/claude/test/hut_bg.png (twice as big), /tmp/hut.jpg"""
from toon import *
IP='#3A1E3E';XW,YH,BS=2500,1200,2.;FLY=770.
DOOR=(150.,560.,230.)                                              # left, right, top of the opening
def room(c):
    G=Pic(c,4.,(0,0),IP);R=random.Random(6)
    G.fill(poly([(0,0),(XW,0),(XW,YH),(0,YH)]),'#E8B98A');G.fill(poly([(0,0),(XW,0),(XW,96),(0,96)]),'#C98B62')
    # beams, panels of the wall
    for x in range(60,2500,40): R.random()<.5 and G.line([(x,R.uniform(130,300)),(x+R.uniform(-4,4),R.uniform(420,740))],3.,'#DDA878',(.3,.3))
    G.group([(rrect(-40,84,2600,42,4),'#A3603A')],[(rrect(-40,110,2600,18,2),'#7C4327')],ink=IP)
    for x in(620,1392,2010): G.group([(rrect(x,60,44,720,4),'#A3603A')],[(rrect(x+28,60,18,720,2),'#7C4327')],ink=IP)
    G.group([(rrect(-40,FLY-34,2600,36,3),'#8E4F33')],[(rrect(-40,FLY-14,2600,18,2),'#6B3A2A')],ink=IP)
    # the opening of the door: night outside, bamboo
    a,b,t=DOOR;G.group([(poly([(a,t),(b,t),(b,FLY),(a,FLY)]),'#3B3380')],[(poly([(a,560),(b,540),(b,FLY),(a,FLY)]),'#2F2A6B'),(ell(b-90,t+90,44,44),'#FFF0BE')],ink=IP)
    for x,w in((a+60,20),(a+130,15),(b-140,18),(b-60,14)): G.group([(rrect(x,t+4,w,FLY-t-6,4),'#4E7F6A')],[(rrect(x+w*.6,t,w*.5,700,1),'#38604F')],lw=3.,ink='#241E4E');[G.line([(x,y),(x+w,y)],4.,'#241E4E',(1,1)) for y in range(int(t)+70,int(FLY),96)]
    G.group([(rrect(a-40,t-40,b-a+80,40,4),'#A3603A'),(rrect(a-40,t-4,40,FLY-t+6,3),'#A3603A'),(rrect(b,t-4,40,FLY-t+6,3),'#A3603A')],[(rrect(a-40,t-14,b-a+80,14,2),'#7C4327')],ink=IP)
    # a window: moon, two stems
    G.group([(rrect(1540,190,360,300,10),'#A3603A')],[(rrect(1540,462,360,30,2),'#7C4327')],ink=IP);w=rrect(1562,212,316,254,4);G.group([(w,'#3B3380')],[(poly([(1540,380),(1900,340),(1900,500),(1540,500)]),'#4B3E94'),(ell(1790,296,56,56),'#8468B8',.6),(ell(1790,296,46,46),'#FFF0BE'),(rrect(1610,200,16,300,3),'#4E7F6A'),(rrect(1652,200,12,300,3),'#38604F')],ink=IP)
    G.line([(1720,212),(1720,466)],10.,'#A3603A',(1,1));G.line([(1562,340),(1878,340)],10.,'#A3603A',(1,1))
    # a shelf with what one needs
    G.group([(rrect(760,330,480,22,4),'#A3603A')],[(rrect(760,342,480,12,2),'#7C4327')],ink=IP)
    G.group([(blob([(800,328,0),(790,290),(812,262),(850,262),(872,290),(862,328,0)]),'#4E96B4')],[(blob([(840,250),(900,250),(900,340),(836,340),(856,300)]),'#36708F')],ink=IP);G.group([(rrect(812,250,38,14,5),'#7FC4D8')],ink=IP)
    for i,(cl,cd) in enumerate((('#E9503A','#B5342F'),('#F2B441','#C98324'),('#5E9C76','#417357'))): G.group([(rrect(930+4*i,308-22*i,120-10*i,20,5),cl)],[(rrect(1010,308-22*i,60,22,3),cd)],ink=IP)
    G.group([(blob([(1130,328,0),(1118,300),(1140,286,0),(1190,286,0),(1212,300),(1200,328,0)]),'#FFF1DC')],[(poly([(1176,280),(1220,280),(1220,330),(1172,330)]),'#D9C2B8')],ink=IP)
    # the floor: mats with a dark edge
    G.fill(poly([(0,FLY),(XW,FLY),(XW,YH),(0,YH)]),'#C9BE7A')
    ys=[FLY,FLY+118,FLY+290,YH+40]
    for r,(y0,y1) in enumerate(zip(ys,ys[1:])):
        for i in range(-3,8):
            f=lambda x,y:(1250+(x-1250)*(1+(y-FLY)/900.),y);x0=i*430-(215 if r%2 else 0);q=[f(x0,y0),f(x0+430,y0),f(x0+430,y1),f(x0,y1)];G.fill(poly(q),('#D6CB86','#CDC27D')[(i+r)%2]);G.fill(poly([q[0],q[1],(q[1][0],y0+9+3*r),(q[0][0],y0+9+3*r)]),'#4F6E5C')
            for _ in range(5): u,v=R.uniform(.05,.8),R.uniform(.2,.9);a_=f(x0+430*u,lerp(y0,y1,v));G.line([a_,(a_[0]+R.uniform(40,120),a_[1])],2.6,'#B9AE68',(.3,.3))
            G.line([q[0],q[3]],3.6,IP,(1,1),sm=False)
        G.line([(0,y0),(XW,y0)],3.6,IP,(1,1),sm=False)
def door(c,o,lw=4.):
    """paper on wood. o: 0 shut .. 1 open (it slides to the right, behind nothing)"""
    G=Pic(c,lw,(0,0),IP);a,b,t=DOOR;x=a+(b-a)*o;w=b-a;G.group([(rrect(x,t,w,FLY-t,4),'#A3603A')],[(rrect(x+w-14,t,16,600,1),'#7C4327')]);
    for i in range(3):
        for j in range(4): G.fill(rrect(x+18+i*(w-30)/3.,t+18+j*(FLY-t-34)/4.,(w-30)/3.-8,(FLY-t-34)/4.-10,3),'#FFF3DA')
def cushion(c,x,y,lw=5.): G=Pic(c,lw);G.group([(blob([(x-250,y-6),(x-262,y-34),(x-200,y-52),(x,y-58),(x+200,y-52),(x+262,y-34),(x+250,y-6),(x,y+10)]),'#C6486A')],[(blob([(x-280,y-24),(x,y-10),(x+280,y-24),(x+280,y+30,0),(x-280,y+30,0)]),'#96305A')]);[Pic(c,3.).line([(x+k,y-50),(x+k*1.12,y-14)],3.4,'#96305A',(.3,.3)) for k in(-150,0,150)]
def lamp(c,x,y,on=1.,fl=0.,lw=5.):
    """a box of paper with a flame in it, on three feet"""
    G=Pic(c,lw);pa=mixc('#8C83A8','#FFE9A8',on);G.group([(rrect(x-46,y-14,14,16,3),'#7C4327'),(rrect(x+32,y-14,14,16,3),'#7C4327'),(rrect(x-52,y-26,104,16,4),'#A3603A')]);G.group([(rrect(x-44,y-150,88,126,5),pa)],[(rrect(x+14,y-150,34,130,2),mixc('#6E658E','#FFC65C',on))]);
    if on>.05: z=[(x-4,y-40),(x-20,y-62),(x-8+fl*16,y-88),(x-4+fl*34,y-118+abs(fl)*14,0),(x+8+fl*14,y-84),(x+14,y-62)];G.fill(blob(z),'#F2934A',on);G.fill(blob([(x-4+(p[0]-x+4)*.55,y-42+(p[1]-y+42)*.6)+tuple(p[2:]) for p in z]),'#FFF6D0',on)
    [G.line([(x+k,y-150),(x+k,y-26)],4.6,'#7C4327',(1,1)) for k in(-44,0,44)];G.line([(x-44,y-90),(x+44,y-90)],4.,'#7C4327',(1,1));G.group([(rrect(x-54,y-164,108,18,5),'#A3603A')],[(rrect(x-54,y-154,108,9,2),'#7C4327')])
def stand(c,x,y,coat=True,lw=5.,sw=0.,sleeves=True):
    """a coat, a hat. By day"""
    G=Pic(c,lw);G.group([(rrect(x-9,y-520,18,520,5),'#A3603A'),(rrect(x-80,y-14,160,18,6),'#A3603A'),(rrect(x-120,y-452,240,16,6),'#A3603A')],[(rrect(x+2,y-520,9,520,2),'#7C4327')])
    if coat:
        S_=lambda p:(p[0]+sw*(p[1]+452)*.25,)+tuple(p[1:]);P=[(-40,-470),(-150,-452),(-196,-420),(-236,-250,0),(-168,-232,0),(-140,-330),(-150,-60,0),(-60,-44),(0,-52,0),(60,-44),(150,-60,0),(140,-330),(168,-232,0),(236,-250,0),(196,-420),(150,-452),(40,-470)]
        if not sleeves: P=[(-40,-470),(-130,-454),(-150,-420),(-142,-330),(-150,-60,0),(-60,-44),(0,-52,0),(60,-44),(150,-60,0),(142,-330),(150,-420),(130,-454),(40,-470)]
        G.group([(blob([(x+a[0],y+a[1])+tuple(a[2:]) for a in map(S_,P)]),'#5E6AA8')],[(blob([(x+a,y+b)+tuple(z) for a,b,*z in((30,-480,0),(20,-300),(40,-40,0),(180,-30,0),(170,-340),(250,-240,0),(260,-460,0))]),'#454E88'),(poly([(x-150,y-86),(x+150,y-86),(x+150,y-60),(x-150,y-60)]),'#E9E2F0')]);G.line([(x-34,y-468),(x+6,y-300),(x+2,y-60)],5.,taper=(.7,.5));G.line([(x+34,y-468),(x+6,y-300)],5.,taper=(.7,.5))
        hat(c,x,y-470,lw)
def hat(c,x,y,lw=5.,r=0.): G=Pic(c,lw);c.save();c.translate(x,y);c.rotate(math.degrees(r));G.group([(blob([(-150,14,0),(-60,-54),(0,-92,0),(60,-54),(150,14,0),(0,26)]),'#E3B06A')],[(blob([(10,-92,0),(60,-54),(150,14,0),(20,30,0),(50,-10)]),'#B97F42')]);[G.line([(k*.12,-80),(k,12)],3.,'#9A6330',(.3,.6)) for k in(-104,-56,-6,46,96)];c.restore()
def bed(c,x,y,up=0.,lump=1.,lw=5.,br=0.):
    """a mattress and a pillow (part one). The blanket comes later, over him"""
    G=Pic(c,lw);G.group([(blob([(x-210,y,0),(x-216,y-30),(x-190,y-44),(x+260,y-44),(x+286,y-30),(x+280,y,0)]),'#FFF1DC')],[(blob([(x-220,y-16),(x+290,y-16),(x+290,y+10,0),(x-220,y+10,0)]),'#D9C2C8')]);G.group([(blob([(x-196,y-44),(x-204,y-74),(x-150,y-88),(x-70,y-82),(x-56,y-56),(x-70,y-42)]),'#8FCBE6')],[(blob([(x-210,y-60),(x-120,y-54),(x-50,y-62),(x-50,y-30,0),(x-210,y-30,0)]),'#5F9FC4')])
def blanket(c,x,y,h=60.,lw=5.,edge=-60.):
    """h: how high he is under it. edge: where it begins"""
    G=Pic(c,lw);G.group([(blob([(x+edge,y+2,0),(x+edge-14,y-40-h*.5),(x+edge+30,y-48-h),(x+110,y-46-h*.9),(x+210,y-40-h*.45),(x+276,y-34),(x+296,y+2,0)]),'#E9503A')],[(blob([(x+edge-20,y-20),(x+120,y-12),(x+300,y-24),(x+310,y+12,0),(x+edge-20,y+12,0)]),'#B5342F')]+[(ell(x+a,y-b-h*.5,15,12),'#FFD49A') for a,b in((20,30),(96,44),(160,18),(62,6),(226,14))]);G.line([(x+edge+16,y-6),(x+edge+6,y-44-h*.5),(x+edge+40,y-34-h)],5.,'#FFF1DC',(1,1))
def fly(c,x,y,s=1.,t=0,seed=0,lw=3.):
    """a dark little body, two wings, and at the end of it all the light"""
    G=Pic(c,lw);w=7*abs(sin(t*1.9+seed));f=1 if seed%2 else -1;X=lambda a:x+f*a*s
    for r in(-.7,.0): G.fill(ell(X(-1),y-9*s-w*s*.5,4.2*s,(8+w*.3)*s,f*(r+.35)),'#FFFFFF',.85)
    G.group([(ell(X(8),y+4*s,9*s,7.4*s,f*.35),'#FFF07A'),(ell(X(-5),y-1*s,8*s,5.2*s,f*.25),'#4A3350'),(ell(X(-13),y-4*s,4.6*s,4.4*s),'#4A3350')]);G.fill(ell(X(6),y+2*s,3.6*s,2.6*s),'#FFFFFF')
def bgpic():
    S=skia.Surface(int(XW*BS),int(YH*BS));c=S.getCanvas();c.scale(BS,BS);room(c);return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]
if __name__=='__main__':
    b=bgpic();cv2.imwrite('/home/claude/test/hut_bg.png',b)
    from shh_cast import ninja,frog
    S=skia.Surface(XW,YH);c=S.getCanvas();c.drawImage(skia.Image.fromarray(cv2.cvtColor(cv2.resize(b,(XW,YH),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2BGRA),colorType=skia.kBGRA_8888_ColorType),0,0)
    door(c,0.);stand(c,2170,850);cushion(c,860,985);c.save();c.translate(860,950);frog(c,dict(lid=(1.,1.),throat=.3));c.restore();lamp(c,1240,960);bed(c,1640,980);blanket(c,1640,980);c.save();c.translate(1500,1080);ninja(c,{});c.restore();[fly(c,1100+60*i,400+30*sin(i),1.,3*i,i) for i in range(5)]
    cv2.imwrite('/tmp/hut.jpg',S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,90])
