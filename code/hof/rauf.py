"""rauf.py: one scuffle, three cuts. python3 rauf.py 480 a:0 a:12 ... -> /tmp/fa.jpg; 'all' -> /home/claude/test/rauf.mp4
He wants his car. She has the door"""
from platz import *
from anim import *
import subprocess
BO.PAL.update(PH);OUT='/home/claude/test/'
def ein(a,b,u):
    if isinstance(a,(int,float)) and isinstance(b,(int,float)): return a+(b-a)*u
    if isinstance(a,dict): return {k:ein(a.get(k,b.get(k)),b.get(k,a.get(k)),u) for k in {**a,**b}}
    if isinstance(a,(tuple,list,np.ndarray)): return tuple(ein(p,q,u) for p,q in zip(a,b))
    return a if u<.5 else b
so=lambda u:u*u*(3-2*u);re=lambda u:u**2.3;ra=lambda u:1-(1-u)**2.6;li=lambda u:u
def spur(K,f):
    """[(frame, pose, how it gets there)]"""
    K=[(*k,li) if len(k)==2 else k for k in K]
    if f<=K[0][0]: return K[0][1]
    for (a,A,_),(b,B_,e) in zip(K,K[1:]):
        if a<=f<=b: return ein(A,B_,e((f-a)/(b-a)))
    return K[-1][1]
two=lambda f:f//2*2
def LK(lw=4.4,rim=.62,l=(-.6,.70,.30),gr=0.,thr=.16): k=Look(BO.PAL,lw=lw,light=l,thr=thr,rim=((.75,.35,-.5),rim,'#8d8a70',.7),ground=gr);return k
def bildn(cam,m,fx=None,sh=(0,0),lw=4.4,bg=None,gr=0.,l=(-.6,.70,.30),thr=.16): im,cel,T=comp(platz(cam) if bg is None else bg,m,cam,LK(lw,l=l,gr=gr,thr=thr),(.55,.52,.60));im=lay(im,fx) if fx is not None else im;return grade(im,sh,.36)
def welt(q,z=0.,x=0.,y=0.,gier=0.):
    """a pose drawn facing +z round the origin, put somewhere in the yard and turned"""
    Ry=rot(gier,0,0);o=dict(q)
    for k in('root','Rh','Lh','Ra','La'): o[k]=tuple(Ry@V(q[k])+V(x,y,z))
    for k in('Rf','Lf','Rp','Lp'): o[k]=tuple(Ry@V(q[k]))
    for k in('pel','che','hea'): o[k]=(q[k][0]+gier,*q[k][1:])
    for k in('Rft','Lft'): o[k]=(q[k][0]+gier,*q[k][1:])
    return o
K_=lambda **k:{**DK,**k}
def lauf(ph):
    """the boar at a run: leaning, fists swinging, the ground gives a bit every time"""
    s,c=math.sin(ph),math.cos(ph);fu=lambda s,c,x:((x,17+max(0,s)*44,78*c+10),(-10*x/abs(x),0 if s<=0 else 30*s,0));(ra_,rf),(la_,lf)=fu(s,c,-32),fu(-s,-c,32);return K_(root=(0,104+10*abs(s),0),pel=(9*c,14,0),che=(-13*c,34,5*s),hea=(4*c,4,0),Ra=ra_,La=la_,Rft=rf,Lft=lf,Rh=(-96,92+26*c*-1,20-86*c),Lh=(96,92+26*c,20+86*c),Rf=(0,-.6,.6),Lf=(0,-.6,.6),maul=16+8*abs(c),face=dict(open=.55,brow=1))
