"""the other two: the skip that ate the street, and what a chilli does to a boy"""
from boy import *
YEL,YELD,RUST,STEEL,TYRE,HOLE,LAMP,CONE,CONEW,BAG,CONC,GLASS,CAR,CARD,CHROME,REDL,GREEN,CHI,CHN,EMB=range(20,40)
PAL.update({YEL:('#d8a13a','#7d4a3a','#f6d27a'),YELD:('#a8662f','#5a2f3a',None),RUST:('#96502f','#4e2636',None),STEEL:('#8f93a8','#4c4664','#d8dcea'),TYRE:('#39364a','#1b1729','#5d5a74'),HOLE:('#33182c','#1c0d1c',None),LAMP:('#fff1a8','#ffd860',None),CONE:('#ee6a2c','#8f2f3c','#ffa564'),CONEW:('#f0e6dc','#94899e',None),BAG:('#3f3c58','#211c36','#8f8fb4'),CONC:('#a7a0ac','#5f5672',None),GLASS:('#5a7290','#2f3654','#b4d2e0'),CAR:('#4c86a8','#2c3f6a','#a4d8e4'),CARD:('#2b2a42','#191628',None),CHROME:('#c4c6d4','#6a6686','#ffffff'),REDL:('#e2473a','#8e2036',None),GREEN:('#5aa03c','#255a3e','#a8d66a'),CHI:('#d8402c','#74203f','#ffa062'),CHN:('#4b5a4c','#2a3040',None),EMB:('#ffb347','#e8652a',None)})
def ring(m,c,ax,R0,r,mat,obj,part,n=14,e=1.0):
    F=frame(ax,(.1,.2,1)); g=m.grp(); P=[V(c)+F@V(math.sin(a)*R0,0,math.cos(a)*R0) for a in np.linspace(0,2*math.pi,n+1)]
    for i in range(n): m.cone(P[i],P[i+1],r,r,mat,obj,part,g,0)
def tyre(m,c,ax,R0,w,obj,part,hub=STEEL):
    ax=nz(ax); c=V(c); m.cone(c-ax*w/2,c+ax*w/2,R0,R0,TYRE,obj,part,None,0,cap=w*.28); m.cone(c-ax*(w/2+.8),c+ax*(w/2+.8),R0*.58,R0*.58,hub,obj,(part,'h'),None,0,cap=.8); m.cone(c-ax*(w/2+1.6),c+ax*(w/2+1.6),R0*.2,R0*.2,TYRE,obj,(part,'b'),None,0,cap=.6)
