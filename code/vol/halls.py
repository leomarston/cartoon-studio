"""halls.py: painted places for the chase. A long hall that can run past for ever, the same hall from the front, and its end"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ink')]
from ink import *
T='/home/claude/test/';H=1080
class Paint:
    """like room.py, for any width"""
    def __init__(s,W,seed=0): s.W=W;s.sd=seed;s.X,s.Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));s.ex=(s.f(3,90,90)-.5)*9;s.ey=(s.f(4,90,90)-.5)*9;s.I=np.zeros((H,W,3),np.float32)
    def f(s,seed,sx,sy,o=3):
        R=np.random.RandomState(seed+s.sd*50);A=np.zeros((H,s.W),np.float32);a=1.;t=0
        for i in range(o): A+=a*cv2.resize(R.rand(max(3,int(H/sy)+3),max(3,int(s.W/sx)+3)).astype(np.float32),(s.W,H),interpolation=cv2.INTER_CUBIC);t+=a;a*=.5;sx/=2.2;sy/=2.2
        A/=t;return np.clip(.5+(A-A.mean())/(A.std()*4.5),0,1)
    def m(s,*Ps,soft=1.,rough=1.):
        S=skia.Surface(s.W,H);c=S.getCanvas();c.clear(0);[c.drawPath(topath(np.array(P,float)),skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)) for P in Ps];m=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,3]
        if rough: m=cv2.remap(m,s.X+s.ex*rough,s.Y+s.ey*rough,cv2.INTER_LINEAR)
        return cv2.GaussianBlur(m,(0,0),soft).astype(np.float32)/255.
    def lay(s,m,col,tex=None,k=.12):
        c=np.array(rgb(col)[::-1],np.float32)[None,None]
        if tex is not None: c=c*(1+(tex[...,None]-.5)*2*k)
        s.I+=(c-s.I)*m[...,None]
    def out(s): return np.clip(s.I*(1+(s.f(14,30,30,2)[...,None]-.5)*.06),0,255).astype(np.uint8)
R4=lambda x,y,w,h:[(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
WC,FC,SK,DO,RU_,RG='#2E505C','#46394F','#4F7274','#5B3F3E','#7C3440','#B98A4A'
def strip(L=3600,ov=360,HZ=700):
    """the hall from the side: wall, doors, pictures, a red runner. Ends where it begins"""
    P=Paint(L+ov,1);b1,b2,b3=P.f(11,520,140),P.f(12,90,360),P.f(13,900,44,4);one=np.ones((H,P.W),np.float32);P.lay(one,WC,b2,.16)
    for i in range((L+ov)//180): P.lay(P.m(R4(i*180,-20,88,HZ),soft=2.)*.35,'#264551',b2)
    P.lay(P.m(R4(-20,-20,P.W+40,130),soft=40.,rough=0)*.7,'#1B303B')
    def door(x): P.lay(P.m(R4(x-26,110,322,HZ-110)),'#3E5A60',b1);P.lay(P.m(R4(x,136,270,HZ-136)),DO,b2,.2);[P.lay(P.m(R4(x+a,y,w,h))*.8,'#46302F',b1) for a,y,w,h in((34,176,90,190),(148,176,90,190),(34,410,90,220),(148,410,90,220))];P.lay(P.m([(x+238+11*cos(t),408+11*sin(t)) for t in np.linspace(0,2*pi,18)],rough=.3),'#D8A94E')
    def pic(x,y,w,h,r,c1,c2):
        q=lambda W_,H_,d=0:[(x+d+a*cos(r)-b*sin(r),y+d+a*sin(r)+b*cos(r)) for a,b in((-W_,-H_),(W_,-H_),(W_,H_),(-W_,H_))];P.lay(P.m(q(w,h,9))*.8,'#1C313B');P.lay(P.m(q(w,h)),'#7A5E45',b2,.2);P.lay(P.m(q(w-20,h-20)),c1,b1);P.lay(P.m([(x-w*.6,y+h*.6),(x-w*.2,y-h*.1),(x+w*.1,y+h*.2),(x+w*.4,y-h*.3),(x+w*.7,y+h*.6)])*.8,c2,b1)
    def moon(x):
        for a,b in((0,0),(1,0),(0,1),(1,1)): x0=x+a*150-b*50;y0=120+b*176;P.lay(P.m([(x0,y0),(x0+130,y0),(x0+84,y0+156),(x0-46,y0+156)],soft=4.)*.55,'#7FB2AE',b1)
    door(520);pic(1080,300,84,104,.05,'#446C6C','#2C4A52');pic(1300,330,60,74,-.04,'#6A5A6C','#43364C');moon(1560);door(2060);pic(2620,290,110,82,-.03,'#7A6A58','#4F4340');moon(2900);pic(3330,310,70,96,.06,'#446C6C','#2C4A52')
    P.lay(P.m(R4(-20,HZ-58,P.W+40,60),rough=.5),SK,b3);P.lay(P.m(R4(-20,HZ-6,P.W+40,14),soft=2.,rough=.4)*.85,'#1A2933')
    fl=P.m(R4(-20,HZ+4,P.W+40,500),rough=.3);P.lay(fl,FC,b3,.34);P.lay(fl*np.clip((P.Y-HZ)/400.,0,1)*.55,'#2C2438',b3)
    for y in(HZ+30,HZ+66,HZ+330): P.lay(P.m(R4(-20,y,P.W+40,4),soft=1.4,rough=.6)*.6,'#251D30')
    for i in range(0,P.W//300): P.lay(P.m([(i*300+90,HZ+4),(i*300+95,HZ+4),(i*300+80,HZ+66),(i*300+72,HZ+66)])*.6,'#251D30')
    y0,y1=HZ+104,HZ+292;P.lay(P.m(R4(-20,y0,P.W+40,y1-y0),soft=1.5,rough=.6),RU_,b3,.22);[P.lay(P.m(R4(-20,y,P.W+40,h),rough=.6),RG,b3,.2) for y,h in((y0+14,8),(y1-26,12))]
    n=L//240
    for i in range(-1,n+3): x=i*240;ym=(y0+y1)/2;P.lay(P.m([(x+60,ym-50),(x+128,ym),(x+36,ym+54),(x-40,ym)])*.9,'#B5524A',b3);P.lay(P.m([(x+52,ym-24),(x+86,ym),(x+40,ym+26),(x+2,ym)])*.9,RG,b3)
    P.lay(P.m([(x,H+30) if i in(0,) else (x,y) for i,(x,y) in enumerate(((-20,y1+4),(P.W+20,y1+4),(P.W+20,y1+20),(-20,y1+20)))],soft=5.)*.0,'#1A1324')
    I=P.I;a=np.linspace(0,1,ov,dtype=np.float32)[None,:,None];I[:,:ov]=I[:,:ov]*a+I[:,L:L+ov]*(1-a);P.I=I[:,:L];P.W=L;P.X=P.X[:,:L];return P.out()
def end():
    """where the hall stops: a wall with a bookcase, and somebody has left a pile of books lying there like a ramp"""
    HZ=700;P=Paint(1920,2);b1,b2,b3=P.f(11,520,140),P.f(12,90,360),P.f(13,900,44,4);one=np.ones((H,1920),np.float32);P.lay(one,WC,b2,.16)
    for i in range(8): P.lay(P.m(R4(i*180,-20,88,HZ),soft=2.)*.35,'#264551',b2)
    P.lay(P.m(R4(-20,-20,1980,130),soft=40.,rough=0)*.7,'#1B303B')
    for a,b in((0,0),(1,0),(0,1),(1,1)): x0=250+a*160-b*54;y0=120+b*186;P.lay(P.m([(x0,y0),(x0+140,y0),(x0+90,y0+166),(x0-50,y0+166)],soft=4.)*.55,'#7FB2AE',b1)
    P.lay(P.m(R4(-20,HZ-58,1960,60),rough=.5),SK,b3);P.lay(P.m(R4(-20,HZ-6,1960,14),soft=2.,rough=.4)*.85,'#1A2933')
    fl=P.m(R4(-20,HZ+4,1960,500),rough=.3);P.lay(fl,FC,b3,.34);P.lay(fl*np.clip((P.Y-HZ)/400.,0,1)*.55,'#2C2438',b3);[P.lay(P.m(R4(-20,y,1960,4),soft=1.4,rough=.6)*.6,'#251D30') for y in(HZ+30,HZ+66,HZ+330)]
    y0,y1=HZ+104,HZ+292;P.lay(P.m([(-20,y0),(1010,y0),(980,y1),(-20,y1)],soft=1.5,rough=.6),RU_,b3,.22);[P.lay(P.m([(-20,y),(990,y),(988,y+h),(-20,y+h)],rough=.6),RG,b3,.2) for y,h in((y0+14,8),(y1-26,12))]
    for i in range(0,4): x=i*240+60;ym=(y0+y1)/2;P.lay(P.m([(x+60,ym-50),(x+128,ym),(x+36,ym+54),(x-40,ym)])*.9,'#B5524A',b3);P.lay(P.m([(x+52,ym-24),(x+86,ym),(x+40,ym+26),(x+2,ym)])*.9,RG,b3)
    P.lay(P.m(R4(1290,40,600,HZ+20),rough=.8),'#4A3334',b2,.2);R=random.Random(4);CO=['#6B4A5E','#3F6B6B','#8A5A44','#58607E','#7C3F45','#6E7450','#8A7A5C']
    for k in range(4):
        ys=66+k*168;P.lay(P.m(R4(1316,ys,548,140),rough=.7),'#241A24',b1);x=1326
        while x<1836: w=R.randint(20,46);h=R.randint(88,128);P.lay(P.m(R4(x,ys+140-h,w-3,h),rough=.5)*.95,R.choice(CO),b2,.25);x+=w+(R.random()<.12)*50
    v=1-.40*np.clip(((P.X-960)/1180)**2+((P.Y-560)/760)**2-.25,0,1);P.I*=v[...,None];return P.out()
if __name__=='__main__':
    os.makedirs(T,exist_ok=True);cv2.imwrite(T+'strip.png',strip());cv2.imwrite(T+'end.png',end());a=cv2.imread(T+'strip.png');b=cv2.imread(T+'end.png');cv2.imwrite('/tmp/h.jpg',np.vstack([cv2.resize(a,(1440,432),interpolation=3),cv2.resize(b,(1440,810),interpolation=3)]),[1,90])
