"""dusk.py: a plain with one hill, and an evening that takes its time. python3 dusk.py -> /tmp/dusk.jpg
World: the hill's flat top is y=0 from x=-1500 to 1500, the mill lives at x=0. d: how far away a layer is (1 = here, 0 = the sky)."""
from tcast import *
# palettes: sky bands from top to bottom, sun, hills far to near, ground, ground shade, wheat, light tint, rim
PAL=dict(
 dusk=dict(sky=['#8E3F72','#B8506F','#DB6A5E','#F08A4F','#F8AE58','#FCD07A'],sun='#FFF0B4',h1='#C2607A',h2='#93446F',h3='#6B3565',g='#5A2C5C',gl='#8A4066',gs='#3B1D48',w='#D98A4E',tint='#FFE2CC',rim='#FFD79A',sh='#2A1238'),
 late=dict(sky=['#3A2A62','#5A3470','#8A4377','#BC5670','#E07560','#F39A58'],sun='#FFD98C',h1='#8A4676',h2='#653467',h3='#47285A',g='#3E2152',gl='#633061',gs='#28163E',w='#A65E55',tint='#DDB4BE',rim='#FFB07A',sh='#1A0D2C'),
 night=dict(sky=['#141B42','#1A2450','#22305F','#2C3D70','#385080','#48648E'],sun='#F4F0D8',h1='#2B3B69',h2='#22305A',h3='#1A254A',g='#1B2347',gl='#2C3966',gs='#11173A',w='#4A5480',tint='#8E9CCB',rim='#B8CCF4',sh='#0A0E28'),
 dawn=dict(sky=['#5FA3B8','#86BCC0','#B0D0C0','#D8DEB8','#F4E4AE','#FCEBB8'],sun='#FFFBE0',h1='#9DBBAE',h2='#7BA092',h3='#5E8479',g='#6D8A5C',gl='#A3B46A',gs='#4B6A52',w='#E6CE7C',tint='#FFF6E4',rim='#FFFDEB',sh='#35504A'))
def pal(u):
    """0 dusk, 1 late, 2 night, 3 dawn"""
    K=['dusk','late','night','dawn'];i=int(min(2,max(0,math.floor(u))));v=clamp(u-i);A,B=PAL[K[i]],PAL[K[i+1]]
    return {k:([mixc(a,b,v) for a,b in zip(A[k],B[k])] if k=='sky' else mixc(A[k],B[k],v)) for k in A}
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def lay(c,cam,d,f,x0=0.,y0=0.):
    """draw a layer that is d near. cam=(k,cx,cy,roll)"""
    k,cx,cy=cam[:3];kd=1+(k-1)*(.35+.65*d);c.save();c.translate(960,540)
    if len(cam)>3 and cam[3]: c.rotate(math.degrees(cam[3]))
    c.scale(kd,kd);c.translate(-(cx-x0)*d-x0*1.,-(cy-y0)*d-y0*1.);f(c);c.restore()
def sky(c,cam,P,sun=(-560.,-60.),stars=0.,moon=None,t=0):
    c.clear(col(P['sky'][0]))
    def bands(c):
        H_=[-1500,-640,-470,-330,-215,-120,1400]
        for i in range(6): F(c,blob([(-3200,H_[i]-20,0),(-1600,H_[i]+14),(-700,H_[i]-12),(200,H_[i]+16),(1200,H_[i]-10),(3200,H_[i]+10,0),(3200,1500,0),(-3200,1500,0)]),P['sky'][i])
        if stars>0:
            R=random.Random(7)
            for i in range(90): x,y,r=R.uniform(-2000,2000),R.uniform(-1100,-150),R.choice((2.,2.4,3.4));F(c,ell(x,y,r,r),'#FFF6DC',stars*(.55+.45*sin(t*.12+i)))
        if moon: F(c,ell(moon[0],moon[1],64,64),'#F4F0D8',.16);F(c,ell(moon[0],moon[1],46,46),'#F7F1D6');F(c,ell(moon[0]+15,moon[1]-8,38,40),P['sky'][2])
        if sun: F(c,ell(*sun,196,196),P['sun'],.20);F(c,ell(*sun,150,150),P['sun'],.35);F(c,ell(*sun,112,112),P['sun'])
        R=random.Random(3)
        for x,y,w in((-900,-420,420),(380,-520,520),(900,-300,360),(-260,-660,460),(-1500,-250,400)):
            a=(x+t*.12);F(c,blob([(a,y,0),(a+w*.2,y-14),(a+w*.45,y-22),(a+w*.7,y-10),(a+w,y,0),(a+w*.6,y+7),(a+w*.25,y+6)]),P['sky'][4],.55)
    lay(c,cam,.06,bands)