SKD=dict(root=(0,150,0),rot=(0,8,0),jaw=12,lid=26,Rh=(-150,30,90),Lh=(150,30,90),Rel=(-1,.5,-.5),Lel=(1,.5,-.5),Ra=(-62,12,-20),La=(62,12,-20),Rf=(0,-1,.35),Lf=(0,-1,.35),claw=30,look=0,tag='k')
def skip(p={},m=None):
    q=dict(SKD); q.update(p); m=m or Mod(); t=q['tag']; R=rot(*q['rot']); c0=V(q['root']); f=lambda x,y,z:c0+R@V(x,y,z); O=lambda n:t+n; X,Y,Z=R[:,0],R[:,1],R[:,2]
    # lower jaw: the tub
    g=m.grp(); tub=m.box(f(0,-14,0),R,(98,46,62),9,YEL,O('tub'),'t',g,0,tx=.13,tz=.16); m.box(f(0,24,2),R,(92,34,56),7,HOLE,O('tub'),'t',g,0,op=1,tx=.05)
    m.box(f(0,30,0),R,(113,6.5,76),4,YELD,O('rim'),'r',(gr:=m.grp()),0); m.box(f(0,30,2),R,(94,20,58),5,HOLE,O('rim'),'r',gr,0,op=1)
    for x in(-72,-36,0,36,72): m.box(f(x,-14,66+x*x*0),R@rot(0,-9,0),(5.5,40,6),2.5,YELD,O('tub'),('b',x),None,0)
    for s in(-1,1):
        for z in(-30,0,30): m.box(f(s*104,-14,z),R@rot(0,0,s*7),(6,40,5.5),2.5,YELD,O('tub'),('s',s,z),None,0)
    m.box(f(0,-62,0),R,(84,7,50),4,RUST,O('tub'),'floor',None,0)
    # rubbish on its tongue
    for i,(x,z,r) in enumerate(((-44,10,30),(8,-4,36),(52,14,28),(-8,34,22),(-70,-20,24),(70,-22,26))): m.ell(f(x,12+(i%3)*4,z),R@rot(i*40,i*25,0),(r,r*.72,r*.9),BAG,O('bag'),i,None,0)
    # torn metal teeth, below and above
    for i,x in enumerate(np.linspace(-90,90,9)): h=(26,18,30,20,34,19,28,17,25)[i]; m.cone(f(x,33,68),f(x+(3,-4,2,5,-2,4,-5,2,-3)[i],33+h,72),8.2,.6,STEEL,O('teeth'),i,None,0,1,.45,Z)
    A=R@rot(0,-q['lid'],0); h0=f(0,40,-66); L=lambda x,y,z:h0+A@V(x,y,z)
    g=m.grp(); m.box(L(0,16,68),A,(112,15,76),9,YEL,O('lid'),'l',g,0,tx=-.05,tz=-.05); m.box(L(0,1,68),A,(96,9,62),5,HOLE,O('lid'),'l',g,0,op=1)
    m.box(L(0,2.5,140),A,(114,6,9),3,YELD,O('lid'),'lip',None,0); m.box(L(0,28,68),A,(10,6,74),3,YELD,O('lid'),'spine',None,0)
    for s in(-1,1): m.box(L(s*66,28,68),A,(6,5,70),2.5,YELD,O('lid'),('rb',s),None,0)
    for i,x in enumerate(np.linspace(-92,92,8)): h=(20,30,18,27,21,32,19,24)[i]; m.cone(L(x,-1,138),L(x+(2,-3,4,-2,3,-4,2,-2)[i],-1-h,142),8,.6,STEEL,O('teeth'),20+i,None,0,1,.45,A[:,2])
    # eyes: two headlamps under a bent bumper
    for s in(-1,1):
        e=L(s*50,28,132); d=A@V(q['look']*.4-s*.12,-.10,1); m.cone(e-nz(d)*16,e+nz(d)*8,17,23,CHROME,O('eye'),s,None,0,cap=2); m.cone(e+nz(d)*6,e+nz(d)*10.5,19.5,18,LAMP,O('eye'),(s,'g'),None,0,cap=2)
        b=e+A@V(0,17,4); m.box(b,A@rot(-s*8,14,s*q.get('frown',20)),(31,6.5,17),3,RUST,O('lid'),('brow',s),None,0)
    # a cone for a horn, a road sign for the other
    b=L(-74,30,40); u=A@V(-.42,1,-.1); m.cone(b,b+nz(u)*8,27,26,CONE,O('horn'),'b',None,0,1,1,A[:,2],cap=2); m.cone(b+nz(u)*6,b+nz(u)*74,19,4,CONE,O('horn'),'c',None,0,cap=2); m.cone(b+nz(u)*28,b+nz(u)*44,15.4,11.8,CONEW,O('horn'),'w',None,0,cap=.4)
    b=L(76,28,30); u=nz(A@V(.4,1,-.2)); m.cone(b,b+u*88,4.2,4.2,STEEL,O('sign'),'p',None,0); n_=A@V(.2,.1,1); m.cone(b+u*92-nz(n_)*1.6,b+u*92+nz(n_)*1.6,31,31,REDL,O('sign'),'d',None,0,cap=1); m.box(b+u*92+nz(n_)*1.6,frame(A@V(-.3,1,0),n_),(22,5.5,1.6),1,CONEW,O('sign'),'d2',None,0)
    # arms: lamp-post, tyre, oil drum, digger teeth
    out={}
    for s,S in(((-1,'R'),(1,'L')) if not q.get('bare') else ()):
        sh=f(s*118,2,-4); wr=V(q[S+'h']); el=ik(sh,wr,104,96,R@V(q[S+'el'])); u=nz(wr-el); tyre(m,sh,X*s,38,30,O('arm'+S),'sh'); m.cone(sh,el,15,12,STEEL,O('arm'+S),'u',None,0)
        for k in(.35,.62): c=sh+(el-sh)*k; w=nz(el-sh); m.cone(c-w*4,c+w*4,18,18,RUST,O('arm'+S),('ru',k),None,0,cap=1.5)
        tyre(m,el,np.cross(u,nz(el-sh))+1e-3,23,22,O('arm'+S),'el',RUST); a=el+u*14; b=wr; m.cone(a,b,27,32,(REDL if s<0 else CAR),O('drum'+S),'d',None,0,1,1,Z,cap=4,mat2=TYRE)
        for k in(.06,.36,.68,.96): c=a+(b-a)*k; r=27+5*k; m.cone(c-u*2.4,c+u*2.4,r+2.8,r+2.8,(REDL if s<0 else CAR),O('drum'+S),('r',k),None,0,cap=1.2)
        fd=nz(V(q[S+'f'])); F=frame(fd,X*0+Y*.2-Z*.0+V(0,.0,1) if abs(fd[2])<.9 else V(0,1,0)); 
        m.ell(wr+fd*6,F,(24,20,24),TYRE,O('hand'+S),'p',None,0)
        for i,an in enumerate((0,95,180,265)):
            cl=math.radians(q['claw'] if not isinstance(q['claw'],dict) else q['claw'][S]); d=F@V(math.sin(math.radians(an)),0,math.cos(math.radians(an))); k0=wr+fd*10+d*14; k1=k0+(d*math.sin(cl+.5)+fd*math.cos(cl+.5))*34; k2=k1+(d*math.sin(cl-.75)+fd*math.cos(cl-.75))*40; m.cone(k0,k1,9,8,STEEL,O('hand'+S),('c',i),(g:=m.grp()),0,1.25,.8,d); m.cone(k1,k2,8,1.0,STEEL,O('hand'+S),('c',i),g,0,1.25,.8,d)
        out[S]=(sh,el,wr)
        # legs: two tyres and a kerbstone
        an=V(q[S+'a']); hp=f(s*52,-66,0); mid=(hp+an)/2+R@V(s*8,0,10); m.cone(hp,mid,17,15,STEEL,O('leg'+S),'t',None,0); m.cone(mid,an+V(0,10,0),14,17,RUST,O('leg'+S),'s',None,0); tyre(m,mid,X,21,24,O('leg'+S),'k'); m.box(an+V(0,2,12),rot(q['rot'][0]*.6+s*10,0,0),(27,14,38),6,CONC,O('leg'+S),'f',None,0)
        for i in(-1,0,1): m.box(an+rot(q['rot'][0]*.6+s*10)@V(i*17,-3,50),rot(q['rot'][0]*.6+s*10,0,0),(7,8,9),3,CONC,O('leg'+S),('toe',i),None,0)
    def grime(K):
        for x,w in((-54,14),(18,12),(56,9)): K.fill([(x-w,32),(x+w,32),(x+w*.6,-6),(x+w*.2,-30),(x-w*.3,-12)],'#96502f',a=190)
        K.line([(-88,-20),(-60,-28),(-46,-20),(-30,-34)],1.6); K.line([(26,-10),(44,-22),(66,-16)],1.5); K.fill([(-22,-20),(10,-14),(14,-34),(-14,-40)],'#96502f',a=170)
    m.decals.append(dict(o=f(0,-14,0),R=R,prims=[tub],draw=grime,obj=O('tub'),mats=[YEL],shade=(.58,.46,.62),far=120.))
    return m,dict(eyes=[L(s*50,28,144) for s in(-1,1)],mouth=f(0,40,70),arm=out,f=f)