SPR1=K_(root=(0,150,0),pel=(24,10,0),che=(26,14,0),hea=(-30,6,0),Rh=(-70,280,-50),Rel=(-1,.1,-.4),Lh=(96,170,90),Lel=(1,-.3,-.4),Rf=(0,.8,-.4),Lf=(.2,.1,1),Lk='offen',Lp=(0,-1,.3),Ra=(-40,96,-60),La=(44,78,40),Rft=(-10,50,0),Lft=(14,-14,0),maul=30,schR=1.,face=dict(open=.8,brow=1))
SCHL=K_(root=(0,104,0),pel=(-22,20,0),che=(-34,34,-4),hea=(30,0,0),Rh=(6,112,150),Rel=(-1,.2,-.2),Rf=(.1,-.1,1),Rp=(1,-.2,0),Lh=(104,120,-46),Lel=(1,0,-.6),Ra=(-40,17,-66),La=(38,17,46),Rft=(-20,26,0),maul=36,schR=.7,face=dict(open=.9,brow=1))
H_=lambda **k:{**DH,**k}
def mit_tuer(q,o,Rt,m,beule=0.):
    """hands on the back of the door. o, Rt: the door in the world; its front is +z"""
    b=lambda x,y,z:V(o)+Rt@V(x,y,z);d=-Rt[:,2]*-1.;q=dict(q);q.update(Rh=tuple(b(33,-12,-12)),Lh=tuple(b(-34,-6,-12)),Rf=tuple(Rt@V(-.35,1,.1)),Lf=tuple(Rt@V(.35,1,.1)),Rp=tuple(Rt[:,2]),Lp=tuple(Rt[:,2]),Rk='claw',Lk='claw');tuer(m,o,Rt,beule);return q
