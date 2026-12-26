"""towed.py: Towed. He wants his car back. There are rules.
python3 towed.py 640 s1:0 s2:20 ... -> /tmp/ta.jpg ; python3 towed.py all [s4 s5] -> /home/claude/test/towed/*.mp4 and towed.mp4"""
import rauf as RA
from rauf import *
from dinge import *
HANDS['spitz']=HANDS['pinch'];HANDS['zeig']=HANDS['point'];BO.PAL.update(PH);TD='/home/claude/test/towed/'
def zettel(m,o,Rt): m.box(V(o),Rt,(13,18,.8),.6,PAP,'Z','z',None,0);f=lambda x,y:V(o)+Rt@V(x,y,.95);m.world([f(-13,9),f(13,9)],.9,5)
AP=V(300,0,-130);AY=12;A_=(-150,0,150);HP=(-372,0,190)
def fahr(m,**k): return auto(m,tuple(AP),rot(k.pop('gier',AY),0,k.pop('kipp',0)),**k)
def haus(m): huette(m,HP,96)
def sitz(m,q,o=A_,gier=100,stuhl_=1):
    """Hilde on her chair"""
    if stuhl_: stuhl(m,(o[0]-4*math.sin(math.radians(gier)),0,o[2]-4*math.cos(math.radians(gier))),gier)
    w=welt(q,z=o[2],x=o[0],gier=gier);_,d=hilde(w,m);return w,d
HO=H_(root=(0,54,2),pel=(0,-10,0),che=(0,2,0),hea=(0,4,0),Ra=(-15,10,38),La=(17,10,30),Rkn=(-.35,.6,1),Lkn=(.35,.6,1),Rft=(-14,0,0),Lft=(18,0,0),Rh=(-13,84,31),Rel=(-1,-.5,-.3),Rf=(.75,.1,.65),Rp=(.5,0,-.6),Rk='grip' if 'grip' in HANDS else 'relax',Lh=(19,62,30),Lel=(1,-.2,-.3),Lf=(-.35,-.35,1),Lp=(0,-1,-.2),face=dict(open=.5,brow=(-.3,.1),mouth='flat'))
def hin(w,S,fr,pr,up): 
    """a thing in her hand: along the fingers, off the palm, up"""
    f=nz(w[S+'f']);p=nz(w[S+'p']);return V(w[S+'h'])+f*fr+p*pr+V(0,up,0)
def L_(*l): return tuple(l)
B_=dict(x=70,z=78,gier=-72)
def boar(m,q,**k): kk={**B_,**k};w=welt(q,z=kk['z'],x=kk['x'],y=kk.get('y',0),gier=kk['gier']);_,d=eber(w,m);return w,d
STD=K_(root=(0,112,0),pel=(4,0,0),che=(10,10,0),hea=(-4,10,0),kv=(0,-6,0),Ra=(-44,17,4),La=(46,17,-6),Rft=(-22,0,0),Lft=(24,0,0),Rh=(-100,84,24),Lh=(102,86,18),maul=2,face=dict(open=.5,brow=.8))
def dunkel(im,k=(.52,.50,.62)): return np.clip(im.astype(np.float32)*np.array(k,np.float32),0,255).astype(np.uint8)
def bild(cam,m,fx=None,lw=4.4,l=(-.6,.70,.35),thr=.16,gr=0.,bg=None,rim=.66):
    """the light goes with the lens: l = right, up, towards us. The edge light always comes from behind, right"""
    w=lambda a:cam.r*a[0]+V(0,1,0)*a[1]-V(cam.f[0],0,cam.f[2])*a[2];lk=Look(BO.PAL,lw=lw,light=w(l),thr=thr,rim=(w((.75,.35,-.55)),rim,'#8d8a70',.7),ground=gr);im,cel,T=comp(platz(cam) if bg is None else bg,m,cam,lk,(.55,.52,.60));im=lay(im,fx) if fx is not None else im;return grade(im,(0,0),.36)