def hydrant(m,x,z,yaw=0):
    R=rot(yaw); f=lambda a,b,c_:V(x,0,z)+R@V(a,b,c_); Y_=YEL; m.cone(f(0,0,0),f(0,5,0),15,15,Y_,'hyd','b',None,0,cap=1); m.cone(f(0,4,0),f(0,46,0),10.5,10,Y_,'hyd','c',None,0,cap=1); m.cone(f(0,45,0),f(0,49,0),13,13,Y_,'hyd','r',None,0,cap=1); m.ell(f(0,49,0),R,(11,9,11),Y_,'hyd','d',None,0); m.cone(f(0,56,0),f(0,62,0),3.4,3.4,STEEL,'hyd','n',None,0,cap=1)
    for s in(-1,1): m.cone(f(s*8,34,0),f(s*17,34,0),5.4,5.4,RUST,'hyd',('s',s),None,0,cap=1)
    m.cone(f(0,32,8),f(0,32,18),7,7,RUST,'hyd','f',None,0,cap=1,mat2=DARK); return f(0,32,19)
def car(c0,R,m=None,crush=0,obj='car',body=CAR):
    """small saloon, length along local z; origin on the ground between the wheels"""
    m=m or Mod(); f=lambda x,y,z:V(c0)+R@V(x,y,z); k=1-crush*.5
    g=m.grp(); m.box(f(0,48,0),R,(78,24,196),17,body,obj,'b',g,0,tx=-.04); m.box(f(0,60,-150),R,(72,14,44),12,body,obj,'b',g,10); m.box(f(0,58,146),R,(72,15,52),12,body,obj,'b',g,10)
    m.box(f(0,76+20*k,-14),R,(64,27*k,92),15,GLASS,obj,'g',None,0,tx=-.13,tz=-.26); m.box(f(0,80+44*k,-14),R,(57,5,64),4.5,body,obj,'r',None,0)
    for z,l in((0,0),): m.box(f(0,76+20*k,z-16),R,(64.6,27*k,5),2,body,obj,'pil',None,0,tx=-.12)
    for s in(-1,1):
        for z in(-116,118): tyre(m,f(s*70,29,z),R[:,0],29,24,obj+'w',(s,z)); 
        m.cone(f(s*52,56,192),f(s*52,56,202),13,13,CHROME,obj,('hl',s),None,0,cap=1.5); m.cone(f(s*52,56,200),f(s*52,56,205),10,10,LAMP,obj,('hg',s),None,0,cap=1); m.box(f(s*56,60,-194),R,(12,8,5),2,REDL,obj,('tl',s),None,0)
    m.box(f(0,34,198),R,(80,8,8),4,CHROME,obj,'bf',None,0); m.box(f(0,34,-198),R,(80,8,8),4,CHROME,obj,'bb',None,0); m.box(f(0,54,197),R,(30,7,4),2,CARD,obj,'gr',None,0)
    for s in(-1,1): m.world([f(s*78.4,72-0,z) for z in np.linspace(-120,120,20)],1,3); m.world([f(s*78.6,y,14) for y in np.linspace(26,71,10)],.9,3); m.world([f(s*78.6,y,-76) for y in np.linspace(26,71,10)],.9,3)
    return m
