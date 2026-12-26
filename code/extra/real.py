"""real.py: how it is. A back street, four o'clock, a can. Thin lines, quiet colours, nothing moves that doesn't have to.
python3 real.py -> /tmp/real.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon','/home/claude/show/extra']
from toon import *
IR='#5B3A45'
def R_(c,w=3.6): return Pic(c,w,(.4,.6),IR)
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def eg(c,p,w=3.,cl=IR): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
def ln(c,P,w,cl=IR,a=1.): c.drawPath(poly(P,False),skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def crv(c,P,w,cl=IR): c.drawPath(blob(P,False),skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
def inside(c,p,f): c.save();c.clipPath(p,True);f();c.restore()
def bx(c,x,y,w,h,cl,r=3,lw=3.): p=rrect(x,y,w,h,r);F(c,p,cl);lw and eg(c,p,lw)
def shd(c,x,y,w,h=None,a=.22): F(c,ell(x,y,w,h or w*.18),'#6A4A6A',a)
GY0,GY1=742.,1080.
# ------------------------------------------------------------------ the street
WL1,WL2,WL3,SHU,SHUD='#F4E0C0','#EDC3A0','#D9E0CF','#8FB3A0','#6E9486'
def window(c,x,y,w=110,h=150,cl=SHU,open_=True,pot=False,lit=0.):
    bx(c,x-6,y-8,w+12,h+14,'#FFF6E4',2);bx(c,x,y,w,h,mixc('#7FA3B0','#FFD982',lit),1,2.6);F(c,poly([(x+8,y+h),(x+w*.5,y),(x+w*.8,y),(x+w*.3,y+h)]),'#FFFFFF',.18);ln(c,[(x+w/2,y),(x+w/2,y+h)],4,'#FFF6E4');ln(c,[(x,y+h*.4),(x+w,y+h*.4)],4,'#FFF6E4')
    for sg in(-1,1):
        X=x-8-w*.52 if sg<0 else x+w+8;bx(c,X,y-6,w*.52,h+10,cl,2);[ln(c,[(X+7,y+8+i*15),(X+w*.52-7,y+8+i*15)],2,SHUD if cl==SHU else mixc(cl,'#5B3A45',.35)) for i in range(int(h/15))]
    bx(c,x-14,y+h+5,w+28,12,'#E7CDAE',2)
    if pot: bx(c,x+18,y+h-22,34,28,'#CF7A55',3);[F(c,ell(x+20+i*9,y+h-30-(i%2)*9,10,10),'#7DA36A') for i in range(4)];[F(c,ell(x+22+i*13,y+h-38-(i%2)*6,5,5),'#E58A8A') for i in range(3)]
def street(c,ev=0.):
    M=lambda a,b:mixc(a,b,ev)
    F(c,rrect(-600,-400,4000,2200,0),M('#CFE8E4','#F3B98E'))
    # far away, between the houses: the sea
    F(c,rrect(1660,470,900,300,0),M('#A9CFD6','#D99C9A'));[ln(c,[(1700+i*90,520+(i*37)%90),(1740+i*90,520+(i*37)%90)],3,M('#DDF0EE','#FBE0B8')) for i in range(8)];F(c,blob([(1660,476,0),(1780,430),(1900,455),(2030,420),(2200,476,0)]),M('#9CBFB8','#B98A94'));p=poly([(1890,505),(1950,505),(1938,522),(1902,522)]);F(c,p,'#FFF6E4');F(c,poly([(1918,500),(1918,450),(1950,500)]),'#FFF6E4')
    # the houses
    for x,w,y,cl in((-600,760,-300,WL3),(160,620,-120,WL1),(780,560,-220,WL2),(1340,330,-60,WL1)):
        bx(c,x,y,w,GY0-y,M(cl,mixc(cl,'#E79A72',.55)),0,3.4);F(c,rrect(x,GY0-70,w,70,0),M('#C9AFA0','#A87A7E'),.55);ln(c,[(x,GY0-70),(x+w,GY0-70)],2.4)
    R=random.Random(2);[ln(c,[(x,y),(x+R.uniform(16,40),y)],2.4,'#B08A78',.5) for x,y in [(R.uniform(-560,1640),R.uniform(60,640)) for _ in range(46)]]
    L=ev;window(c,-260,190,110,150,'#D98E7A',lit=L);window(c,40,190,96,150,'#D98E7A',lit=0);window(c,250,170,lit=0,pot=True);window(c,560,170,lit=L);window(c,900,120,104,140,'#C9857A',lit=L*.0,pot=False);window(c,1170,120,96,140,'#C9857A',lit=L);window(c,1440,220,100,130,lit=L)
    window(c,250,460,104,130,lit=L*0)
    # doors
    bx(c,548,430,150,GY0-430,'#6E9486',4);[bx(c,566,452+i*96,114,76,'#5C8074',3,2.4) for i in range(3)];F(c,ell(682,600,6,6),'#F2D9A0');eg(c,ell(682,600,6,6),2.4);bx(c,530,GY0-14,186,16,'#E2CDB6',2)
    bx(c,1180,420,160,GY0-420,'#B5645A',4);[bx(c,1200,444+i*98,120,78,'#9C5049',3,2.4) for i in range(3)];bx(c,1164,GY0-14,192,16,'#E2CDB6',2)
    # washing
    ln(c,[(160,96),(460,130),(780,100)],2.6);
    for i,(x,w,h,cl) in enumerate(((240,60,86,'#F4F1E6'),(312,70,60,'#E5A08E'),(394,44,94,'#9DBDC4'),(450,80,70,'#F4F1E6'),(546,56,84,'#EBC772'),(616,40,50,'#C9857A'),(664,40,50,'#C9857A'))): y=112+16*(1-((x-460)/300.)**2);p=blob([(x,y,0),(x+w,y+1,0),(x+w+3,y+h,0),(x+w/2,y+h+4),(x-3,y+h,0)]);F(c,p,cl);eg(c,p,2.8);[ln(c,[(x+u,y-6),(x+u,y+6)],4,'#C98F5C') for u in(5,w-5)]
    # the ground, and a wall at the end where it goes down
    F(c,rrect(-600,GY0,2300,900,0),M('#D9C8BE','#C99A94'));[ln(c,[(-600,y),(1700,y)],2.2,M('#BFA9A4','#A97D82'),.8) for y in(776,828,900,990)];[ln(c,[(x+(i%2)*70,a),(x+(i%2)*70-10,b)],2.2,M('#BFA9A4','#A97D82'),.8) for i,(a,b) in enumerate(((742,776),(776,828),(828,900),(900,990),(990,1080))) for x in range(-560,1700,150)];ln(c,[(-600,GY0),(1670,GY0)],3.4)
    # the stairs down to the harbour
    for i in range(6): y=GY0+i*34;x=1690+i*70;F(c,poly([(x,y+40),(x+900,y+40),(x+900,1300),(x-10,1300)]),M('#C6B2AC','#B08088'))
    F(c,poly([(1690,GY0),(1760,GY0),(1700,1090),(1610,1090)]),M('#E6D8CC','#DDB0A0'));ln(c,[(1690,GY0),(1610,1090)],3.4);ln(c,[(1760,GY0),(1700,1090)],3)
    for i in range(7): a=(1760+i*62,GY0+i*44);b=(1700+i*76,1090+i*30);F(c,poly([a,(a[0]+62,a[1]),(b[0]+76,b[1]),b]),M('#D2C0B8','#C08E90'));F(c,poly([(a[0]+62,a[1]),(a[0]+62,a[1]+44),(b[0]+76,b[1]+30),(b[0]+76,b[1])]),M('#AF9A98','#8F6470'));ln(c,[(a[0]+62,a[1]),(b[0]+76,b[1])],2.8)
    # a railing
    for i in range(5): x,y=1770+i*110,GY0-6+i*70;ln(c,[(x,y),(x,y-120)],8);ln(c,[(x,y),(x,y-120)],3.4,'#8FB3A0')
    ln(c,[(1770,GY0-126),(2210,GY0+154)],10);ln(c,[(1770,GY0-126),(2210,GY0+154)],5,'#8FB3A0')
    # a lamp
    ln(c,[(1640,GY0+4),(1640,330)],13);ln(c,[(1640,GY0+4),(1640,330)],7,'#6E9486');bx(c,1616,GY0-10,48,20,'#6E9486',3);p=blob([(1612,336,0),(1622,290),(1658,290),(1668,336,0)]);F(c,p,M('#F4E9C8','#FFE07A'));eg(c,p,3);bx(c,1606,276,68,14,'#6E9486',3)
def bench(c):
    for x in(330,540): bx(c,x,GY0-4,16,58,'#6E9486',2)
    shd(c,440,GY0+56,150,10);bx(c,300,GY0-100,276,20,'#C98F5C',4);bx(c,300,GY0-68,276,20,'#C98F5C',4);[bx(c,x,GY0-104,12,70,'#6E9486',2) for x in(326,540)];bx(c,290,GY0-26,296,24,'#D9A06C',4)
def bins(c,k,x,y,jolt=0.,lid=0.):
    cl=('#9FB2B8','#7FA08F','#C99A6A')[k];cd=('#7E9199','#628273','#A87A50')[k];shd(c,x+8,y,46);c.save();c.translate(x,y);c.rotate(jolt*6);G=R_(c);b=blob([(-38,0,0),(-44,-104,0),(44,-104,0),(38,0,0),(0,5)]);G.group([(b,cl)],[(blob([(14,-120,0),(18,10,0),(60,10,0),(60,-120,0)]),cd)]);[ln(c,[(-42+i*1.2,-80+i*26),(42-i*1.2,-80+i*26)],2.4) for i in range(3)];c.save();c.translate(0,-104-lid*30);c.rotate(lid*16);G.group([(blob([(-50,0,0),(-44,-12),(0,-22),(44,-12),(50,0,0)]),cl),(rrect(-10,-32,20,12,4),cl)],[(blob([(14,-40,0),(18,10,0),(60,10,0),(60,-40,0)]),cd)]);c.restore();c.restore()
def can(c,x,y,a=0.,s=1.,st=0.):
    """what it's all about. a: how far it has rolled, st: standing"""
    shd(c,x+3,y+2,17*s,5*s);c.save();c.translate(x,y-13*s);c.scale(s,s);G=R_(c,3.)
    if st: b=rrect(-13,-22,26,36,5);G.group([(b,'#C9D3D6')],[(rrect(-13,-14,26,20,0),'#D9604F'),(rrect(4,-24,20,50,0),'#7E9199',.45)])
    else:
        c.rotate(math.degrees(a));p=ell(0,0,13.5,13);G.group([(p,'#C9D3D6')],[(ell(3,4,12,11),'#9DB0B6')]);eg(c,ell(0,0,9,8.6),2.);ln(c,[(-4,-3),(3,1)],3)
    c.restore()
