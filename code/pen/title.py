"""title.py: two and a half seconds, always the same. Under the sofa, dark. 60 pictures: the eyes at 8, the button at 18, the lamp at 28, all of them at 40.
python3 title.py 0 8 .. -> /tmp/ti.jpg; 'all' -> /home/claude/test/title.mp4"""
from remote import *
import remote
# letters, by hand: strokes with points, drawn with a broad pen. (0,0) bottom left, 100 high
LT=dict(U=[[(0,-100),(4,-34),(26,0),(56,-6),(66,-40),(68,-102)]],N=[[(2,2),(0,-98,0),(58,-2,0),(62,-102)]],D=[[(4,-100),(2,0)],[(-8,-98),(34,-96),(66,-62),(58,-18),(26,2),(-6,0)]],E=[[(58,-100),(2,-96,0),(0,-2,0),(62,-4)],[(2,-52),(46,-54)]],R=[[(2,2),(0,-100)],[(-6,-98),(38,-100),(58,-76),(40,-52),(4,-48)],[(22,-50),(66,2)]],T=[[(-6,-98),(70,-102)],[(32,-100),(34,2)]],H=[[(0,-102),(2,2)],[(62,-100),(60,2)],[(0,-50),(62,-54)]],S=[[(60,-88),(34,-104),(6,-86),(14,-60),(46,-46),(60,-22),(36,2),(2,-10)]],O=[[(34,-102),(4,-76),(4,-26),(32,2),(64,-22),(66,-74),(40,-102)]],F=[[(60,-102),(2,-98,0),(0,2)],[(2,-52),(44,-54)]],A=[[(-4,2),(30,-104,0),(68,2)],[(8,-34),(54,-36)]])
ADV=dict(U=88,N=86,D=88,E=80,R=84,T=78,H=84,S=80,O=90,F=64,A=84)
def word(I,s,x,y,k,c_,w,u=1.,seed=1):
    R=random.Random(seed)
    for i,ch in enumerate(s):
        if ch==' ': x+=54*k;continue
        v=max(0.,min(1.,u*len(s)*1.3-i*1.0));dy=(1-EASE['pop'](v))*46*k if v<1 else 0;a=R.uniform(-.06,.06);jy=R.uniform(-5,5)*k
        if v>0:
            for st in LT[ch]: P=[(x+p[0]*k*cos(a)-p[1]*k*sin(a),y+jy+dy+p[0]*k*sin(a)+p[1]*k*cos(a))+tuple(p[2:]) for p in st];I.line(P,w*(.55+.45*v),(.8,.55),c_,wob=1.1,var=.16)
        x+=ADV[ch]*k
def width(s,k): return sum(54 if ch==' ' else ADV[ch] for ch in s)*k
Ft=CouchF([(0,dict(sk='sitz',arms='schoss',q=dict(lid=(-1.2,-1.2),mouth='flat',px=0,py=2,brow=(-14,-14),pr=6.))),(16,dict(sk='sitz',q=dict(lid=(-1.2,-1.2),mouth='flat',px=30,py=6,brow=(-14,-14),pr=6.)),3,'lin'),(24,dict(sk='sitz',q=dict(lid=(-1.2,-1.2),mouth='flat',px=0,py=4,brow=(-14,-14),pr=6.)),3,'lin'),(28,dict(sk='hoch',neck=(0,-352),q=dict(lid=(.98,.98),mouth='grit',brow=(4,4),ear='low')),2,'lin'),(35,dict(sk='sitz',rot=-3,q=dict(lid=(.5,.1),mouth='flat',brow=(-2,-10))),5,'soft'),(42,dict(sk='lass',neck=(0,-280),q=dict(lid=(.16,.16),mouth='smirk',brow=(-8,-8))),8,'pop')])
Mt=Mote([(0,Ms(l=1.1,r=1.1,btn=(-6.,-6.,0.))),(28,Ms(h=1.16,wb=.84,sp=2.3,l=0.,r=0.,ear=1.,btn=(0.,0.,0.)),2,'lin'),(34,Ms(h=.94,l=.5,r=.5,ear=.2,btn=(-14.,4.,-4.)),6,'pop'),(42,Ms(l=1.1,r=1.1,ear=-.2,btn=(-4.,-6.,2.)),7,'pop')],x=lambda t:0.,y=lambda t:0.)
def ready_t():
    remote.ready() if 0 else None
    b=cv2.imread(T_+'under_full.png');Y,X=np.mgrid[0:H,0:W].astype(np.float32);d=np.sqrt(((X-960)/1000)**2+((Y-560)/620)**2);remote.BGR=b;remote.GLOW=cv2.GaussianBlur(np.clip(.26+.40*(d<.98)+.34*(d<.66),0,1).astype(np.float32),(0,0),3.);remote.FLOORM=(Y>628).astype(np.float32)*.6;Ft.run(0,64);Mt.run(0,64)
