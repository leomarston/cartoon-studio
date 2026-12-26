"""balcony_bg.py: morning, a balcony, from the height of a flower pot. 3400 wide. python3 balcony_bg.py -> /home/claude/test/balcony.png, balcony_near.png"""
import pen
WW=3400
pen.W=WW
from pen import *
BR='#5E463A'
SUNX=-.62                                                      # the shadows of the bars run towards us and to the left
def paint():
    W=WW;A=Water('#FAF6EA',21);R=random.Random(12);FL=566
    A.wash([(-20,-20,0),(W+20,-20,0),(W+20,FL,0),(-20,FL,0)],'#A9D3E2',.95,.30,0,size=520);A.wash([(-20,-20,0),(W+20,-20,0),(W+20,220,0),(-20,220,0)],'#7DB8D4',.55,.5,0,size=460,fade=(0,0,0,260))
    for x,y,s in((300,130,1.),(1160,210,1.3),(2050,120,1.1),(2850,230,.9)):
        P=[(x-150*s,y+30*s),(x-120*s,y-10*s),(x-60*s,y-20*s),(x-30*s,y-60*s),(x+40*s,y-64*s),(x+76*s,y-24*s),(x+140*s,y-14*s),(x+170*s,y+28*s),(x,y+42*s)];A.flat(P,'#FBF8EF',.92,1.6);A.wash([(x-140*s,y+24*s),(x,y+14*s),(x+160*s,y+22*s),(x,y+42*s)],'#C9D6DC',.6,.3,0)
    H_=[]                                                       # roofs, a long way down there
    x=-60
    while x<W:
        w=R.uniform(150,330);h=R.uniform(80,230);y=FL-h;H_.append((x,y,w,h,R.random()));q=[(x,y,0),(x+w,y,0),(x+w,FL,0),(x,FL,0)];A.wash(q,R.choice(('#E3C3A4','#D9B7A0','#E6D3AC','#CDB9AE','#D8C6B8')),.80,.3,.2,size=150);A.wash([(x+w*.72,y,0),(x+w,y,0),(x+w,FL,0),(x+w*.72,FL,0)],'#A8968F',.45,.3,0);rf=[(x-14,y+4,0),(x+w*.5,y-R.uniform(26,60),0),(x+w+14,y+4,0)];R.random()<.7 and A.wash(rf,R.choice(('#C98A72','#B98A7E','#C79A78')),.8,.3,.2);x+=w-R.uniform(0,20)
    A.wash([(-20,300,0),(W+20,300,0),(W+20,FL,0),(-20,FL,0)],'#DCE6E4',.35,.3,0,size=600)
    fl=[(-20,FL,0),(W+20,FL,0),(W+20,1100,0),(-20,1100,0)];A.wash(fl,'#E9C9A6',.95,.25,.1,size=300);A.wash(fl,'#D29E7C',.45,.6,0,size=220);T=[];Y=[FL,616,684,776,900,1066,1290];VX=1700;VY=250
    pt=lambda x,y:(VX+(x-VX)*(y-VY)/(1080-VY),y)
    for i,(a,b) in enumerate(zip(Y,Y[1:])):
        for k in range(-30,31):
            x0,x1=VX+k*300+(i%2)*0,VX+(k+1)*300;q=[(*pt(x0,a),0),(*pt(x1,a),0),(*pt(x1,b),0),(*pt(x0,b),0)]
            if q[1][0]<-60 or q[0][0]>W+60: continue
            T.append(q);((i+k)%2==0) and A.wash(q,R.choice(('#C9846A','#D08E70','#C07E68')),R.uniform(.45,.7),.35,.3,size=90)
    A.flat([(-20,FL-20,0),(W+20,FL-20,0),(W+20,FL+10,0),(-20,FL+10,0)],'#E8E0D0',.95);A.wash([(-20,FL-4,0),(W+20,FL-4,0),(W+20,FL+10,0),(-20,FL+10,0)],'#A79C92',.7,.3,0)
    # what the sun does: every bar lies on the floor once more
    for x in range(-200,W+900,118):
        q=[(x,FL+10,0),(x+15,FL+10,0),(x+15+SUNX*560*1.25,FL+530,0),(x-14+SUNX*560*1.25,FL+530,0)];A.wash(q,'#8E6A74',.62,.2,.15)
    def pot(x,y,w,h,c1='#C9805E',c2='#8E5344'):
        p=[(x-w*.5,y-h,0),(x+w*.5,y-h,0),(x+w*.38,y,0),(x-w*.38,y,0)];r=[(x-w*.56,y-h-34,0),(x+w*.56,y-h-34,0),(x+w*.54,y-h+34,0),(x-w*.54,y-h+34,0)];sh=[(x-w*.36,y-8,0),(x+w*.36,y-4,0),(x+w*.2,y+60),(x-w*1.1,y+210,0),(x-w*1.6,y+190)];A.wash(sh,'#8E6A74',.7,.25,.2);A.flat(p,'#F1E2CC',1.);A.wash(p,c1,.95,.3,.3,size=120);A.flat(r,'#F1E2CC',1.);A.wash(r,c1,1.,.3,.3,size=120);A.wash([(x-w*.5,y-h,0),(x-w*.14,y-h,0),(x-w*.12,y,0),(x-w*.38,y,0)],c2,.6,.3,.1);A.wash([(x-w*.56,y-h-34,0),(x-w*.16,y-h-34,0),(x-w*.16,y-h+34,0),(x-w*.54,y-h+34,0)],c2,.6,.3,.1);A.wash([(x-w*.5,y-h+34,0),(x+w*.5,y-h+34,0),(x+w*.49,y-h+58,0),(x-w*.49,y-h+58,0)],c2,.7,.3,0);return p,r
    P1=pot(420,860,420,300);P2=pot(1480,640,150,120,'#C98E5E');P3=pot(1640,650,170,150,'#B9705A')
    G_=[]
    def leaves(x,y,n,r,seed,fl_=None):
        Q=random.Random(seed)
        for i in range(n): a=Q.uniform(-3.1,0);d=Q.uniform(.3,1.)*r;lx,ly=x+d*cos(a)*1.3,y+d*sin(a)*.9;s=Q.uniform(34,62)*r/200;k=Q.uniform(-.6,.6);l=[(lx+s*cos(t+k)*(1+.16*math.cos(5*t)),ly+s*.8*sin(t+k)*(1+.16*math.cos(5*t))) for t in np.linspace(0,2*pi,18,endpoint=False)];A.flat(l,'#EEF0D8',.9,.6);A.wash(l,Q.choice(('#6F9A5E','#5E8A5A','#86A862')),1.,.35,.35,size=60);A.wash([(p[0]-s*.2,p[1]+s*.3) for p in l[:9]],'#3E6A50',.5,.3,0);G_.append((l,lx,ly,s))
        for i in range(fl_ or 0):
            a=Q.uniform(-2.7,-.4);d=Q.uniform(.75,1.2)*r;fx,fy=x+d*cos(a)*1.2,y+d*sin(a)*1.05
            for j in range(7): b=j*.9;z=[(fx+22*cos(b)+15*cos(t),fy+17*sin(b)+13*sin(t)) for t in np.linspace(0,2*pi,10,endpoint=False)];A.flat(z,'#F8E4DC',.9,.6);A.wash(z,Q.choice(('#C94F4A','#D8685A','#B93E48')),1.,.3,.3,size=40);G_.append((z,None,None,None))
    leaves(420,540,26,190,8,4);leaves(1480,520,16,90,3);leaves(1640,500,18,100,5,3)
    # the can on its side. Somebody lives in there
    can=[(2520,470,0),(2980,452,0),(3010,720,0),(2560,800,0)];A.wash([(2440,790),(2980,730),(2900,860),(2100,980),(1960,930)],'#8E6A74',.7,.25,.2);A.flat(can,'#EDEBE4',1.);A.wash(can,'#9FB0B4',.9,.35,.3,size=140);A.wash([(2556,700,0),(3008,650,0),(3012,724,0),(2562,804,0)],'#6E7F88',.7,.3,.2);mo=[(2540+96*cos(t),636+168*sin(t)) for t in np.linspace(0,2*pi,20,endpoint=False)];A.flat(mo,'#D9DDD8',1.);A.wash(mo,'#7E8E96',.9,.3,.2);mi=[(2542+82*cos(t),638+150*sin(t)) for t in np.linspace(0,2*pi,20,endpoint=False)];A.flat(mi,'#2E2F38',1.);sp=[(3000,560,0),(3190,470),(3270,392,0),(3310,420,0),(3230,520),(3010,650,0)];A.flat(sp,'#EDEBE4',1.);A.wash(sp,'#9FB0B4',.9,.3,.3);ha=[(2640,470),(2660,330),(2800,280),(2920,340),(2930,456)]
    straw=random.Random(4)
    def lines(c):
        I=Pen(c,2.4,3);L=lambda P,w=2.4,a=.85,e=(.3,.3),**k:I.line(P,w,e,BR,a=a,wob=1.1,var=.22,**k)
        for x,y,w,h,r in H_:
            L([(x,FL-30),(x,y,0),(x+w,y,0),(x+w,FL-30)],1.9,.55)
            for i in range(int(h/54)):
                for j in range(int(w/52)):
                    if straw.random()<.7: a,b=x+20+j*50,y+22+i*50;L([(a,b,0),(a+18,b,0),(a+18,b+24,0),(a,b+24,0)],1.6,.45,closed=True)
            if r<.4: L([(x+w*.3,y-6),(x+w*.3,y-62)],1.8,.5);L([(x+w*.3-20,y-52),(x+w*.3+20,y-52)],1.6,.5);L([(x+w*.3-13,y-40),(x+w*.3+13,y-40)],1.6,.5)
        for q in T: L([q[0][:2],q[3][:2]],2.+(q[0][1]-FL)/260,.6);L([q[3][:2],q[2][:2]],2.+(q[0][1]-FL)/260,.6)
        for a in(0,1): L([(-10,FL-20+a*30),(W/2,FL-19+a*30),(W+10,FL-20+a*30)],2.8,.9)
        for q in(P1[0],P1[1],P2[0],P2[1],P3[0],P3[1],can,mo,sp)+tuple(g[0] for g in G_): c.drawPath(path(spl(q,True)),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear))
        for l,lx,ly,s in G_:
            L(l,2.2 if lx else 1.7,.85,closed=True)
            if lx: L([(lx-s*.5,ly+s*.3),(lx,ly),(lx+s*.5,ly-s*.3)],1.7,.55)
        for p,r in(P1,P2,P3): L(p,3.,closed=True);L(r,3.,closed=True)
        L(can,3.,closed=True);L(mo,3.2,closed=True);L(mi,2.4,closed=True);L(sp,3.);L([(3262,384,0),(3340,404),(3318,440,0)],4.,.9);L(ha,14.,.9,(1,1));I.line(ha,8.,(1,1),'#B9C4C6',wob=.4);[L([(2640+k*110,480),(2660+k*112,770-k*22)],1.8,.4) for k in range(3)]
    base=A.out();paint.G=[g[0] for g in G_]+[P1[0],P1[1],P2[0],P2[1],P3[0],P3[1],can,mo,sp];return base,lines