# 1 -------------------------------------------------- the car stands across the line, with a clamp on it. She's having her coffee
def s1(g):
    m=Mod();fahr(m);haus(m);t=spur([(0,(0.,)),(22,(0.,)),(30,(1.,),so),(44,(1.,)),(52,(0.,),so)],g)[0]
    q=ein(HO,{**HO,'Rh':(-8,100,22),'hea':(0,-6,0),'Rf':(.8,.3,.5)},t);w,_=sitz(m,q);becher(m,tuple(hin(w,'R',9,4,3)),rot(100,-26*t,0))
    zettel(m,tuple(AP+rot(AY,0,0)@V(47,88,20)),rot(AY+90,-46,0));cam=Cam((612,31,-6),(-60,74,96),40,roll=-3);return bild(cam,m,lw=4.6)
# 2 -------------------------------------------------- something heavy's coming
def s2(g):
    m=Mod();haus(m);st=[k for k in(14,30,46) if g>=k];d=g-st[-1] if st else 99;hop=5.*math.exp(-d*.35)*abs(math.cos(d*.8)) if st else 0;zu=g>=46
    e=spur([(0,dict(open=.10,brow=(0,.1),mouth='zu',look=(0,0))),(14,dict(open=.10,brow=(0,.1),mouth='zu',look=(0,0))),(18,dict(open=.6,brow=(0,.4),mouth='zu',look=(0,.0)),ra),(30,dict(open=.6,brow=(0,.4),mouth='zu',look=(0,.0))),(33,dict(open=.6,brow=(0,.4),mouth='zu',look=(1.2,.1)),ra),(48,dict(open=.6,brow=(0,.4),mouth='zu',look=(1.2,.2))),(54,dict(open=.72,brow=(-.2,.5),mouth='zu',look=(.2,1.1)),ra)],g)
    n=spur([(0,(0.,)),(50,(0.,)),(58,(1.,),so)],g)[0];q=ein({**HO,'Rh':(-9,95,23),'Rf':(.8,.25,.5),'hea':(0,0,0)},{**HO,'Rh':(-13,92,27),'hea':(4,-14,0)},n);q={**q,'face':e};q['Rh']=tuple(V(q['Rh'])+V(0,hop*.5,0));w,_=sitz(m,q);o=hin(w,'R',9,4,3);becher(m,tuple(o),rot(100,-14*(1-n),0));cam=Cam((-6,122,118),(-150,113,146),31,roll=2);fx=Fx()
    if st and d<8: r=random.Random(len(st));[fx.blob([(x+math.cos(a)*11,y+math.sin(a)*15) for a in np.linspace(0,6.283,9)[:-1]],'#1c100e') for x,y in((cam.pr(o+V(r.uniform(-5,5),8+d*4.2-d*d*.42,r.uniform(-5,5)))[0]) for _ in range(3))]
    im=bild(cam,m,fx,5.2);k=spur([(0,(0.,)),(46,(0.,)),(50,(1.,),ra)],g)[0];return im if k<=0 else dunkel(im,tuple(1-(1-a)*k for a in(.50,.48,.60)))
# 3 -------------------------------------------------- between his legs
def s3(g):
    m=Mod();haus(m);q={**HO,'hea':(4,-22,0),'Rh':(-13,86,30),'face':dict(open=.6 if not 26<=g<30 else .05,brow=(-.2,.4),mouth='flat',look=(0,.6))};w,_=sitz(m,q);becher(m,tuple(hin(w,'R',9,4,3)),rot(100,0,0))
    a=spur([(0,(0.,)),(10,(0.,)),(14,(-.18,),so),(19,(1.12,),ra),(23,(1.,),so)],g)[0];b=ein({**STD,'Ra':(-62,17,8),'La':(64,17,-10),'root':(0,104,0),'Rft':(-26,0,0),'Lft':(28,0,0)},{**STD,'Ra':(-62,17,8),'La':(64,17,-10),'root':(0,101,0),'Rft':(-26,0,0),'Lft':(28,0,0),'che':(-16,20,0),'Rh':(-150,112,-70),'Rel':(-.4,-1,-.2),'Rf':(-.5,-.1,-1),'Rp':(0,-1,0)},a);b['Rk']='zeig' if a>.5 else 'faust'
    boar(m,b);cam=Cam((222,15,30),(-60,74,112),54,roll=-5);return bild(cam,m,lw=5.)