def hills(c,cam,P,t=0):
    def far(c):
        F(c,blob([(-3400,20,0),(-2400,-90),(-1700,-20),(-900,-120),(-200,-30),(600,-96),(1300,-24),(2200,-110),(3400,0,0),(3400,1400,0),(-3400,1400,0)]),P['h1'])
        for x,s in((-1180,1.),(760,.8),(1900,1.1)): F(c,poly([(x-14*s,-60),(x-10*s,-150*s),(x,-176*s),(x+10*s,-150*s),(x+14*s,-60)]),P['h1'])        # other towers. who knows
    def mid(c):
        F(c,blob([(-3400,120,0),(-2300,40),(-1400,110),(-500,40),(500,120),(1500,44),(2500,120),(3400,70,0),(3400,1400,0),(-3400,1400,0)]),P['h2']);R=random.Random(9)
        for i in range(9):
            x=-1700+i*440+R.uniform(-60,60);y=58+R.uniform(0,30);w=R.uniform(50,80);F(c,poly([(x,y+40),(x,y),(x+w*.5,y-26),(x+w,y),(x+w,y+40)]),mixc(P['h2'],P['gl'],.45));F(c,poly([(x+w*.3,y+18),(x+w*.45,y+18),(x+w*.45,y+30),(x+w*.3,y+30)]),P['sky'][5],.9);[F(c,ell(x-20-j*24,y+22,14,26),mixc(P['h2'],P['h3'],.6)) for j in range(R.randrange(1,4))]
    def near(c):
        F(c,blob([(-3400,250,0),(-2100,190),(-900,240),(300,186),(1500,250),(2500,196),(3400,240,0),(3400,1400,0),(-3400,1400,0)]),P['h3']);R=random.Random(2)
        for i in range(7): x=-2600+i*760;F(c,blob([(x,240,0),(x+180,206),(x+420,214),(x+600,250,0),(x+420,300),(x+120,290)]),mixc(P['h3'],P['w'],.42));[F(c,tube([(x+60+j*56,238+4*(j%3)),(x+90+j*56,282)],[1.8,1.8]),P['h3'],.7) for j in range(9)]
    lay(c,cam,.16,far);lay(c,cam,.34,mid);lay(c,cam,.58,near)
def ground(c,cam,P,t=0):
    def g(c):
        F(c,blob([(-4200,420,0),(-2700,150),(-1900,34),(-1400,0),(-400,2),(600,0),(1400,2),(1950,40),(2700,160),(4200,430,0),(4200,2600,0),(-4200,2600,0)]),P['g'])
        F(c,blob([(-2050,58,0),(-1400,3),(-400,3),(600,2),(1400,4),(2050,56,0),(1500,32),(500,20),(-600,24),(-1500,34)]),P['gl'])
        # the road comes up, passes in front of the mill, goes down again
        F(c,blob([(-4200,520,0),(-2700,226),(-1900,96),(-1300,48),(-300,42),(700,44),(1400,50),(2000,100),(2800,240),(4200,540,0),(4200,640,0),(2800,304),(2000,150),(1400,92),(700,84),(-300,82),(-1300,90),(-1900,144),(-2700,290),(-4200,620,0)]),mixc(P['gl'],P['w'],.55))
        R=random.Random(12)
        for i in range(120):
            x=R.uniform(-2000,2000);y=R.choice((R.uniform(6,34),R.uniform(100,420)));b=abs(x)>1500 and (abs(x)-1500)**1.5*.010 or 0;s=.6+y/300.;F(c,poly([(x-5*s,y+b),(x-9*s,y+b-15*s),(x-1*s,y+b-5*s),(x+1*s,y+b-21*s),(x+3*s,y+b-4*s),(x+10*s,y+b-13*s),(x+6*s,y+b)]),P['gs'] if y>90 else mixc(P['gl'],P['w'],.4),.8)
        for i in range(26): x=R.uniform(-1700,1700);y=R.uniform(120,460);F(c,ell(x,y,R.uniform(14,40),R.uniform(4,8)),P['gs'],.5)
    lay(c,cam,1.,g)
def wall_(c,P,x0=430.,x1=760.):
    """a low wall of stones, for sitting on"""
    c.saveLayer(None,None);G=Cut(c,(4,5),.35);R=random.Random(5);G.group([(blob([(x0-16,14,0),(x0-8,-44),(x0+20,-52),(x1-30,-50),(x1+4,-46),(x1+14,14,0)]),mixc(P['gl'],'#CDB4B8',.5))],sh=0)
    y=0
    for j in range(3):
        x=x0-6+(j%2)*18
        while x<x1-20: w=R.uniform(38,64);G.group([(blob([(x+3,y-1),(x+4,y-17),(x+w-6,y-18),(x+w-3,y-1)]),mixc(P['gl'],('#E2CBC8','#C9ADB6','#D6BDBE')[R.randrange(3)],.62))],sh=.6);x+=w
        y-=18
    c.restore()
if __name__=='__main__':
    R=[]
    for u,cam,st,mo,sn in((0.,(1.,0.,-260.),0,None,(-560.,-60.)),(1.,(.62,200.,-300.),.3,None,(-560.,60.)),(2.,(1.,-100.,-280.),1.,(520.,-560.),None),(3.,(1.4,0.,-300.),0,None,(620.,-90.))):
        P=pal(u);S=skia.Surface(W,H);c=S.getCanvas();sky(c,cam,P,sn,st,mo);hills(c,cam,P);ground(c,cam,P)
        def fi(c): wall_(c,P);aspa(c,dict(at=(0.,14.),lift=0 if u!=1 else 170.,eye=(1,1) if u==1 else (0,0)));perol(c,dict(at=(-330.,24.)),held=lambda G,a,b,w,an:lance(G,w,-pi/2+.05,210,150));cardo(c,dict(at=(-640.,24.),face=-1));breva(c,dict(at=(560.,-48.)))
        lay(c,cam,1.,fi);R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    cv2.imwrite('/tmp/dusk.jpg',cv2.resize(np.vstack([np.hstack(R[:2]),np.hstack(R[2:])]),(2560,1440),interpolation=cv2.INTER_AREA),[1,92])