def rail(c,x0=-60,x1=3460):
    """iron, dark green, painted often"""
    I=Pen(c,3.4,8);FL=556
    for x in range(x0,x1,118): p=[(x-9,34,0),(x+9,34,0),(x+9,FL,0),(x-9,FL,0)];I.fill(p,'#3F5A50');I.fill([(x+2,34,0),(x+9,34,0),(x+9,FL,0),(x+2,FL,0)],'#6E8A78');I.line([(x-9,34),(x-9,FL)],3.,(1,1));I.line([(x+9,34),(x+9,FL)],3.,(1,1));k=[(x-15,300),(x,284),(x+15,300),(x,316)];I.fill(k,'#3F5A50');I.line(k,2.8,closed=True)
    for y,h in((14,30),(520,16)): p=[(x0,y,0),(x1,y,0),(x1,y+h,0),(x0,y+h,0)];I.fill(p,'#3F5A50');I.fill([(x0,y,0),(x1,y,0),(x1,y+h*.35,0),(x0,y+h*.35,0)],'#6E8A78');I.line([(x0,y),(x1,y)],3.4,(1,1));I.line([(x0,y+h),(x1,y+h)],3.4,(1,1))
def near():
    """leaves close to the lens"""
    S=skia.Surface(1500,1080);c=S.getCanvas();c.clear(0);I=Pen(c,6.,4);R=random.Random(6)
    for i in range(15):
        x,y=R.uniform(60,1400),R.uniform(760,1100)+90*abs(sin(i));s=R.uniform(110,190);k=R.uniform(-.8,.8);l=[(x+s*cos(t+k)*(1+.15*math.cos(5*t)),y+s*.8*sin(t+k)*(1+.15*math.cos(5*t))) for t in np.linspace(0,2*pi,20,endpoint=False)];I.fill(l,('#2F4F42','#3A5E48','#274238')[i%3]);I.line(l,6.,closed=True,c_='#152520');I.line([(x-s*.6,y+s*.3),(x,y),(x+s*.6,y-s*.3)],4.,(.2,.2),'#152520',a=.7)
    return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
