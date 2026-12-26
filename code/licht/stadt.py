"""stadt.py: where it happens. python3 stadt.py gasse|kai|rohr|tunnel|nest|dach -> /home/claude/test/l_<name>.npy
No water, no paper: big flat shapes that lean, three tones of blue, and a dry brush over all of it. What's near is black"""
from zwei import *
OUT='/home/claude/test/'
N0,N1,N2,N3,N4='#0B0E28','#131A44','#1D2A66','#2C4390','#4A6CC0';WARM,WARMD='#F5B544','#B85E2C';V1,V2,V3='#1C1440','#2E2266','#46368E';T1,T2,T3='#0E2A40','#184A62','#2A7488'
class Bu:
    def __init__(b,W,H,cl=N0): b.W,b.H=W,H;b.a=np.zeros((H,W,4),np.uint8);b.a[...,:3]=hx(cl);b.a[...,3]=255;b.s=skia.Surface(b.a,colorType=skia.kRGBA_8888_ColorType);b.c=b.s.getCanvas();b.R=random.Random(5)
    def p(b,P,cl,a=1.,rand=0,rc='#070818'):
        q=pfad([x[:2] for x in P]);b.c.drawPath(q,skia.Paint(AntiAlias=True,Color=col(cl,a)));rand and b.c.drawPath(q,skia.Paint(AntiAlias=True,Color=col(rc),Style=skia.Paint.kStroke_Style,StrokeWidth=rand,StrokeJoin=skia.Paint.kMiter_Join))
    def v(b,P,c1,c2,A,B_,a=1.): b.c.drawPath(pfad([x[:2] for x in P]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear(points=[skia.Point(*map(float,A)),skia.Point(*map(float,B_))],colors=[col(c1,a),col(c2,a)])))
    def l(b,P,w,cl='#070818',a=1.): q=pfad([x[:2] for x in P],False);b.c.drawPath(q,skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kButt_Cap,StrokeJoin=skia.Paint.kMiter_Join))
    def fertig(b,korn=5.,wolke=7.,seed=3):
        """dry brush, a bit of grain"""
        im=b.a[...,:3].astype(np.float32);R=np.random.RandomState(seed);H,W=b.H,b.W;n=cv2.resize(R.randn(H//2,W//2).astype(np.float32),(W,H));f=cv2.resize(R.randn(max(3,H//26),max(3,W//120)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);g=cv2.resize(R.randn(max(3,H//170),max(3,W//210)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);h=im.mean(2,keepdims=True)/255.;k=(f*wolke*.55+g*wolke)[...,None]*(.35+h)+n[...,None]*korn*(.4+h);return np.clip(im+k*np.float32([.8,.9,1.25]),0,255).astype(np.uint8)
def himmel(b,y,c1='#0A0C2A',c2='#33358C',mond=None,r=None):
    b.v([(0,0),(b.W,0),(b.W,y),(0,y)],c1,c2,(0,0),(0,y));r=r or random.Random(2);[b.c.drawCircle(r.uniform(0,b.W),r.uniform(0,y*.7),r.choice((1.2,1.6,2.4)),skia.Paint(AntiAlias=True,Color=col('#DDE4FF',r.uniform(.4,.95)))) for _ in range(int(b.W*y/16000))]
    if mond: x,yy,q=mond;[b.c.drawCircle(x,yy,q*k,skia.Paint(AntiAlias=True,Color=col('#8FA6FF',a))) for k,a in((2.1,.06),(1.6,.09),(1.25,.12))];b.c.drawCircle(x,yy,q,skia.Paint(AntiAlias=True,Color=col('#E8EDFF')));[b.c.drawCircle(x+u*q,yy+v*q,q*k,skia.Paint(AntiAlias=True,Color=col('#C2CCF2'))) for u,v,k in((-.35,-.2,.2),(.3,.25,.26),(.1,-.5,.12),(-.2,.45,.13))]
    for i in range(7): x,yy=r.uniform(0,b.W),r.uniform(y*.25,y*.85);w=r.uniform(160,420);b.p([(x-w,yy),(x-w*.4,yy-14),(x+w*.5,yy-20),(x+w,yy-2),(x+w*.3,yy+8),(x-w*.6,yy+10)],'#2B2C78',.55)
def fenster_(b,P,an,r):
    """four corners. an: somebody's still up"""
    b.p([lerp4(P,u,v) for u,v in((-.16,-.10),(1.16,-.10),(1.16,1.12),(-.16,1.12))],'#0C1034')
    if an: b.p(P,WARMD);b.p([lerp4(P,0,0),lerp4(P,1,0),lerp4(P,1,.62),lerp4(P,0,.86)],WARM);r.random()<.4 and b.p([lerp4(P,.0,0),lerp4(P,.34,0),lerp4(P,.2,1),lerp4(P,0,1)],'#8A3E2E')
    else: b.p(P,'#1A2660');b.p([lerp4(P,.1,0),lerp4(P,.5,0),lerp4(P,.2,1),lerp4(P,0,1),lerp4(P,0,.2)],'#33509E')
    w=max(1.5,hypot(P[1][0]-P[0][0],P[1][1]-P[0][1])*.05);b.l([lerp4(P,.5,0),lerp4(P,.5,1)],w,'#0C1034');b.l([lerp4(P,0,.45),lerp4(P,1,.45)],w,'#0C1034')
def lerp4(P,u,v): a=(P[0][0]+(P[1][0]-P[0][0])*u,P[0][1]+(P[1][1]-P[0][1])*u);d=(P[3][0]+(P[2][0]-P[3][0])*u,P[3][1]+(P[2][1]-P[3][1])*u);return (a[0]+(d[0]-a[0])*v,a[1]+(d[1]-a[1])*v)
VX,VY=1120.,560.
GP=lambda X,Y,u:(VX+(X-VX)*u,VY+(Y-VY)*u)                          # X,Y: where it'd be at depth 1
LAMPEN=[(-10,1.55),(-10,.98),(-10,.64),(-10,.43),(-10,.295),(-10,.205),(-10,.145)]
def gasse(W=2300,H=1320):
    """down the street, along the water"""
    b=Bu(W,H);himmel(b,760,mond=(1500,190,64));r=random.Random(7);U=[3.4,1.9,1.18,.80,.56,.40,.29,.21,.155,.118]
    for S in(1,-1):
        for i in range(len(U)-1)[::-1]:
            u0,u1=U[i],U[i+1];X=-560 if S>0 else 2560;top=r.uniform(-760,-330) if S>0 else r.uniform(-420,-60);bo=1190 if S>0 else 1330;f=((N2,N3),(V2,V3),(T2,'#23637C'),('#2A2F6E','#3B4696'))[(i+(S<0))%4];d=min(1.,.25+u1*1.1);A_,B__=mix('#3A3F98',f[0],d),mix('#4A54B4',f[1],d)
            P=[GP(X,top,u1),GP(X,top,u0),GP(X,bo,u0),GP(X,bo,u1)];b.p(P,B__ if S<0 else A_);b.p([lerp4(P,0,0),lerp4(P,1,0),lerp4(P,1,.40),lerp4(P,0,.62)],A_ if S<0 else mix(A_,'#080A22',.42));q=GP(X,top-150,(u0+u1)/2);b.p([GP(X,top,u1),q,GP(X,top,u0)],mix(A_,'#080A22',.6));b.p([GP(X,top-30,u1),GP(X,top-30,u0),GP(X,top+26,u0),GP(X,top+26,u1)],mix(A_,'#080A22',.7))
            for fy in range(4):
                y0=top+130+fy*300
                if y0+170>bo-150: break
                for k in range(3):
                    a,e=(k+.24)/3.,(k+.74)/3.;ua,ue=1/((1-a)/u1+a/u0),1/((1-e)/u1+e/u0);fenster_(b,[GP(X,y0,ua),GP(X,y0,ue),GP(X,y0+170,ue),GP(X,y0+170,ua)],r.random()<.30,r)
            b.l([GP(X,top,u1),GP(X,bo,u1)],max(1.5,3.4*u1),mix('#080A22',A_,.3))
    # the ground, the edge, the water
    b.v([GP(-560,1190,.10),GP(-560,1190,3.4),GP(1180,1190,3.4),GP(1180,1190,.10)],'#3A50A8','#18225A',(0,VY),(0,H))
    for k in range(-4,9): X=-560+k*215;(X<=1180 and X>=-560) and b.l([GP(X,1190,.10),GP(X,1190,3.4)],3,'#101746',.7)
    u=3.
    while u>.11: b.l([GP(-560,1190,u),GP(1180,1190,u)],max(1.2,4*u),'#101746',.7);u*=.86
    b.p([GP(1180,1190,.10),GP(1180,1190,3.4),GP(1180,1330,3.4),GP(1180,1330,.10)],'#0C1236');b.v([GP(1180,1330,.10),GP(1180,1330,3.4),GP(2560,1330,3.4),GP(2560,1330,.10)],'#33509E','#0E1744',(0,VY),(0,H))
    for i in range(70): u=r.uniform(.13,1.7);X=r.uniform(1240,2500);w=r.uniform(40,170);b.p([GP(X-w,1330,u),GP(X,1326,u),GP(X+w,1330,u),GP(X,1336,u)],r.choice(('#6C90E0','#2A3F8A','#F5B544' if r.random()<.35 else '#4A6CC0')),.8)
    b.p([GP(1130,1190,.10),GP(1130,1190,3.4),GP(1190,1190,3.4),GP(1190,1190,.10)],'#5A78CC');M=[(GP(-560,1190,.118)),(GP(1180,1190,.118))];b.p([(VX-190,VY-60),(VX-60,VY-150),(VX+40,VY-70),(VX+150,VY-120),(VX+210,VY-30),(VX+210,VY+90),(VX-200,VY+78)],'#3A3F98');return b.fertig()
def kai(W=4600,H=1440):
    """the same street, from the water. y=1010 is where one stands"""
    b=Bu(W,H);himmel(b,700,mond=(3500,170,70));r=random.Random(11);x=-60
    while x<W:
        w=r.uniform(380,640);top=r.uniform(-60,190);f=((N2,N3),(V2,V3),(T2,'#23637C'),('#2A2F6E','#3B4696'))[int(x/100)%4];b.p([(x,top),(x+w,top),(x+w,900),(x,900)],f[0]);b.p([(x,top),(x+w*.62,top),(x+w*.20,900),(x,900)],mix(f[0],'#080A22',.38));b.p([(x-14,top),(x+w+14,top),(x+w+4,top+34),(x-4,top+34)],mix(f[0],'#080A22',.65))
        n=int(w//150);tu=r.randrange(n)
        for fy in range(3):
            y0=top+90+fy*250
            if y0>640: break
            for k in range(n):
                X=x+(k+.5)*w/n;y1=y0+150
                if y1>820: continue
                fenster_(b,[(X-38,y0),(X+38,y0),(X+38,y1),(X-38,y1)],r.random()<.32,r);b.p([(X-56,y1+18),(X+56,y1+18),(X+50,y1+34),(X-50,y1+34)],mix(f[1],'#FFFFFF',.06))
        X=x+(tu+.5)*w/n;b.p([(X-66,690),(X+66,690),(X+66,900),(X-66,900)],'#0C1034');b.p([(X-52,706),(X+52,706),(X+52,900),(X-52,900)],r.choice(('#7A2E4A','#2A6A6A','#8A5A2E')));b.p([(X-52,706),(X+4,706),(X-30,900),(X-52,900)],r.choice(('#4A1A36',)));b.p([(X-90,672),(X+90,672),(X+76,692),(X-76,692)],f[1])
        for _ in range(9):
            bx,by=r.uniform(x+20,x+w-70),r.uniform(top+60,860);b.p([(bx,by),(bx+46,by),(bx+46,by+16),(bx,by+16)],f[1],.55)
        b.l([(x,top),(x,900)],3.4);x+=w
    b.p([(0,896),(W,896),(W,940),(0,940)],'#3A50A8');b.p([(0,936),(W,936),(W,950),(0,950)],'#0C1236');b.v([(0,950),(W,950),(W,H),(0,H)],'#2A3C8C','#141C4E',(0,950),(0,1260))
    for i in range(int(W/64)):
        for j,(y0,y1) in enumerate(((958,998),(1002,1056),(1060,1136),(1140,1240),(1244,1372),(1376,1540))): k=1+j*.42;X=((i*96*k+(j%2)*48)-W*.2);b.p([(X,y0),(X+88*k,y0),(X+86*k,y1),(X+2*k,y1)],r.choice(('#2A3C8C','#24347C','#324698','#202E70')),.75)
    return b.fertig()
def rohr(W=2300,H=1300):
    """where the street's water goes"""
    b=Bu(W,H);b.p([(0,0),(W,0),(W,H),(0,H)],'#1D2A66');r=random.Random(3)
    for j in range(24):
        y=j*56-10
        for i in range(-1,24): x=i*112+(j%2)*56;b.p([(x+3,y+3),(x+108,y+3),(x+108,y+52),(x+3,y+52)],r.choice(('#22327A','#1D2A66','#283A88','#1A2458')))
    b.p([(0,0),(W,0),(W,120),(0,150)],'#0B0E28');b.p([(0,150),(W,120),(W,150),(0,184)],'#4A6CC0');b.p([(0,0),(620,0),(300,H),(0,H)],'#0B0E28',.45);X,Y,R_=1180,640,400
    k=[(X+R_*1.18*cos(a),Y+R_*1.18*sin(a)) for a in np.linspace(0,2*pi,60)];b.p(k,'#0A0C24')
    for i in range(22): a0,a1=2*pi*i/22+.015,2*pi*(i+1)/22-.015;b.p([(X+R_*q*cos(a),Y+R_*q*sin(a)) for q,a in((1.0,a0),(1.15,a0),(1.15,a1),(1.0,a1))],mix('#3E5AB4','#1A2458',.5+.5*sin(a0-.7)))
    b.p([(X+R_*.985*cos(a),Y+R_*.985*sin(a)) for a in np.linspace(0,2*pi,60)],'#05060F');b.p([(X+R_*.985*cos(a),Y+R_*.985*sin(a)) for a in np.linspace(pi*.52,pi*1.45,30)]+[(X-R_*.80*cos(a-pi)*-1*-1,Y+R_*.90*sin(a)) for a in np.linspace(pi*1.45,pi*.52,30)],'#1A2458',.8)
    # bent bars
    for u,k in((-250,-1),(-150,-1.6),(170,1.5),(270,1)): b.l([(X+u,Y-R_*.99*math.sqrt(max(0,1-(u/R_)**2))),(X+u+k*20,Y-60),(X+u+k*46,Y+60)],17,'#0A0C24');b.l([(X+u-4,Y-R_*.99*math.sqrt(max(0,1-(u/R_)**2))),(X+u+k*20-4,Y-60)],5,'#4A6CC0')
    b.p([(X-150,Y+R_*.9),(X+150,Y+R_*.9),(X+190,1090),(X-190,1090)],'#2A7488');b.p([(X-60,Y+R_*.9),(X+30,Y+R_*.9),(X+20,1090),(X-90,1090)],'#6CC4D0',.6);b.v([(0,1070),(W,1070),(W,H),(0,H)],'#2A4C94','#0C1236',(0,1070),(0,H))
    for i in range(60): x,y=r.uniform(0,W),r.uniform(1080,H);w=r.uniform(30,150);b.p([(x-w,y),(x,y-4),(x+w,y),(x,y+5)],r.choice(('#4A6CC0','#1A2458','#6C90E0')),.7)
    return b.fertig()
def tunnel(W=2200,H=1300):
    """further in"""
    b=Bu(W,H,'#05060F');X,Y=1100,600;r=random.Random(9);U=[2.6,1.9,1.4,1.03,.76,.56,.41,.30,.22]
    for i,(u0,u1) in enumerate(zip(U,U[1:])):
        for k in range(18):
            a0,a1=2*pi*k/18+(i%2)*.17+.012,2*pi*(k+1)/18+(i%2)*.17-.012;q=mix('#0B0E28',('#1C1440','#1D2A66','#241A50')[(k*5+i)%3],min(1,.25+.6*u1));q=mix(q,'#3A4FA8',.30*max(0,-sin((a0+a1)/2-.5))*min(1,u1+.3));b.p([(X+560*u0*cos(a0)*1.05,Y+520*u0*sin(a0)),(X+560*u0*cos(a1)*1.05,Y+520*u0*sin(a1)),(X+560*u1*1.03*cos(a1)*1.05,Y+520*u1*1.03*sin(a1)),(X+560*u1*1.03*cos(a0)*1.05,Y+520*u1*1.03*sin(a0))],q)
    b.p([(X-60,Y+96),(X+60,Y+96),(X+1100,H+100),(X-1100,H+100)],'#0E2A40');b.p([(X-26,Y+96),(X+26,Y+96),(X+470,H+100),(X-470,H+100)],'#184A62')
    for i in range(46): u=r.uniform(.12,1.4);x=r.uniform(-300,300);w=r.uniform(30,120);b.p([(X+(x-w)*u,Y+500*u),(X+x*u,Y+494*u),(X+(x+w)*u,Y+500*u),(X+x*u,Y+508*u)],r.choice(('#2A7488','#0E2A40','#4AA4B4')),.8)
    b.p([(X+124*cos(a),Y+114*sin(a)) for a in np.linspace(0,2*pi,40)],'#04040C');return b.fertig()
def nest(W=2600,H=1320):
    """what it wanted them for"""
    b=Bu(W,H,'#0C0A24');r=random.Random(12);b.v([(0,0),(W,0),(W,H),(0,H)],'#120C30','#3A2260',(0,0),(0,H))
    for j in range(20):
        y=j*62
        for i in range(-1,22): x=i*128+(j%2)*64;d=hypot((x-1300)/1200.,(y-760)/760.);b.p([(x+3,y+3),(x+124,y+3),(x+124,y+58),(x+3,y+58)],mix(mix('#6A3A6E','#1A1240',min(1,d)),r.choice(('#0C0A24','#7A4A7A')),.16),.8)
    for x0,x1 in((-60,300),(2300,2660)): b.p([(x0,0),(x1,0),(x1-(60 if x0<0 else 0),H),(x0,H)] if x0<0 else [(x0,0),(x1,0),(x1,H),(x0+60,H)],'#080616')
    b.p([(0,0),(W,0),(W,130),(2000,60),(1300,30),(600,64),(0,140)],'#080616');b.v([(0,1000),(700,960),(1300,948),(1900,962),(W,1000),(W,H),(0,H)],'#7A3E5C','#1C1238',(1300,950),(1300,H));b.p([(500,1010),(1300,986),(2100,1010),(1900,1090),(1300,1120),(700,1086)],'#B8643E',.55)
    # rags and straw
    for i in range(90): a=r.uniform(pi*1.0,2*pi);x,y=1300+r.uniform(460,560)*cos(a)*1.25,1060+110*sin(a);w=r.uniform(50,130);k=r.uniform(-.5,.5);b.p([(x-w,y-w*k),(x+w,y+w*k),(x+w*.9,y+w*k+15),(x-w*.9,y-w*k+13)],r.choice(('#5A3A78','#8A4A6A','#3A2A60','#B8743E')),1.,2.)
    return b.fertig()
def dach(W=2600,H=1300):
    """from above one sees how many there are"""
    b=Bu(W,H);himmel(b,760,'#0A0C2A','#4A3C9C',mond=(2000,240,120));r=random.Random(21)
    for row in range(6):
        y=610+row*120;s=.45+row*.26;x=-100
        while x<W+100:
            w=r.uniform(120,240)*s;h=r.uniform(90,230)*s;f=mix('#3A3F98',(N1,V1,N2,'#101844')[r.randrange(4)],min(1.,.25+row*.17));b.p([(x,y-h),(x+w,y-h),(x+w,H),(x,H)],f);b.p([(x-8*s,y-h),(x+w*.5,y-h-r.uniform(30,80)*s),(x+w+8*s,y-h)],mix(f,'#080A22',.5));b.p([(x+w*.62,y-h),(x+w,y-h),(x+w,H),(x+w*.8,H)],mix(f,'#6C90E0',.16))
            for fy in range(4):
                for k in range(2): fx,yy=x+w*(.18+.4*k),y-h+24*s+fy*46*s;b.p([(fx,yy),(fx+22*s,yy),(fx+22*s,yy+28*s),(fx,yy+28*s)],WARM if r.random()<.16 else mix(f,'#080A22',.45))
            x+=w+r.uniform(0,16)*s
    return b.fertig()
if __name__=='__main__':
    for n in sys.argv[1:]: im=globals()[n]();np.save(OUT+'l_'+n+'.npy',im);cv2.imwrite(f'/tmp/l_{n}.jpg',cv2.resize(im,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA)[...,::-1]);print(n,im.shape,flush=True)