def pots(c,which):
    for k,(x,y) in enumerate(((1500,792),(1398,1116))):
        if k!=which: continue
        shd(c,x+6,y,40);G=R_(c);G.group([(blob([(-34+x,y-62,0),(x+34,y-62,0),(x+24,y,0),(x-24,y,0)]),'#CF7A55'),(rrect(x-40,y-76,80,20,3),'#CF7A55')],[(blob([(x+10,y-90,0),(x+8,y+10,0),(x+60,y+10,0),(x+60,y-90,0)]),'#A8583F')]);R=random.Random(k)
        G.group([(ell(x+u,y-86-v,r,r),'#7DA36A') for u,v,r in((-24,0,20),(0,14,24),(24,2,20),(-8,32,16),(14,34,14))],[(ell(x+20,y-80,30,24),'#5C8456')]);[(F(c,ell(x+u,y-92-v,6.5,6.5),('#F2A0A0','#FFE9B0')[i%2])) for i,(u,v) in enumerate(((-24,6),(0,26),(22,8),(-6,-4),(14,40)))]
def chalk(c): ln(c,[(1492,800),(1406,1100)],7,'#FFFDF4',.8)
def cat(c,x,y,t=0,wash=0.,look=0.,s=1.,held=False):
    """orange. In the way"""
    held or shd(c,x,y+2,50);c.save();c.translate(x,y);c.scale(s,s);G=R_(c);br=1.5*sin(t*.12);G.group([(tube([(40,-10),(66,-6),(74,-24+4*sin(t*.2)),(60,-34+4*sin(t*.2))],[8,8,7,5]),'#E8A05A')]);b=blob([(-44,0,0),(-50,-26),(-30,-46-br),(14,-48-br),(46,-28),(48,0,0)]);G.group([(b,'#E8A05A')],[(tube([(u,-60),(u+5,-34)],[4,2]),'#C2713A') for u in(-6,10,26)]+[(ell(0,6,60,14),'#C2713A',.35)])
    h=8*sin(t*.5)*wash;c.save();c.translate(-30,-52-br*1.5+h*.4);c.rotate(-14*wash+h*.6);G.group([(poly([(-26,-14),(-24,-42),(-6,-26)]),'#E8A05A'),(poly([(26,-14),(24,-42),(6,-26)]),'#E8A05A'),(ell(0,-6,30,24),'#E8A05A')],[(ell(0,8,14,10),'#FBE6CB'),(tube([(-4,-34),(-3,-20)],[3,2]),'#C2713A'),(tube([(5,-34),(4,-20)],[3,2]),'#C2713A')])
    for sg in(-1,1):
        if look and not wash: F(c,ell(sg*12+look*4,-8,4.4,5.4),IR)
        else: crv(c,[(sg*12-6,-7),(sg*12,-4),(sg*12+6,-7)],3.)
    F(c,poly([(-3,0),(3,0),(0,4)]),'#C96A5A');crv(c,[(-6,7),(0,4),(6,7)],2.4)
    if wash: G.group([(tube([(-10,30),(-12+h,12)],[8,7]),'#E8A05A')])
    c.restore();c.restore()
