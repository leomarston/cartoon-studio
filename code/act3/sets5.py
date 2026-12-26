"""two houses that look at each other. One smells of onions, the other one of vanilla"""
from sets import *
from sets3 import cached
from sets2 import back as kback
HX,HZ0,HZ1=330.,260.,-460.                                 # the walls stand at x=+-330, from z=260 back to -460
WZ,WY0,WY1,WW=-100.,214.,372.,150.                         # the window: where on the wall, sill, top, width
def house(kind):
    w,h=int((HZ0-HZ1)*S),int(760*S); P=Pt(w,h,31 if kind=='a' else 47); rng=np.random.default_rng(5 if kind=='a' else 8); wx=(HZ0-WZ)*S; X=lambda z:z  # x on the wall runs away from the camera
    y=lambda q:h-q*S
    if kind=='a':
        P.fill(R(0,0,w,h),'#c9824e','#8d4a4a',tex=.08); bricks(P,0,0,w,h,('#d99a62','#a55c44','#bd7450','#8a4a44'),rng,n=330); stains(P,rng,5)
        fr,fr2,dr,dr2='#e8cfa0','#a8826a','#2f6a5c','#1f3f48'
    else:
        P.fill(R(0,0,w,h),'#f0c8c0','#b487a6',tex=.05); stains(P,rng,3)
        for i in range(9): P.fill(R(i*w/9,0,w/18,h),'#f8dcd0',a=.35,tex=.04)
        fr,fr2,dr,dr2='#fdf4ea','#c8a8c0','#5ab0a8','#2f6a7c'
    P.fill(R(0,0,w,50),fr,fr2,tex=.05,line=3.4); P.fill(R(0,50,w,16),'#1c1430',a=.4)
    for x in range(16,w,74): P.fill(R(x,22,38,30) if kind=='a' else [(x+19+20*math.cos(a),30+20*math.sin(a)) for a in np.linspace(0,3.14,9)],fr2,line=2)
    P.fill(R(0,y(196),w,18),fr,fr2,tex=.04,line=2.6); P.fill(R(0,y(196)+18,w,12),'#1c1430',a=.35)
    # smaller windows left and right and above
    for zx,yy,lit in((.12,372,1),(.80,372,0),(.15,640,0),(.46,640,0),(.78,640,1)): window(P,w*zx,y(yy),190,300,lit,fr,fr2,rng=rng)
    # the big one: a hole
    x0,x1=wx-WW/2*S,wx+WW/2*S; a_,b_=y(WY1),y(WY0)
    top=[(x0-26,a_-26),(x1+26,a_-26)] if kind=='a' else [(x0-26,a_-10)]+[(wx+(x1-x0+52)/2*math.cos(t),a_-6-86*math.sin(t)) for t in np.linspace(3.1,.04,11)]+[(x1+26,a_-10)]
    P.fill(top+[(x1+26,b_+10),(x0-26,b_+10)],fr,fr2,tex=.05,line=3.6)
    # the door under it, up three steps
    dx=wx-86*S*.5; dw=86*S; dt=y(168); P.fill(R(dx-22,dt-24,dw+44,h-dt+24),fr,fr2,tex=.05,line=3.4); P.fill(R(dx,dt,dw,h-dt),dr,dr2,tex=.06,line=3.4)
    if kind=='a':
        for yy in(24,170): [P.fill(R(dx+k,dt+yy,70,120),'#1c1430',a=.25,line=2.2) for k in(24,dw-94)]
        P.fill([(dx+dw-26+9*math.cos(a),dt+190+9*math.sin(a)) for a in np.linspace(0,5.7,9)],'#f0c860',line=2)
        for bx in(.10,.72):                                     # onions on a string, a barrel, a bench
            q=w*bx
            for i in range(6): P.fill([(q+(i%2)*26+18*math.cos(a),y(150)+i*30+17*math.sin(a)) for a in np.linspace(0,5.8,10)],'#e8b060','#a8604a',line=2.2)
        P.fill(R(w*.80,h-190,150,190),'#8a5a3c','#4e3440',tex=.08,line=3.2); [P.fill(R(w*.80-4,h-190+k,158,16),'#5a5470','#38324e',line=2.2) for k in(26,136)]
    else:
        P.fill([(dx+dw/2+66*math.cos(a),dt+120+66*math.sin(a)) for a in np.linspace(0,6.1,16)],'#fbe9b8','#e8b890',tex=.03,line=2.8); P.line([(dx+dw/2,dt+54),(dx+dw/2,dt+186)],3,dr2); P.line([(dx+dw/2-66,dt+120),(dx+dw/2+66,dt+120)],3,dr2); P.fill([(dx+dw-24+9*math.cos(a),dt+250+9*math.sin(a)) for a in np.linspace(0,5.7,9)],'#fdf4ea',line=2)
        aw=dt-70; n=8                                           # a little striped roof over the door
        for i in range(n): xa=dx-60+i*(dw+120)/n; ww=(dw+120)/n; P.fill([(xa+10*(1 if i<n/2 else -1)*0,aw,1),(xa+ww,aw,1),(xa+ww,aw+70,1),(xa+ww/2,aw+92),(xa,aw+70,1)],'#e8687a' if i%2==0 else '#fdf4ea','#a8486a' if i%2==0 else '#c8b0c0',tex=.04,line=2.4)
        for bx in(.10,.80): P.fill([(w*bx,h-150),(w*bx+150,h-150),(w*bx+124,h),(w*bx+26,h)],'#5ab0a8','#2f6a7c',tex=.05,line=3); [P.fill([(w*bx+75+rng.uniform(-70,70)+34*math.cos(a),h-190+rng.uniform(-40,30)+30*math.sin(a)) for a in np.linspace(0,5.6,8)],('#e8687a','#7aa86a','#fbe9b8')[i%3],'#8a4a6a' if i%3==0 else '#4a6a5c' if i%3==1 else '#c89a7a',line=2) for i in range(9)]
    for i in range(3): P.fill(R(dx-40-i*16,h-20*(3-i),dw+80+i*32,22),fr2,'#6b5872',tex=.05,line=2.6)
    P.air(w/2,h,w*.8,200,'#1a1230',.36); o=P.out(); yy,xx=int(a_),int(b_); o[yy:xx,int(x0):int(x1)]=0      # look in
    m=cv2.copyMakeBorder(np.zeros((xx-yy-8,int(x1)-int(x0)-8),np.uint8),4,4,4,4,cv2.BORDER_CONSTANT,value=255); s=o[yy:xx,int(x0):int(x1)]; s[m>0]=(28,20,36,255); return o
