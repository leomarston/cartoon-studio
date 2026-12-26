"""Night Wash 1: something from far away"""
from ep8 import *
from ep9 import shift,turn9
from ep6 import _bg
from cwthings import *
from cwsets import *
import flat2d
from model import Look
flat2d.ROUND[0]=1; W1={}; PALW={**PAL,**CWP}; PALS=tint(PALW,(.86,.84,1.0),(.8,.8,1.0)); PALT=tint(PALW,(1.0,1.0,.98),(.96,.96,1.0))
def shot(name,n):
    def d(fn): W1[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
INK9=(0x2a,0x1c,0x2c)
def LO(**k): return Look(**{**dict(pal=PALS,lw=4.4,light=(-.45,.8,.45),thr=.0,rim=None,ground=0.,ink=INK9),**k})
def LT(**k): return Look(**{**dict(pal=PALT,lw=4.6,light=(-.2,.9,.45),thr=.0,rim=None,ground=0.,ink=INK9),**k})
def gr(im,sh=(0,0),vig=.18): return grade(im,sh,vig=vig)
def bg(k,fn,cam): return bgk('cw_'+k,fn,cam).copy()
SIT=dict(root=(0,63,0),Ra=(-15,7,24),La=(15,7,24),Rh=(-17,40,27),Lh=(17,40,27),Rf=(.1,-.6,.8),Lf=(-.1,-.6,.8),Rp=(0,-1,-.5),Lp=(0,-1,-.5))
def seat(m,x,z,yaw,p,**k): bucket(m,(x,0,z)); return capy(CA({**SIT,**p},x,z,yaw),m)[1]
def lp(a,b,t): return tuple(V(a)*(1-t)+V(b)*t)
def hwalk(g,per=16,amp=1.):
    u=g/per*2*math.pi; s,c=math.sin(u),math.cos(u); return dict(root=(0,86+3*abs(c),0),R=(0,6,0),Ra=(-9,10+13*max(0,c),22*s*amp),La=(9,10+13*max(0,-c),-22*s*amp),Rft=(-6,16*max(0,-s)-8*max(0,s),0),Lft=(6,16*max(0,s)-8*max(0,-s),0),hd=(0,170+2.5*math.sin(2*u),14+4*math.cos(2*u)))
CAM1=Cam((-60,90,760),(-60,150,-200),46)
@shot('s1',120)
def s1(f):
    """a quiet night"""
    g=two(f); im=bg('s1',cworld,CAM1); m=Mod(); sw=math.sin(g*.42); x=-250+18*math.sin(g*.05)
    tb=keys(g,[(30,620),(64,-205,'out')]) if 30<=g<64 else keys(g,[(64,-205),(66,-214),(84,-900,'out')]) if g>=64 else None
    q=dict(root=(0,84,0),R=(8*sw,16,0),hd=(4*sw,160,30),hea=(6*sw,20,0),Rh=(-14+22*sw,92,30),Lh=(8+30*sw,66,34),Rk='fist',Lk='fist',Rf=(.7,-.5,.4),Lf=(-.7,-.4,.4),face=dict(open=.62,look=(.2*sw,-.7),brow=(0,.3)))
    if 60<=g<74: q.update(hea=(-40,8,0),face=dict(open=1.,look=(-.8,0),brow=(.6,.6)))
    p=HE(q,x,20,0); heron(p,m); top=V(p['Rh'])*1.6-V(p['Lh'])*.6; broom(m,top,(x+44*sw,16,52)); seat(m,18,30,-14,dict(face=dict(open=.42 if not 92<=g<96 else 0.),sw=.6*math.sin(g*.1)))
    if tb is not None: a=-tb*1.6; rr=random.Random(5); y=22+abs(math.sin(tb*.02))*26; m2=Mod(); [m2.chain([V(tb,y,70)+rot(0,0,a)@rot(i*40,i*31,0)@V(math.cos(t)*20,math.sin(t)*20,6*math.sin(t*3)) for t in np.linspace(0,6.283,15)],[1.7]*15,CARYD,'tb',i,None,0) for i in range(8)]; m2.P and [m.P.append(c) for c in ()]
    im=show(im,m,CAM1,LO(lw=4.0)); 
    if tb is not None: im=show(im,m2,CAM1,LO(lw=2.6,ground=0.))
    return gr(im)
@shot('s2',72)
def s2(f):
    """somebody who has seen everything"""
    g=two(f); cam=Cam((2,86,196),(0,84,0),36); im=bg('s2',lambda c:cv2.GaussianBlur(cworld(Cam((20,96,300),(10,120,-200),50)),(0,0),2.2),cam); m=Mod(); tw=keys(g,[(44,0),(47,1,'snap'),(52,0,'io')]) if g>=44 else 0; seat(m,0,0,-6,dict(hea=(keys(g,[(54,0),(62,-20,'io')]) if g>=54 else 0,0,4*tw),sw=3*math.sin(g*.18)*(g<44),face=dict(open=.42 if not 24<=g<28 else 0.,look=(keys(g,[(48,0),(52,-1.,'snap')]) if g>=48 else 0,0)))); im=show(im,m,cam,LO(lw=5.2,ground=None)); fx=Fx()
    # a moth has an opinion about him
    if g<44: t=g/44.; q=(960+330*math.cos(g*.34)*(1-t*.6)+30*math.sin(g*1.3),300+130*math.sin(g*.51)-40*t); w=14*abs(math.sin(g*1.6))+4; [fx.blob([(q[0],q[1]),(q[0]+s*w*1.4,q[1]-15),(q[0]+s*w*1.7,q[1]+3),(q[0]+s*w*.8,q[1]+11)],'#f6ead2') for s in(-1,1)]; fx.poly(ell_(q[0],q[1],3.4,8),'#5a4636')
    return gr(lay(im,fx))
def wands(m,o,d1,d2): 
    for S,d in(('R',d1),('L',d2)): w=V(o['arm'][S][2]); d=nz(d); stick(m,w-d*4,w+d*9,2.6,PUPL,'wd'+S); stick(m,w+d*9,w+d*34,3.6,STAR9,'wg'+S)
def sig(g,seq):
    """hard poses, snapped: (time, Rh, Lh, Rd, Ld)"""
    K=[(t,(V(a),V(b),V(c),V(d))) for t,a,b,c,d in seq]; out=[]
    for i in range(4): out.append(tuple(keys(g,[(t,v[i],'snap') for t,v in K])))
    return out
@shot('s3',112)
def s3(f):
    """eleven points"""
    g=two(f); cam=Cam((330,136,540),(110,96,0),42); im=bg('s3',cworld,cam); m=Mod(); up=(0,1,0); 
    seq=[(0,(-30,74,12),(30,74,12),(0,-1,.2),(0,-1,.2)),(8,(-60,122,10),(60,122,10),(-1,0,0),(1,0,0)),(20,(-22,150,24),(22,150,24),(0,1,.1),(0,1,.1)),(30,(-22,130,34),(22,130,34),(.3,1,-.6),(-.3,1,-.6)),(38,(-22,150,24),(22,150,24),(0,1,.1),(0,1,.1)),(46,(-22,130,34),(22,130,34),(.3,1,-.6),(-.3,1,-.6)),(56,(-62,120,8),(10,118,34),(-1,0,0),(-1,0,.2)),(66,(-22,150,24),(22,150,24),(0,1,.1),(0,1,.1)),(76,(-20,156,10),(20,156,10),(.8,1,0),(-.8,1,0))]
    a,b,c,d=sig(g,[(t-3,*r) for t,*r in seq] if 0 else seq); q=dict(Rh=a,Lh=b,Rk='fist',Lk='fist',hd=(0,172,10),face=dict(open=1.,look=(.5,-.2),brow=(-.4,.9)) if g<92 else dict(open=.6,look=(0,-.9),brow=(.2,.2)),hea=(0,keys(g,[(92,0),(98,34,'io')]) if g>=92 else 0,0),crest=.25)
    p=HE(q,120,-40,24); o=heron(p,m)[1]; R=rot(24); wands(m,o,R@V(c),R@V(d)); u=keys(g,[(0,-60),(26,150,'io'),(40,235,'io'),(80,300,'io')]); 
    # in from the right along the road, round the corner, up to his boots
    if g<26: x,z,yw=keys(g,[(0,860),(26,360,'io')]),230,-90
    elif g<44: t=(g-26)/18.; x=360-210*math.sin(t*1.571); z=230-(1-math.cos(t*1.571))*40; yw=-90-90*t
    else: x=150; z=keys(g,[(44,190),(84,66,'io'),(88,60,'out')]); yw=-180
    jr=keys(g,[(84,0),(87,-3,'snap'),(92,0,'io')]) if g>=84 else 1.2*math.sin(g*1.4); beetle(m,x,z,yw,.92,g,jr,1.,1,face=dict(smile=1.),blink=(g//5%2) if g<50 else 0); im=show(im,m,cam,LO(lw=4.2)); fx=Fx()
    if g<84: c0=cam.pr(V(x,22,z)-rot(yw)@V(20,0,74))[0]; [fx.poly(ell_(c0[0]+(18+i*20)*(1 if g<40 else .3),c0[1]-8*i+4*math.sin(g+i),7+3*i,6+2.6*i),'#e6dcec',150-40*i) for i in range(3) if (g//3+i)%3]
    return gr(lay(im,fx))
@shot('s4',58)
def s4(f):
    """what she sees"""
    g=two(f); cam=Cam((0,84,150),(0,86,0),50); im=bg('s4',lambda c:cv2.GaussianBlur(cworld(Cam((150,90,200),(150,120,-200),58)),(0,0),1.6),cam); hit_=g>=12; x=keys(g,[(0,-150),(8,-30,'io'),(40,-30),(48,-34)]); w=keys(g,[(0,V(-70,80,60)),(8,V(-60,140,50),'io'),(12,V(6,88,96),'in'),(16,V(10,86,96)),(24,V(34,60,80),'io'),(30,V(-84,118,92),'io'),(38,V(70,96,96),'io'),(44,V(60,60,60),'io')]); m=Mod(); p=CA(dict(root=(0,52,0),Lh=tuple(w-V(x,0,0)),Lk='open',Lf=(0,.3,-1),Lp=(0,0,1),hea=(4,2,0),face=dict(open=.42 if not 20<=g<23 else 0,look=(.1,0))),x,0,6); p['Lh']=tuple(w); p['Lf']=(-.1,.3,1); p['Lp']=(0,0,1); capy(p,m); sponge(m,w+V(0,0,13),rot(0,90,10),1.5) if g<24 else (stick(m,w,w+V(0,26,6),1.8,CHR9,'sq'),m.box(w+V(0,30,8),np.eye(3),(26,3,3),1.5,PUPL,'sq','b',None,0)); im=show(im,m,cam,LO(lw=5.,ground=None)); fx=Fx()
    if hit_:
        # soap on the glass, and one stroke with the rubber
        r=random.Random(6); B=[(960+r.gauss(0,430),560+r.gauss(0,190),r.uniform(50,130)) for _ in range(34)]; lay9=np.zeros((H,W,4),np.uint8); f2=Fx(); [f2.poly(ell_(a,b+(g-12)*.8,q*1.06+4,q+4),'#7fb0c8') for a,b,q in B]; [f2.poly(ell_(a,b+(g-12)*.8,q*1.06,q),'#f4fbff') for a,b,q in B]; [f2.poly(ell_(a-q*.25,b-q*.3+(g-12)*.8,q*.3,q*.2),'#d8f0fa') for a,b,q in B]; L9_=f2.a.copy()
        if g>=30: xw=keys(g,[(30,-80),(38,W+200,'io')]); L9_[:,:int(np.clip(xw,0,W))]=0
        sc=min(1,(g-11)/4.); im=over(im,cv2.warpAffine(L9_,np.float32([[sc,0,960*(1-sc)],[0,sc,540*(1-sc)]]),(W,H)))
        if 30<=g<38: fx.poly([(xw-16,40),(xw+16,40),(xw+44,H-150),(xw+12,H-150)],'#2a1c2c')
    # the frame of the windscreen, her wheel
    e='#c48438'; d='#7a4a2c'; fx.poly([(0,0),(W,0),(W,90),(W*.78,64),(W*.22,64),(0,90)],e); fx.poly([(0,0),(110,60),(210,H),(0,H)],e); fx.poly([(W,0),(W-110,60),(W-210,H),(W,H)],e); fx.blob([(-60,H+60),(120,H-150),(W/2,H-196),(W-120,H-150),(W+60,H+60)],d); [fx.ink(np.array(q,float),7,INK9) for q in([(0,90),(W*.22,64),(W*.78,64),(W,90)],[(110,60),(210,H)],[(W-110,60),(W-210,H)])]; fx.ink(np.array([(120,H-150),(W*.32,H-182),(W/2,H-196),(W*.68,H-182),(W-120,H-150)],float),7,INK9)
    c=(560,H+60); [fx.ink(np.array([(c[0]+math.cos(a)*q,c[1]+math.sin(a)*q*.8) for a in np.linspace(3.2,6.24,30)],float),w_,cc) for q,w_,cc in((250,44,INK9),(250,32,'#4a3040'))]; fx.poly(ell_(1240,H-90,60,52),INK9); fx.poly(ell_(1240,H-90,52,45),'#fbe9cc'); a=g*.03; fx.ink(np.array([(1240,H-90),(1240+34*math.cos(a-2),H-90+30*math.sin(a-2))],float),6,INK9); fx.poly(ell_(1420,H-80,34,30),INK9); fx.poly(ell_(1420,H-80,28,24),'#e8647a')
    return gr(lay(im,fx),shake(f,12,10,7,1),vig=.22)
@shot('s5',50)
def s5(f):
    """round and round"""
    g=f; cam=Cam((26,110,330),(0,84,-80),46); im=bg('s5',ctun,cam); m=Mod(); z=keys(g,[(0,-330),(50,10)]); sq=1+.05*math.sin(g*1.1); beetle(m,0,z,0,.96,g,1.5*math.sin(g*1.3),sq,1,face=dict(smile=1.4)); sw=16*math.sin(g*.5); [roller(m,s*(74+abs(sw)*.3),-60,s*g*1.5,184,34,c,'ro%d'%s) for s,c in((-1,(BRSR,BRST)),(1,(BRSB,TOWW)))]; hrol(m,keys(g,[(0,176),(20,120,'io'),(50,128)]),-150,g*1.5); im=show(im,m,cam,LT()); fx=Fx(); r=random.Random(8)
    for i in range(46): ph=(g*.05+r.random())%1; a=r.uniform(0,6.283); s0=r.choice((-1,1)); c=cam.pr(V(s0*70,r.uniform(20,170),-40))[0]; q=(c[0]+math.cos(a)*ph*260,c[1]+math.sin(a)*ph*150+180*ph*ph); s=r.uniform(10,30)*(1-ph*.5); fx.poly(ell_(q[0],q[1],s+3,s+3,11),'#7fb0c8'); fx.poly(ell_(q[0],q[1],s,s,11),'#f4fbff')
    return gr(lay(im,fx),((f%4-1.5)*1.6,((f//2)%2*2-1)*2.))
@shot('s6',56)
def s6(f):
    """and dry"""
    g=two(f); cam=Cam((-6,100,170),(-12,80,0),40); im=bg('s6',ctun,cam); on=E_('io',(g-8)/10.) if g<40 else 1-E_('out',(g-40)/4.); pf=keys(g,[(8,0),(24,1.,'io'),(40,1.12),(44,1.3,'snap'),(48,1.2,'io')]); m=Mod(); beetle(m,0,0,0,.96,g,.8*math.sin(g*2)*on,1,1,poof=pf,face=dict(smile=1.6 if g>=40 else -.2,look=(0,0))); [m.cone((x,170,30),(x,142,20),11,15,CHR9,'dry',x,None,0,cap=1,mat2=PUPL) for x in(-36,0,36)]; im=show(im,m,cam,LT(lw=5.)); fx=Fx()
    if on>.1: [fx.ink(np.array([(x+math.sin(t*7+g+i)*16,330+t*(420+60*math.sin(i*2.1))) for t in np.linspace(0,1,14)]),np.sin(np.linspace(.1,3.0,14))*9*on,'#e8fbff',150) for i,x in enumerate(np.linspace(300,1500,13)) if (g//2+i)%3]
    if 44<=g<52: c=cam.pr(V(-13,88,-14))[0]; ploing(fx,c[0],c[1]-10,250+8*(g-44),11,8)
    return gr(lay(im,fx))
def sill9(im): 
    fx=Fx(); fx.poly([(0,760),(W,740),(W,H),(0,H)],'#fbe9cc'); fx.poly([(0,860),(W,840),(W,H),(0,H)],'#d8a8a0'); fx.ink(np.array([(0,760),(W,740)],float),7,INK9); fx.ink(np.array([(0,860),(W,840)],float),5,INK9); return lay(im,fx)
CAMJ=Cam((0,46,130),(0,34,0),46)
def jarbg(c): return cv2.GaussianBlur(cworld(Cam((-160,110,40),(-200,110,-200),46)),(0,0),5)
@shot('s7',44)
def s7(f):
    """the tip"""
    g=two(f); im=sill9(bg('s7',jarbg,CAMJ)); m=Mod(); n=4 if g<16 else 5; j=keys(g,[(16,0),(18,-3,'snap'),(24,0,'io')]) if g>=16 else 0; jar(m,(0,2+j*0,0),1.25,n); 
    if g<16: y=keys(g,[(0,96),(5,64,'io'),(9,64),(16,14,'in')]); m.cone((0,y,16) if y<40 else (0,y,1),(0,y,18) if y<40 else (0,y,3),4.4,4.4,STAR9,'co','c',None,0,cap=.6)
    if g<14: w=V(0,keys(g,[(0,112),(5,80,'io'),(8,80),(14,130,'in')]),2); hand(m,w,(0,-1,.1),(0,0,-1),1,'pinch','hd9',SKNL,SKNL,1.2); m.cone(w+V(0,2,0),w+V(4,60,-20),5,7,VEST,'hd9','a',None,0)
    im=show(im,m,CAMJ,LO(ground=2.,lw=5.4)); fx=Fx()
    if 16<=g<24: c=CAMJ.pr(V(0,24,16))[0]; ploing(fx,c[0],c[1],230+10*(g-16),10,9,'#fff2a8')
    return gr(lay(im,fx))

def ncup(m,h,k=1.,c=BRSR,tag='cu'): cupn(m,V(h)+V(0,-5,8),k,tag,c)
def sticks(m,h,tip,tag='cs'): h,tip=V(h),V(tip); [stick(m,h+V(s*1.2,3,0),tip+V(s*.8,0,0),.9,CARYD,tag+str(s)) for s in(-1,1)]
CAMR=Cam((0,316,262),(4,320,-200),42)
def roofbg(c): return cworld(c)
def roofpair(m,g,ph,pc,zs=-176):
    """both on the edge of the roof, legs hanging"""
    S9=dict(root=(0,18,0),Ra=(-14,-30,20),La=(14,-30,20),Rft=(0,30,0),Lft=(0,30,0)); i0=m.snap(); H_=dict(root=(0,24,0),Ra=(-10,-34,22),La=(10,-34,22),Rkn=(-.2,.6,1),Lkn=(.2,.6,1),Rft=(-6,22,0),Lft=(6,22,0),hd=(0,108,14)); o1=heron(HE({**H_,**ph},-52,zs,14),m)[1]; o2=capy(CA({**S9,**pc},46,zs,-8),m)[1]; shift(m,i0,(0,262,0)); [o['arm'].update({S:tuple(V(p)+V(0,262,0) for p in o['arm'][S]) for S in('R','L')}) for o in(o1,o2)]; return o1,o2
@shot('s8',150)
def s8(f):
    """supper"""
    g=two(f); im=bg('s8',roofbg,CAMR); L=keys(g,[(60,0),(96,.25,'io'),(150,1.,'in')]) if g>=60 else 0; sp=(960+260,190); m=Mod()
    ch=(g//5)%2; up_=22<=g<30 or 44<=g<52; tk=g>=70
    ph=dict(Rh=(-14,46,30) if not up_ else (-6,86,34),Lh=(16,40,28),Rk='pinch',Lk='claw',Lf=(-.8,.1,.5),Rf=(.4,.3,.8),bk=.5 if up_ else .16*ch*(g<70),hea=(0,12,0) if g<56 else (keys(g,[(56,0),(62,26,'io')]),keys(g,[(56,12),(64,-34,'io')]),0),hd=(0,108,14) if g<112 else (0,118,2),crest=0 if g<112 else E_('out',(g-112)/8.),face=dict(open=.8,look=(.1,-.7),brow=(0,.2)) if g<56 else dict(open=1.,look=(.5,.7),brow=(.7,.3)) if g<112 else dict(open=1.,es=1.3,pup=.6,look=(.4,.7),brow=(1.6,-.4)))
    if 78<=g<100: n_=math.sin((g-78)*.9); ph.update(Rh=(34+5*n_,44,26),Rk='fist',Rf=(1,.1,.2),face=dict(open=1.,look=(.4+.5*(n_>0),.6),brow=(1.,.2)))
    pc=dict(Rh=(-14,40,30),Lh=(16,48,34) if not 34<=g<40 else (8,62,42),Rk='claw',Lk='pinch',Rf=(.8,.1,.5),hea=(0,8,0) if not 80<=g<100 else (4*math.sin((g-78)*.9),8,0),towel=1,straw=0,jaw=0,face=dict(open=.42 if not 104<=g<107 else 0,look=(0,-.6) if g<126 else (0,.2),mouth='flat',bend=.12*ch))
    if g>=118: pc.update(hea=(keys(g,[(118,0),(132,12,'io')]),keys(g,[(118,8),(132,-26,'io')]),0))
    o1,o2=roofpair(m,g,ph,pc); sh=V(0,262,0); [ncup(m,V(o['arm'][S][2])+V(0,0,2),1.15,c,t) for o,S,c,t in((o1,'L',BRSB,'c1'),(o2,'R',BRSR,'c2'))]; sticks(m,V(o1['arm']['R'][2]),V(o1['arm']['R'][2])+V(6,14,14),'s1') if not 78<=g<100 else None; sticks(m,V(o2['arm']['L'][2]),V(o2['arm']['L'][2])+V(-6,8,14),'s2')
    lk=LO(lw=4.8,ground=None) if L<.5 else LO(lw=4.8,ground=None,pal=tint(PALW,(.94,.98,1.12),(.8,.86,1.1))); fx=Fx()
    if g>=8: r_=4+keys(g,[(8,0),(60,6,'io'),(110,26,'io'),(150,150,'in')]); glint(fx,sp,r_*3.); fx.poly(ell_(sp[0],sp[1],r_,r_),'#f4ffff')
    im=lay(im,fx); im=glow(im,sp[0],sp[1],80+700*L,'#bfeeff',.1+.7*L) if L>0 else im; im=show(im,m,CAMR,lk); 
    if g>=140: im=cv2.addWeighted(im,1-(g-140)/10.*.8,np.full_like(im,255),(g-140)/10.*.8,0)
    return gr(im,shake(f,120,4,30,2) if f>=120 else (0,0))
CAM9=Cam((60,120,700),(60,170,-160),50)
def turnsig(fx,cam,p,g,s=1,k=1.):
    """it indicates. it was brought up well"""
    if (g//5)%2: c=cam.pr(V(p))[0]; fx.poly(ell_(c[0],c[1],20*k,20*k),INK9); fx.poly(ell_(c[0],c[1],15*k,15*k),'#ffb03a'); fx.poly(ell_(c[0],c[1],8*k,8*k),'#fff0c0')
@shot('s9',112)
def s9(f):
    """it indicates"""
    g=f if f<34 else two(f); cam=CAM9; im=bg('s9',cworld,cam); t=E_('in',g/20.) if g<20 else 1; P0,P1=V(1500,1300,-900),V(430,330,60); 
    pos=P0*(1-t)+P1*t if g<20 else keys(g,[(20,P1),(26,V(300,160,60),'out'),(34,V(430,150,60),'io'),(60,V(420,118,60),'io'),(112,V(420,112+4*math.sin(g*.15),60))]); fx=Fx(); c=cam.pr(pos)[0]; tl=1. if g<20 else max(.16,1-(g-20)/16.)
    a=math.atan2(-.62,.72); tail(fx,(c[0],c[1]),a,1700*tl,150*(.4+.6*tl)*(1 if g>8 else g/8.),g,13); im=lay(im,fx); im=glow(im,c[0],c[1],500,'#bfeeff',.6*max(0,1-abs(g-20)/16.)+.08)
    m=Mod(); w=keys(g,[(18,0),(22,1,'out'),(40,.7),(54,0,'io')]) if g>=18 else 0; fl=math.sin(g*1.3)
    if w<=0: heron(HE(dict(hd=(6 if g<18 else 0,170,10),hea=(30,-20 if g<18 else 0,0),crest=.8 if g<18 else 1.,bk=.3,face=dict(open=1.,es=1.3,pup=.6,look=(.6,.5 if g<18 else 0),brow=(1.4,-.4))),-300,10,30),m) if g<18 or g>=54 else None
    else: heron(dict(HE(dict(),0,0,0),root=(-330-20*w,150+8*fl,0),R=(60,0,80*w),hd=(-406-20*w,180+10*fl,20),hea=(0,0,-20),Rh=(-440+24,150,-6),Lh=(-440+24,164,14),Rk='fist',Lk='fist',Ra=(-262+90*0,150+20*fl,-6),La=(-258,166-20*fl,14),bk=.9,crest=.2,face=dict(open=1.,es=1.3,pup=.5,brow=(1.6,-.6))),m)
    seat(m,-60,30,14,dict(sw=0 if w<=0 else 0,hea=(keys(g,[(60,0),(70,20,'io')]) if g>=60 else 0,0,0),face=dict(open=.42 if not(w>.5) else .2,look=(.6,.1))))
    if g>=8: comet(m,pos,.95,rot(-24),1.,dict(open=1.,look=(-.5,-.1) if g<70 or g>90 else (-.2,-.7),es=1.05)); 
    im=show(im,m,cam,LO(lw=4.2)); fx=Fx()
    if 20<=g<44: r=random.Random(3); [fx.blob([(x+math.cos(q)*s*1.5,y+math.sin(q)*s*.7) for q in np.linspace(0,5.4,8)],'#c89ab0',int(220*(1-(g-20)/24.))) for x,y,s in[((960+(r.uniform(-1,1))*(300+50*(g-20))),r.uniform(640,760),r.uniform(24,60)) for _ in range(16)]]
    if g>=40: turnsig(fx,cam,pos+V(-84,44,40),g,1,1.9)
    if g<20: rays(fx,c[0],c[1],g,20,300,1500,'#dff8ff',(3,12),a=150)
    return gr(lay(im,fx),shake(f,20,16,16,1) if f>=20 else (0,0))
@shot('s10',84)
def s10(f):
    """there is nothing in the book about this"""
    g=two(f); cam=Cam((0,150,250),(0,146,0),46); im=bg('s10',lambda c:cv2.GaussianBlur(cworld(Cam((-60,150,330),(-40,150,-200),52)),(0,0),2.6),cam); m=Mod(); es=keys(g,[(0,1.),(8,1.7,'out'),(12,1.5,'io'),(50,1.5),(58,1.15,'io')]); tr=2.2*math.sin(g*2.1)*(g<48)
    heron(HE(dict(root=(0,86,0),hd=(tr,176 if g<50 else 168,8),hea=(26 if g<50 else keys(g,[(50,26),(56,30,'snap')]),-4 if g<50 else 14,0),bk=keys(g,[(0,0),(10,.9,'io'),(50,.9),(56,.1,'snap')]),crest=keys(g,[(0,0),(7,1.1,'out'),(50,1.1),(60,.2,'io')]),Rh=(-34,96,16),Lh=(34,96,16),Rk='open',Lk='open',Rf=(-.4,.8,.3),Lf=(.4,.8,.3),face=dict(open=1.,es=es,pup=.4 if g<50 else .8,look=(.2,0) if g<50 else (.5,-.8),brow=(2.,-.6) if g<50 else (1.,.4))),-52,0,6),m)
    th=g>=50; k_=E_('snap',(g-50)/5.) if th else 0; capy(CA(dict(root=(0,52,0),hea=(keys(g,[(20,0),(30,-24,'io'),(42,-24),(48,8,'io')]) if g>=20 else 0,keys(g,[(20,0),(30,-14,'io'),(42,-14),(48,0,'io')]) if g>=20 else 0,0),Lh=lp((40,36,14),(58,96,22),k_),Lk='fist',Lf=(.5,.7,-.3) if th else None,sw=2*math.sin(g*.2)*(g>=30)*(g<44),face=dict(open=.42 if not 36<=g<39 else 0,look=(-.5,.2) if 20<=g<44 else (.3,0))),52,20,8),m); im=show(im,m,cam,LO(lw=5.2,ground=None)); im=glow(im,1750,420,620,'#bfeeff',.16); return gr(im)
@shot('s11',116)
def s11(f):
    """a little to the left"""
    g=two(f); cam=Cam((330,120,560),(150,110,-60),44); im=bg('s11',cworld,cam); m=Mod(); sq=keys(g,[(0,1),(60,1),(70,1.12,'io'),(76,.96),(84,1.2,'io'),(90,1.32),(94,.8,'snap'),(100,1.)]); xc=keys(g,[(0,450),(40,150,'io')]); z=keys(g,[(0,110),(40,60,'io'),(60,-40,'io'),(76,-60),(90,-84),(94,-330,'in'),(116,-520,'out')]); jt=((g//2)%2*2-1)*3*(66<=g<92); 
    ww=math.sin(g*.42); a,b=((-30-14*ww,140,30),(30-14*ww,140,30)) if g<60 else ((-26,120,40+20*ww),(26,120,40+20*ww)); hx_=-36
    if g<92: o=heron(HE(dict(Rh=a,Lh=b,Rk='fist',Lk='fist',hd=(0,172,10+8*(g>=60)*ww),crest=.5,hea=(18,0,0),bk=.3+.3*(g>=66),face=dict(open=1.,es=1.15,look=(.6,0),brow=(1.,.4) if g<60 else (-.4,1.))),hx_,60,30),m)[1]; wands(m,o,(0,1,.2) if g<60 else (.2,.4,1),(0,1,.2) if g<60 else (-.2,.4,1))
    fr=dict(open=1.,look=(-.6,-.2)) if g<60 else dict(open=.5 if 80<=g<94 else 1.,look=(-.2,.4))
    m2=Mod(); comet(m2,(xc+jt,98 if g<94 else 92,z),.98 if g<90 else .9,rot(-26 if g<60 else 8),1.,fr,sq=sq); im0=im; im=show(im,m2,cam,LO(lw=4.2)); 
    # once it's inside, the front of the building is in front of it
    if z<-120:
        F=np.zeros((H,W,3),np.float32); k9='s11f'
        if k9 not in _bg: A=np.zeros((H,W,3),np.float32); A[:]=(255,0,255); fr_=cached('cwfront',cw_front); h_=fr_.shape[0]/2.2; hang(A,cam,'cwfront',fr_,(-BW/2,h_,-200),(BW,0,0),(0,-h_,0)); q=(np.abs(A-np.array((255,0,255),np.float32)).max(-1)>30).astype(np.float32); _bg[k9]=cv2.GaussianBlur(q,(0,0),.7)
        M9=_bg[k9][...,None]; im=(im*(1-M9)+im0*M9).astype(np.uint8)
    seat(m,-100,20,24,dict(face=dict(open=.42,look=(.7,0)),hea=(24,0,0))); 
    if g>=92: heron(HE(dict(root=(0,60,-10),R=(0,-20,0),Ra=(-14,9,30),La=(14,9,30),hd=(0,140,-6),hea=(-30 if g<104 else 10,0,0),crest=1.,Rh=(-40,40,-20),Lh=(40,40,-20),Rk='open',Lk='open',face=dict(open=1.,es=1.4,pup=.5,look=(-.6,0),brow=(1.8,-.4))),hx_-40,80,40),m)
    im=show(im,m,cam,LO(lw=4.2)); fx=Fx()
    if g<60: turnsig(fx,cam,V(xc,98,z)+rot(-16)@V(-84,44,40),g,1,1.7)
    if 94<=g<104: c=cam.pr(V(150,96,-190))[0]; ploing(fx,c[0],c[1],250+14*(g-94),13,10); 
    return gr(lay(im,fx),((g//2%2*2-1)*3*(66<=g<92),0) if g<92 else shake(f,94,14,10,3))


CT=Cam((40,118,352),(0,100,-60),48)
def hose(m,h,tip,melt=0,g=0): h,tip=V(h),V(tip); d=nz(tip-h); m.chain([h-d*30+V(0,-40,-10),h-d*16+V(0,-14,-4),h],[3.6]*3,BRSB,'ho','h',None,0); m.cone(h,h+d*16,4,3.4,CHR9,'ho','n',None,0) if not melt else m.chain([h,h+d*10,h+d*17+V(0,-6,0),h+d*18+V(0,-17,0)],[4,3.6,3.4,2.4],CHR9,'ho','n',None,0)
def drops(fx,a,b,g,n=26,seed=1,c='#8fd4f0',arc=60):
    a,b=V2_(a),V2_(b); r=random.Random(seed)
    for i in range(n): t=(g*.11+i/n)%1; q=a+(b-a)*t+np.array([r.uniform(-1,1)*50*t,-arc*math.sin(t*3.14)+r.uniform(-1,1)*40*t]); s=r.uniform(8,20)*(.5+t); an=math.atan2(*(b-a)[::-1]); P_=[(q[0]+math.cos(u)*s*1.7*math.cos(an)-math.sin(u)*s*.7*math.sin(an),q[1]+math.cos(u)*s*1.7*math.sin(an)+math.sin(u)*s*.7*math.cos(an)) for u in np.linspace(0,6.283,13)[:-1]]; fx.poly(P_,c); fx.poly([(q[0]+(x-q[0])*.45-2,q[1]+(y-q[1])*.45-3) for x,y in P_],'#e8fbff')
def V2_(p): return np.array([float(p[0]),float(p[1])])
def puffs(fx,L,c=('#f6fbff','#b8d0e4')):
    for x,y,r in L: fx.poly(ell_(x,y,r+4,r+4),INK9)
    for x,y,r in L: fx.poly(ell_(x,y,r,r),c[1])
    for x,y,r in L: fx.poly(ell_(x-r*.10,y-r*.14,r*.86,r*.84),c[0])
@shot('s12',150)
def s12(f):
    """page one: water"""
    g=two(f); im=bg('s12',ctun,CT); m=Mod(); C0=V(74,92,-120); hot9=keys(g,[(0,1),(150,1)]); 
    spr=12<=g<38; ph=66<=g; fcC=dict(open=1.,look=(-.7,-.3) if g<100 else (-.6,-.6)); jit=.6*math.sin(g*2.1)*spr; comet(m,C0+V(jit,0,0),.95,rot(-10),1.,fcC)
    if g<62:
        pc=dict(root=(0,52,0),Rh=(-10,60,36),Lh=(18,64,40),Rk='fist',Lk='fist',Rf=(.6,.2,.8),Lf=(.3,.2,.9),face=dict(open=.42 if not 46<=g<49 else 0,look=(.4,.1) if g<42 else (.2,-.6)),hea=(0,0 if g<42 else 16,0)); p=CA(pc,-58,20,58); o=capy(p,m)[1]; h=V(o['arm']['L'][2]); d=nz(C0-h+V(0,10,0)); hose(m,h+d*4,h+d*24,g>=42,g)
        heron(HE(dict(Rh=(-14,96,22),Lh=(10,86,26),Rk='claw',Lk='pinch',hd=(0,164,16),hea=(0,26 if g<10 else -4,0),crest=.2 if g<40 else 1.,bk=0 if g<40 else .6,face=dict(open=.9,look=(.1,-.7),brow=(-.2,.6)) if g<10 else dict(open=1.,look=(.5,0),brow=(.4,.2)) if g<40 else dict(open=1.,es=1.3,pup=.5,look=(.5,-.3),brow=(1.6,-.4))),-126,24,50),m)
    else:
        # page two: sponge, on a long stick
        k9=keys(g,[(62,0),(74,1,'io'),(96,1),(104,.0,'io')]); bn=g>=88; tip=V(lp((-40,150,40),(-2,110,-56),k9)); pc=dict(Rh=(-20,74,30),Lh=(20,92,36),Rk='fist',Lk='fist',face=dict(open=.42 if not 112<=g<115 else 0,look=(.5,.3) if g<100 else (.1,.6))); p=CA(pc,-66,30,58); o=capy(p,m)[1]; a_=V(o['arm']['R'][2]); b_=V(o['arm']['L'][2]); u=nz(b_-a_); stick(m,a_-u*20,tip,2.2,CARYD,'spst'); sponge(m,tip+nz(tip-b_)*6,rot(40,0,20*math.sin(g*.9)*(74<=g<88)),1.7,bn)
        if bn and g>=126: r=random.Random(3); [m.ell(tip+V(r.uniform(-20,20),-(g-126)*(g-126)*.35-r.uniform(0,20),r.uniform(-10,10)),np.eye(3),(5,5,5),PUPL,'cr',i,None,0) for i in range(7)] if g<140 else None
        heron(HE(dict(Rh=(-14,96,22),Lh=(10,86,26),Rk='claw',Lk='pinch',hd=(0,164,16) if g<108 else (14,158,26),hea=(0,20 if g<72 else 0,0) if g<108 else (30,-10,0),crest=.3 if g<92 else .9,bk=0 if g<92 else .4,face=dict(open=.9,look=(.1,-.7),brow=(-.2,.6)) if g<72 else dict(open=1.,look=(.6,0),brow=(.4,.2)) if g<92 else dict(open=1.,es=1.2,pup=.6,look=(.5,.5),brow=(1.4,-.4))),-128,30,50),m)
    # the book with the eleven points
    im=show(im,m,CT,LT()); fx=Fx(); c=CT.pr(C0+V(-70,20,50))[0]; 
    if spr: q0=CT.pr(h+d*24)[0]; drops(fx,q0,c,g,24)
    if 16<=g<62: k=min(1,(g-16)/10.)*(1 if g<40 else max(0,1-(g-40)/22.)); r=random.Random(4); puffs(fx,[(c[0]+r.uniform(-1,1)*(260+8*(g-16)),c[1]-r.uniform(-.4,1)*(220+8*(g-16)),r.uniform(70,170)*k) for _ in range(20)]) if k>.04 else None
    if 78<=g<126: s_=CT.pr(tip)[0]; r=random.Random(7); [fx.poly(ell_(s_[0]+20*math.sin(g*.3+i*2)+r.uniform(-20,20),s_[1]-30-((g*7+i*50)%260),(16-i)*1.4,(16-i)*1.4),'#3a3048' if bn else '#e6f2f8',150) for i in range(6)]
    if 86<=g<92: s_=CT.pr(tip)[0]; star(fx,s_[0],s_[1],150-12*(g-86),seed=g,n=9,cols=(('#ff7a22',1.),('#ffd45a',.7),('#fffbe6',.4)))
    return gr(lay(im,fx))
@shot('s13',76)
def s13(f):
    """page twelve isn't in the book"""
    g=two(f); cam=Cam((-10,86,190),(0,84,0),38); im=bg('s13',lambda c:cv2.GaussianBlur(ctun(Cam((-60,110,300),(60,100,-300),52)),(0,0),2.4),cam); m=Mod(); sn=g>=30; a=keys(g,[(10,0),(20,1,'io'),(29,1.25,'io'),(31,.9,'snap'),(38,0,'io')]) if g>=10 else 0; b=keys(g,[(44,0),(54,1,'io')]) if g>=44 else 0
    pc=dict(root=(0,52,0),glove=3 if g>=12 else 1,Rh=lp((-20,48,26),(-4,58,40),min(1,a)) if g<44 else lp((-20,48,26),(-26,100,-6),min(1,b*2) if b<.5 else 1) if g<54 else keys(g,[(54,(-26,100,-6)),(60,(-24,60,40),'out')]),Lh=lp((20,48,26),(16,62,34),min(1,a)) if g<54 else keys(g,[(54,(20,48,26)),(60,(24,70,40),'out')]),Rk='pinch' if a>.2 and g<34 else 'fist' if g>=48 else 'relax',Lk='open' if g<44 else 'fist',Lf=(0,1,.2) if a>.2 and g<54 else None,Lp=(0,0,-1),face=dict(open=.42 if not 4<=g<7 else 0,look=(0,.0) if g<10 or g>=36 else (.1,-.6)),hea=(0,8 if 10<=g<34 else 0,0),sw=3*math.sin(g*.25)*(g<10)); o=capy(CA(pc,0,0,8),m)[1]
    if g>=48:
        p1=V(o['arm']['R'][2]); p2=V(o['arm']['L'][2]) if g>=58 else p1+V(8,60,10); u=nz(p2-p1); stick(m,p1-u*26,p1+u*96,3.,CARYD,'pk'); e=p1+u*88; pr=nz(np.cross(u,(0,0,1))); [m.cone(e,e+s_*pr*34-u*8,6,2.2,CHR9,'pk',('h',s_),None,0,1,.8) for s_ in(-1,1)]
    im=show(im,m,cam,LT(lw=5.4,ground=None)); fx=Fx()
    if 30<=g<36: c=cam.pr(V(o['arm']['L'][2]))[0]; ploing(fx,c[0],c[1],120+10*(g-30),9,9)
    if 58<=g<66: q=cam.pr(e)[0]; glint(fx,q,130*(1-abs(g-61)/6.))
    return gr(lay(im,fx),shake(f,30,5,5,1) if f<40 else (0,0),vig=.24)
def sat9(m,o,R,k=1.,tag='sa'): o=V(o); m.box(o,R,(9*k,9*k,13*k),2*k,CHR9,tag,'b',None,0); [m.box(o+R@V(s*27,0,0)*k,R,(15*k,1.4*k,10*k),.8*k,BRSB,tag,('p',s),None,0) for s in(-1,1)]; stick(m,o+R@V(0,9,0)*k,o+R@V(0,24,0)*k,1.*k,PUPL,tag); m.ell(o+R@V(0,25,0)*k,R,(3*k,3*k,3*k),BRSR,tag,'a',None,0)
def boot9(m,o,R,k=1.,tag='bo'): o=V(o); g=m.grp(); m.cone(o+R@V(0,16,-2)*k,o+R@V(0,0,-2)*k,8*k,7*k,TOWW,tag,'s',g,0,cap=1.4*k,mat2=PUPL); m.ell(o+R@V(0,-2,5)*k,R,(8*k,6.4*k,14*k),TOWW,tag,'s',g,4*k); m.box(o+R@V(0,-7,4)*k,R,(8.6*k,2*k,14.6*k),1.6*k,PUPL,tag,'l',None,0)
def flag9(m,o,R,k=1.,tag='fl'): o=V(o); stick(m,o,o+R@V(0,52,0)*k,1.4*k,CHR9,tag); m.box(o+R@V(16,42,0)*k,R,(15*k,9*k,1.*k),.8*k,BRST,tag,'f',None,0)
def cone9(m,o,R,k=1.,tag='tc'): o=V(o); m.cone(o,o+R@V(0,32,0)*k,12*k,2.6*k,TOWL,tag,'c',None,0,cap=1*k); m.cone(o+R@V(0,11,0)*k,o+R@V(0,18,0)*k,9.3*k,7.2*k,TOWW,tag,'w',None,0,cap=.4*k); m.box(o,R,(14*k,1.8*k,14*k),1.2*k,TOWL,tag,'b',None,0)
def clock9(m,o,R,k=1.,g=0,tag='ck'): o=V(o); m.cone(o-R@V(0,0,4)*k,o+R@V(0,0,4)*k,13*k,13*k,BRSR,tag,'c',None,0,cap=1.6*k); m.cone(o+R@V(0,0,4)*k,o+R@V(0,0,5)*k,10*k,10*k,EYEW,tag,'f',None,0); [m.ell(o+R@V(s*8,13,0)*k,R,(5*k,4*k,4*k),CHR9,tag,('b',s),None,0) for s in(-1,1)]; stick(m,o+R@V(0,0,5.6)*k,o+R@V(0,7,5.6)*k,.9*k,PUPL,tag+'h'); stick(m,o+R@V(0,0,5.6)*k,o+R@V(5,-2,5.6)*k,.9*k,PUPL,tag+'h')
def ufo9(m,o,k=1.,g=0,face=1,tag='uf'): o=V(o); m.cone(o,o+V(0,3,0)*k,20*k,20*k,MINT,tag,'d',None,0,cap=2*k); m.ell(o+V(0,6,0)*k,np.eye(3),(11*k,10*k,11*k),GLAS,tag,'g',None,0); m.ell(o+V(0,8,4)*k,np.eye(3),(6*k,6.4*k,5*k),TREG,tag,'a',None,0); [m.ell(o+V(s*2.6,9,8.4)*k,np.eye(3),(1.7*k,2.2*k,1.2*k),PUPL,tag,('e',s),None,0) for s in(-1,1)]; [m.ell(o+V(math.sin(a+g*.2)*18,1.4,math.cos(a+g*.2)*18)*k,np.eye(3),(2.2*k,)*3,STAR9,tag,('l',i),None,0) for i,a in enumerate(np.linspace(0,5.2,6))]
THG=[sat9,boot9,flag9,cone9,clock9]
@shot('s14',168)
def s14(f):
    """things that got stuck over the years"""
    g=two(f); im=bg('s12',ctun,CT); m=Mod(); C0=V(40,92,-120); d=keys(g,[(0,1.),(16,.96),(30,.84),(44,.72),(58,.58),(72,.42),(86,.3),(100,.2),(140,.12)]); hs=(12,26,40,54,68,82,96); nh=[h for h in hs if h<=g]; sh_=0
    for h in hs:
        if h<=g<h+5: sh_=(5-(g-h))*1.4*((g//2)%2*2-1)
    eyes=dict(open=1.,look=(-.6,-.2)) if g<72 else dict(open=.0 if 74<=g<78 else 1.,look=(-.6,.1),smile=.5) if g<104 else dict(open=1.,look=(0,-.6),smile=.8); comet(m,C0+V(sh_,0,0),.95,rot(-8+2*math.sin(g*.2)),d,eyes)
    # swing: up slowly, down at once
    ph=0
    for h in hs:
        if h-10<=g<h: ph=E_('io',(g-h+10)/8.)
        elif h<=g<h+4: ph=-.35
    if g>=102: ph=keys(g,[(102,0),(110,.2)])
    side=(-1)**len(nh); pc=dict(Rh=lp((-16,64,34),(-22,104,10),max(0,ph)),Lh=lp((16,72,38),(6,116,6),max(0,ph)),Rk='fist',Lk='fist',R=(0,-8*max(0,ph)+14*max(0,-ph),0),face=dict(open=.42 if ph>=0 else .2,look=(.5,.2)),hea=(0,-10*max(0,ph),0)); o=capy(CA(pc,-78,34,50),m)[1]; p1,p2=V(o['arm']['R'][2]),V(o['arm']['L'][2]); w=nz(rot(50)@V(-.2,.9,-.6)*max(0,ph)+rot(50)@V(.15,.35,1.)*(1-max(0,ph))+rot(50)@V(0,-.5*max(0,-ph)*2,0)); stick(m,p1-w*14,p1+w*74,2.6,CARYD,'pk'); e=p1+w*70; pr=nz(np.cross(w,rot(50)@V(1,0,0))); [m.cone(e,e+s_*pr*26-w*7,5,1.8,CHR9,'pk',('h',s_),None,0,1,.8) for s_ in(-1,1)]
    # what falls off, and somebody who sorts it by size
    for i,(fn,h) in enumerate(zip(THG,hs)):
        if g>=h:
            t=(g-h)/24.; xl=(-34+26*i if 0 else (30,64,2,94,-24)[i]); x0,y0,z0=(0,150,-60); xx=x0+(xl-x0)*min(1,t*1.5); zz=z0+(70+8*(i%2)-z0)*min(1,t*1.5); y=max(9 if i in(0,1,4) else 2,y0+170*t-620*t*t) if t<1.2 else (9 if i in(0,1,4) else 2); on=y<10 and t>.5; ra=(0 if on else t*420); rr=rot(20*i,0,ra)
            if i==4: clock9(m,(xx+(1.5*((g//2)%2*2-1) if on and g<h+50 else 0),y+5,zz),rr,1.,g)
            elif i==0: sat9(m,(xx,y,zz),rot(30,0,ra if not on else 14),.8)
            else: fn(m,(xx,y,zz),rr,.95 if i!=2 else .8)
    if g>=82:
        t=(g-82)/24.; u=V(20,130,-60)+V(-60*t,20*math.sin(t*4)+60*t*t*.4,140*t); (ufo9(m,u,.9,g) if t<2.4 else None)
    hx9=-186; wr=g>=104; heron(HE(dict(Rh=(-12,92,26),Lh=(12 if not wr else 12+4*math.sin(g*.8),92,30),Rk='claw',Lk='pinch',hd=(0,166 if not wr else 156,14 if not wr else 26),hea=(keys(g,[(0,20),(60,20),(70,10),(104,40,'io')]),0 if not wr else 26,0),crest=.4 if 80<=g<110 else .1,bk=.5 if 82<=g<104 else 0,face=dict(open=1.,look=(.6,-.1),brow=(.8,.2),es=1.1) if g<104 else dict(open=.8,look=(.5,-.7) if (g//12)%2 else (-.2,-.7),brow=(-.2,.5))),hx9,-66,56),m)
    im=show(im,m,CT,LT()); fx=Fx()
    for h in hs:
        if h<=g<h+8: c=CT.pr(C0+V(-50,30,70))[0]; r=random.Random(h); star(fx,c[0],c[1],130-14*(g-h),seed=h,n=9,cols=(('#fff6de',1.),('#8fd4f0',.5))) if g<h+4 else None; [fx.blob([(c[0]+math.cos(a)*(60+34*(g-h))+math.cos(q)*s,c[1]+math.sin(a)*(40+26*(g-h))+3.2*(g-h)**2+math.sin(q)*s) for q in np.linspace(0,5,5)],'#7a6a78') for a,s in[(r.uniform(-3.1,.2),r.uniform(7,20)) for _ in range(9)]]
    return gr(lay(im,fx),(sh_*.8,abs(sh_)*.6))
@shot('s15',92)
def s15(f):
    """under all that it is blue, and ticklish"""
    g=two(f); cam=Cam((10,104,300),(6,96,0),42); im=bg('s15',ctun,cam); m=Mod(); tk=g>=36; w=math.sin(g*1.1)*tk; fc=dict(open=0. if 6<=g<10 else 1.,look=(-.3,-.8),smile=.5) if g<22 else dict(open=1.,look=(.6,.2),smile=.7) if g<36 else dict(open=1.,froh=1,mouth='lach',look=(0,0)); comet(m,(6+7*w,96+4*abs(w),-30),1.04,rot(6*w,0,7*w),.0 if g>=2 else .06,fc,sq=1+.05*w); bx=keys(g,[(20,1),(36,0,'io')])
    [roller(m,s*(112+120*bx-6*w*s),10,s*g*1.3,176,30,c,'ro%d'%s) for s,c in((-1,(BRSR,BRST)),(1,(BRSB,TOWW)))]; im=show(im,m,cam,LT(lw=5.)); fx=Fx()
    if g<20: [glint(fx,(q,y),a*(1-abs(g-t)/6.)) for q,y,a,t in((640,300,120,6),(1220,420,90,11),(900,760,80,15)) if abs(g-t)<6]
    if tk: r=random.Random(5); [ (fx.poly(ell_(x,y,s+3,s+3),'#7fb0c8'),fx.poly(ell_(x,y,s,s),'#f4fbff')) for x,y,s in[(960+r.choice((-1,1))*r.uniform(260,560),900-((g*r.uniform(8,16)+r.uniform(0,900))%900),r.uniform(10,34)) for _ in range(26)]]
    return gr(lay(im,fx))
@shot('s16',132)
def s16(f):
    """point eleven: dry"""
    g=two(f); cam=Cam((-112,118,330),(26,108,-60),52); im=bg('s16',ctun,cam); m=Mod(); C0=V(40,96,-170); on=g>=30; k=keys(g,[(30,.0),(50,.25,'io'),(84,.7,'io'),(132,1.5,'in')]) if on else 0; b_=E_('snap',(g-24)/4.) if g>=24 else 0; sk=((g//2)%2*2-1)*2.5*k
    comet(m,C0+V(sk,0,0),.98,rot(-12),0.,dict(open=1.,look=(-.6,0),smile=.8) if g<60 else dict(open=1.,look=(.8,-.1),mouth='o') if g<100 else dict(open=1.,es=1.15,look=(-.7,-.1),mouth='o',pup=.8)); m.box((-140,96,-60),rot(90),(15,20,6),3,CHR9,'pan','b',None,0); m.ell((-133 if g<27 else -136,96,-60),np.eye(3),(5,9,9),BRSR,'pan','k',None,0)
    bl=k*1.2; q=HE(dict(Rh=(-20,96,24),Lh=(24,96,20) if b_<=0 else (26,100,20),hd=(0-26*bl,168,12-14*bl),hea=(0,-6 if g<24 else 0,0),crest=keys(g,[(0,.1),(24,.1),(30,.5),(84,1.3,'io')]),bk=0 if g<60 else .4+.4*k,Rk='fist',Lk='open',face=dict(open=.7,look=(0,0),brow=(-.2,.6)) if g<30 else dict(open=.0,brow=(.2,.2)) if g<56 else dict(open=1.,es=1.2+.2*k,pup=.6,look=(.6,.3),brow=(1.6,-.4))),-92,-30,48)
    if b_>0 and g<44: q['Rh']=(-126,96,-54); q['Rf']=(-1,0,0); q['Rk']='zeig' if 0 else 'open'
    heron(q,m); capy(CA(dict(Rh=(-26,48,24),Lh=(26,48,24),hea=(keys(g,[(60,0),(72,-20,'io')]) if g>=60 else 0,0,0),face=dict(open=.42 if not 90<=g<93 else 0,look=(-.5,.2) if g>=60 else (0,0)),sw=-6*k),104,70,-48),m)
    im0=im; fx=Fx(); c=cam.pr(C0+V(30,20,-60))[0]
    if on: tail(fx,(c[0],c[1]-10),.12+.05*math.sin(g*.2),260+1500*min(1,k),120+420*k,g,int(9+12*min(1,k)),4,.6); im=lay(im,fx)
    im=show(im,m,cam,LT()); fx=Fx()
    if g>=70: 
        r=random.Random(g//3); n=int(2+5*k)
        for i in range(n): x,y=c[0]+r.uniform(-500,500),c[1]+r.uniform(-330,260); P_=[(x,y)]; 
        for i in range(n):
            x,y=c[0]+r.uniform(-560,560),c[1]+r.uniform(-330,260); P_=[(x,y)]
            for _ in range(4): x+=r.uniform(-60,60); y+=r.uniform(-60,60); P_.append((x,y))
            fx.ink(np.array(P_,float),15,INK9); fx.ink(np.array(P_,float),9,'#fff6a8')
    if 26<=g<32: c1=cam.pr(V(-120,96,-52))[0]; ploing(fx,c1[0],c1[1],90+8*(g-26),8,8)
    return gr(lay(im,fx),((f//2%2*2-1)*5*k,(f//3%2*2-1)*4*k))


def scamp(cam): return cam
@shot('s17',92)
def s17(f):
    """the whole shop"""
    g=two(f); cam=Cam((-40,130,860),(-40,190+keys(g,[(40,0),(92,90,'io')]),-300),50); im=bg('s17',lambda c:cworld(Cam((-40,130,860),(-40,190,-300),50),bld=0),cam) if g<40 else cworld(cam,bld=0); lift=keys(g,[(0,0),(30,0),(44,26,'io'),(60,40,'io'),(92,560,'in')]); jt=((g//2)%2*2-1)*(3 if g<44 else 2)*(g<72); tl=keys(g,[(0,0),(30,0),(44,3,'io'),(60,-2,'io'),(92,12,'in')]); T=(jt,lift,0); Rm=rot(0,0,tl)
    fx=Fx(); pc=cam.pr(V(150+jt,92+lift,-420))[0]; tail(fx,(pc[0]+60,pc[1]-10+lift*.2),keys(g,[(0,-.42),(34,-.30),(56,.7,'io'),(92,1.05,'io')]),980+lift*1.6,190+lift*.4,g,17,5,.7); im=lay(im,fx); d=im.astype(np.float32); Q=cbuild(d,cam,T,Rm,1,420,1,1 if lift>1 else 0); im=np.clip(d,0,255).astype(np.uint8)
    if lift>2:                                             # a hole stays behind
        fx=Fx(); q=cam.pr(np.array([(-430,0,-110),(430,0,-110),(430,0,-640),(-430,0,-640)],float))[0]
    m=Mod(); W_=lambda p:tuple(Q(p)); hb=Q((-205,170,-160)); a=20*math.sin(g*.5)
    if g<30: heron(HE(dict(hd=(0,166,10),crest=1.1,bk=.8,Rh=(-40,110,20),Lh=(40,110,20),Rk='open',Lk='open',face=dict(open=1.,es=1.4,pup=.5,look=(0,-.4),brow=(1.8,-.4))),-160,-120,10),m)
    else: o_=hb+V(0,-60,30); heron(dict(HE0,root=tuple(o_),R=(0,10,a*.5),hd=tuple(o_+V(4,86,20)),hea=(0,-10,0),Rh=tuple(hb+V(-24,8,26)),Lh=tuple(hb+V(24,8,26)),Rk='fist',Lk='fist',Ra=tuple(o_+V(-14-a*.6,-74,6)),La=tuple(o_+V(10-a*.8,-70,16)),bk=1.,crest=1.1,face=dict(open=1.,es=1.5,pup=.45,look=(0,-.8),brow=(2.,-.6))),m)
    s_=Q((-60,0,-120)); i0=m.snap(); seat(m,0,0,0,dict(sw=0)); shift(m,i0,tuple(s_)); im=show(im,m,cam,LO(lw=4.0,ground=None)); fx=Fx()
    if 26<=g<70: r=random.Random(3); u=(g-26)/44.; [fx.blob([(x+math.cos(q)*s*1.5,y+math.sin(q)*s*.8) for q in np.linspace(0,5.4,8)],'#c89ab0',int(200*(1-u))) for x,y,s in[((960+r.uniform(-1,1)*(380+500*u)),r.uniform(690,800)-60*u,r.uniform(30,80)*(1+u)) for _ in range(22)]]
    return gr(lay(im,fx),((f//2%2*2-1)*4*(f<72),(f//3%2*2-1)*4*(f<72)))
def fly(im,cam,g,T,Rm,ph,pc,cf,hdg=0,hold=(-205,170,-160),lw=4.2,cap_=(-60,0,-120),capy_yaw=0,body=None,extra=None,ty=(1.,)):
    """the comet pulls, the shop follows"""
    d=im.astype(np.float32); Q=cbuild(d,cam,T,Rm,1,420,1,1); im=np.clip(d,0,255).astype(np.uint8); m=Mod(); cp=Q((150,108,60)); comet(m,cp,.98,Rm@rot(hdg),0.,cf,sq=1.)
    hb=Q(hold); i0=m.snap(); 
    if ph is not None: o_,b_=ph(hb); heron(b_,m)
    i0=m.snap(); seat(m,0,0,capy_yaw,pc) if body is None else body(m); turn9(m,i0,Rm,(0,0,0)); shift(m,i0,tuple(Q(cap_))); 
    if extra: extra(m,Q)
    im=show(im,m,cam,LO(lw=lw,ground=None,pal=tint(PALW,(.92,.94,1.08),(.74,.76,1.0)))); return im,Q
def hang_on(g,fr=None,sw=26):
    def p(hb):
        a=sw*math.sin(g*.4); b=sw*math.cos(g*.4); o_=hb+V(-10-abs(a)*.3,-56,34); return o_,dict(HE0,root=tuple(o_),R=(0,10,a*.6),hd=tuple(o_+V(4,86,22)),hea=(0,-6,0),Rh=tuple(hb+V(-24,8,28)),Lh=tuple(hb+V(24,8,28)),Rk='fist',Lk='fist',Ra=tuple(o_+V(-16-a,-66+abs(b)*.4,10+b*.4)),La=tuple(o_+V(10-a*1.2,-62,20-b*.4)),bk=.9,crest=.9,face=fr or dict(open=1.,es=1.4,pup=.5,look=(0,-.6),brow=(1.8,-.5)))
    return p
def planet(im,x,y,r,c,ring=None,g=0,seed=1,clean=None):
    fx=Fx(); rr=random.Random(seed); fx.poly(ell_(x,y,r+7,r+7,60),INK9); fx.poly(ell_(x,y,r,r,60),c[0]); 
    lay9=Fx(); [lay9.blob([(x+u*r*1.2,y+(v+.10*math.sin(u*4+seed+v*9))*r) for u in np.linspace(-1,1,9)]+[(x+u*r*1.2,y+(v+h+.08*math.sin(u*5+seed*2+v*7))*r) for u in np.linspace(1,-1,9)],c[1+i%2]) for i,(v,h) in enumerate(((-.72,.18),(-.30,.22),(.12,.14),(.44,.24)))]; lay9.blob([(x+math.cos(q)*r*1.02,y+math.sin(q)*r*1.02) for q in np.linspace(-.6,2.2,14)]+[(x+math.cos(q)*r*.78-r*.10,y+math.sin(q)*r*.78-r*.10) for q in np.linspace(2.2,-.6,14)],c[3])
    A=lay9.a.copy(); mk=Fx(); mk.poly(ell_(x,y,r,r,60),'#ffffff'); A=(A.astype(np.uint16)*mk.a[...,3:4]//255).astype(np.uint8); im=over(over(im,fx.a),A); return im
@shot('s18',156)
def s18(f):
    """rather far from home"""
    g=two(f); u=f/156.; cam=Cam((0,170,1250),(0,150,-200),50); im=space(cam,int(f*4)); im=planet(im,1660-560*u,300+60*u,190,('#f0b070','#e09058','#f6cc90','#c0704e')); fx=Fx()
    # its ring, in front and behind
    rx,ry=(1660-560*u),(300+60*u); L_=lambda k,a0,a1:np.array([(rx+math.cos(q)*k*1.0,ry+math.sin(q)*k*.24+math.cos(q)*k*.10) for q in np.linspace(a0,a1,60)]); [ (fx.ink(L_(k,0,math.pi),w+8,INK9),fx.ink(L_(k,0,math.pi),w,c)) for k,w,c in((330,34,'#e8c0c8'),(384,20,'#c890b0'))]; im=lay(im,fx)
    im=planet(im,300-240*u,820,120,('#8fd0c0','#6cb0b0','#b8e8d0','#4f8c9c'),seed=4); X=keys(g,[(0,-1500),(60,-120,'out'),(156,240,'io')]); Y=150+40*math.sin(g*.08)+60; rl=8*math.sin(g*.07); T=(X,Y-200,0); Rm=rot(-14+8*math.sin(g*.05),0,rl); fx=Fx(); c=cam.pr(V(T)+V(150,100,60))[0]; tail(fx,(c[0]-10,c[1]),math.pi-.12+.06*math.sin(g*.1),1500,210,g,17,5,.5); im=lay(im,fx); im,Q=fly(im,cam,g,T,Rm,hang_on(g),dict(sw=0,face=dict(open=.42 if not 80<=g<84 else 0,look=(.4,0)),hea=(12,0,0)),dict(open=1.,look=(.7,.2),smile=.9),30); return gr(im)
@shot('s19',124)
def s19(f):
    """work is work"""
    g=two(f); cam=Cam((-60,150,420),(-40,150,-120),50); im=space(cam,900+int(f*4)); mx=keys(g,[(0,2700),(36,1240,'out'),(88,1180),(124,-800,'in')]); my=110; R0=500; T=(-60,-190+8*math.sin(g*.12),-60); Rm=rot(-6,0,3*math.sin(g*.1))
    im=planet(im,mx,my,R0,('#b8b0c4','#a49cb4','#c8c2d0','#8c84a4'),seed=2); fx=Fx(); [ (fx.poly(ell_(mx+a*R0,my+b*R0,q*R0+4,q*R0*.9+4),INK9),fx.poly(ell_(mx+a*R0,my+b*R0,q*R0,q*R0*.9),'#948ca8')) for a,b,q in((-.70,.20,.11),(.42,.10,.14),(.30,.62,.10),(-.02,.36,.07),(.72,.42,.08))]; im=lay(im,fx)
    wp=keys(g,[(44,0),(50,0),(74,1,'io')]) if g>=44 else 0; pv=V(0,0,-200); Q0=lambda p:V(T)+pv+Rm@(V(p)-pv); cp=(-70,262,-150); E0=lambda w:V(cp)+V(20,166+118*w,30); tx=cam.pr(Q0(E0(0)))[0]; ty=cam.pr(Q0(E0(wp)))[0][1]
    if g>=50:                                              # one stripe of clean moon
        ox=mx-1240+0 if g>=74 else 0; x0=cam.pr(V(-60,-190,-60)+pv+(V(E0(0))-pv))[0][0]-62+(mx-1210 if g>=88 else 0); A=Fx(); y1=my+R0+20; y0=ty if g<74 else cam.pr(Q0(E0(1)))[0][1]-0; y0=min(y0,cam.pr(V(-60,-190,-60)+pv+(V(E0(1))-pv))[0][1]+6) if g>=74 else y0; A.poly([(x0,y0),(x0+124,y0),(x0+124,y1),(x0,y1)],'#fff8dc'); A.poly([(x0+18,y0),(x0+34,y0),(x0+34,y1),(x0+18,y1)],'#ffffff'); mk=Fx(); mk.poly(ell_(mx,my,R0,R0,60),'#ffffff'); im=over(im,(A.a.astype(np.uint16)*mk.a[...,3:4]//255).astype(np.uint8))
        if 76<=g<92: fx=Fx(); [glint(fx,(x0+62+d,y0+dy),a_*(1-abs(g-t)/7.)) for d,dy,a_,t in((-10,60,120,80),(20,190,90,86)) if abs(g-t)<7]; im=lay(im,fx)
    def body(m):
        th=g>=84; r_=g>=30 and g<84; pc=dict(root=(0,52,0),Rh=(4,92+30*wp,30) if r_ else (-24,48,24),Lh=(22,120+36*wp,26) if r_ else (30,86,30) if th else (26,48,24),Rk='fist',Lk='fist',Lf=(0,1,.1) if th else None,Rf=(0,.6,.8) if r_ else None,face=dict(open=.42 if not 92<=g<95 else 0,look=(.1,.6) if r_ else (0,0)),hea=(0,-24 if r_ else 0,0)); o=capy(CA(pc,0,0,0),m)[1]; a=V(o['arm']['R'][2]); b=V(o['arm']['L'][2]); e=V(20,166+118*wp,30) if r_ else a+V(-6,120,0); stick(m,a-nz(e-a)*16,e,2.2,CHR9,'sq'); m.box(e,rot(0,0,0),(29,4,4),1.6,PUPL,'sq','b',None,0)
    im,Q=fly(im,cam,g,T,Rm,lambda hb:(lambda o_:(o_,dict(HE0,root=tuple(o_),R=(30,14,8*math.sin(g*.3)),hd=tuple(o_+V(-24,64,30)),hea=(20,46,10*math.sin(g*.25)),Rh=tuple(hb+V(-24,8,28)),Lh=tuple(o_+V(12,58,34)),Rk='fist',Lk='open',Lf=(-.4,1,.1),Ra=tuple(o_+V(-16,-70,10)),La=tuple(o_+V(12,-72,16)),bk=.1,crest=.1,face=dict(open=.45,es=1.05,pup=.7,look=(0,-.8),brow=(.8,-.6)))))(hb+V(0,-56,34)),None,dict(open=1.,look=(.7,.2),smile=.9),30,cap_=cp,body=body); return gr(im)
@shot('s20',116)
def s20(f):
    """oh"""
    g=two(f); cam=Cam((300,190,620),(130,150,-40),46); im=space(cam,1700+int(f*3)); T=(0,20*math.sin(g*.12),0); Rm=rot(18,0,3*math.sin(g*.1)); tr=keys(g,[(0,34),(14,34),(24,-54,'io'),(52,-54),(60,-6,'io')]) if g<70 else keys(g,[(60,-20),(74,20,'io')]); fc=dict(open=1.,look=(.6,.2),smile=.8) if g<18 else dict(open=0. if 30<=g<33 or 38<=g<41 else 1.,es=1.05,look=(-.7,.1),mouth='o' if g>=26 else 'line') if g<56 else dict(open=1.,es=1.2,pup=.7,look=(-.1,-.1) if g<74 else (.3,-.8),mouth='o' if g<72 else 'line',smile=-.6)
    fx=Fx(); c=cam.pr(V(150,110,60))[0]; tail(fx,(c[0],c[1]),2.7+.06*math.sin(g*.1),1300,180,g,15,5,.5) ; im=lay(im,fx); im,Q=fly(im,cam,g,T,Rm,hang_on(g,dict(open=1.,es=1.2,look=(.7,0),brow=(.6,1.)) if g<60 else None,14 if g<60 else 26),dict(sw=0,face=dict(open=.42 if not 46<=g<49 else 0,look=(.7,.1)),hea=(44,0,0)),fc,tr-18); fx=Fx()
    if 24<=g<30: c=cam.pr(Q((150,190,60)))[0]; ploing(fx,c[0],c[1],130+10*(g-24),8,8)
    if g>=80: turnsig(fx,cam,V(Q((150,108,60)))+V(70,40,70),g,1,1.7)
    return gr(lay(im,fx),shake(f,56,5,8,1) if 56<=f<66 else (0,0))
@shot('s21',100)
def s21(f):
    """back where it belongs, more or less"""
    g=two(f); cam=Cam((-40,130,860),(-40,190,-300),50); im=bg('s17',lambda c:cworld(c,bld=0),cam); y=keys(g,[(0,1000),(34,70,'out'),(44,60,'io'),(52,0,'in'),(55,16,'out'),(59,0,'in')]); tl=keys(g,[(0,-16),(34,5,'io'),(52,5),(55,-7,'out'),(62,-4,'io')]); T=(0,y,0); Rm=rot(keys(g,[(0,-30),(40,0,'io')]),0,tl)
    fx=Fx(); c=cam.pr(V(150,110+y,60))[0]; tail(fx,(c[0],c[1]-20),-1.35,1300,190,g,15,5,.5); im=lay(im,fx) if g<56 else im; land=g>=52
    fr=dict(open=1.,es=1.3,pup=.5,look=(0,-.8),brow=(1.8,-.5)) if g<60 else dict(open=.3,look=(0,-.2),brow=(.4,-.4)); ho=hang_on(g,fr,20 if g<52 else 0)
    im,Q=fly(im,cam,g,T,Rm,ho if g<62 else (lambda hb:(None,HE(dict(root=(0,44,0),R=(0,50,0),hd=(0,40,88),hea=(0,20,0),Rh=(-34,8,60),Lh=(34,8,60),Rk='open',Lk='open',Rf=(-.4,-.2,1),Lf=(.4,-.2,1),Ra=(-14,8,-50),La=(14,8,-50),Rft=(0,60,0),Lft=(0,60,0),bk=.6+.3*math.sin(g*.7),crest=0,face=dict(open=.35,look=(0,-.2),brow=(.4,-.5))),-205,-40,20))),dict(sw=0,face=dict(open=.42 if not 74<=g<77 else 0),hea=(0,0,0)),dict(open=1.,look=(0,-.7),smile=.2) if g<70 else dict(open=1.,look=(-.6,-.1),smile=.6),0)
    if land: fx=Fx(); r=random.Random(3); u=min(1,(g-52)/36.); [fx.blob([(x+math.cos(q)*s*1.5,yy+math.sin(q)*s*.8) for q in np.linspace(0,5.4,8)],'#c89ab0',int(210*(1-u))) for x,yy,s in[((960+r.uniform(-1,1)*(400+520*u)),r.uniform(720,820)-50*u,r.uniform(30,80)*(1+u)) for _ in range(24)]] if u<1 else None; im=lay(im,fx)
    return gr(im,shake(f,52,20,16,2) if f>=52 else (0,0))


@shot('s22',140)
def s22(f):
    """how do you pay for that"""
    g=two(f); cam=Cam((0,64,190),(6,58,0),50); im=sill9(bg('s22',jarbg,cam)) if 0 else bg('s22',jarbg,cam); in_=g>=84; gl=keys(g,[(84,0),(88,1.,'out'),(140,.85)]) if in_ else 0; m=Mod(); lk_=(-.5,-.5) if g<40 else (.2,-.9) if g<58 else (-.6,-.5); nd=keys(g,[(58,0),(64,1,'io'),(68,-.4,'snap'),(74,0,'io')]) if g>=58 else 0
    comet(m,(78+8*nd,84-4*nd,-96),.80,rot(-14,6*nd,0),0.,dict(open=1. if not(20<=g<23 or 104<=g<107) else 0.,look=lk_,smile=.3 if g<58 else 1.),sq=1+.03*math.sin(g*.2)); im=show(im,m,cam,LO(lw=5.,ground=None)); im=sill9(im); m=Mod(); jar(m,(-58,3,0),1.35,5)
    if 40<=g: 
        t=g-40; 
        if g<62: q=V(64+0*t,8+keys(g,[(40,0),(52,16,'out'),(56,11,'io')]),12); r=0
        elif g<72: q=V(64-60*(g-62)/10.,19,12)+V(0,16*abs(math.sin((g-62)*.63)),0); r=10*math.sin(g)
        elif g<84: u=(g-72)/12.; q=V(4-62*u,19+104*math.sin(u*2.55)-6*u,12+4*u); r=-300*u
        else: q=V(-58,25+2*math.sin(g*.3),18); r=8*math.sin(g*.2)
        m9=Mod(); starp(m9,q,rot(0,0,r),.95 if g<84 else .74)
    im=glow(im,960-330,560,620,'#ffe88a',.55*gl) if gl>0 else im; im=show(im,m,cam,LO(lw=5.,ground=3. if 0 else None,pal=PALW if gl>0 else PALS)); fx=Fx()
    if g>=40: im=show(im,m9,cam,LO(lw=5.,ground=None,pal=PALW))
    c=cam.pr(V(-58,26,4))[0]
    if gl>0: im=glow(im,c[0],c[1],300,'#fff2b0',.55*gl); 
    if 84<=g<94: ploing(fx,c[0],c[1],260+14*(g-84),13,11,'#fff2a8')
    return gr(lay(im,fx))
@shot('s23',100)
def s23(f):
    """goodbye"""
    g=f if f>=46 else two(f); cam=Cam((-40,130,860),(-40,190,-300),50); im=bg('s17',lambda c:cworld(c,bld=0),cam); d=im.astype(np.float32); Q=cbuild(d,cam,(0,0,0),rot(0,0,-4),1,420,1,0); im=np.clip(d,0,255).astype(np.uint8); fx=Fx(); p=keys(g,[(0,V(330,110,80)),(20,V(340,150,80),'io'),(46,V(330,130,80),'io'),(70,V(1300,1200,-1500),'in')]); c=cam.pr(p)[0]
    if g>=40: 
        e0=cam.pr(V(330,130,80))[0]; L=np.array([V2_(e0)*(1-t)+V2_(c)*t+np.array([0,-120*math.sin(t*3.14)*min(1,(g-46)/24.)]) for t in np.linspace(0,1,40)]) if g>=46 else None
        if L is not None: al=int(255*max(0,1-max(0,(g-76))/24.)); fx.ink(L,np.linspace(6,34,40)*max(.2,1-(g-60)/50.),'#8fd0f4',al); fx.ink(L,np.linspace(2,18,40)*max(.2,1-(g-60)/50.),'#f4ffff',al)
    if g<46: tail(fx,(c[0]+20,c[1]-20),-.7,240+4*g,70,g,9,5,.5)
    im=lay(im,fx); m=Mod()
    if g<72: comet(m,p,.8*(1-.5*max(0,(g-46)/26.)),rot(-24),0.,dict(open=1. if not 12<=g<15 else 0,look=(-.6,-.1) if g<34 else (.6,.6),smile=1.))
    wv=math.sin(g*.5)*14; seat(m,-60,-90,10,dict(Lh=(34,104,20),Lk='open',Lf=(.2,1,.1),hea=(20,-4 if g<50 else -18,0),face=dict(open=.42,look=(.6,.1 if g<50 else .7)))); heron(HE(dict(root=(0,80,0),Rh=(-26+wv,150,16),Rk='open',Rf=(.1,1,.1),Lh=(26,70,20),hd=(0,160,12),hea=(24,-6 if g<50 else -24,0),bk=.15,crest=.1,face=dict(open=.8,look=(.6,.1 if g<50 else .6),brow=(.8,-.2))),-190,-80,14),m); im=show(im,m,cam,LO(lw=4.)); fx=Fx()
    if g<46: turnsig(fx,cam,V(p)+V(70,30,40),g,1,1.7)
    if 70<=g<82: glint(fx,(c[0] if c[0]<W-60 else 1700,max(60,c[1])),70*(1-(g-70)/12.))
    return gr(lay(im,fx),shake(f,47,8,8,1) if 47<=f<56 else (0,0))
CAMR2=Cam((0,310,240),(4,314,-200),42)
def rooftilt(c): d=cworld(c,bld=0).astype(np.float32); cbuild(d,c,(0,0,0),rot(0,0,-3),1,420,0,0); return np.clip(d,0,255).astype(np.uint8)
@shot('s24',150)
def s24(f):
    """point twelve. he writes it down"""
    g=two(f); cam=CAMR2; im=bg('s24',rooftilt,cam); wr=g<52; bell=g>=112; tick=30<=g<40; m=Mod(); bk_=lambda o:None
    ph=dict(Rh=(-2+5*math.sin(g*.9)*(g<30),52+(8*math.sin((g-30)*.6) if tick else 0),34) if wr else lp((-2,52,34),(22,70,30),E_('io',(g-52)/8.)) if g<78 else (-6,64,30),Lh=(16,40,34) if wr else (20,40,26),Rk='pinch' if wr else 'claw',Lk='claw',Lf=(-.8,.1,.5),Rf=(.3,-.4,.8) if wr else (.8,.2,.5),hd=(0,104,18) if wr else (0,110,12),hea=(8,26,0) if wr else (30 if g<78 else 0,0,0) if not bell else keys(g,[(112,(0,0,0)),(118,(-34,4,0),'snap')]),crest=.1 if not bell else .9,bk=0 if not bell else .3,face=dict(open=.55,look=(0,-.7),brow=(-.1,.3)) if wr else dict(open=.6 if g<104 else 0. if 104<=g<108 else .7,look=(.6,0) if g<78 else (0,-.2),brow=(.4,-.1)) if not bell else dict(open=1.,es=1.2,pup=.7,look=(-.7,-.1),brow=(1.2,.2)))
    pc=dict(Rh=(-14,40,30) if g<56 or g>=78 else lp((-14,40,30),(-26,58,34),E_('io',(g-56)/6.)),Lh=(16,46,34),Rk='claw',Lk='relax',Rf=(.8,.1,.5),hea=(0,6,0) if g<56 else (-24 if g<78 else 0,4,0) if not bell else (keys(g,[(122,0),(130,-34,'io')]),4,0),straw=1,sw=2*math.sin(g*.2)*(g>=84),face=dict(open=.42 if not 88<=g<91 else 0,look=(-.4,0) if 56<=g<78 else (0,-.2) if not bell else (-.7,-.1)))
    i0=m.snap(); o1,o2=roofpair(m,g,ph,pc); 
    if wr: b_=V(o1['arm']['L'][2])+V(6,6,8); m.box(b_,rot(10,-50,0),(11,14,1.6),.8,BRSR,'bk','c',None,0); m.box(b_+rot(10,-50,0)@V(0,0,1.6),rot(10,-50,0),(9.6,12.6,1.),.4,EYEW,'bk','p',None,0); w=V(o1['arm']['R'][2]); stick(m,w+V(3,-3,8),w+V(-2,16,2),1.1,BRST,'pn')
    else: ncup(m,V(o1['arm']['R'][2])+V(2,0,2),1.15,BRSB,'c1')
    ncup(m,V(o2['arm']['R'][2])+V(0,0,2),1.15,BRSR,'c2'); jar(m,(-2,262,-158),1.05,3); turn9(m,i0,rot(0,0,-3),(0,0,-200)); m9=Mod(); starp(m9,(-2,280+1.5*math.sin(g*.2),-143),rot(0,0,8*math.sin(g*.15)),.62); turn9(m9,(0,0,0),rot(0,0,-3),(0,0,-200)); im=glow(im,960,640,620,'#ffe88a',.42+.03*math.sin(g*.3)); im=show(im,m,cam,LO(lw=4.8,ground=None,pal=tint(PALW,(1.0,.95,.90),(.80,.76,.96)))); im=show(im,m9,cam,LO(lw=4.6,ground=None,pal=PALW)); q=cam.pr(V(0,280,-150))[0]; im=glow(im,q[0],q[1],170,'#fff2b0',.55); fx=Fx()
    if tick and g>=34: c=cam.pr(V(o1['arm']['R'][2]))[0]; ploing(fx,c[0],c[1],70+8*(g-34),7,7)
    if 66<=g<74: c=cam.pr((V(o1['arm']['R'][2])+V(o2['arm']['R'][2]))/2)[0]; ploing(fx,c[0],c[1]-10,80+8*(g-66),8,8)
    return gr(lay(im,fx))
QUE=[('moon',('#b8b0c4','#a49cb4','#c8c2d0','#8c84a4'),2,120),('ring',('#f0b070','#e09058','#f6cc90','#c0704e'),1,104),('p',('#8fd0c0','#6cb0b0','#b8e8d0','#4f8c9c'),4,96),('ufo',None,0,0),('p',('#e88a8a','#cc6a78','#f4b0a0','#a04c68'),7,116),('p',('#8fa8e8','#6c88cc','#b8ccf4','#5068a8'),9,92),('ring',('#c8a0d8','#a880c0','#e0c4ec','#80609c'),5,110),('p',('#f2d070','#d8b050','#fae49c','#b08838'),6,100),('p',('#9cc87c','#7cac68','#c4e4a0','#5c8858'),8,108),('p',('#e0b8a0','#c89880','#f0d4c0','#a07468'),3,100)]
@shot('s25',196)
def s25(f):
    """word gets round"""
    g=two(f); u=E_('io',(f-14)/66.); cam=Cam((-330+130*u,150+30*u,620-20*u),(-300+1150*u,150-20*u,-40+120*u),46); im=cworld(cam,bld=0) if f<82 else bg('s25',lambda c:cworld(c,bld=0),cam); d=im.astype(np.float32); cbuild(d,cam,(0,0,0),rot(0,0,-4),1,420,1,0) if u<.99 or 1 else None; im=np.clip(d,0,255).astype(np.uint8); L=[]
    for i,(kd,c,sd,r) in enumerate(QUE*2): 
        x=370+i*300-(16*math.sin(g*.12+i) if 0 else 0); P_=V(x,r+18+5*math.sin(g*.14+i*1.7),250); z=(P_-cam.p)@cam.f
        if z>60: L.append((z,i,kd,c,sd,r,P_))
    for z,i,kd,c,sd,r,P_ in sorted(L,key=lambda q:-q[0]):
        q=cam.pr(P_)[0]; R_=r*cam.F/z
        if kd=='ufo': m=Mod(); ufo9(m,P_+V(0,40,0),2.6,g,tag='u%d'%i); im=show(im,m,cam,LO(lw=4.)); r=70; R_=r*cam.F/z
        elif R_>3:
            fx=Fx(); fx.poly(ell_(q[0]+R_*.1,cam.pr(V(P_[0],0,250))[0][1],R_*.9,R_*.16),'#1c1840',120); im=lay(im,fx)
            rg=lambda fx,a0,a1,o:[fx.ink(np.array([(q[0]+math.cos(t)*R_*k,q[1]+math.sin(t)*R_*k*.24+math.cos(t)*R_*k*.12) for t in np.linspace(a0,a1,40)]),R_*w+o,cc) for k,w,cc in((1.6,.16,INK9 if o else '#e8c0c8'),(1.9,.10,INK9 if o else '#c890b0'))]
            if kd=='ring': fx=Fx(); rg(fx,math.pi,2*math.pi,R_*.05); rg(fx,math.pi,2*math.pi,0); im=lay(im,fx)
            im=planet(im,q[0],q[1],R_,c,seed=sd) if R_>12 else (lambda fx:(fx.poly(ell_(q[0],q[1],R_+2,R_+2),INK9),fx.poly(ell_(q[0],q[1],R_,R_),c[0]),lay(im,fx))[-1])(Fx()); fx=Fx()
            if kd=='moon' and R_>12: A=Fx(); A.poly([(q[0]-R_*.62,q[1]-R_*.2),(q[0]-R_*.36,q[1]-R_*.2),(q[0]-R_*.36,q[1]+R_*1.1),(q[0]-R_*.62,q[1]+R_*1.1)],'#fff8dc'); mk=Fx(); mk.poly(ell_(q[0],q[1],R_,R_,50),'#ffffff'); im=over(im,(A.a.astype(np.uint16)*mk.a[...,3:4]//255).astype(np.uint8))
            if kd=='ring': rg(fx,0,math.pi,R_*.05); rg(fx,0,math.pi,0)
            bl=((g+i*13)%70)<4
            for s in(-1,1):
                ex,ey=q[0]-R_*.16+s*R_*.26,q[1]-R_*.12
                if bl: fx.ink(np.array([(ex-R_*.13,ey),(ex,ey+R_*.03),(ex+R_*.13,ey)]),max(1,R_*.05),INK9)
                else: fx.poly(ell_(ex,ey,R_*.165,R_*.19),INK9); fx.poly(ell_(ex,ey,R_*.135,R_*.16),'#fbf7ec'); fx.poly(ell_(ex-R_*.05,ey+R_*.01,R_*.065,R_*.075),'#241a2c')
            fx.ink(np.array([(q[0]-R_*.28,q[1]+R_*.24),(q[0]-R_*.16,q[1]+R_*.28),(q[0]-R_*.02,q[1]+R_*.24)]),max(1,R_*.05),INK9); im=lay(im,fx)
        if ((g+i*3)//5)%2: fx=Fx(); s=R_*.17; p=(q[0]-R_*.86,q[1]+R_*.30); fx.poly(ell_(p[0],p[1],s,s),INK9); fx.poly(ell_(p[0],p[1],s*.76,s*.76),'#ffb03a'); fx.poly(ell_(p[0],p[1],s*.4,s*.4),'#fff0c0'); im=lay(im,fx)
    m=Mod(); fnt=keys(g,[(104,0),(120,1.,'in')]) if g>=104 else 0; B=cam.p+cam.f*430; ri=nz(np.cross(cam.f,(0,1,0))) if 0 else cam.r
    if f>=64:
        o9=cam.p+cam.f*400-cam.r*150; yw=math.degrees(math.atan2(cam.p[0]-o9[0],cam.p[2]-o9[2])); in9=keys(g,[(64,130),(76,0,'out')]); X9=o9-cam.r*in9
        if fnt<1.: i0=m.snap(); heron(HE(dict(root=(0,86,0),hd=(0,172,10),hea=(38,0,0),bk=keys(g,[(76,0),(84,1.,'out')]) if g>=76 else 0,crest=keys(g,[(76,0),(84,1.2,'out')]) if g>=76 else 0,Rh=(-30,74,12) if g<78 else (-30,100,16),Lh=(30,74,12) if g<78 else (30,100,16),Rk='open',Lk='open',face=dict(open=1.,es=1. if g<78 else 1.5,pup=1. if g<78 else .4,look=(.6,0),brow=(.4,0) if g<78 else (2.,-.6)) if g<104 else dict(open=0.,brow=(.6,-.6))),X9[0]-0,X9[2],yw),m); (turn9(m,i0,frame((0,1,0),cam.f)@rot(0,0,-92*fnt)@frame((0,1,0),cam.f).T,(X9[0],0,X9[2])) if fnt>0 else None)
        c9=o9+cam.r*88; sn=g>=146; a=keys(g,[(126,0),(136,1,'io'),(145,1.25,'io'),(147,.9,'snap'),(156,0,'io')]) if g>=126 else 0; capy(CA(dict(root=(0,52,0),glove=3 if g>=130 else 1,Rh=lp((-20,48,26),(-4,58,40),min(1,a)),Lh=lp((20,48,26),(16,64,34),min(1,a)),Rk='pinch' if .2<a and g<150 else 'relax',Lk='open' if a>.2 else 'relax',Lf=(0,1,.2) if a>.2 else None,hea=(keys(g,[(64,30),(112,30),(118,-44,'io'),(124,-44),(130,0,'io')]),0 if g<112 or g>=126 else 14,0),sw=0 if g<160 else keys(g,[(160,0),(166,5,'io')]),face=dict(open=.42 if not(92<=g<95 or 168<=g<172) else 0,look=(.6,.1) if g<112 else (-.5,-.7) if g<126 else (0,0))),c9[0],c9[2],yw-4),m); im=show(im,m,cam,LO(lw=4.8)); fx=Fx()
        if 146<=g<154: w=cam.pr(c9+rot(yw)@V(16,70,38))[0]; ploing(fx,w[0],w[1],80+9*(g-146),9,9)
        if 119<=g<132: b=cam.pr(X9-cam.r*60)[0]; [fx.blob([(b[0]-60+x+math.cos(q)*s*1.4,b[1]-10+math.sin(q)*s*.7-(g-119)*2) for q in np.linspace(0,5.4,8)],'#c89ab0',int(200*(1-(g-119)/13.))) for x,s in((-90,40),(-10,54),(80,44))]
        im=lay(im,fx)
    out=gr(im,shake(f,120,7,7,2) if 120<=f<130 else (0,0))
    if f>=178: r=(1-E_('in',(f-178)/14.))*1250; w=cam.pr(c9+V(0,92,0))[0]; k=np.clip((r-np.hypot(np.mgrid[0:H,0:W][1]-w[0],np.mgrid[0:H,0:W][0]-w[1]))/2.+.5,0,1)[...,None]; out=(out*k+np.array((34,24,48))*(1-k)).astype(np.uint8)
    return out
ORDW='s1 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 s12 s13 s14 s15 s16 s17 s18 s19 s20 s21 s22 s23 s24 s25'.split()
if __name__=='__main__':
    t=0
    for n in ORDW: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