def chface(K,f):
    op=f.get('open',1.); lx,ly=f.get('look',(0,0)); ms=f.get('mouth','grin'); bi=f.get('brow',(0,0))[0]; hot_=f.get('hot',1)
    for s in(-1,1):
        X=lambda P:[(p[0]*s,*p[1:]) for p in P]; d=(1-op)*4.2
        K.fill(X([(.5,-2.6,1),(2.2,2.6),(6.6,6.2),(12.0,8.6),(16.4,10.6,1),(14.4,4.0),(11.0,-1.6),(6.6,-4.6),(2.8,-4.6)]),'#4a1026'); w=X([(1.7,-2.2+bi*.3,1),(4.2,1.2-d*.7),(8.2,4.0-d),(13.0,6.2-d,1),(12.0,2.0),(9.0,-1.6),(5.0,-3.2)]); K.fill(w,'#ff9a2e'); K.clip(w); K.fill(X([(2.9,-1.7+bi*.3,1),(5.0,.9-d*.7),(8.4,3.1-d),(11.8,4.8-d,1),(10.8,1.8),(8.4,-.8),(5.2,-2.2)]),'#fff3b4'); 
        if not hot_ or f.get('pupil'): K.fill(X([(7.4+lx*s+math.cos(a)*1.3,.9+ly+math.sin(a)*1.7) for a in np.linspace(0,6,11)]),'#8e1a22')
        K.end(); K.fill(X([(.3,-1.0+bi,1),(3.4,2.6+bi*.4),(8.0,6.2),(13.2,8.9),(18.0,12.4,1),(12.0,11.4),(6.6,8.4),(2.2,4.6),(.2,2.2+bi,1)]),'#33091c')
    K.line([(-.9,-3.0),(-.4,-5.4)],.4); K.line([(-1.7,-7.0),(-.7,-8.0),(.9,-7.8)],.55)
    y=-13.0
    if ms=='grin':
        P=[(-7.8,y+4.0,1),(-3.4,y+1.4),(2.6,y+1.0),(8.4,y+4.6,1),(6.2,y-1.6),(.6,y-3.4),(-5.0,y-1.9)]; K.fill(P,'#fff0c8'); K.clip(P); K.line([(-8,y+1.6),(-3,y-.7),(3,y-1.0),(8.6,y+2.0)],.42,taper=False); [K.line([(x,y+5),(x*.92,y-4)],.3,taper=False) for x in(-5.6,-3.4,-1.2,1.0,3.2,5.2,6.8)]; K.end(); K.line(P[:4],.8); K.line([P[3][:2],P[4],P[5],P[6],P[0][:2]],.6); K.line([(8.0,y+5.6),(9.0,y+4.7),(8.9,y+3.8)],.45)
    if ms=='yell':
        P=[(-6.8,y+4.4,1),(-2.4,y+3.2),(2.4,y+3.2),(6.8,y+4.6,1),(6.0,y-3.4),(0,y-6.6),(-6.0,y-3.4)]; K.fill(P,'#7a1420'); K.clip(P); K.fill([(-6,y-7,1),(-4,y-2),(0,y+.8),(4,y-2),(6,y-7,1)],'#ff8a2a'); K.fill([(-4,y-7,1),(-2.4,y-3.4),(0,y-1.6),(2.4,y-3.4),(4,y-7,1)],'#ffe07a'); K.fill([(-8,y+6,1),(8,y+6,1),(5.6,y+1.8),(3.8,y+3.0),(1.8,y+1.4),(-.2,y+2.9),(-2.2,y+1.4),(-4,y+3.0),(-5.8,y+1.8)],'#fff0c8'); K.end(); K.line(P[:4],.8); K.line([P[3][:2],P[4],P[5],P[6],P[0][:2]],.6)
    if ms=='flat': K.line([(-5.0,y+1.0),(-1,y-.4),(3.0,y),(6.4,y+2.2)],.8); K.line([(6.0,y+3.0),(6.9,y+2.3),(6.8,y+1.4)],.45)