# 4 -------------------------------------------------- MINE
def s4(g):
    m=Mod();P1={**STD,'che':(-20,14,-4),'hea':(16,16,0),'Rh':(-120,120,-96),'Rel':(-1,-.4,.2),'Rf':(-.3,.2,-1),'Rp':(0,-1,0),'Rk':'zeig','Lh':(70,96,66),'Lel':(1,-.2,0),'maul':20,'face':dict(open=.75,brow=1)};P2={**STD,'che':(8,6,0),'hea':(-6,14,0),'Rh':(-34,140,92),'Rel':(-.5,-1,0),'Rf':(.6,.4,-.7),'Rp':(1,0,0),'Rk':'zeig','Lh':(100,90,30),'maul':3,'face':dict(open=.6,brow=1)};P3={**STD,'root':(0,106,8),'che':(0,34,0),'hea':(0,-2,0),'kv':(0,-10,12),'Rh':(-86,70,64),'Lh':(88,70,60),'maul':30,'ohr':1,'face':dict(open=.95,brow=1)}
    q=spur([(0,P1),(12,P1),(15,{**P1,'che':(-24,8,-4),'maul':8},so),(20,P2,ra),(23,{**P2,'Rh':(-30,142,104)},so),(26,P2,so),(29,{**P2,'Rh':(-30,142,104)},so),(32,P2,so),(38,{**P2,'che':(4,-4,0),'hea':(0,2,0),'maul':0},so),(43,P3,re),(46,{**P3,'maul':38,'che':(0,37,0)},ra),(58,{**P3,'maul':34})],g);q=dict(q);q['Rk']='zeig' if g<40 else 'faust';boar(m,q)
    cam=Cam((-196,118,206),(44,172,86),42,roll=5);fx=Fx();return bild(cam,m,fx,4.8,l=(-.5,.72,.55))
# 5 -------------------------------------------------- she's got a slip for that
def s5(g):
    m=Mod();haus(m);a=spur([(0,(0.,)),(12,(0.,)),(15,(-.12,),so),(20,(1.06,),ra),(23,(1.,),so)],g)[0];z=g>=16
    fa=dict(open=.55,brow=(-.3,.2),mouth='flat',look=(.6,.9));fa=dict(fa,open=.05,look=(.6,.4)) if 6<=g<10 else fa
    if g>=30: fa=dict(open=.4,brow=(-.3,.3),mouth='schief',look=(-.5,-.6))
    q=ein({**HO,'hea':(6,-16,0),'Lh':(18,64,20)},{**HO,'hea':(6,-10,0) if g<30 else (-14,2,0),'Lh':(30,98,40),'Lel':(1,-.8,-.2),'Lf':(.1,1,.35),'Lp':(-1,0,.2),'Lk':'spitz'},a);q=dict(q);q['Lk']='spitz' if a>.3 else 'relax';q['face']=fa;w,_=sitz(m,q);becher(m,tuple(hin(w,'R',9,4,3)),rot(100,0,0))
    if a>.3: zettel(m,tuple(hin(w,'L',15,3,9)),rot(100+14,-8,-6))
    cam=Cam((34,104,200),(-128,98,152),36,roll=-3);return dunkel(bild(cam,m,None,5.),(.80,.79,.86))