NAME=False                                                      # no writing anywhere, says the owner. True: the name on the wall
FT_,MT_=(640,836),(1290,822)
def frame(t):
    if t<28:
        o=np.clip(np.array([20,13,11],np.float32)+GRN[...,None]*2.,0,255).astype(np.uint8).copy()
        def g(c):
            p_=skia.Paint(AntiAlias=True,Color=col('#E9E5D6'));k_=skia.Paint(AntiAlias=True,Color=col('#0B090C'));q=Ft.S[t]['q']
            if t>=8 and t not in(21,22):
                u=min(1.,(t-7)/2.);nx,ny=FT_[0],FT_[1]-318*.92
                for ex,a in((-42,43),(44,41)): c.drawOval(skia.Rect.MakeXYWH(nx+(ex-a)*.92,ny+(-206-46*u)*.92,2*a*.92,92*u*.92),p_);c.drawCircle(nx+(ex+q['px']*.9)*.92,ny-202*.92,6.6,k_) if u==1 else None
            if t>=18:
                u=min(1.,(t-17)/3.);x,y=MT_[0]-4*1.22,MT_[1]-112*1.22;I=Pen(c,4.,2);I.fill([(x+53*u*cos(b),y+60*u*sin(b)) for b in np.linspace(0,2*pi,18,endpoint=False)],'#6E5220');[c.drawOval(skia.Rect.MakeXYWH(x+dx-9,y-25*u,18,46*u),k_) for dx in(-20,18)];I.line([(x+40*cos(b),y+46*sin(b)) for b in np.linspace(3.6,4.8,8)],4.,(.2,.2),'#D8A446')
        return put(o,lay(g),1.,1.,m=1.)
    u=[.95,.45,1.15,1.][min(3,t-28)];w=WARM*u;am=AMB*(.9+.7*u)+WARM*.17*u;blink=1.2 if t in(28,) else kv([(29,-.3),(36,.1),(41,.42)],t);q=dict(lid=blink,on=1.,px=0,py=4,br=sin(t*.2));cam=(1.05-.05*sm(28,60,t),960,560)
    fc=lay(lambda c:crofront(c,960,824,.92,**q),cam);fb=lay(lambda c:(c.translate(0,18),bench(c)),cam);ff=lay(lambda c:Ft.draw(c,t,*FT_,.92),cam);fm=lay(lambda c:Mt.draw(c,t,1.22,at=MT_),cam);o=room(cam,w*.95,[fc],amb=AMB*1.1)
    def tx(c):                                                   # the name is on the wall, where his light falls
        I=Pen(c,9.,7)
        for n,k,x,y,w_,a_,b_ in(('UNDER THE',1.22,862,238,24,29,36),('SOFA',1.95,1196,462,36,34,40)): word(I,n,x+8,y+9,k,'#3A2A1E',w_+1,lin(a_,b_,t),4);word(I,n,x,y,k,'#F6EBD0',w_,lin(a_,b_,t),4)
    if NAME: o=put(o,lay(tx,cam),1.,1.,m=1.)
    o=put(o,fc,w,AMB*(1.+.6*u),m=.60)
    for a,e in((fb,(0,8)),(ff,(-62,12)),(fm,(56,12))): s_=cv2.warpAffine(a[...,3],np.float32([[1,0,e[0]],[0,1,e[1]]]),(W,H));rim=np.clip(a[...,3].astype(np.float32)-s_,0,255)/255.;o=put(o,a,w*1.2,am*1.6,m=rim)
    return o
if __name__=='__main__':
    ready_t()
    if sys.argv[1]=='all':
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','11','-pix_fmt','yuv420p',T_+'title.mp4'],stdin=subprocess.PIPE)
        for t in range(60): p.stdin.write(np.ascontiguousarray(frame(t)).tobytes())
        p.stdin.close();p.wait()
    else:
        R_=[]
        for d in map(int,sys.argv[1:]): a=cv2.resize(np.ascontiguousarray(frame(d)),(640,360),interpolation=3);cv2.putText(a,str(d),(8,22),0,.6,(90,90,255),2,16);R_.append(a)
        while len(R_)%3: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/ti.jpg',np.vstack([np.hstack(R_[i:i+3]) for i in range(0,len(R_),3)]),[1,90])