def potfront():
    A=Water('#FAF6EA',33);Q=random.Random(5);m=np.zeros((1080,WW),np.float32);G_=[]
    for i in range(22):
        lx,ly=420+Q.uniform(-230,230),548+Q.uniform(-46,40);s=Q.uniform(44,66);k=Q.uniform(-.6,.6);l=[(lx+s*cos(t+k)*(1+.16*math.cos(5*t)),ly+s*.8*sin(t+k)*(1+.16*math.cos(5*t))) for t in np.linspace(0,2*pi,18,endpoint=False)];m=np.maximum(m,A.mask(l,.6));A.flat(l,'#EEF0D8',.98,.6);A.wash(l,Q.choice(('#6F9A5E','#5E8A5A','#86A862')),1.,.35,.35,size=60);G_.append((l,lx,ly,s))
    def ln(c):
        I=Pen(c,2.4,3)
        for l,lx,ly,s in G_: c.drawPath(path(spl(l,True)),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear));I.line(l,2.4,(.3,.3),BR,closed=True,wob=1.1,var=.22);I.line([(lx-s*.5,ly+s*.3),(lx,ly),(lx+s*.5,ly-s*.3)],1.8,(.3,.3),BR,a=.6)
    S=skia.Surface(WW,1080);c=S.getCanvas();c.clear(0);ln(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3:].astype(np.float32)/255.;b=np.clip(a[...,:3]*al+A.out()*(1-al),0,255);al2=np.maximum(m,al[...,0]);f=b.astype(np.float32);g=f@np.array([.114,.587,.299],np.float32);b=(f*.88+g[...,None]*.12)*.90+np.array([232,244,250],np.float32)*.10;return np.dstack([b,al2*255]).astype(np.uint8)[:,:900]