# 6 -------------------------------------------------- he reads it. He eats it
def s6(g):
    m=Mod();R1={**STD,'root':(0,108,0),'che':(6,20,0),'hea':(-10,16,0),'kv':(0,-6,6),'Rh':(-30,150,112),'Rel':(-.5,-1,0),'Rf':(.3,.85,-.2),'Rp':(1,0,.1),'Rk':'spitz','Lh':(98,84,30),'maul':0,'face':dict(open=.8,brow=-.2,weit=.2,look=(-2.,-1.5))};R2={**R1,'che':(6,8,0),'hea':(0,0,0),'maul':2,'face':dict(open=.45,brow=.9,look=(0,0))};R3={**R2,'hea':(-8,4,0),'maul':32,'Rh':(-16,164,108),'face':dict(open=.7,brow=.6,look=(0,-1))};R4={**R2,'Rh':(-10,172,100),'maul':1,'face':dict(open=.45,brow=.9,look=(0,0))};R5={**R2,'Rh':(-86,84,34),'Rf':(0,-1,.1),'hea':(0,-4,0)}
    q=spur([(0,R1),(14,R1),(16,{**R1,'face':dict(open=.8,brow=-.2,weit=.2,look=(2.,-1.5))},ra),(24,{**R1,'face':dict(open=.8,brow=-.2,weit=.2,look=(2.,-1.5))}),(27,R2,ra),(38,R2),(42,R3,ra),(46,R3),(48,R4,re),(52,R5,ra),(96,R5)],g);q=dict(q);q['Rk']='spitz' if g<49 else 'faust'
    if 52<=g<78: k=(g-52)//4%2;q['maul']=(1,11)[k];q['hea']=(-3+6*((g-52)//8%2),-4+3*k,0)
    if g>=78: d=g-78;q['maul']=0;q['hea']=(0,-4-10*math.exp(-d*.5)*(d>0),0);q['face']=dict(open=.45,brow=1.)
    w,d_=boar(m,q)
    if g<47: zettel(m,tuple(V(w['Rh'])+nz(w['Rf'])*30+nz(w['Rp'])*8),rot(B_['gier']+4,-10,-8))
    cam=Cam((-168,150,214),(34,178,92),38,roll=-3);return bild(cam,m,None,4.8,l=(-.5,.72,.55))
# 7 -------------------------------------------------- there's more where that came from
def s7(g):
    m=Mod();haus(m);fa=dict(open=.5,brow=(-.2,.2),mouth='flat',look=(.4,.8))
    if 10<=g<14: fa=dict(fa,open=.05)
    a=spur([(0,(0.,)),(18,(0.,)),(21,(-.1,),so),(25,(1.08,),ra),(28,(1.,),so)],g)[0]
    q=ein({**HO,'hea':(6,-14,0),'Lh':(20,72,30),'Lf':(-.4,.3,1),'Lp':(-.6,.7,0)},{**HO,'hea':(6,-14,0),'Lh':(30,98,40),'Lel':(1,-.8,-.2),'Lf':(.1,1,.35),'Lp':(-1,0,.2)},a);q=dict(q);q['Lk']='spitz' if a>.2 else 'relax';q['face']=fa;w,_=sitz(m,q);becher(m,tuple(hin(w,'R',9,4,3)),rot(100,0,0))
    if a>.2: zettel(m,tuple(hin(w,'L',15,3,9)),rot(114,-8,-6))
    cam=Cam((14,112,190),(-130,104,152),33,roll=-3);return dunkel(bild(cam,m,None,5.2),(.80,.79,.86))
SHOTS=[]
def blatt(w,L_,out='/tmp/ta.jpg'):
    L=[]
    for d in L_: n_,t=d.split(':');x=cv2.resize(np.ascontiguousarray(globals()[n_](int(t))[...,:3]),(w,w*9//16),interpolation=cv2.INTER_AREA);cv2.putText(x,d,(8,20),0,.55,(255,80,80),2,16);L.append(x)
    q=1920//w
    while len(L)%q: L.append(L[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(L[i:i+q]) for i in range(0,len(L),q)])[...,::-1],[1,90])
if __name__=='__main__' and sys.argv[1].isdigit(): blatt(int(sys.argv[1]),sys.argv[2:])
