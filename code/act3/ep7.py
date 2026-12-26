"""Swap"""
from ep6 import *
from cast5 import *
from sets4 import *
DAY=tint(PAL,(1.,1.,.97),(.74,.78,1.0)); DUSK.update(tint(PAL)); KP.update(tint(PAL,(1.04,.96,.86),(.92,.74,.86)))
E4={}
def shot4(name,n):
    def d(fn): E4[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
LD=lambda **k:look(**{**dict(g0=7,lw=4.6,rim=((-.2,.5,-.8),.64,'#fffbe0',.8),pal=DAY),**k})
SITT=dict(root=(0,46,0),pel=(0,-4,0),che=(0,8,0),Ra=(-9,9,26),La=(9,9,26),Rkn=(-.2,.3,1),Lkn=(.2,.3,1),Rft=(-8,0,0),Lft=(8,0,0),tin=0)
def eater(m,i,x,z,yaw,g,tag,ph=0,**k):
    """somebody having lunch: down to the tray, up to the mouth"""
    t=.5+.5*math.sin((g+ph)*.32); b=math.sin((g+ph)*.16); p=dict(SITT,che=(0,10+4*t,0),hea=(10*b,10-10*t,0),Rh=(-16+10*(1-t),70+30*(1-t),30-8*(1-t)),Lh=(18,68,30),Rf=(.3,.3,.8),Lf=(-.3,.1,.8),Rk='pinch',Lk='relax',face=dict(open=.8,mouth='bite' if t<.25 else 'flat',mh=.7,brow=(0,.4))); p.update(k); kid(m,i,place(p,x,z,yaw),tag,.95)
def flock(m,P_,g,tag='fl',**k):
    """[(x,y,z,yaw,size,phase)]"""
    for i,(x,y,z,yw,s,ph) in enumerate(P_): pigeon(m,(x,y,z),yw,s,flap=math.sin(g*1.5+ph),pitch=k.get('pitch',0),tag=tag+str(i),boss=(i==0 and k.get('boss',0)),wide=1.25 if i==0 and k.get('boss',0) else 1.)
@shot4('a1',88)
def a1_(f):
    """twelve o'clock"""
    g=two(f); u=E_('io',f/88.); cam=Cam((-210+190*u,92,150-10*u),(-150+260*u,86,-160),50,roll=2-3*u); im=canteen(cam); m=Mod(); table(m,-60,-90,0,130,'t1'); table(m,250,-170,0,110,'t2'); [(eater(m,i,-150+i*62,-138,0,g,'e%d'%i,i*7),tray(m,(-150+i*62,63.4,-94),k=.9,tag='y%d'%i)) for i in range(4)]
    bx=-330+g*6.6; boy(place(dict(walk(g,24),tin=1,face=dict(open=.8,mouth='smirk',brow=(-.2,.6))),bx,-228,88),m); hd=math.degrees(math.atan2(bx-250,40)); bigkid(m,place(dict(SITT,che=(0,16,0),hea=(np.clip(hd+20,-60,40)*.9,4,0),Rh=(-26,72,30),Lh=(26,72,30),Rf=(.8,.1,.3),Lf=(-.8,.1,.3),Rk='fist',Lk='fist',face=dict(open=.55,mouth='flat',brow=(-1.2,-.2))),250,-218,0),'bk',1.3); sandwich(m,(250,63,-166),k=1.1)
    return grade(show(im,m,cam,LD()))
@shot4('a2',92)
def a2_(f):
    """swap"""
    g=two(f); cam=Cam((-26,104,128),(6,84,-20),44,roll=-2); im=bgk('s2',canteen,Cam((-60,120,220),(40,130,-200),50,roll=-2),2.6); m=Mod(); table(m,0,0,0,130,'t1'); tx=keys(g,[(0,0),(52,0),(56,-2),(64,190,'in')]); ty=63+(keys(g,[(52,0),(56,14,'out'),(64,20)]) if g>=52 else 0); sh_=E_('io',(g-30)/8.)
    p=dict(SITT,che=(0,4+4*(g<30),0),hea=keys(g,[(0,(0,16,0)),(14,(0,16,0)),(18,(0,8,8),'io'),(30,(0,8,8)),(38,(12,-26,0),'io'),(54,(12,-26,0)),(62,(44,-14,0),'snap'),(74,(44,-14,0)),(80,(0,18,0),'io')]),Rh=keys(g,[(0,(-15,72,38)),(50,(-15,72,38)),(56,(-26,84,30),'snap'),(74,(-26,84,30)),(80,(-18,70,34),'io')]),Lh=keys(g,[(0,(15,72,38)),(50,(15,72,38)),(56,(26,84,30),'snap'),(74,(26,84,30)),(80,(18,70,34),'io')]),Rf=(.5,.1,.8),Lf=(-.5,.1,.8),Rk='claw' if g<50 else 'open',Lk='claw' if g<50 else 'open',face=keys(g,[(0,dict(open=.7,mouth='smirk',brow=(-.2,.6),look=(0,-1))),(18,dict(eyes='froh',mouth='grins',rot=1),'snap'),(30,dict(eyes='froh',mouth='grins',rot=1)),(36,dict(open=1.,mouth='o',mw=.8,brow=(.8,1.2),look=(0,1.)),'snap'),(56,dict(open=1.,wide=.7,mouth='schrei',brow=(1.4,1.6),look=(1.,.4)),'snap'),(76,dict(open=.7,mouth='welle',brow=(1.2,.2),look=(0,-1.2)),'snap')])); boy(place(p,0,-48,0),m); lunchtin(m,(tx,ty,4),rot(0,0,-tx*.06),6 if g<20 or g>30 else 18,(0,0,0,0),.92)
    if g>=44:                                                # an arm, from up there
        hx_=keys(g,[(44,170),(52,24,'io'),(56,24),(64,212,'in')]); hd=V(hx_ if g<56 else tx+24,ty+18,8); F_=nz(V(-.8,-.5,-.1)); m.cone(hd+V(150,110,-10),hd+V(9,8,0),17,7.6,SKB,'arm','a',None,0); m.cone(hd+V(150,110,-10),hd+V(62,46,-4),21,14,JERS,'arm','s',None,0,cap=2,mat2=DARK); hand(m,hd,F_,V(0,-1,0),-1,'claw','ha',g_mat=SKB,skin=SKB,sc=2.0)
    if g>=60:                                                # and what you get for it
        sy=keys(g,[(60,150),(68,63,'in'),(71,68,'out'),(74,63,'in')]); sandwich(m,(0,sy,6),rot(12,0,0 if g>=68 else 8),1.25)
    im=show(im,m,cam,LD(lw=5.,ground=None)); 
    if sh_>0 and g<66: k=sh_*(1 if g<58 else max(0,1-(g-58)/8.)); S_=cv2.GaussianBlur(cv2.fillPoly(np.zeros((H,W),np.uint8),[np.array([(W*.30,-10),(W+20,-10),(W+20,H+20),(W*.42,H+20),(W*.36,H*.5)],np.int32)],255),(0,0),5)[...,None]/255.; im=(im*(1-S_*.42*k)+np.array((40,30,80))*S_*.42*k).astype(np.uint8)
    return grade(im,shake(f,68,4,4,1))
@shot4('a3',64)
def a3_(f):
    """no, no, no"""
    g=two(f); cam=Cam((-40,70,176),(10,112,-30),48,roll=-6); im=bgk('s3',canteen,Cam((-60,70,240),(60,170,-160),54,roll=-7),1.6); m=Mod(); w=math.sin(g*.9); bigkid(m,place(dict(root=(0,72,0),che=(-14,-4,0),hea=keys(g,[(0,(-20,16,0)),(28,(-20,16,0)),(34,(34,-10,0),'snap'),(64,(36,-12,4))]),Rh=(-24,86,14),Lh=(24,72,22),Rf=(.4,-.4,.7),Lf=(-.6,.2,.6),Rk='fist',Lk='claw',face=keys(g,[(0,dict(open=.5,mouth='grins',brow=(-1.6,.2),look=(-.6,-.8))),(34,dict(open=.12,mouth='smirk',brow=(-.2,.8)),'snap')])),34,-26,0),'bk'); lunchtin(m,(62,94,6),rot(-20,0,0),4,(0,0,0,0),.85)
    boy(place(dict(root=(0,68,0),che=(8*w,8,0),hea=(22*w,-12,0),Rh=(-34-7*w,98,22),Lh=(30-7*w,92,24),Rf=(-.2,1,.1),Lf=(.2,1,.1),Rp=(0,0,1),Lp=(0,0,1),Rk='open',Lk='open',tin=0),-70,44,130),m); im=show(im,m,cam,LD(lw=5.)); return grade(im)
@shot4('a4',96)
def a4_(f):
    """golden"""
    g=two(f); cam=Cam((14,94,150),(0,98,-10),42,roll=1); im=bgk('s4',canteen,Cam((30,110,260),(-30,130,-200),50,roll=1),2.); m=Mod(); table(m,0,20,0,120,'t1'); lid=keys(g,[(0,4),(8,4),(16,96,'out')]); bite_=g>=48; cy=keys(g,[(24,72),(34,96,'io'),(40,100),(46,116,'io'),(52,116),(60,98,'io')]); cp=V(0,cy,keys(g,[(24,24),(34,26,'io'),(46,8,'io'),(52,8),(60,24,'io')])); hold=g>=26
    p=dict(SITT,che=(0,8,0),hea=keys(g,[(0,(0,16,0)),(24,(0,14,0)),(34,(0,4,0),'io'),(44,(0,-2,0)),(48,(0,8,0),'in'),(54,(0,0,0),'io'),(76,(0,2,0)),(80,(0,-6,0),'snap')]),Rh=(-26,72,30) if not hold else tuple(V(-15,cy-84+82,cp[2]+6)*V(1,1/1.3,1/1.3)+V(0,0,16)),Lh=(26,72,30) if not hold else tuple(V(15,cy-84+82,cp[2]+6)*V(1,1/1.3,1/1.3)+V(0,0,16)),Rf=(.7,.2,.4),Lf=(-.7,.2,.4),Rk='claw',Lk='claw',face=keys(g,[(0,dict(open=.6,mouth='smirk',brow=(-1.2,.4),look=(0,-1))),(14,dict(open=1.,wide=.8,mouth='o',brow=(1.2,1.4),look=(0,-.8)),'snap'),(40,dict(open=1.,mouth='schrei',brow=(.8,1.2),look=(0,-.4)),'io'),(48,dict(eyes='zu',mouth='voll'),'snap'),(60,dict(eyes='froh',mouth='voll',rot=1),'snap'),(80,dict(open=1.,wide=1.,pin=1,mouth='voll',brow=(1.6,1.6)),'snap')])); bigkid(m,place(p,0,-34,0),'bk',1.3)
    if 80>g>=24: crescent(m,cp,rot(0,-10,0),.42,1.,1.,'cs',bites=(0,) if bite_ else ())
    lunchtin(m,(0,63,38),rot(0),lid,(0,0,0,0),.95)
    im=show(im,m,cam,LD(lw=5.2,ground=None)); c=cam.pr(V(0,70,38))[0]; fx=Fx()
    if 10<=g<44: k=E_('out',(g-10)/8.)*(1 if g<34 else (44-g)/10.); im=glow(im,c[0],c[1]-20,620,'#ffe08a',.7*k); rays(fx,c[0],c[1],g,16,120,1200,'#fff2b8',(4,16),a=int(130*k))
    if 48<=g<62: 
        r=random.Random(3); t=(g-48)/24.
        for i in range(12): x=c[0]+r.uniform(-60,60)+r.uniform(-260,260)*t; y=c[1]-330+r.uniform(-120,60)*t+900*t*t; s_=r.uniform(6,14); fx.poly([(x-s_,y),(x,y-s_*.7),(x+s_,y+s_*.2),(x+s_*.2,y+s_*.7)],'#e8a848')
    return grade(lay(im,fx),shake(f,48,5,5,1) if f<60 else shake(f,80,6,6,2))
GOLD9=('#fff0b8','#f2b84c','#b5642e')
def crop(k): return dict(root=(0,keys(k,[(0,104),(6,70,'in'),(11,80,'out'),(16,76,'io')]),0),R=keys(k,[(0,(0,-6,0)),(26,(0,-6,0)),(32,(0,10,6),'io'),(46,(0,10,6)),(52,(-26,-2,-6),'io'),(62,(26,-2,6),'io')]),sq=keys(k,[(0,1.2),(6,.72,'in'),(11,1.12,'out'),(16,1.,'io')]),Rh=keys(k,[(0,(-74,150,0)),(8,(-60,64,16),'io'),(24,(-60,64,16)),(32,(-40,96,42),'io'),(48,(-40,96,42)),(56,(-24,72,44),'io')]),Lh=keys(k,[(0,(74,150,0)),(8,(60,64,16),'io'),(24,(60,64,16)),(32,(40,96,42),'io'),(48,(40,96,42)),(56,(24,72,44),'io')]),face=keys(k,[(0,dict(mouth='schrei',open=1.,brow=(1.,1.))),(12,dict(open=1.,mouth='flat',brow=(1.,1.2)),'snap'),(30,dict(open=1.,wide=.6,mouth='welle',brow=(1.4,1.4),look=(0,-1.)),'snap'),(50,dict(open=1.,wide=.8,mouth='welle',brow=(1.6,1.2),look=(-1.,0),schweiss=1),'snap'),(62,dict(open=1.,wide=.8,mouth='welle',brow=(1.6,1.2),look=(1.,0),schweiss=1),'snap')]))
@shot4('a5',100)
def a5_(f):
    """he smells wonderful"""
    g=two(f); cam=Cam((-30,52,240),(0,66,0),46,roll=-5) if f<14 else Cam((20,78,236),(0,80,-10),48,roll=3)
    if g<14:
        im=hot(g,GOLD9,spin=2.6); fx=Fx(); c0=cam.pr(V(0,60,0))[0]; 
        if g<4: mm=Mod(); bigkid(mm,dict(CROUCH,tin=0),'bk',1.2)
        else: mm=croboy(dict(root=(0,(60,110,60,86,76)[(g-4)//2],0),sq=(.5,1.5,.6,1.2,.9)[(g-4)//2],Rh=(-70,130,0),Lh=(70,130,0)))[0]
        cel,T,O=draw(mm,cam,look(ground=None),lines=False); rays(fx,c0[0],c0[1],g,34,360,1700,'#fffbe0',(4,18),a=190); return grade(over(lay(im,fx),sil(cel,'#fffdf0',('#f2a83a',5))),((g//2%2*2-1)*7,(g//4%2*2-1)*5))
    k=g-14; im=bgk('s5',canteen,cam); m=Mod(); croboy(crop(k),m); near=E_('io',(k-34)/16.)
    for i,(x,z,yw) in enumerate(((-168,-60,60),(-118,-120,30),(120,-120,-30),(172,-56,-60))): b=math.sin(k*.5+i); kid(m,i,place(dict(root=(0,72,8*near),che=(0,4+14*near,0),hea=(0,-4-12*near+3*b*near,0),Rh=(-20,84+10*near,18),Lh=(20,84+10*near,18),Rk='claw' if near>.5 else 'relax',Lk='claw' if near>.5 else 'relax',Rf=(.4,.3,.7),Lf=(-.4,.3,.7),face=dict(open=1.,mouth='o',brow=(1.,1.2)) if near<.3 else dict(eyes='froh',mouth='zunge')),x*(1-.16*near),z*(1-.16*near),yw),'k%d'%i,.95)
    im=show(im,m,cam,LD(lw=4.8)); fx=Fx(); c0=cam.pr(V(0,80,0))[0]
    if k<4: star(fx,c0[0],c0[1],(760,600)[k//2],seed=k,n=15,cols=(('#f2a83a',1.),('#ffe07a',.74),('#fffdf0',.44)))
    if k<12: rays(fx,c0[0],c0[1],g,26,420,1700,'#fffbe0',(3,12),a=170)
    if k>=18: 
        for i in range(4): t=np.linspace(0,1,18); x=c0[0]-190+i*126+np.sin(t*7-g*.4+i)*22*t; y=c0[1]-150-t*230; fx.ink(np.stack([x,y],1),np.sin(t*math.pi)*6+.2,'#ffe9b0',200)
    if 26<=k<44: t=(k-26)/18.; x=c0[0]+130+36*math.sin(t*9); y=c0[1]+40+300*t; fx.poly([(x-16,y),(x-2,y-10),(x+15,y-2),(x+4,y+11)],INK); fx.poly([(x-12,y),(x-1,y-7),(x+11,y-1),(x+3,y+8)],'#e8a848')
    fin=lay(im,fx,.1)
    if k==0: fin=cv2.addWeighted(fin,.35,np.full_like(fin,255),.65,0)
    return grade(fin,shake(f,14,14,12,4) if f<50 else (0,0))
@shot4('a6',84)
def a6_(f):
    """at the window"""
    g=two(f); cam=Cam((-10,112,120),(0,104,-20),42,roll=-1.5); im=np.clip(daysky(cam),0,255).astype(np.uint8); m=Mod(); hills=[(x,H*(.80+.03*math.sin(x*.006))) for x in range(-20,W+60,80)]; fx0=Fx(); fx0.poly(hills+[(W+40,H+40),(-40,H+40)],'#6fae5c'); im=lay(im,fx0)
    m.box((0,60,-6),np.eye(3),(120,3.4,12),1.4,JERW,'fr','s',None,0); m.box((0,168,-14),np.eye(3),(120,5,5),1.4,JERW,'fr','t',None,0); [m.box((x,112,-14),np.eye(3),(3.6 if x==0 else 6,56,4),1.2,JERW,'fr',('v',x),None,0) for x in(-96,0,96)]; m.box((0,112,-14),np.eye(3),(96,3,4),1.2,JERW,'fr','h',None,0)
    ps=[(-46,0,8,1),(34,26,10,1),(-16,34,9,1),(66,38,10,1),(-76,42,9,1),(8,46,10,1),(48,50,9,1),(-60,52,10,1),(-32,55,9,1),(22,57,9,1),(80,59,9,1),(-88,61,9,1)]; turn=g>=66
    for i,(x,t0,d_,_) in enumerate(ps):
        if g<t0: continue
        t=min(1,(g-t0)/8.); z=-30-(12 if i%2 else 0); s_=1.0
        if t<1: pigeon(m,(x+(1-t)*((-1)**i)*70,76+(1-t)*70,z-(1-t)*60),180 if i%2==0 else 160,s_,flap=math.sin(g*1.5+i),tag='p%d'%i,boss=i==0,wide=1.25 if i==0 else 1.)
        else: hy=0 if not turn else 0; lk=(math.degrees(math.sin((g+i*9)*.5))*.6 if (g+i*5)%16<8 else 24*((-1)**i)) if not turn else 0; pigeon(m,(x,63.4,z),0 if turn or g>t0+12 else 40*((-1)**i),s_,step=0,bob=.3*math.sin(g*.6+i) if not turn else 0,look_=lk,tag='p%d'%i,boss=i==0,wide=1.25 if i==0 else 1.,pup=(0,0))
    im=show(im,m,cam,LD(lw=5.,ground=None,l=(-.4,.7,.6))); fx=Fx()
    if 66<=g<72: [ploing(fx,*cam.pr(V(x,82,-30))[0],46,6,6) for x,_,_,_ in ps[:4]]
    return grade(lay(im,fx),shake(f,66,4,4,1),vig=.24)
def crorun(g,per=12):
    q=runc(g,per); return dict(Ra=tuple(V(q['Ra'])*(1.,1.05,1.15)),La=tuple(V(q['La'])*(1.,1.05,1.15)),Rft=q['Rft'],Lft=q['Lft'],y=q['root'][1])
def croplace(p,x,z,yaw,m,tag='cr'):
    R=rot(yaw); T=V(x,0,z); q=dict(p); r=q.get('root',(0,76,0)); q['root']=tuple(R@V(r)+T)
    for k in('Rh','Lh','Ra','La'): 
        if k in q: q[k]=tuple(R@V(q[k])+T)
    a=q.get('R',(0,0,0)); q['R']=(a[0]+yaw,a[1],a[2]); 
    for k in('Rft','Lft'): a=q.get(k,(0,0,0)); q[k]=(a[0]+yaw,a[1],a[2])
    return croboy(q,m,tag)
def crun(m,g,x,z,yaw,bites=(),tag='cr',fc=None):
    c=crorun(g); s=math.sin(g*.52); return croplace(dict(root=(0,74+6*abs(s),0),R=(0,8,6*s),Rh=(-52,104+14*s,24),Lh=(52,104-14*s,24),Ra=c['Ra'],La=c['La'],Rft=c['Rft'],Lft=c['Lft'],bites=bites,face=fc or dict(open=1.,wide=.8,mouth='schrei',brow=(1.6,1.4))),x,z,yaw,m,tag)
def swarm9(n,seed=1): r=random.Random(seed); return [(r.uniform(-1,1),r.uniform(-1,1),r.uniform(0,1),r.uniform(.8,1.3),r.uniform(0,6)) for _ in range(n)]
@shot4('a7',72)
def a7_(f):
    """round the tables"""
    g=f; an=lambda t:-1.9+t*.082; a=an(g); cam=Cam((-20,58,196),(10,76,-70),58,roll=-5); im=bgk('s7',canteen,cam); m=Mod(); table(m,0,-80,0,120,'t1'); P=lambda t,r=1.:(math.sin(an(t))*176*r,-70+math.cos(an(t))*112*r); x,z=P(g); x2,z2=P(g+1); yw=math.degrees(math.atan2(x2-x,z2-z)); crun(m,g,x,z,yw)
    for i,(u,v,w_,s,ph) in enumerate(swarm9(11,4)):
        t=g-9-w_*20; 
        if t<-26: continue
        xx,zz=P(t,1+.16*u); xb,zb=P(t+1,1+.16*u); pigeon(m,(xx,96+30*v+8*math.sin(g*.3+ph),zz),math.degrees(math.atan2(xb-xx,zb-zz)),1.15*s,flap=math.sin(g*1.4+ph),tag='p%d'%i,boss=i==0)
    for i in range(3): kid(m,i,place(dict(SITT,root=(0,36,0),che=(0,40,0),hea=(0,-20,0),Rh=(-10,82,20),Lh=(10,82,20),Rk='open',Lk='open',Rf=(.2,.9,-.2),Lf=(-.2,.9,-.2),face=dict(open=1.,wide=.6,mouth='o',brow=(1.4,1.4))),-70+i*70,-128,0),'k%d'%i,.95)
    return grade(show(im,m,cam,LD(lw=4.8)))
@shot4('b1',60)
def b1_7(f):
    """out"""
    g=f; cam=Cam((-60+30*f/60.,42,150+2.*f),(0,92,-110),54,roll=-5+3*f/60.); im=yard(cam); m=Mod(); op_=E_('back',(g-4)/6.); [m.box(V(s*62,68,-298)+rot(-s*100*op_)@V(-s*31,0,0),rot(-s*100*op_),(30,67,2.6),1.5,COATB,'dr%d'%s,0,None,0) for s in(-1,1)] if g<60 else None; z=-330+g*7.6; 
    if g>=5: crun(m,g,0,z,0,bites=(-44,) if g>30 else ())
    for i,(u,v,w_,s,ph) in enumerate(swarm9(13,7)):
        zz=z-60-w_*150; 
        if zz>-300: pigeon(m,(u*(26+70*min(1,(zz+300)/160.)),92+34*v+7*math.sin(g*.3+ph),zz),6*u,1.2*s,flap=math.sin(g*1.4+ph),tag='p%d'%i,boss=i==0)
    im=show(im,m,cam,LD(lw=5.)); fx=Fx(); r=random.Random(8); 
    for i in range(10):
        t0=8+i*5; t=(g-t0)/24.
        if 0<=t<.7: w0=V(r.uniform(-24,24),90,-330+t0*7.6); q=cam.pr(w0+V(r.uniform(-40,40)*t,60*t-330*t*t,0))[0]; s_=r.uniform(8,15); a=t*9; fx.poly([(q[0]+math.cos(a+k*1.57)*s_*(1 if k%2 else .6),q[1]+math.sin(a+k*1.57)*s_*(1 if k%2 else .6)) for k in range(4)],'#e8a848')
    return grade(lay(im,fx),shake(f,5,10,8,1))
@shot4('a8',100)
def a8_(f):
    """not his problem"""
    g=two(f); cam=Cam((16,96,130),(0,98,-20),42,roll=0); m=Mod(); im=np.clip(daysky(Cam((0,110,200),(0,120,-100),46)),0,255).astype(np.uint8); fx0=Fx(); fx0.poly([(x,H*(.52+.02*math.sin(x*.005))) for x in range(-20,W+60,80)]+[(W+40,H+40),(-40,H+40)],'#7fba66'); im=cv2.GaussianBlur(lay(im,fx0),(0,0),3.); mo=Mod()
    def pass_(t,d,bites): 
        x=(-300+t*15)*d; crun(mo,g,x,-330,90*d,bites); [pigeon(mo,(x-d*(70+w_*150),104+30*v,-330+20*u),90*d,1.4*s,flap=math.sin(g*1.4+ph),tag='p%d'%i) for i,(u,v,w_,s,ph) in enumerate(swarm9(8,9))]
    if 10<=g<54: pass_(g-10,1,(-44,))
    if 56<=g<100: pass_(g-56,-1,(-44,30,))
    if mo.P: im=show(im,mo,cam,LD(lw=3.4,ground=None))
    wl=cached('cback',cant_back); wall=wl[430:960,0:420,:3]; fr=np.zeros((H,W),np.uint8)   # the wall with its window in it
    g0=(np.array(hx('#f0d894'))*np.ones((H,W,1),np.float32)); g0[int(H*.66):]=np.array(hx('#5fa8a0')); g0[int(H*.645):int(H*.665)]=np.array(hx('#e8604a')); tx_=noise(26,5,W,H)[...,None]; g0=g0*(1+.05*tx_); hole=np.zeros((H,W),np.uint8); cv2.rectangle(hole,(330,60),(1590,660),255,-1); hl=hole[...,None]/255.; im=np.ascontiguousarray((im*hl+g0*(1-hl)).clip(0,255).astype(np.uint8)); fx=Fx()
    for x0,y0,x1,y1 in((306,36,1614,66),(306,650,1614,690),(306,36,340,690),(1580,36,1614,690),(944,60,976,660)): fx.poly([(x0-4,y0-4),(x1+4,y0-4),(x1+4,y1+4),(x0-4,y1+4)],INK); fx.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],'#fbf3dc')
    im=lay(im,fx); table(m,0,14,0,130,'t1'); p=dict(SITT,che=(0,14,0),hea=keys(g,[(0,(0,14,0)),(14,(0,12,0)),(24,(-34,-4,0),'io'),(44,(38,-4,0),'lin'),(54,(20,4,0)),(64,(40,-4,0),'io'),(84,(-34,-4,0),'lin'),(92,(0,14,0),'io')]),Rh=(-14,72,34),Lh=(14,72,34),Rf=(.6,.3,.5),Lf=(-.6,.3,.5),Rk='claw',Lk='claw',face=keys(g,[(0,dict(open=.6,mouth='flat',brow=(.8,-.2),look=(0,-1.))),(20,dict(open=1.,mouth='flat',brow=(.6,1.),look=(-1.,0)),'snap'),(44,dict(open=1.,mouth='flat',brow=(.6,1.),look=(1.,0)),'io'),(52,dict(open=.6,mouth='welle',brow=(1.,.2),look=(0,-1.)),'snap'),(62,dict(open=1.,mouth='flat',brow=(1.2,1.),look=(1.,0)),'snap'),(84,dict(open=1.,mouth='flat',brow=(1.2,1.),look=(-1.,0)),'io'),(92,dict(eyes='zu',mouth='welle'),'snap')])); boy(place(p,0,-32,0),m); sandwich(m,(0,70,26),rot(0,24,0),1.1)
    return grade(show(im,m,cam,LD(lw=5.,ground=None)))
RING=[(-112,40,64),(-84,86,40),(-30,112,14),(34,110,-16),(86,84,-42),(114,36,-66),(-128,-10,84),(128,-14,-84)]
@shot4('b2',104)
def b2_7(f):
    """the boss tastes first"""
    g=two(f); cam=Cam((-40,34,150),(8,66,-60),52,roll=-5); im=bgk('t2',yard,Cam((-40,34,150),(8,66,-60),52,roll=-5)); m=Mod(); tr=math.sin(g*2.2)*1.4; bz=keys(g,[(0,170),(40,64,'lin'),(104,64)]); pk=keys(g,[(48,0),(52,1,'in'),(56,1),(60,0,'io')]) if g>=48 else 0; b_=(-44,30,)+((8,) if g>=54 else ()); croplace(dict(root=(tr,72,-78),R=(0,-4,2),Rh=(-52,96,-66),Lh=(52,96,-66),Rf=(0,1,0),Ra=(-16,10,-70),La=(16,10,-70),bites=b_,face=keys(g,[(0,dict(open=1.,wide=.6,mouth='welle',brow=(1.6,1.4),look=(0,-1.),schweiss=1)),(54,dict(eyes='zu',mouth='schrei'),'snap'),(66,dict(open=1.,wide=.6,mouth='welle',brow=(1.6,1.4),look=(0,-1.),schweiss=1),'snap')])),0,0,0,m)
    for i,(x,z,yw) in enumerate(RING[:7]):
        hop_=6*abs(math.sin(g*.4+i)) if g<44 else 0; pigeon(m,(x*(1-.08*min(1,g/60.)),hop_*0,z-70),180+yw*.9 if 0 else math.degrees(math.atan2(-x,-z)),1.25,step=g*.5+i,bob=math.sin(g*.5+i),tag='p%d'%i)
    pigeon(m,(6,0,bz-60 if g<48 else bz-60+(-26 if 48<=g<58 else 0)),180,1.7,step=g*.42 if g<40 else 0,bob=math.sin(g*.42) if g<40 else 0,peck=0,pitch=-26*pk,boss=1,wide=1.3,tag='pb',look_=0 if g<66 else 180 if 0 else keys(g,[(66,0),(72,34,'snap'),(80,34),(86,-34,'snap'),(96,0,'io')])); im=show(im,m,cam,LD(lw=5.)); fx=Fx(); c=cam.pr(V(6,86,-60))[0]
    if 52<=g<58: star(fx,c[0],c[1],110,seed=2,cols=(('#ffe07a',1.),('#fffdf0',.6)))
    return grade(lay(im,fx),shake(f,52,5,5,1))
@shot4('b3',96)
def b3_7(f):
    """cheese"""
    g=two(f); cam=Cam((56,34,-60),(-6,88,130),54,roll=4); im=bgk('t3',lambda c:np.clip(yard(c),0,255).astype(np.uint8),cam); m=Mod(); up_=keys(g,[(0,0),(8,1,'back'),(60,1),(70,0,'io')]); st=E_('snap',(g-20)/6.) if g<48 else 1-E_('snap',(g-48)/6.); eat=g>=70
    p=dict(root=(0,72,0),che=(0,-4,0),hea=keys(g,[(0,(0,-6,0)),(50,(0,-6,0)),(56,(0,4,6),'io'),(70,(0,4,6)),(76,(0,10,0),'io')]),Rh=(-30,80,16),Lh=tuple(V(18,82,32)*(1-up_)+V(20,150,16)*up_) if not eat else keys(g,[(70,(18,82,32)),(78,(9,110,26),'io')]),Lf=(0,1,.1) if up_>.5 else (-.6,.4,.3),Lp=(0,-.2,1) if up_>.5 else (0,0,-1),Lk='claw',Rk='relax',tin=0,Ra=(-14,9,0),La=(14,9,6),face=keys(g,[(0,dict(open=.9,mouth='schrei',brow=(-.8,.8))),(20,dict(open=.9,mouth='grins',brow=(-.6,1.))),(50,dict(open=1.,mouth='flat',mw=.7,brow=(1.,1.)),'snap'),(64,dict(open=.5,mouth='welle',brow=(-.8,.6)),'io'),(78,dict(open=.5,mouth='voll',brow=(-.8,.6)),'snap'),(86,dict(eyes='zu',mouth='welle',schweiss=1),'snap')])); boy(place(p,-6,112,176),m); sw=V(p['Lh']); Rr=rot(176); sandwich(m,Rr@sw+V(-6,0,112)+V(0,12,-2),rot(176,0,10),1.0)
    for i,(x,z) in enumerate(((-70,20),(-34,-2),(8,-10),(44,6),(82,26),(-54,48),(66,56))): away=180+x*.2; toward=math.degrees(math.atan2(-6-x,112-z)); hy=st; pigeon(m,(x,0,z),away if 0 else 180+10*((-1)**i),1.3,step=0,bob=.2*math.sin(g*.4+i),look_=(((toward-180-10*((-1)**i)+180)%360-180)*hy),tag='p%d'%i,boss=i==2,wide=1.25 if i==2 else 1.)
    return grade(show(im,m,cam,LD(lw=5.,l=(.45,.6,-.66),rim=((-.3,.6,.7),.66,'#fffbe0',.8))))
@shot4('b4',108)
def b4_7(f):
    """whoever eats her food"""
    g=two(f); cam=Cam((-14,30,112),(0,38,0),42,roll=-2); im=bgk('t4',yard,Cam((-40,60,240),(20,90,-200),50,roll=-2),4.); m=Mod(); pop=g>=54; sw_=keys(g,[(34,1.),(44,1.3,'io'),(46,1.15),(53,1.9,'in')]) if g>=34 else 1.
    if not pop: ch=g<18; pigeon(m,(0,2,0),keys(g,[(0,-24),(22,-24),(28,0,'io')]),1.75,step=0,bob=(.5*math.sin(g*1.6) if ch else 0),boss=1,wide=1.3*sw_,look_=0,pup=(0,-1.) if g>30 else (0,0),tag='pb'); 
    else: k=g-54; y=30+keys(k,[(0,0),(6,24,'out'),(14,0,'io'),(54,2)]); lk=keys(k,[(0,0),(20,0),(24,-50,'snap'),(32,-50),(36,50,'snap'),(44,50),(48,0,'snap')]); pigcro(m,(0,y,0),0,1.75,.25+.2*math.sin(g*.8),'pc',lk,(0,-1.2) if 12<k<22 else (0,0)); m.chain([V(0,y+27,4),V(0,y+34,2),V(3,y+39,-3)],[2.,2.4,1.],PIGD,'pcq','q',None,0)
    back=[(-62,-70,40),(-24,-92,14),(30,-90,-16),(66,-66,-40)]; near=E_('io',(g-88)/16.)
    for i,(x,z,yw) in enumerate(back): pigeon(m,(x*(1-.1*near),0,z+16*near),yw,1.3,step=g*.5 if near>0 else 0,bob=.3*math.sin(g*.4+i) if g<54 else 0,look_=0,tag='p%d'%i,pup=(0,0))
    im=show(im,m,cam,LD(lw=5.2)); fx=Fx(); c=cam.pr(V(0,32,0))[0]
    if 54<=g<58: star(fx,c[0],c[1],(560,420)[(g-54)//2],seed=5,n=14,cols=(('#f2a83a',1.),('#ffe07a',.74),('#fffdf0',.44)))
    if 54<=g<66: rays(fx,c[0],c[1],g,22,360,1500,'#fffbe0',(3,12),a=150)
    return grade(lay(im,fx),shake(f,54,9,8,1))
@shot4('b5',88)
def b5_7(f):
    """and then there were none"""
    g=f; cam=Cam((0,96,250),(0,92,-60),54,roll=3*math.sin(f*.05)); im=bgk('t5',yard,Cam((-20,62,206),(4,92,-60),56,roll=3)); cam=Cam((-20,62,206),(4,92,-60),56,roll=3); m=Mod(); an=lambda t:t*.105; P=lambda t,r=1.,h=0:(math.sin(an(t))*(165*r),96+34*math.sin(an(t)*1.7+h)+h*6,-40+math.cos(an(t))*88*r); fx=Fx(); croplace(dict(root=(0,70,-150),R=(0,-2,0),Rh=(-46,120,-130),Lh=(46,120,-130),Ra=(-16,10,-140),La=(16,10,-140),bites=(-44,30,8),face=dict(open=1.,wide=.6,mouth='o',brow=(1.4,1.4),look=(1.2*math.sin(an(g)),.4))),0,0,0,m)
    for i,(u,v,w_,s,ph) in enumerate([(0,0,0,1.3,0)]+swarm9(9,12)):
        t=g-i*3.4; q=P(t,1+.10*u,v); q2=P(t+1,1+.10*u,v); yw=math.degrees(math.atan2(q2[0]-q[0],q2[2]-q[2])); t0=0 if i==0 else 14+i*7
        if g>=t0: pigcro(m,q,yw,1.35*s if i else 1.7,math.sin(g*1.3+ph),'c%d'%i)
        else: pigeon(m,q,yw,1.25*s,flap=math.sin(g*1.4+ph),tag='p%d'%i)
        if i and t0<=g<t0+4: c=cam.pr(V(q))[0]; star(fx,c[0],c[1],150,seed=i,cols=(('#f2a83a',1.),('#ffe07a',.7),('#fffdf0',.4)))
    return grade(lay(show(im,m,cam,LD(lw=4.8)),fx))
@shot4('b6',84)
def b6_7(f):
    """oh"""
    g=two(f); cam=Cam((0,96,214),(0,58,-10),46,roll=1); im=bgk('t6',yard,cam); m=Mod(); lk=[(-86,-30,40),(-56,20,24),(-20,40,8),(20,40,-8),(56,20,-24),(86,-30,-40),(-34,-60,20),(34,-60,-20)]
    for i,(x,z,yw) in enumerate(lk):
        t=max(0,1-g/8.); y=22+t*60+2*math.sin(g*.3+i); a=keys(g,[(12,0),(18,(60 if i%2 else -60),'snap'),(30,(60 if i%2 else -60)),(34,(-60 if i%2 else 60),'snap'),(46,(-60 if i%2 else 60)),(56,0,'snap')]); pigcro(m,(x,y,z),yw*.5,1.35,.1 if g>8 else math.sin(g*1.4+i),'c%d'%i,a,(0,0) if g<56 else (0,.6))
    if g>=54:                                                # and who is standing there
        for i,x in enumerate((-62,-22,22,62)):
            k=E_('back',(g-54-i*2)/8.)
            if k<=0: continue
            up=-64-60*(1-k); arm=i in(1,2) or 1; s_=1 if i%2 else -1; p=place(dict(root=(0,72+up,0),che=(0,6,0),hea=(8*s_*math.sin(g*.3+i),-6,8*s_),Rh=(-26,146+up+4*math.sin(g*.7+i),14),Lh=(20,70+up,16),Rf=(0,1,0),Lf=(0,-1,.2),Rp=(0,0,1),Rk='fist',Lk='relax'),x,112+(i%2)*8,180); p['tin']=0; kid(m,i,p,'k%d'%i,.95); f0=V(x,0,112+(i%2)*8)+rot(180)@(V(p0:=-26,156+up+4*math.sin(g*.7+i),14)*.95); m.cone(f0-V(0,8,0),f0+V(0,9,0),1.1,1.1,CHROME,'fk%d'%i,'h',None,0); m.cone(f0+V(-3.4,9,0),f0+V(3.4,9,0),1.1,1.1,CHROME,'fk%d'%i,'b',None,0); [m.cone(f0+V(d,9,0),f0+V(d,20,0),.9,.5,CHROME,'fk%d'%i,d,None,0) for d in(-3.4,0,3.4)]
    im=show(im,m,cam,LD(lw=5.)); fx=Fx()
    return grade(lay(im,fx),shake(f,56,4,5,1))
@shot4('b7',72)
def b7_7(f):
    """south"""
    g=f; cam=Cam((0,40,260),(0,190,-160),52,roll=-3+.05*f); im=bgk('t7',yard,Cam((0,40,260),(0,190,-160),52,roll=-1)); cam=Cam((0,40,260),(0,190,-160),52,roll=-1); m=Mod(); t=g/72.
    for i in range(9): r_=(i+1)//2; s=(-1)**i; x=-160+430*t-r_*30; y=90+260*t+(r_*22*s if i else 0)+4*math.sin(g*.3+i); z=40-300*t; pigcro(m,(x,y,z),64,1.5*(1-.35*t),math.sin(g*.9+i),'c%d'%i,roll=-12)
    for i in range(4): x=-190+g*3.6-i*56; s2=runc(g+i*4,12); kid(m,i,place(dict(s2,hea=(0,-24,0),Lh=(26,140+6*math.sin(g*.5+i),20),Lf=(.2,1,.2),Lk='fist',face=dict(open=1.,mouth='grins',brow=(.4,1.))),x,20,78),'k%d'%i,.95); f0=V(x,0,20)+rot(78)@V(26*.95,150*.95,20*.95); m.cone(f0,f0+V(0,16,0),1.,1.,CHROME,'fk%d'%i,'h',None,0); [m.cone(f0+V(d,16,0),f0+V(d,24,0),.7,.5,CHROME,'fk%d'%i,d,None,0) for d in(-3,0,3)]
    im=show(im,m,cam,LD(lw=4.8)); fx=Fx(); q=(W*.62+40*math.sin(f*.12),H*(.18+.9*t)); a=math.sin(f*.12)*.8; 
    if t>.3: fx.poly([(q[0]+(u*math.cos(a)-v*math.sin(a)),q[1]+(u*math.sin(a)+v*math.cos(a))) for u,v in((-26,0),(-4,-15),(24,-4),(8,16))],INK); fx.poly([(q[0]+(u*math.cos(a)-v*math.sin(a))*.8,q[1]+(u*math.sin(a)+v*math.cos(a))*.8) for u,v in((-26,0),(-4,-15),(24,-4),(8,16))],'#e8a848')
    return grade(lay(im,fx))
@shot4('c1',150)
def c1_7(f):
    """halves"""
    g=two(f); cam=Cam((6,78,176),(0,72,-10),42,roll=0); im=bgk('t8',yard,Cam((6,78,230),(0,92,-200),46,roll=0),1.4); m=Mod(); m.box((0,33,-20),np.eye(3),(92,3,15),1.5,WOOD,'bn','s',None,0); [m.box((x,16,-20),np.eye(3),(4,16,12),1,WOODD,'bn',x,None,0) for x in(-74,74)]
    sit=g>=30; bx=keys(g,[(0,-190),(24,-46,'lin')]); br=keys(g,[(52,0),(58,1,'snap')]) if g>=52 else 0; gv=keys(g,[(62,0),(72,1,'io')]) if g>=62 else 0; bt=E_('io',(g-84)/8.); laugh=g>=122; b=math.sin(g*1.1)*2 if laugh else 0
    f1=keys(g,[(0,dict(open=.8,mouth='flat',brow=(.6,.8),look=(.8,0))),(36,dict(open=.7,mouth='flat',brow=(.8,.4),look=(1.,-.2)),'io'),(48,dict(open=.6,mouth='flat',brow=(.2,.4),look=(0,-1.)),'io'),(72,dict(open=.8,mouth='smirk',brow=(.2,.8),look=(1.,0)),'io'),(92,dict(eyes='zu',mouth='voll'),'snap'),(102,dict(open=.5,mouth='welle',brow=(1.2,-.2)),'snap'),(114,dict(open=.7,mouth='welle',brow=(1.2,.2),look=(1.,0)),'io'),(122,dict(eyes='froh',mouth='grins',rot=1),'snap')])
    if g<28: boy(place(dict(walk(g,24),tin=0,Lh=(18,86,24),Lk='claw',Lf=(-.4,.4,.6),face=f1),bx,-10,88),m); hs=rot(88)@V(18,86,24)+V(bx,0,-10); sandwich(m,hs+V(0,5,2),rot(88),.9)
    else:
        p=dict(SITT,root=(0,44,0),che=(0,6+2*b*.4,0),hea=keys(g,[(28,(0,0,0)),(36,(36,-2,0),'io'),(48,(6,16,0),'io'),(62,(6,14,0)),(72,(34,2,0),'io'),(84,(0,4,0),'io'),(108,(0,4,0)),(116,(36,0,0),'io'),(122,(30,-8+2*b,6))]),Rh=(-13,74,28) if g<52 else (-13-8*br,74+11*bt*(1 if g<104 else -.8),28-4*bt),Lh=(13,74,28) if g<52 else tuple(V(13+8*br,74,28)*(1-gv)+V(46,82,22)*gv) if g<80 else (22,70,26),Rf=(.5,.2,.8),Lf=(-.5,.2,.8),Rk='claw',Lk='claw' if g<78 else 'relax',face=f1); boy(place(p,-44,-18,0),m)
        if g<52: sandwich(m,(-44,78,16),rot(0,18,0),1.)
        elif g<100: q=V(-44,0,-18)+V(p['Rh']); sandwich(m,q+V(3,4,4),rot(0,18,14),1.,1,'s1',)
        if 52<=g<78: q=V(-44,0,-18)+V(p['Lh']); sandwich(m,q+V(-2,4,4),rot(0,18,-14),1.,1,'s2')
    f2=keys(g,[(0,dict(open=.5,mouth='welle',brow=(1.4,-.2),look=(0,-1.))),(40,dict(open=.7,mouth='flat',brow=(1.2,.2),look=(-1.,-.2)),'io'),(72,dict(open=1.,mouth='o',brow=(1.2,1.2),look=(-1.,-.6)),'snap'),(84,dict(open=.8,mouth='flat',brow=(.8,.6),look=(-.2,-1.)),'io'),(94,dict(eyes='zu',mouth='voll'),'snap'),(104,dict(open=.5,mouth='welle',brow=(1.2,-.2)),'snap'),(114,dict(open=.7,mouth='welle',brow=(1.2,.2),look=(-1.,0)),'io'),(122,dict(eyes='froh',mouth='schrei',rot=1),'snap')]); tk=E_('io',(g-74)/6.); bigkid(m,place(dict(SITT,root=(0,38,0),che=(0,14-6*tk+b*.6,0),hea=keys(g,[(0,(6,24,0)),(40,(-30,14,0),'io'),(70,(-30,12,0)),(84,(0,8,0),'io'),(108,(0,6,0)),(116,(-34,4,0),'io'),(122,(-28,-8+2*b,-6))]),Rh=tuple(V(-16,58,28)*(1-tk)+V(-15,(62+9*bt) if g<104 else 57,28)*tk),Lh=(16,58,28),Rf=(.5,.2,.8),Lf=(-.5,.2,.8),Rk='claw' if tk>.3 else 'relax',Lk='relax',face=f2),44,-22,0),'bk',1.24)
    if 78<=g<100: sandwich(m,V(44-15*1.24,(62+9*bt)*1.24-3,-22+28*1.24)+V(4,5,4),rot(0,18,-14),1.,1,'s2')
    im=show(im,m,cam,LD(lw=5.)); fx=Fx(); c=cam.pr(V(44,60,0))[0]
    if 34<=g<46: [fx.ink(np.stack([c[0]-60+t_*120,c[1]+10+i*16+np.sin(t_*9+g*1.3)*7],1),np.sin(t_*math.pi)*3.6+.3,'#fff6de',230) for i in range(2) for t_ in (np.linspace(0,1,20),)]
    for i in range(5): r=random.Random(i); q=cam.pr(V(44+r.uniform(-20,20),r.uniform(58,100),6))[0]; s_=r.uniform(4,8); fx.poly([(q[0]-s_,q[1]),(q[0],q[1]-s_*.7),(q[0]+s_,q[1]+2),(q[0],q[1]+s_*.7)],'#e8a848')
    return grade(lay(im,fx))
@shot4('h1',84)
def h1_7(f):
    """two"""
    g=two(f); cam=Cam((-10,130,206),(2,114,10),38,roll=-1); im=bgk('t9',kitchen,cam); m=Mod(); counter(m,34,0,150,86); x1=keys(g,[(0,-26),(42,-26),(52,18,'io')]); x2=keys(g,[(18,-120),(30,-72,'io'),(42,-72),(52,66,'io')]); lunchtin(m,(x1,86.5,42),rot(0),keys(g,[(0,30),(8,30),(12,0,'in')]),(0,0,0,0),.95); 
    if g>=16: lunchtin(m,(x2,86.5,42),rot(6),0,(0,0,0,0),.95,'ti2')
    gran(GR(root=(-34,96,-10),che=(8,6,0),hea=keys(g,[(0,(6,14,0)),(20,(20,10,0),'io'),(44,(20,10,0)),(54,(34,0,0),'io')]),Rh=(max(-84,min(x2,-40)),104,34) if g>18 else (-26,keys(g,[(0,122),(12,104,'in')]),36),Lh=(min(x1+2,-6),106,30) if g>=14 else (-8,102,32),Rf=(.4,-.4,.8),Lf=(.3,-.3,.8),Rk='open',Lk='open',face=dict(smile=keys(g,[(0,.6),(54,1.2,'io')]),lens=1),slide=E_('io',(g-54)/8.) if g>=54 else 0),m)
    boy(place(dict(root=(0,70,0),che=(-10,10,0),hea=keys(g,[(0,(-24,2,0)),(26,(-24,2,0)),(32,(-10,16,0),'snap'),(46,(-10,16,0)),(56,(-34,-4,6),'io')]),Rh=keys(g,[(0,(-24,90,34)),(46,(-24,90,34)),(52,(-36,102,42),'io')]),Lh=(-4,102,42) if g>=50 else (20,90,30),Rf=(.2,.1,.9),Lf=(-.2,.1,.9),Rk='open',Lk='open',tin=0,face=keys(g,[(0,dict(open=.8,mouth='flat',brow=(.2,.6),look=(-.6,-.4))),(30,dict(open=1.,mouth='o',brow=(1.,1.4),look=(-.6,-1.)),'snap'),(54,dict(eyes='froh',mouth='grins',rot=1),'snap')])),84,-6,0),m); im=show(im,m,cam,klook(g0=6)); fx=Fx(); c=cam.pr(V(x1,104,44))[0]
    if 12<=g<16: ploing(fx,c[0],c[1],90,9,8)
    return grade(lay(im,fx),vig=.24)
@shot4('c2',104)
def c2_7(f):
    """what is it today"""
    g=two(f); cam=Cam((0,104,150),(0,92,-16),46,roll=0); im=bgk('t10',canteen,Cam((0,110,250),(0,130,-200),50),2.); m=Mod(); table(m,0,20,0,130,'t1'); lid=keys(g,[(0,3),(66,3),(74,104,'out')]); k=E_('out',(g-68)/8.); cnt=(20,34,48); nod=8*max(0,math.sin((g-20)/14.*math.pi*2)) if 20<=g<62 else 0; a_=dict(che=(0,8,0),Rf=(.5,.1,.8),Lf=(-.5,.1,.8),Rk='claw',Lk='claw')
    F1=keys(g,[(0,dict(open=.8,mouth='grins',brow=(-.2,.8),look=(1.,0))),(18,dict(open=.8,mouth='smirk',brow=(-.8,.8),look=(1.,0))),(62,dict(open=1.,mouth='flat',brow=(.6,.8),look=(0,-1.)),'io'),(74,dict(open=1.,wide=.8,mouth='schrei',brow=(1.2,1.6),look=(0,-1.)),'snap')]); F2=keys(g,[(0,dict(open=.8,mouth='smirk',brow=(.6,.8),look=(-1.,0))),(18,dict(open=.8,mouth='grins',brow=(.4,.8),look=(-1.,0))),(62,dict(open=1.,mouth='flat',brow=(.8,1.),look=(0,-1.)),'io'),(74,dict(open=1.,wide=.8,mouth='schrei',brow=(1.4,1.6),look=(0,-1.)),'snap')])
    boy(place(dict(SITT,root=(0,60,0),**{**a_,'hea':(keys(g,[(0,34),(58,34),(64,0,'io')]),nod+keys(g,[(58,0),(64,10,'io')]),0),'Rh':(-15,72,34),'Lh':(15,72,34)},face=F1),-44,-28,0),m); bigkid(m,place(dict(SITT,root=(0,40,0),**{**a_,'hea':(keys(g,[(0,-34),(58,-34),(64,0,'io')]),nod+keys(g,[(58,0),(64,10,'io')]),0),'Rh':(-13,54,36),'Lh':(13,54,36)},face=F2),44,-34,0),'bk',1.24); [lunchtin(m,(x,63,20),rot(0),lid,(0,0,0,0),.86,'ti%d'%x) for x in(-44,44)]
    im=show(im,m,cam,LD(lw=5.,ground=None)); fx=Fx()
    if g>=68: 
        for x in(-44,44): c=cam.pr(V(x,74,20))[0]; im=glow(im,c[0],c[1],560,'#ffc24a',.42*k); rays(fx,c[0],c[1],g+x,16,160,1500,'#fff6c8',(4,14),a=90)
        im=lay(im,fx)
    if f>=88: w=min(1,(f-87)/9.); im=cv2.addWeighted(im,1-w,np.full_like(im,255),w,0)
    fin=grade(im,shake(f,74,5,5,1),vig=.2)
    if f>=96: fin=(fin*max(0,1-(f-95)/7.)).astype(np.uint8)
    return fin
ORDER4='a1 a2 a3 a4 a5 a6 a7 b1 a8 b2 b3 b4 b5 b6 b7 c1 h1 c2'.split()
for n,fn in list(E4.items()): SH[n]=fn
if __name__=='__main__':
    t=0
    for n in ORDER4: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