def longcat(c,x,y,up_,t=0,sw=0.,look=0.):
    """somebody has it under the arms. (x,y): where it stood; up_: how high its chest has gone. The rest comes when it comes"""
    G=R_(c);top=y-34-up_;ft=y-max(0,up_-74);X=lambda u:x+sw*u;L=[(X(0),top+6),(X(.4),lerp(top,ft,.45)),(X(1.),ft-22)]
    if up_>74: shd(c,x,y+2,34)
    else: shd(c,x,y+2,46)
    G.group([(tube([(X(1.),ft-22),(X(1.1)+24,ft-14),(X(1.4)+34,ft-30+5*sin(t*.3)),(X(1.5)+26,ft-44+5*sin(t*.3))],[8,8,7,5]),'#E8A05A')]);G.group([(tube(L,[20,18-min(5,up_*.05),22]),'#E8A05A'),(tube([(X(1.)-12,ft-20),(X(1.)-15,ft-3)],[8,7]),'#E8A05A'),(tube([(X(1.)+12,ft-20),(X(1.)+14,ft-3)],[8,7]),'#E8A05A')],[(tube([add(p,(-6,0)) for p in L],[10,9,11]),'#FBE6CB')]+[(tube([(lerp(L[0][0],L[2][0],u)+10,lerp(top,ft,u)-3),(lerp(L[0][0],L[2][0],u)+30,lerp(top,ft,u)+2)],[3.4,3.4]),'#C2713A') for u in(.25,.42,.59,.76)])
    G.group([(tube([(x-10,top+10),(x-30,top+2),(x-42,top+6)],[7,6.5,6]),'#E8A05A')]);G.group([(tube([(x+12,top+10),(x+30,top+2),(x+42,top+6)],[7,6.5,6]),'#E8A05A')])
    c.save();c.translate(x-2,top-18);G.group([(poly([(-26,-14),(-24,-42),(-6,-26)]),'#E8A05A'),(poly([(26,-14),(24,-42),(6,-26)]),'#E8A05A'),(ell(0,-6,30,24),'#E8A05A')],[(ell(0,8,14,10),'#FBE6CB'),(tube([(-4,-34),(-3,-20)],[3,2]),'#C2713A'),(tube([(5,-34),(4,-20)],[3,2]),'#C2713A')]);[(F(c,ell(sg*12+look*4,-7,4.4,3.4),IR),ln(c,[(sg*12-7,-11),(sg*12+7,-11)],3.)) for sg in(-1,1)];F(c,poly([(-3,0),(3,0),(0,4)]),'#C96A5A');crv(c,[(-6,8),(0,5),(6,8)],2.4);c.restore();return x,top