def roomb():
    """the other kitchen: everything pale, everything in rows"""
    w,h=1500,900; P=Pt(w,h,71); P.fill(R(0,0,w,h),'#f6d8d4','#d8a8b8',tex=.04)
    for i in range(0,w,60):
        for j in range(500,h,60): P.fill(R(i+2,j+2,56,56),'#fdf0ea' if (i//60+j//60)%2 else '#8fd0c4','#d8c0c8' if (i//60+j//60)%2 else '#5a98a0',tex=.04)
    for y in(170,350):
        P.fill(R(60,y,w-120,20),'#fdf4ea','#c8a8b8',line=3)
        for i in range(12):
            x=110+i*112; k=(i+y)%4
            if k==0: P.fill(R(x,y-84,62,84),'#fdf4ea','#d0b0c0',line=2.6); P.fill(R(x+6,y-58,50,58),('#e8687a','#8fd0c4','#f2c063')[i%3],line=1.6); P.fill(R(x-4,y-98,70,16),'#e8687a','#a8486a',line=2.4)
            elif k==1: P.fill([(x,y),(x+8,y-40),(x+70,y-40),(x+78,y)],'#e8687a','#a8486a',line=2.6); P.fill([(x+39+44*math.cos(a),y-46+30*math.sin(a)) for a in np.linspace(3.14,6.28,9)],'#fdf4ea','#e8c8c8',line=2.4); P.fill([(x+39+9*math.cos(a),y-82+9*math.sin(a)) for a in np.linspace(0,5.8,8)],'#c8405a',line=2)
            elif k==2: P.fill([(x+6,y),(x,y-60),(x+66,y-60),(x+60,y)],'#8fd0c4','#4a98a0',line=2.6)
            else: [P.fill([(x+36+(30-j*8)*math.cos(a),y-14-j*20+12*math.sin(a)) for a in np.linspace(0,5.9,10)],('#fbe9b8','#f0b0b8','#fdf4ea')[j],line=2.2) for j in range(3)]
    return P.out()
def pair(cam,z=0.):
    """the two of them, and the street running away between"""
    d=street(cam,z0=-460,trees=False,seg=9).astype(np.float32); q=[]
    for sd,k in((-1,'a'),(1,'b')):
        im=cached('hs5'+k,lambda:house(k)); hh=760.; rm=cached('hk5a',lambda:kback()) if k=='a' else cached('hk5b',roomb); q.append((abs(sd*HX-cam.p[0]),sd,k,im,rm))
    Rd=road()
    for i in range(5): q4=Rd.shape[0]//4; hang(d,cam,'rd5%d'%(i%4),Rd[(3-i%4)*q4:(4-i%4)*q4],(-HX-60,0,-460+i*300),(2*HX+120,0,0),(0,0,300))
    for _,sd,k,im,rm in sorted(q,key=lambda t:-t[0]):
        X=sd*HX; B_=np.zeros((8,8,4),np.uint8); B_[:]=(74,44,66,255) if sd<0 else (150,104,136,255); hang(d,cam,'rb5'+k,B_,(X+sd*230,700,WZ+(620 if sd<0 else -620)),(0,0,-1240 if sd<0 else 1240),(0,-640,0)); hang(d,cam,'rm5'+k,rm,(X+sd*190,WY1+70,WZ+(260 if sd<0 else -260)),(0,0,-520 if sd<0 else 520),(0,-300,0)); hang(d,cam,'hs5'+k,im,(X,760,HZ0),(0,0,HZ1-HZ0),(0,-760,0))
    return np.clip(d,0,255).astype(np.uint8)
if __name__=='__main__':
    import time; from model import Cam
    T=[]
    for c in(Cam((0,150,330),(0,230,-300),58),Cam((60,250,-100),(-330,290,-100),44),Cam((-60,250,-100),(330,290,-100),44),Cam((0,40,120),(40,180,-300),66,roll=5)): t=time.time(); T.append(cv2.resize(pair(c),(960,540),interpolation=cv2.INTER_AREA)); print(time.time()-t)
    cv2.imwrite('/tmp/s5.jpg',cv2.cvtColor(np.vstack([np.hstack(T[:2]),np.hstack(T[2:])]),cv2.COLOR_RGB2BGR),[1,90])