STEH=H_(root=(0,80,0),pel=(8,3,0),che=(4,10,0),hea=(0,4,0),Ra=(-17,10,-14),La=(17,10,16),face=dict(open=.55,brow=(-.4,0),mouth='flat'))
# ------------------------------------------------------------------ a: here he comes
def a(f):
    g=two(f);AB,TR=26,38;m=Mod();z=lerp_(-1020,-330,g/AB) if g<AB else lerp_(-330,-196,li(min(1.,(g-AB)/(TR-AB))));sh=(0,0);v=g-TR
    if g<AB: q=lauf(g*.52+.6)
    else: q=spur([(AB,lauf(AB*.52+.6),li),(AB+6,SPR1,ra),(TR-4,{**SPR1,'root':(0,176,0),'Rh':(-74,300,-66)},so),(TR,SCHL,re),(TR+2,SCHL,li),(TR+8,{**SCHL,'root':(0,98,6),'che':(-30,38,-4)},ra)],g)
    eber(welt(q,z=z),m);rutsch=0 if v<0 else 46*ra(min(1.,v/9.));st=dict(STEH)
    if v>=0: st=ein(STEH,{**STEH,'root':(0,74,-14),'che':(4,-6,0),'hea':(0,-8,0),'Ra':(-19,10,-16),'La':(19,10,22),'face':dict(open=.2,brow=(-1.2,-.4),mouth='zahn')},ra(min(1.,(v+1)/3.)))
    zi=0 if v<0 else 4*math.exp(-v*.3)*(1 if v%4<2 else -1);Rt=rot(180+zi,-3,zi*.4);hq=mit_tuer(welt(st,z=rutsch,gier=180),(0,104,-40+rutsch),Rt,m,0. if v<0 else .55);hilde(hq,m)
    cam=Cam((104-10*f/50.,66+5*f/50.,232+rutsch*.8-34*so(min(1.,f/40.))),(-30,118,-240),44,roll=-7+3*f/50.);fx=Fx()
    for i,k in enumerate((4,10,16,22)): Puff(-30 if i%2 else 30,2,lerp_(-1020,-330,k/AB),n=5,r=17,v=80,life=13,seed=i,c=('#6d6a60','#45433f'),born=k,line=False).draw(fx,cam,g)
    if v>=0:
        q_,_,zz=cam.pr(V(4,112,-52+rutsch))
        if v<4: star(fx,q_[0],q_[1],(300,380)[v//2],n=13,cols=(('#c9c3a4',1.),('#f6f2dc',.62)),seed=2+v//2)
        Bits(0,110,-60,n=16,v=330,r=5,seed=4,cols=('#8c3b34','#5c5a62','#b9b4a8'),born=TR,up=.8,dirs=(0,360)).draw(fx,cam,g);Puff(-18,2,24,n=6,r=15,v=110,life=16,seed=8,c=('#6d6a60','#45433f'),born=TR,line=False,dirs=(40,140)).draw(fx,cam,g);sh=shake(f,TR,20,12,3)
    return bildn(cam,m,fx,sh,4.6)
def lerp_(a,b,u): return a+(b-a)*u
# ------------------------------------------------------------------ b: her side of it
def b(f):
    g=two(f);TR=4;v=g-TR;bl=0. if v<0 else 1.02-.30*math.exp(-v*.5)*math.cos(v*1.2);z0=46;m=Mod();Rt=rot(180,-2,0);k=0 if v<0 else math.exp(-v*.28)*math.cos(v*.9)
    fa=spur([(0,dict(open=.2,brow=(-1.2,-.4),mouth='zahn',look=(0,0)),li),(14,dict(open=.12,brow=(-1.2,-.4),mouth='zahn',look=(0,0)),li),(18,dict(open=.85,brow=(.5,.7),mouth='zu',look=(0,0)),ra),(23,dict(open=.85,brow=(.5,.7),mouth='zu',look=(0,0)),li),(25,dict(open=.80,brow=(.4,.7),mouth='zu',look=(-1.3,-.1)),ra),(36,dict(open=.80,brow=(.4,.7),mouth='zu',look=(-1.3,-.1)),li),(38,dict(open=.10,brow=(.0,.3),mouth='zu',look=(-.6,0)),li),(41,dict(open=.50,brow=(-1.0,.7),mouth='schief',look=(0,0)),ra)],g)
    st={**STEH,'root':(0,76,-10+5*k),'che':(4,-1-4*k,0),'hea':(spur([(0,(26,)),(TR,(26,)),(TR+3,(52,),ra),(37,(50,)),(43,(44,))],g)[0],2-7*k+(3 if 18<=g<36 else 0),-5 if v>=0 else 0),'face':fa};eber(welt({**SCHL,'root':(0,98,6)},z=-196+z0),m);hilde(mit_tuer(welt(st,z=z0,gier=180),(0,122,-36+z0),Rt,m,bl),m)
    cam=Cam((-178,143,z0-6),(0,140,z0-13-3*min(1,f/50.)),25-3.*so(min(1.,f/50.)),roll=3);fx=Fx()
    if 0<=v<10: Bits(0,140,z0-20,n=9,v=150,r=2.2,seed=9,cols=('#8c3b34','#c06a56'),born=TR,up=.7,dirs=(20,160)).draw(fx,cam,g)
    return bildn(cam,m,fx,shake(f,TR,15,9,5),5.6,l=(-.75,.62,-.10),thr=.10)
# ------------------------------------------------------------------ c: and hers
def c(f):
    g=two(f);AU,TR,EN=10,18,30;m=Mod();v=g-TR;ga=spur([(0,(180.,)),(AU,(262.,)),(AU+2,(268.,)),(TR,(150.,)),(TR+4,(58.,)),(EN,(40.,)),(EN+10,(120.,)),(66,(128.,))],g)[0]
    if AU+2<g<=TR+4: ga=lerp_(268,58,((g-AU-2)/(TR+2-AU))**1.5)
    st=spur([(0,{**STEH,'face':dict(open=.5,brow=(-.9,.4),mouth='zu')},li),(AU,{**STEH,'root':(0,70,-6),'che':(26,12,-6),'hea':(-60,0,4),'Ra':(-24,10,-22),'La':(20,10,20),'face':dict(open=.35,brow=(-1.3,-.3),mouth='zahn')},so),(TR,{**STEH,'root':(0,80,8),'che':(-18,4,8),'hea':(16,0,-4),'Ra':(-22,10,20),'La':(22,10,-18),'Lft':(20,24,0),'face':dict(open=.3,brow=(-1.4,-.4),mouth='zahn')},li),(EN,{**STEH,'root':(0,76,2),'che':(-22,14,8),'hea':(20,4,0),'Ra':(-20,10,22),'La':(20,10,-14),'face':dict(open=.45,brow=(-1.,0),mouth='flat')},ra),(EN+10,{**STEH,'root':(0,82,0),'che':(8,3,0),'hea':(30,0,0),'face':dict(open=.55,brow=(-.5,.2),mouth='flat')},so),(EN+20,{**STEH,'root':(0,82,0),'che':(8,3,0),'hea':(44,8,-4),'face':dict(open=.62,brow=(.3,.5),mouth='zu',look=(-.9,-.5))},so)],g)
    st=welt(st,gier=ga);Rt=rot(ga,-3 if g<EN+6 else 4,0);o=rot(ga,0,0)@V(0,0,42)+V(0,106 if g<EN+6 else 92,0);hilde(mit_tuer(st,tuple(o),Rt,m,.62),m)
    # he's where the door comes round
    if v<0: q=spur([(0,{**SCHL,'root':(0,98,6)},li),(8,K_(root=(0,110,-14),che=(-14,16,0),hea=(8,0,0),Rh=(-40,150,70),Rf=(.3,.6,.8),Lh=(100,110,20),maul=8,face=dict(open=.8,brow=0)),so),(TR,K_(root=(0,112,-16),che=(-10,10,0),hea=(10,-6,0),Rh=(-60,150,60),Rf=(.2,.8,.5),Rk='offen',Lk='offen',Lh=(100,140,40),maul=14,face=dict(open=1.,brow=0)),so)],g);eber(welt(q,z=-186),m)
    else:
        u=v/24.;q=K_(root=(0,0,0),pel=(0,0,0),che=(16,-18,10),hea=(-20,-26,8),Rh=(-96,96,60),Lh=(120,80,70),Rel=(-1,0,-.4),Lel=(1,0,-.4),Rf=(-.4,.7,.5),Lf=(.5,.7,.5),Rk='offen',Lk='offen',Ra=(-48,-70,54),La=(46,-60,78),Rft=(-20,-40,0),Lft=(24,-50,0),maul=34,face=dict(open=1.,brow=0));dr=20+v*15.;x,y,z=60+v*44.,128+v*20-v*v*.62,-176+v*9.;Rk_=rot(0,0,-dr*.9)@rot(-50,0,0);w=dict(q);w['root']=(x,y,z)
        for k in('Rh','Lh','Ra','La'): w[k]=tuple(Rk_@V(q[k])+V(x,y,z))
        for k in('Rf','Lf'): w[k]=tuple(Rk_@V(q[k]))
        w['pel']=(-50,0,-dr*.9);w['che']=(-34,-16,-dr*.9+8);w['hea']=(-70,-20,-dr*.9)
        v<22 and eber(w,m)
    cam=Cam((-430+40*so(min(1.,f/60.)),56,-250+30*so(min(1.,f/60.))),(0,118+6*so(min(1.,max(0,f-30)/24.)),-96+84*so(min(1.,max(0,f-30)/24.))),40-17*so(min(1.,max(0,f-32)/22.)),roll=4);fx=Fx()
    if 0<=v<4: q_,_,zz=cam.pr(V(20,140,-110));star(fx,q_[0],q_[1],(330,420)[v//2],n=14,cols=(('#c9c3a4',1.),('#f6f2dc',.62)),seed=5+v//2)
    if v>=0: Bits(30,130,-110,n=18,v=360,r=5,seed=6,cols=('#8c3b34','#5c5a62','#b9b4a8'),born=TR,up=.8).draw(fx,cam,g);Puff(0,2,-10,n=6,r=16,v=100,life=16,seed=3,c=('#6d6a60','#45433f'),born=TR,line=False).draw(fx,cam,g)
    sh=shake(f,TR,22,11,7) if f<40 else shake(f,44,13,12,2);return bildn(cam,m,fx,sh,4.4,l=(-.55,.72,-.40),thr=.12)
SZ=[(a,50),(b,50),(c,70)];AB_=[0,50,100,170]
def frame(t):
    for (fn,n),s in zip(SZ,AB_):
        if s<=t<s+n: return fn(t-s)
if __name__=='__main__':
    if sys.argv[1]=='all': n=AB_[-1];ps=[subprocess.Popen([sys.executable,__file__,'teil',str(i*n//2),str((i+1)*n//2),OUT+f'rauf_{i}.mp4']) for i in range(2)];[p.wait() for p in ps];open(OUT+'rauf.txt','w').write("file 'rauf_0.mp4'\nfile 'rauf_1.mp4'\n");subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'rauf.txt','-c','copy',OUT+'rauf.mp4'])
    elif sys.argv[1]=='teil':
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE);[p.stdin.write(np.ascontiguousarray(frame(t)).tobytes()) for t in range(int(sys.argv[2]),int(sys.argv[3]))];p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);L=[]
        for d in sys.argv[2:]: n_,t=d.split(':');x=cv2.resize(np.ascontiguousarray(globals()[n_](int(t))[...,:3]),(w,w*9//16),interpolation=cv2.INTER_AREA);cv2.putText(x,d,(8,20),0,.55,(255,80,80),2,16);L.append(x)
        q=1920//w
        while len(L)%q: L.append(L[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(L[i:i+q]) for i in range(0,len(L),q)])[...,::-1],[1,90])