HD=dict(root=(0,98,0),pel=(0,0,0),che=(0,0,0),hea=(0,0,0),neck=(0,0,0),Rh=(-40,96,10),Lh=(40,96,10),Rel=(-1,-.2,-.8),Lel=(1,-.2,-.8),Rf=(0,-1,.2),Rp=(1,0,.2),Lf=(0,-1,.2),Lp=(-1,0,.2),Rk='fist',Lk='fist',Ra=(-22,8,0),La=(22,8,0),Rkn=(-.3,0,1),Lkn=(.3,0,1),Rft=(-20,0,0),Lft=(20,0,0),face={},lag=(0,0,0),tail=None,tag='h')
def chilli(p={},m=None):
    q=dict(HD); q.update(p); m=m or Mod(); t=q['tag']; ob=lambda n:t+n; root=V(q['root']); Rp=rot(*q['pel']); Rc=rot(*q['che']); Rh=rot(*q['hea']); waist=root+Rp@V(0,13,0); cc=waist+Rc@V(0,27,1); nb=cc+Rc@V(0,18,-2); hc=nb+Rc@V(0,7,4)+Rh@V(0,17,3)+V(q['neck'])
    h=lambda x,y,z:hc+Rh@V(x,y,z); c=lambda x,y,z:cc+Rc@V(x,y,z); r=lambda x,y,z:root+Rp@V(x,y,z); lag=V(q['lag'])
    g=m.grp(); hp=[m.ell(h(0,0,0),Rh,(14.4,17,14.6),CHI,ob('head'),'h',g,0),m.cone(h(0,-6,3.5),h(0,-19,8.5),11.5,5.2,CHI,ob('head'),'h',g,6,1.02,1,Rh[:,2]),m.cone(h(0,-19,8.5),h(0,-27,15),5.2,2.6,CHI,ob('head'),'h',g,4),m.cone(h(0,-27,15),h(0,-29.5,23),2.6,.5,CHI,ob('head'),'h',g,1.5),m.cone(h(0,-2,13.4),h(0,-6.6,16.2),1.1,1.5,CHI,ob('head'),'h',g,3)]
    m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f=q['face']:chface(K,f),obj=ob('head'),mats=[CHI]))
    g=m.grp(); m.ell(h(0,9.5,-1.5),Rh,(14.8,11,14.8),GREEN,ob('cal'),'c',g,0)
    for i in range(9):
        a=i/9*2*math.pi+.35; d=V(math.sin(a),0,math.cos(a)); k=1.0 if math.cos(a)>.3 else 1.15; P0=V(0,13,-1.5)+d*6; P1=V(0,12,-1.5)+d*18; P2=V(0,3.5 if math.cos(a)>.3 else 2,-1.5)+d*26*k+Rh.T@lag*.25; tt=np.linspace(0,1,8)[:,None]; Q_=(1-tt)**2*P0+2*tt*(1-tt)*P1+tt*tt*P2; m.chain([h(*v) for v in Q_],list(5.6*np.clip(1-tt[:,0]**1.7,0,1)+.5),GREEN,ob('cal'),('l',i),None,0,1.3,.62,(0,1,0))
    tt=np.linspace(0,1,10)[:,None]; Q_=(1-tt)**2*V(0,17,-2)+2*tt*(1-tt)*V(1,40,-3)+tt*tt*(V(4,43,-26)+Rh.T@lag); m.chain([h(*v) for v in Q_],list(np.interp(tt[:,0],(0,.25,.85,1),(5.0,3.3,3.4,4.2))),GREEN,ob('stem'),0,None,0); e1=h(*Q_[-1]); e0=h(*Q_[-2]); m.cone(e1-nz(e1-e0)*1,e1+nz(e1-e0)*3.4,4.4,4.6,PANT,ob('stem'),1,None,0,cap=.8)
    m.cone(nb+Rc@V(0,-8,-1),h(0,-10,-4),7.6,6.8,CHI,ob('neck'),0,None,0)
    # chest, back, belly
    g=m.grp(); B=ob('body'); m.box(c(0,4,-1),Rc,(20,15,11.5),10,CHI,B,'t',g,0,tx=.22); jb=[len(m.P)-1]
    for s in(-1,1): jb.append(m.ell(c(s*9.6,5.5,7.6),Rc@rot(s*14,0,s*8),(11.2,8.2,6.4),CHI,B,('pec',s),g,1.6))
    m.cone(c(0,-8,0),r(0,3,0),14,12.4,CHI,B,'b',g,6,1,.74,Rc[:,2]); jb.append(len(m.P)-1)
    for j,y in enumerate((-9,-17)):
        for s in(-1,1): m.ell(c(s*4.7,y,9.6),Rc,(4.9,4.3,3.0),CHI,B,('ab',s,j),g,1.3)
    out={}
    for s,S in((-1,'R'),(1,'L')):
        sh=c(s*24,9,-2); wr=V(q[S+'h']); el=ik(sh,wr,31,29,Rc@V(q[S+'el'])); hi=Rc[:,2]; m.ell(sh+Rc@V(s*1.5,1.5,0),frame(el-sh,hi),(10.4,13,10.4),CHI,B,'d'+S,g,3); a=el-sh; g2=m.grp(); A_=ob('arm'+S); m.cone(sh,el,7.6,6.2,CHI,A_,'u',g2,0); m.ell(sh+a*.52+Rc@V(0,0,2.4),frame(a,hi),(7.6,12,7.8),CHI,A_,'u',g2,2); b=wr-el; g3=m.grp(); m.cone(el,wr,6.6,4.6,CHI,A_,'f',g3,0); m.ell(el+b*.36,frame(b,hi),(9.2,13.5,8.4),CHI,A_,'f',g3,3)
        for i in range(6):                                   # a calyx for each shoulder
            F_=frame(sh-el,hi); an=i/6*6.283+.3; d=F_@V(math.sin(an),0,math.cos(an)); u_=nz(sh-el); p0=sh+u_*7.5; tt=np.linspace(0,1,7)[:,None]; Q_=(1-tt)**2*(p0+d*3)+2*tt*(1-tt)*(p0+d*14+u_*1.5)+tt*tt*(p0+d*17-u_*(15 if i%2 else 11)); m.chain(list(Q_),list(5.0*np.clip(1-tt[:,0]**1.7,0,1)+.45),GREEN,ob('pad'+S),i,None,0,1.25,.6,u_)
        m.ell(sh+nz(sh-el)*7,frame(sh-el,hi),(8.2,4.0,8.2),GREEN,ob('pad'+S),'top',None,0)
        w=nz(b); m.cone(wr-w*7,wr-w*1.5,6.2,6.6,GREEN,A_,'w',None,0,cap=1.4)
        for i in range(6):
            F_=frame(-w,hi); an=i/6*6.283; d=F_@V(math.sin(an),0,math.cos(an)); p0=wr-w*6; m.cone(p0+d*5.2,p0-w*9+d*10.6,3.0,.4,GREEN,A_,('wl',i),None,0)
        hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],ob('hand'+S),CHI,CHI,1.72); out[S]=(sh,el,wr)
    # what is left of the trousers
    g=m.grp(); m.ell(r(0,0,0),Rp,(15.4,11.5,11.4),PANT,ob('pant'),'p',g,0); m.cone(r(0,10,0),r(0,5,0),14.2,14.8,DARK,ob('pant'),'belt',None,0,1,.76,Rp[:,2],cap=1.2)
    for s,S in((-1,'R'),(1,'L')):
        hp_=r(s*7.6,-4,0); an=V(q[S+'a']); kn=ik(hp_,an,45,44,Rp@V(q[S+'kn'])); a=kn-hp_; g2=m.grp(); L_=ob('leg'+S); m.cone(hp_+a*.3,kn,10.4,7.8,CHI,L_,'t',g2,0); b=an-kn; g3=m.grp(); m.cone(kn,an,7.6,4.6,CHI,L_,'s',g3,0); m.ell(kn,np.eye(3),(8.2,8.2,8.2),CHI,L_,'s',g3,1); m.ell(kn+b*.34-nz(Rp@V(q[S+'kn']))*3.0,frame(b,Rp@V(q[S+'kn'])),(8.2,14.5,8.4),CHI,L_,'s',g3,3)
        cut=hp_+a*.66; sh=m.cone(hp_,cut,13.0,12.6,PANT,ob('pant'),'l'+S,g,3,cap=None) if 0 else m.cone(hp_,cut,13.4,13.0,PANT,ob('pant'),'l'+S,None,0,cap=1.6,mat2=DARK); F_=frame(a,Rp[:,2])
        for i in range(8): an2=i/8*6.283+.2; d=F_@V(math.sin(an2),0,math.cos(an2)); m.cone(cut+d*10.2-nz(a)*3,cut+d*11.4+nz(a)*(7 if i%2 else 3.5),3.4,.6,PANT,ob('pant'),('j',S,i),None,0)
        F=rot(*q[S+'ft']); f=lambda x,y,z:an+F@V(x,y,z); g4=m.grp(); o=ob('foot'+S); m.cone(f(0,2,-1),f(0,-2.6,8),5.4,5.2,CHI,o,'f',g4,0); m.ell(f(0,-3.6,-3),F,(5,4.4,5.4),CHI,o,'f',g4,2)
        for i,x in enumerate((-5.2,0,5.2)): m.cone(f(x*.6,-3.4,9),f(x,-4.6,18-abs(x)*.5),4.2,2.9,CHI,o,('toe',i),None,0)
    # the scarf stays
    for j,(y0,R0,R1,tu,tl,ph) in enumerate(((18,14.6,12.8,4.6,(12,4),.4),(23,12.4,11.0,4.3,(-6,-6),1.7))):
        A=np.linspace(0,2*math.pi,21)+ph; T_=Rc@rot(0,tl[0],tl[1]); m.chain([c(0,y0,.3)+T_@V(math.sin(a)*R0,math.sin(3*a+j)*.4,math.cos(a)*R1) for a in A],[tu*(1+.10*math.sin(2*a+j*2)) for a in A],SCARF,ob('scarf'),j,None,0)
    tail=q['tail'] if q['tail'] is not None else [c(-9,20,-11),c(-16,14,-22),c(-24,4,-30),c(-30,-12,-34),c(-34,-30,-34)]
    tail_ribbon(m,tail,ob('scarf'),q.get('tailh',(0,.2,1)),1.35)
    return m,dict(head=hc,Rh=Rh,chest=cc,Rc=Rc,arm=out,root=root,stem=e1)
def tail_ribbon(m,tail,o,hint,sc=1.0):
    n=len(tail); gt=m.grp(); tt=np.linspace(0,n-1,(n-1)*3+1); TT=np.array(tail,float); C_=np.stack([g1(np.interp(tt,range(n),TT[:,k]),1.2,False) for k in range(3)],1); N_=len(C_)
    for i in range(N_-1): u=i/(N_-1); w0=(2.9+1.5*u)*sc; w1=(2.9+1.5*(i+1)/(N_-1))*sc; m.cone(C_[i],C_[i+1]+(C_[i+1]-C_[i])*(0 if i==N_-2 else .12),w0,w1,SCB if N_-7<=i<=N_-5 else SCARF,o,'tail',gt,0,1.35,.34,hint,cap=.35 if i>=N_-2 else None)