if __name__=='__main__':
    cv2.imwrite('/home/claude/test/balcony_pot.png',potfront())
    o,l=paint();S=skia.Surface(WW,1080);c=S.getCanvas();c.clear(0);l(c);rail(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3:].astype(np.float32)/255.;b=np.clip(a[...,:3]*al+o*(1-al),0,255).astype(np.uint8)
    # what stands in front of the rail has to be drawn over it again
    m=np.zeros((1080,WW),np.uint8);S=skia.Surface(WW,1080);c=S.getCanvas();c.clear(0);p_=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)
    for P in paint.G: c.drawPath(path(spl(P,True)),p_)
    q=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=16);c.drawPath(path(spl([(2640,470),(2660,330),(2800,280),(2920,340),(2930,456)]),False),q)
    m=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,3].astype(np.float32)[...,None]/255.
    S=skia.Surface(WW,1080);c=S.getCanvas();c.clear(0);l(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3:].astype(np.float32)/255.;b2=np.clip(a[...,:3]*al+o*(1-al),0,255)
    b=np.clip(b*(1-m)+b2*m,0,255).astype(np.uint8);f=b.astype(np.float32);g=f@np.array([.114,.587,.299],np.float32);f=f*.88+g[...,None]*.12;b=np.clip(f*.90+np.array([232,244,250],np.float32)*.10,0,255).astype(np.uint8)
    cv2.imwrite('/home/claude/test/balcony.png',b);cv2.imwrite('/home/claude/test/balcony_near.png',near());cv2.imwrite('/tmp/bal.jpg',np.vstack([cv2.resize(b,(1700,540),interpolation=3),cv2.resize(b[300:1000,2200:3400],(1700,992),interpolation=3)]),[1,88])