# ------------------------------------------------------------------ the people, as they are
DD=dict(at=(0.,0.),face=1,hop=0.,lean=0.,tilt=0.,nod=0.,yaw=.35,lid=.0,px=.3,py=0.,brow=0.,ang=0.,m=0.,mo=0.,fat=0.,hl=(-30.,-52.),hr=(30.,-52.),fl=(-13.,0.,0.),fr=(13.,0.,0.),sq=1.,snot=1.,red=0.,duck=0.,cap=1.,cane=True,happy=0.,bl=1,br=-1,pinch=0.)
def eyes_(c,X,Y,d,q,r=6.4):
    for sg in(-1,1):
        x=X+sg*d;y=Y
        if q['happy']>.5: crv(c,[(x-7,y+3),(x,y-4),(x+7,y+3)],3.6);continue
        if q['lid']>.9: crv(c,[(x-7,y-1),(x,y+3),(x+7,y-1)],3.6);continue
        F(c,ell(x+q['px']*3,y+q['py']*3,r*.72,r*(1-q['lid']*.75)),IR);F(c,ell(x+q['px']*3+1.6,y+q['py']*3-2.4*(1-q['lid']),1.7,1.7*(1-q['lid']*.6)),'#FFFFFF')
        g=q['ang']*sg;b=q['brow']*5
        if q['ang'] or q['brow']: ln(c,[(x-8,y-13-b-g*-4),(x+8,y-13-b+g*-4)],3.6)
def nino(c,q,t=0,held=None):
    q={**DD,**q};c.save();c.translate(*q['at']);c.scale(q['face'],1.);c.translate(0,-q['hop']);G=R_(c);sk,sd='#F0B488','#D98E6C';lx=q['lean']*30;dy=q['duck']*34
    for sg,f in((-1,q['fl']),(1,q['fr'])):
        P=(sg*11+lx*.2,-58+dy*.8);k,e,_=ik(P,(f[0],f[1]-10),28,26,-1,1.4);G.group([(tube([P,k,e],[7,6,5.5]),sk),(tube([(lerp(k[0],e[0],.55 if sg<0 else .85),lerp(k[1],e[1],.55 if sg<0 else .85)),e],[7.4,7.4]),'#FFF6E4')]);G.group([(move(blob([(-14,-13,0),(-15,0,0),(22,0,0),(24,-8),(10,-15)]),f[0],f[1],f[2]),'#E0584F')],[(rrect(f[0]-30,f[1]-3,70,8,0),'#FFF6E4')])
    S=lambda sg:(sg*20+lx*.9,-96+dy);out={}
    def arm(sg):
        h,b=(q['hl'],q['bl']) if sg<0 else (q['hr'],q['br']);s=S(sg);e,w,_=ik(s,h,25,24,b,1.3);out[sg]=w;G.group([(tube([s,e,w],[6.5,6,5.6]),sk),(ell(w[0],w[1],8,7.6),sk)]);G.group([(tube([s,(lerp(s[0],e[0],.8),lerp(s[1],e[1],.8))],[12,13.5]),'#F6CC5C')],root=[(s[0]-sg*3,s[1],13)])
    arm(-1);b=blob([(-20+lx,-106+dy),(20+lx,-106+dy),(27+lx*.6,-74+dy),(32+lx*.2,-44+dy,0),(0,-40+dy),(-32+lx*.2,-44+dy,0),(-27+lx*.6,-74+dy)]);G.group([(b,'#F6CC5C')],[(blob([(12+lx,-120+dy,0),(14,-30+dy,0),(60,-30+dy,0),(60,-120+dy,0)]),'#DDA441'),(tube([(-50,-66+dy),(0,-62+dy),(50,-66+dy)],[4,4,4]),'#4E6FA8')])
    held and held(G,out)
    c.save();c.translate(lx*1.25,-142+dy+q['nod']*4);c.rotate(math.degrees(q['tilt'])+q['lean']*8);c.scale(1/q['sq']**.5,q['sq']);X=q['yaw']*12
    G.group([(blob([(-44,-8),(-52,-26),(-34,-32),(-42,-52),(-18,-46),(-8,-64),(10,-48),(32,-54),(34,-34),(50,-24),(44,0),(46,18),(28,22),(-28,24),(-48,16)]),'#4A3856')]);ft=q['fat'];hd=blob([(-36,-10),(-30,-34),(0,-40),(30,-34),(36,-10),(34+8*ft,16),(18+4*ft,34),(0,38),(-18-4*ft,34),(-34-8*ft,16)]);G.group([(ell(-36+X*-.4,4,7,9),sk),(ell(36-X*.4,4,7,9),sk),(hd,sk)],[(blob([(22+X*.4,-50,0),(26+X*.4,0),(8,44,0),(60,44,0),(60,-50,0)]),sd,.55)]+([(ell(0,30-40*q['red']+30,60,40),'#E0584F',.5)] if q['red'] else []))
    [F(c,ell(X+sg*22,12,7,5),'#E88A72',.7) for sg in(-1,1)];eyes_(c,X,-2+q['nod']*4,13,q);G.group([(move(rrect(-10,-4,20,8,3),X*1.4,8+q['nod']*4,-.2),'#FBE3C0')],lw=2.2);mx,my=X*1.2,21+q['nod']*3;mouth(c,G,mx,my,q)
    G.group([(blob([(-37,-22,0),(-10,-28),(20,-28),(37,-20,0),(37,-10,0),(20,-17),(-10,-17),(-37,-11,0)]),'#E0584F'),(blob([(-36,-18,0),(-54,-26),(-58,-12,0),(-46,-10)]),'#E0584F'),(blob([(-36,-16,0),(-50,-6),(-48,6,0),(-38,-2)]),'#E0584F')],lw=3.);G.group([(blob([(-38,-22,0),(-34,-46),(-6,-52),(24,-48),(39,-20,0),(26,-30),(18,-22,0),(8,-32),(-4,-20,0),(-12,-32),(-24,-18,0),(-28,-28)]),'#4A3856')],[(tube([(-20,-42),(4,-44)],[2.5,2.5]),'#7A6690')],lw=3.2);c.restore();arm(1);c.restore();return out
def mouth(c,G,mx,my,q):
    if q['pinch']: G.group([(ell(mx+4,my,5.5,5),'#E88A72')],lw=2.8);F(c,ell(mx+5,my,2,2),IR);return
    if q['mo']>.05: h=15*q['mo'];p=blob([(mx-9,my-2-q['m']*2),(mx+9,my-2-q['m']*2),(mx+6,my+h*.7),(mx,my+h),(mx-6,my+h*.7)]);G.group([(p,'#8A3A4A')],[(ell(mx,my+h+1,7,h*.4),'#E88A8A')],lw=2.8)
    else: crv(c,[(mx-9,my-q['m']*4),(mx,my+q['m']*2),(mx+9,my-q['m']*4)],3.2)
def bo(c,q,t=0,held=None):
    """her little brother; the mitts belong to their grandmother"""
    q={**DD,**q};c.save();c.translate(*q['at']);c.scale(q['face'],1.);c.translate(0,-q['hop']);G=R_(c);sk,sd='#F0B488','#D98E6C';lx=q['lean']*26;dy=q['duck']*24
    for sg,f in((-1,q['fl']),(1,q['fr'])):
        P=(sg*12,-40+dy*.8);k,e,_=ik(P,(f[0],f[1]-8),18,17,-1,1.5);G.group([(tube([P,k,e],[11,11,10]),'#7FA0C0')]);G.group([(move(blob([(-13,-11,0),(-14,0,0),(19,0,0),(21,-7),(8,-13)]),f[0],f[1],f[2]),'#C99A6A')])
    S=lambda sg:(sg*24+lx*.8,-76+dy);out={}
    def arm(sg):
        h,b=(q['hl'],q['bl']) if sg<0 else (q['hr'],q['br']);s=S(sg);e,w,_=ik(s,h,17,16,b,1.4);out[sg]=w;G.group([(tube([s,e,w],[9,8.5,8]),'#F4F1E6')],root=[(s[0]-sg*4,s[1],11)]);a=atan2(w[1]-e[1],w[0]-e[0])+pi/2
        c.save();c.translate(*w);c.rotate(math.degrees(a));c.scale(sg*-1,1);G.group([(blob([(9,0),(13,-12),(25,-17),(28,-8),(16,6)]),'#E0584F'),(blob([(-15,8,0),(-18,-18),(-8,-37),(9,-37),(17,-18),(14,8,0)]),'#E0584F')],[(ell(-9+(i%2)*13+(5 if i//2%2 else 0),-28+(i//2)*13,3.2,3.2),'#FFF0DC') for i in range(6)]);G.group([(rrect(-18,4,35,10,3),'#FFF6E4')],lw=3.);c.restore()
    arm(-1);b=blob([(-24+lx,-84+dy),(24+lx,-84+dy),(33+lx*.4,-50+dy),(28,-26+dy),(0,-22+dy),(-28,-26+dy),(-33+lx*.4,-50+dy)]);G.group([(b,'#F4F1E6')],[(blob([(-19+lx,-68+dy,0),(19+lx,-68+dy,0),(40,-40+dy),(40,0,0),(-40,0,0),(-40,-40+dy)]),'#7FA0C0'),(tube([(-17+lx,-90+dy),(-14+lx,-60+dy)],[4,4]),'#7FA0C0'),(tube([(17+lx,-90+dy),(14+lx,-60+dy)],[4,4]),'#7FA0C0'),(blob([(14+lx,-100+dy,0),(14,0,0),(60,0,0),(60,-100+dy,0)]),'#5F7FA6',.4)])
    c.save();c.translate(lx*1.2,-112+dy+q['nod']*4);c.rotate(math.degrees(q['tilt'])+q['lean']*8);c.scale(1/q['sq']**.5,q['sq']);X=q['yaw']*12;ft=q['fat'];hd=blob([(-38,-6),(-30,-32),(0,-38),(30,-32),(38,-6),(38+9*ft,16),(20+5*ft,33),(0,36),(-20-5*ft,33),(-38-9*ft,16)]);G.group([(ell(-39,5,7,9),sk),(ell(39,5,7,9),sk),(hd,sk)],[(blob([(24+X*.4,-50,0),(28+X*.4,0),(10,44,0),(60,44,0),(60,-50,0)]),sd,.55)]+([(ell(0,30-40*q['red']+30,60,40),'#E0584F',.5)] if q['red'] else []));[F(c,ell(X+sg*22,13,7.5,5.5),'#E88A72',.7) for sg in(-1,1)];eyes_(c,X,-1+q['nod']*4,13,q);G.group([(ell(X*1.4,8+q['nod']*4,6,5),'#EBA27C')],lw=2.4)
    if q['snot']: ln(c,[(X*1.4+2,13+q['nod']*4),(X*1.4+3,13+q['nod']*4+8*q['snot'])],5.6);ln(c,[(X*1.4+2,13+q['nod']*4),(X*1.4+3,13+q['nod']*4+8*q['snot'])],3.,'#BFDCA8')
    mouth(c,G,X*1.1,24+q['nod']*3,q);G.group([(blob([(-41,-14,0),(-38,-38),(0,-54),(38,-38),(41,-14,0),(0,-22)]),'#5FA08E'),(blob([(-34,-24,0),(-56,-30),(-62,-18),(-40,-10,0)]),'#5FA08E')],[(blob([(10,-60,0),(14,0,0),(60,0,0),(60,-60,0)]),'#467E70',.7)]);G.group([(rrect(-7,-57,14,8,3),'#5FA08E')],lw=2.8);c.restore();arm(1);c.restore();return out
def opa(c,q,t=0,held=None):
    """he has a sandwich, and all afternoon"""
    q={**DD,**dict(hl=(-34.,-120.),hr=(40.,-120.),fl=(-16.,0.,0.),fr=(18.,0.,0.)),**q};c.save();c.translate(*q['at']);c.scale(q['face'],1.);c.translate(0,-q['hop']);G=R_(c);sk,sd='#F2BE9A','#DB9A7C';lx=q['lean']*40+(0 if q.get('sit') else 14);st=q.get('sit',0.);dy=q['duck']*30+st*34
    for sg,f in((-1,q['fl']),(1,q['fr'])):
        P=(sg*13-(8*st),-98+dy);k,e,_=ik(P,(f[0],f[1]-10),46,44,-1,1.3);sh_='#8C6A5E';rl=q.get('roll',0.);G.group([(tube([P,k,e],[13,12,11] if not rl else [13,12,6]),sh_ if not rl else sk)]+([(tube([P,k,(lerp(k[0],e[0],.15),lerp(k[1],e[1],.15))],[13.5,13,14]),sh_)] if rl else []));G.group([(move(blob([(-15,-13,0),(-16,0,0),(26,0,0),(28,-8),(8,-15)]),f[0],f[1],f[2]),'#7A5A86')])
    S=lambda sg:(sg*24+lx,-168+dy);out={}
    def arm(sg):
        h,b=(q['hl'],q['bl']) if sg<0 else (q['hr'],q['br']);s=S(sg);e,w,_=ik(s,h,38,36,b,1.3);out[sg]=w;G.group([(ell(w[0],w[1],9.5,9),sk),(tube([s,e,(lerp(e[0],w[0],.86),lerp(e[1],w[1],.86))],[12,11.5,10]),'#D9A44E')],[(tube([(s[0]+6,s[1]+8),(e[0]+5,e[1]+8)],[6,6]),'#B57F35')],root=[(s[0]-sg*4,s[1]-2,14)])
    arm(-1);b=blob([(-24+lx,-180+dy),(20+lx,-184+dy),(30+lx,-150+dy),(27+lx*.3,-88+dy,0),(0,-84+dy),(-27+lx*.3,-88+dy,0),(-32+lx*.8,-150+dy)]);G.group([(b,'#D9A44E')],[(blob([(-8+lx,-190+dy,0),(12+lx,-190+dy,0),(8+lx*.5,-80+dy,0),(-2+lx*.4,-80+dy,0)]),'#FFF6E4'),(blob([(16+lx,-196+dy,0),(16,-80+dy,0),(60,-80+dy,0),(70,-196+dy,0)]),'#B57F35',.6)]);[F(c,ell(lerp(-6+lx,-3+lx*.4,u),lerp(-168+dy,-96+dy,u),2.6,2.6),IR) for u in(.2,.5,.8)]
    held and held(G,out)
    c.save();c.translate(lx*1.35,-216+dy+q['nod']*5);c.rotate(math.degrees(q['tilt'])+q['lean']*8);X=q['yaw']*13;hd=blob([(-30,-10),(-26,-36),(0,-42),(26,-36),(31,-8),(29,18),(14,34),(0,38),(-14,34),(-28,18)]);G.group([(ell(-31,2,7,10),sk),(ell(31-X*.6,2,6,9),sk),(hd,sk)],[(blob([(18+X*.4,-50,0),(22+X*.4,0),(6,46,0),(60,46,0),(60,-50,0)]),sd,.55)]);eyes_(c,X,-6+q['nod']*4,11,q,6.);ck=q.get('chew',0.);G.group([(blob([(X*1.5-9,2),(X*1.5-4,-8),(X*1.5+8,-6),(X*1.5+14,5),(X*1.5+4,11),(X*1.5-7,9)]),'#EBA27C')],lw=2.8)
    if q['mo']>.05: G.group([(ell(X*1.1,25,8,4+8*q['mo']),'#8A3A4A')],lw=2.6)
    k=3*sin(t*.9)*ck;G.group([(blob([(X*1.1,12+k*.4),(X*1.1+14,11+k),(X*1.1+28,19+k),(X*1.1+20,25+k),(X*1.1,20+k*.4),(X*1.1-20,25-k),(X*1.1-28,19-k),(X*1.1-14,11-k)]),'#FBF6EE')],lw=2.8)
    for sg in(-1,1): ln(c,[(X+sg*11-7,-21-q['brow']*5+sg*q['ang']*3),(X+sg*11+7,-21-q['brow']*5-sg*q['ang']*3)],6.4);ln(c,[(X+sg*11-7,-21-q['brow']*5+sg*q['ang']*3),(X+sg*11+7,-21-q['brow']*5-sg*q['ang']*3)],3.4,'#FBF6EE')
    if q['cap']: G.group([(blob([(-36,-24,0),(-36,-46),(0,-58),(34,-46),(52,-26,0),(20,-28),(-10,-26)]),'#8C8A72')],[(blob([(6,-70,0),(10,-10,0),(70,-10,0),(70,-70,0)]),'#6E6C58',.7)])
    else: G.group([(blob([(-33,-14,0),(-38,-26),(-28,-30,0)]),'#FBF6EE'),(blob([(30,-14,0),(37,-26),(26,-30,0)]),'#FBF6EE')],lw=2.8);crv(c,[(-6,-42),(4,-56),(14,-50)],3.)
    c.restore();arm(1);c.restore();return out
def lying(c,who,x,y,f,t,puff=0.,red=0.,out_=0.):
    """flat on the belly, nose to the can. puff: cheeks full, out_: blowing"""
    c.save();c.translate(x,y);c.scale(f,1.);G=R_(c);sk='#F0B488';shd(c,-40,4,96,8)
    if who=='nino':
        k=4*sin(t*.4);G.group([(tube([(-92,-14),(-124,-8),(-128,-38+k)],[7,6.5,6]),sk)]);G.group([(blob([(-138,-34+k,0),(-120,-34+k,0),(-118,-60+k),(-132,-62+k)]),'#E0584F')]);G.group([(tube([(-92,-10),(-120,-6),(-140,-24-k)],[7,6.5,6]),sk)]);G.group([(blob([(-150,-20-k,0),(-132,-20-k,0),(-134,-46-k),(-148,-46-k)]),'#E0584F')]);G.group([(blob([(-100,-2,0),(-104,-26),(-60,-32),(-24,-38),(-14,-16),(-20,0,0)]),'#F6CC5C')],[(ell(-60,2,60,12),'#DDA441'),(tube([(-66,-50),(-62,10)],[4,4]),'#4E6FA8')]);G.group([(tube([(-24,-20),(-6,-4),(16,-3)],[10,7,6]),sk),(ell(18,-4,8,6),sk)])
    else:
        k=4*sin(t*.4+1);G.group([(tube([(-76,-14),(-104,-10),(-108,-34+k)],[11,10,9]),'#7FA0C0')]);G.group([(blob([(-118,-30+k,0),(-98,-30+k,0),(-98,-54+k),(-112,-55+k)]),'#C99A6A')]);G.group([(blob([(-84,-2,0),(-90,-28),(-50,-38),(-18,-38),(-10,-16),(-16,0,0)]),'#F4F1E6')],[(blob([(-100,-60,0),(-34,-60,0),(-30,10,0),(-100,10,0)]),'#7FA0C0')]);G.group([(blob([(-22,-14),(-10,-20),(20,-16),(34,-8),(28,0),(-14,2)]),'#E0584F')],[(ell(-2+i*12,-10,3,3),'#FFF0DC') for i in range(3)])
    c.save();c.translate(8+out_*4,-46);q={**DD,'yaw':.75,'px':.8,'py':.5,'fat':puff,'red':red,'pinch':1. if out_>.1 else 0.,'mo':0.,'m':-.2,'brow':.3,'ang':.5 if out_ else 0.,'lid':.9 if out_>.8 and (t//3)%3==0 else 0.};X=9.;ft=puff
    G.group([(blob([(-44,-8),(-52,-26),(-34,-32),(-42,-52),(-18,-46),(-8,-64),(10,-48),(32,-54),(34,-34),(46,-24),(40,0),(28,22),(-28,24),(-48,16)]),'#4A3856')]) if who=='nino' else None
    hd=blob([(-36,-10),(-30,-34),(0,-40),(30,-34),(37,-10),(36+12*ft,16),(20+8*ft,35),(0,38),(-18-4*ft,34),(-34-6*ft,16)]);G.group([(ell(-22,4,7,9),sk),(hd,sk)],[(ell(0,74-62*red,70,46),'#E0584F',.55)] if red>.02 else []);[F(c,ell(X+sg*21,12,8,6),'#E88A72',.7) for sg in(-1,1)];eyes_(c,X,-2,13,q)
    if who=='nino': G.group([(move(rrect(-10,-4,20,8,3),X*1.4,8,-.2),'#FBE3C0')],lw=2.2)
    else: G.group([(ell(X*1.4,8,6,5),'#EBA27C')],lw=2.4);ln(c,[(X*1.4+2,13),(X*1.4+3-out_*2,20)],5.6);ln(c,[(X*1.4+2,13),(X*1.4+3-out_*2,20)],3.,'#BFDCA8')
    mouth(c,G,X*1.9,22,q)
    if who=='nino': G.group([(blob([(-37,-22,0),(-10,-28),(20,-28),(37,-20,0),(37,-10,0),(20,-17),(-10,-17),(-37,-11,0)]),'#E0584F'),(blob([(-36,-18,0),(-54-10*out_,-26),(-58-10*out_,-12,0),(-46,-10)]),'#E0584F')],lw=3.);G.group([(blob([(-38,-22,0),(-34,-46),(-6,-52),(24,-48),(39,-20,0),(26,-30),(18,-22,0),(8,-32),(-4,-20,0),(-12,-32),(-24,-18,0),(-28,-28)]),'#4A3856')],lw=3.2)
    else: G.group([(blob([(-41,-14,0),(-38,-38),(0,-54),(38,-38),(41,-14,0),(0,-22)]),'#5FA08E'),(blob([(-34,-24,0),(-56,-30),(-62,-18),(-40,-10,0)]),'#5FA08E')],[(blob([(10,-60,0),(14,0,0),(60,0,0),(60,-60,0)]),'#467E70',.7)])
    c.restore();c.restore()
def sandwich(c,x,y,b=0.,a=0.):
    c.save();c.translate(x,y);c.rotate(math.degrees(a));G=R_(c,3.);p=blob([(-24,-10,0),(24,-10,0),(22,10,0),(-22,10,0)]);E=ell(26-b*34,-4,16,16);q=skia.Op(p,E,skia.PathOp.kDifference_PathOp) if b>0 else p;b<1 and G.group([(q,'#EFC98A')],[(rrect(-30,-3,60,5,0),'#D9604F'),(rrect(-30,2,60,3,0),'#8FB56A')]);c.restore()
if __name__=='__main__':
    S=skia.Surface(2100,1080+760);c=S.getCanvas();c.save();c.scale(1.,1.);c.translate(60,0);street(c);bench(c);opa(c,dict(at=(440,GY0+50),sit=1.,yaw=.1,fl=(14.,0.,0.),fr=(38.,0.,0.),hl=(-4.,-116.),hr=(26.,-118.)),0);chalk(c);pots(c,0);[bins(c,k,x,y) for k,(x,y) in enumerate(((860,850),(970,900),(1080,850)))];cat(c,1240,890);nino(c,dict(at=(160,900),ang=.6,brow=.1));can(c,230,900);bo(c,dict(at=(1500,900),face=-1,hl=(-46.,-60.),hr=(46.,-60.)));pots(c,1);c.restore()
    c.save();c.translate(0,1080);F(c,rrect(0,0,2100,760,0),'#D9C8BE');c.scale(2.4,2.4);nino(c,dict(at=(70,280),ang=.8,yaw=.4));nino(c,dict(at=(190,280),mo=1.,m=1.,happy=1.,hl=(-46.,-150.),hr=(46.,-150.),bl=-1,br=1));bo(c,dict(at=(310,280),hl=(-46.,-70.),hr=(46.,-70.)));bo(c,dict(at=(420,280),face=-1,ang=.6,hl=(-40.,-120.),hr=(40.,-120.),bl=-1,br=1));opa(c,dict(at=(530,290),brow=.6));opa(c,dict(at=(640,290),cap=0,happy=1.,roll=1.));lying(c,'nino',160+640,290,1,0,1.,.6,1.);lying(c,'bo',870,290,-1,0,1.,.5,1.) if False else None;c.restore()
    S.makeImageSnapshot().save('/tmp/real.jpg',skia.kJPEG)
