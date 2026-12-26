"""everybody else: grandmother, the celery, the egg, the cupcake, the hot-dog man, the little one, and a boy who is a skip"""
from cast import *
import random
PLUM,APRON,GREY,LENS,SKG,STALK,LEAF,SHELL,ICE,CASE,CHERRY,TIN,BREAD,SAUS,MOUS,HATW,ROMP,CARTR,CARTW,GOLD,YOLK,SKM=range(60,82)
PAL.update({PLUM:('#8c4f86','#4b2c5c','#b07ab0'),APRON:('#efe4cf','#a48fa2',None),GREY:('#c9c4d4','#7f789a','#ffffff'),LENS:('#dcebf0','#b4c6da',None),SKG:('#b87850','#7e4440','#dd9f72'),STALK:('#c2dc82','#6c9a52','#f0f8c4'),LEAF:('#58a548','#28603f','#9ad468'),SHELL:('#f1e2cd','#ab8f9e','#fffaf0'),ICE:('#f3a2b6','#a85c86','#ffdfe6'),CASE:('#f2dcc0','#a88894',None),CHERRY:('#d92f3c','#7c1638','#ff9a9a'),TIN:('#e2b13c','#8e5e36','#ffe9a0'),BREAD:('#dca45c','#8d5a42','#f6d294'),SAUS:('#c1503a','#6c2638','#f08a6a'),MOUS:('#3a2430','#1f121c',None),HATW:('#f4efe6','#a69db0',None),ROMP:('#e8c24a','#96703c',None),CARTR:('#cf4238','#742440','#f28a6c'),CARTW:('#efe6d8','#a094a8',None),GOLD:('#d8b04a','#7c5530','#fff0b0'),YOLK:('#ffc23a','#d9822c','#fff0a0'),SKM:('#e2b08e','#a2665e','#f8d4b4')})
# --------------------------------------------------------------- grandmother
GD=dict(root=(0,48,0),che=(0,4,0),hea=(0,0,0),Rh=(-22,56,14),Lh=(22,56,14),Rel=(-1,-.4,-.5),Lel=(1,-.4,-.5),Rf=(.1,-.8,.6),Rp=(.8,0,.2),Lf=(-.1,-.8,.6),Lp=(-.8,0,.2),Rk='relax',Lk='relax',face={},slide=0,box=0)
def gface(K,f):
    sm=f.get('smile',.5); br=f.get('brow',0); op=f.get('open',1.); lx,ly=f.get('look',(0,0)); over_=f.get('over',0)      # over: she looks over her glasses
    if over_:
        for s in(-1,1): X=lambda P:[(p[0]*s,*p[1:]) for p in P]; w=X([(1.8,1.8,1),(3.0,3.6*1),(5.4,4.0),(7.6,2.4,1),(5.2,1.4)]); K.fill(w,'#f6f1ea'); K.clip(w); K.fill([(4.6*s+lx+math.cos(a)*1.2,2.6+ly+math.sin(a)*1.4) for a in np.linspace(0,6,11)],'#3a2430'); K.end(); K.line(X([(1.5,1.7),(3.0,3.8),(5.4,4.3),(8.0,2.4)]),.8)
    for s in(-1,1): K.fill([(s*2.0,5.6+br,1),(s*4.6,7.4+br),(s*8.4,6.4+br*.4,1),(s*4.8,6.2+br)],'#a59cb8')
    K.line([(-4.4,-8.4+sm*1.2),(-2,-9.4),(1.6,-9.5),(4.8,-8.2+sm*1.6)],.6); K.line([(4.4,-7.4+sm*1.6),(5.2,-8.1+sm*1.6),(5.1,-9+sm*1.6)],.4); K.line([(-6.8,-3.8),(-6.2,-6.4)],.3); K.line([(6.8,-3.8),(6.4,-6.0)],.3); K.line([(-1.6,-5.2),(0,-5.9),(1.7,-5.2)],.42)
def gran(p={},m=None,tag='g'):
    q=dict(GD); q.update(p); m=m or Mod(); ob=lambda n:tag+n; root=V(q['root']); Rc=rot(*q['che']); Rh=rot(*q['hea']); c=lambda x,y,z:root+Rc@V(x,y,z); nb=c(0,32,1); hc=nb+Rc@V(0,3,3)+Rh@V(0,9.5,1.5); h=lambda x,y,z:hc+Rh@V(x,y,z)
    g=m.grp(); hp=[m.ell(h(0,0,0),Rh,(12.2,12.0,11.8),SKG,ob('head'),'h',g,0),m.ell(h(0,-5.6,3.4),Rh,(10.4,7.0,8.8),SKG,ob('head'),'h',g,4)]; m.ell(h(0,-3.4,13.0),Rh,(2.7,2.4,2.4),SKG,ob('head'),'nose',None,0)
    for s in(-1,1): m.ell(h(s*12.2,-2,-1),Rh@rot(s*24),(1.6,3.8,2.8),SKG,ob('head'),'e%d'%s,None,0)
    m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f=q['face']:gface(K,f),obj=ob('head'),mats=[SKG],shade=(.72,.6,.68)))
    # hair in a bun
    g=m.grp(); m.ell(h(0,3.0,-2.0),Rh,(13.2,12.2,12.4),GREY,ob('hair'),'cap',g,0); m.box(h(0,-8.4,9.0),Rh,(14,13,11),6,-1,ob('hair'),'cap',g,2,op=1); m.ell(h(0,16.5,-4),Rh,(7.2,6.0,6.8),GREY,ob('hair'),'bun',None,0)
    for a0 in(-.9,-.3,.35,.95): m.world([h(math.sin(a0)*13.3*math.cos(t),3+12.4*math.sin(t),-2+12.5*math.cos(a0)*math.cos(t)*.98) for t in np.linspace(.35,1.35,12)],.7,2)
    m.world([h(math.cos(t)*7.3,16.5+math.sin(t*1.0)*3.2,-4+6.9*math.sin(t+.5)*.6+3) for t in np.linspace(.3,2.6,10)],.6,2.4)
    # glasses, low on the nose when she looks over them
    d=-2.8*q['slide']
    for s in(-1,1):
        o=h(s*5.3,-1.0+d,11.6); F_=Rh@rot(s*13,6,0); 
        if q['face'].get('lens',1): m.cone(o-F_[:,2]*.2,o+F_[:,2]*.35,4.6,4.6,LENS,ob('gla'),('l',s),None,0,cap=.2)
        ring(m,o,F_[:,2],4.7,.72,MOUS,ob('gla'),('r',s),16)
    m.cone(h(-1.2,-1.0+d,12.9),h(1.2,-1.0+d,12.9),.6,.6,MOUS,ob('gla'),'b',None,0)
    for s in(-1,1): m.cone(h(s*9.8,-.6+d,10.6),h(s*12.6,0,-1),.55,.55,MOUS,ob('gla'),('a',s),None,0)
    # dress, shawl collar, apron
    B=ob('body'); g=m.grp(); t=[m.ell(c(0,19,0),Rc,(15.2,14,12.4),PLUM,B,'t',g,0),m.cone(c(0,14,0),V(root[0],root[1]-34,root[2]),14.6,23,PLUM,B,'t',g,6,1,.86,Rc[:,2],cap=1.4,mat2=DARK)]; m.cone(c(0,27,-.5),c(0,33.5,.5),10.6,6.2,APRON,ob('col'),0,None,0,1,.9,cap=1.0)
    def ap(K):
        K.fill([(-8.0,8,1),(8.0,8,1),(9.6,-4),(17,-14,1),(19.5,-46,1),(-19.5,-46,1),(-17,-14,1),(-9.6,-4)],'#efe4cf'); K.line([(-8,8),(8,8)],.6); K.line([(-8,8),(-9.6,-4),(-17,-14),(-19.5,-46)],.6,taper=False); K.line([(8,8),(9.6,-4),(17,-14),(19.5,-46)],.6,taper=False); K.fill([(-7.6,-20,1),(7.6,-20,1),(7.0,-31),(0,-33),(-7.0,-31)],'#e2d2ba'); K.line([(-7.6,-20),(7.6,-20)],.55,taper=False); K.line([(7.6,-20),(7.0,-31),(0,-33),(-7,-31),(-7.6,-20)],.55); K.line([(-13,-22),(-14.4,-38)],.45); K.line([(12.4,-24),(14.6,-40)],.45)
    m.decals.append(dict(o=c(0,12,0),R=Rc,prims=t,draw=ap,obj=B,mats=[PLUM],shade=(.62,.56,.7),far=60.)); out={}
    for s,S in((-1,'R'),(1,'L')):
        sh=c(s*13,24,0); wr=V(q[S+'h']); el=ik(sh,wr,17,16,Rc@V(q[S+'el'])); hi=Rc[:,2]; m.cone(sh,el,6.4,6.0,PLUM,B,'u'+S,g,3); mid=el+(wr-el)*.42; m.cone(el,mid,5.8,6.6,PLUM,ob('slv'+S),0,(g2:=m.grp()),0,1,1,hi,cap=1.2,mat2=DARK); m.ell(el,np.eye(3),(5.9,5.9,5.9),PLUM,ob('slv'+S),0,g2,.6); m.cone(el,wr-nz(wr-el)*2,4.0,2.9,SKG,ob('arm'+S),0,None,0); hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],ob('hand'+S),SKG,SKG,1.12); out[S]=(sh,el,wr)
        m.cone(V(root[0]+s*8,root[1]-41,root[2]+2),V(root[0]+s*9,root[1]-42.5,root[2]+11),5.4,4.6,MOUS,ob('shoe'+S),0,None,0,1.05,.9,(0,1,0))
    return m,dict(head=hc,Rh=Rh,arm=out,c=c)
# --------------------------------------------------------------- the celery: long, thin, delighted
CD=dict(HD,root=(0,106,0),Ra=(-18,8,0),La=(18,8,0),Rh=(-36,100,8),Lh=(36,100,8),drop=0,snap=None)
def cface(K,f):
    op=f.get('open',1.); lx,ly=f.get('look',(0,0)); ms=f.get('mouth','grin'); bi,bo=f.get('brow',(0,0)); y=-9.5
    for s in(-1,1):
        X=lambda P:[(p[0]*s,*p[1:]) for p in P]; k=max(.12,op); w=X([(math.cos(a)*3.0+4.0,math.sin(a)*4.2*k+1.0) for a in np.linspace(0,6.283,15)[:-1]]); K.fill([(4.0*s+(x-4.0*s)*1.16,1.0+(yy-1.0)*1.12) for x,yy in w],'#22381f'); K.fill(w,'#fbf8ec'); K.clip(w); K.fill([(3.5*s+lx+math.cos(a)*1.25,.6+ly+math.sin(a)*1.6) for a in np.linspace(0,6,11)],'#1c2418'); K.end(); K.fill(X([(1.0,6.4+bi,1),(4.0,8.0+bo*.6),(7.6,7.4+bo,1),(4.0,6.6+bo*.5)]),'#22381f')
    if ms=='grin': P=[(-4.6,y+1.8,1),(0,y+.8),(4.8,y+2.2,1),(3.2,y-1.6),(0,y-2.4),(-3.0,y-1.6)]; K.fill(P,'#fbf8ec'); K.clip(P); [K.line([(x,y+3),(x,y-3)],.24,taper=False) for x in(-2.4,0,2.4)]; K.end(); K.line(P[:3],.55); K.line([P[2][:2],P[3],P[4],P[5],P[0][:2]],.45)
    if ms=='flat': K.line([(-3.4,y),(0,y+.3),(3.6,y-.1)],.6)
    if ms=='wave': K.line([(-4.4,y-.6),(-2.6,y+.8),(-.6,y-.7),(1.6,y+.8),(4.2,y-.6)],.6)
    if ms=='oh': K.fill([(math.cos(a)*2.0,y+math.sin(a)*2.8) for a in np.linspace(0,6,11)],'#4a1c26'); K.line([(math.cos(a)*2.0,y+math.sin(a)*2.8) for a in np.linspace(0,6.283,14)],.4,taper=False)
    K.line([(-.6,-3.2),(.5,-4.6),(-.5,-5.0)],.36)
def celery(p={},m=None,tag='v'):
    q=dict(CD); q.update(p); m=m or Mod(); ob=lambda n:tag+n; root=V(q['root']); Rp=rot(*q['pel']); Rc=rot(*q['che']); Rh=rot(*q['hea']); waist=root+Rp@V(0,10,0); cc=waist+Rc@V(0,24,0); nb=cc+Rc@V(0,16,0); hc=nb+Rc@V(0,12,1)+Rh@V(0,13,0)+V(q['neck']); c=lambda x,y,z:cc+Rc@V(x,y,z); r=lambda x,y,z:root+Rp@V(x,y,z); h=lambda x,y,z:hc+Rh@V(x,y,z); lag=Rh.T@V(q['lag'])
    g=m.grp(); hp=[m.cone(h(0,-12,0),h(0,12,0),9.0,10.2,STALK,ob('head'),'h',g,0,1,.86,Rh[:,2],cap=3.4)]; m.ell(h(0,-3.6,9.4),Rh,(1.7,2.6,2.0),STALK,ob('head'),'n',None,0)
    for a0 in(-68,-46,48,70,150,180,210): m.mark(hp[0],[(.06,a0),(.5,a0*1.02),(.93,a0)],.6)
    m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f=q['face']:cface(K,f),obj=ob('head'),mats=[STALK])); rr=random.Random(4)
    for i in range(13):                                      # a head of leaves
        a=i/13*6.283*1.62; t=.35+.65*(i%5)/4; d=V(math.sin(a),0,math.cos(a)); ln=20+9*(i%3); b0=h(d[0]*5,11,d[2]*5); p1=h(d[0]*(9+7*t),11+ln*.62,d[2]*(9+7*t)); p2=h(*(d*(15+13*t)+V(0,11+ln*(1.0-.35*t),0)+lag*1.1)); tt=np.linspace(0,1,8)[:,None]; Q_=(1-tt)**2*b0+2*tt*(1-tt)*p1+tt*tt*p2; m.chain(list(Q_),list(1.3+5.6*np.sin(np.clip(tt[:,0]*1.12,0,1)*math.pi)**.8*(1 if i%2 else .8)),LEAF if i%3 else 65,ob('leaf'),i,None,0,1.25,.62,d)
        for k in(.45,.65,.82): 
            e=(1-k)**2*b0+2*k*(1-k)*p1+k*k*p2; s_=1 if int(k*100)%2 else -1; sd=np.cross(nz(p2-p1),d); m.cone(e,e+nz(sd*s_+nz(p2-p1)*.6)*7.5,3.4,.5,LEAF,ob('leaf'),i,None,0)
    m.cone(nb+Rc@V(0,-6,0),h(0,-9,0),4.8,5.2,STALK,ob('neck'),0,None,0)
    # five stalks tied together make a chest
    for i,(x,z,r1,r2) in enumerate(((0,-3.5,5.4,6.4),(-6.6,-1.0,4.6,6.2),(6.6,-1.0,4.6,6.2),(-3.4,3.4,4.8,6.0),(3.6,3.2,4.8,6.0))): k=m.cone(r(x*.72,2,z*.8),c(x*1.32,13,z),r1,r2,STALK,ob('body'),i,None,0,cap=1.6); [m.mark(k,[(.05,a0),(.5,a0*.9),(.95,a0)],.6) for a0 in(-34,6,44)]
    out={}
    for s,S in((-1,'R'),(1,'L')):
        sh=c(s*13.5,9,0); wr=V(q[S+'h']); el=ik(sh,wr,30,29,Rc@V(q[S+'el'])); hi=Rc[:,2]; A_=ob('arm'+S)
        if q['snap']==S:                                     # broken clean through
            e2=sh+(el-sh)*.62; m.cone(sh,e2,4.7,4.3,STALK,A_,'u',None,0,cap=.5,mat2=65); out[S]=(sh,e2,wr); [m.cone(e2,e2+nz(el-sh)*(5+3*(i%3))+rot(i*70,20,0)@V(2.4,0,0),.9,.3,65,A_,('fi',i),None,0) for i in range(6)]
        else:
            k=m.cone(sh,el,4.7,4.2,STALK,A_,'u',(g:=m.grp()),0); k2=m.cone(el,wr,4.3,3.7,STALK,A_,'f',g,.0); [m.mark(k_,[(.06,a0),(.5,a0),(.94,a0)],.55) for k_ in(k,k2) for a0 in(-40,0,42)]; hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],ob('hand'+S),STALK,STALK,1.28); out[S]=(sh,el,wr)
        m.ell(sh,np.eye(3),(6.0,5.6,5.6),STALK,A_,'s',None,0)
    dr=q['drop']; g=m.grp()                                  # his trousers, far too big
    if dr<.5: m.ell(r(0,-1,0),Rp,(12.8,9.6,10.4),PANT,ob('pant'),'p',g,0); m.cone(r(0,8,0),r(0,3.5,0),12.6,13.0,TRIM,ob('pant'),'belt',None,0,1,.82,Rp[:,2],cap=1.1)
    for s,S in((-1,'R'),(1,'L')):
        hp_=r(s*5.4,-3,0); an=V(q[S+'a']); kn=ik(hp_,an,47,46,Rp@V(q[S+'kn'])); L_=ob('leg'+S); k=m.cone(hp_,kn,4.9,4.3,STALK,L_,'t',(g3:=m.grp()),0); k2=m.cone(kn,an,4.4,3.7,STALK,L_,'s',g3,0); [m.mark(k_,[(.06,a0),(.5,a0),(.94,a0)],.55) for k_ in(k,k2) for a0 in(-40,0,42)]
        if dr<.5: cut=hp_+(kn-hp_)*.74; m.cone(hp_,cut,9.6,11.4,PANT,ob('pant'),'l'+S,None,0,cap=1.6,mat2=DARK)
        else: m.cone(an+V(0,16,0),an+V(0,-2,2),7.6,12.4,PANT,ob('pant'),'l'+S,g,3,cap=1.6,mat2=DARK); m.cone(an+V(0,8,0),an+V(0,2,1),10.6,12.6,PANT,ob('pant'),'f'+S,None,0,cap=1.6)
        F=rot(*q[S+'ft']); f=lambda x,y,z:an+F@V(x,y,z); m.cone(f(0,-2.4,-2),f(0,-4.2,14),4.6,3.6,STALK,ob('foot'+S),0,None,0,1.15,.8,F[:,1])
    if dr>=.5: m.cone(V(*q['Ra'])+V(0,10,2),V(*q['La'])+V(0,10,2),7,7,PANT,ob('pant'),'mid',g,3); m.ell(r(0,-2,0),Rp,(8.6,8.4,7.6),STALK,ob('body'),'hip',None,0)
    for j,(y0,R0,R1,tu,tl,ph) in enumerate(((15,11.4,10.0,4.0,(12,4),.4),(19.6,9.8,8.8,3.8,(-6,-6),1.7))): A=np.linspace(0,2*math.pi,21)+ph; T_=Rc@rot(0,tl[0],tl[1]); m.chain([c(0,y0,.3)+T_@V(math.sin(a)*R0,math.sin(3*a+j)*.4,math.cos(a)*R1) for a in A],[tu*(1+.10*math.sin(2*a+j*2)) for a in A],SCARF,ob('scarf'),j,None,0)
    tail_ribbon(m,q['tail'] if q['tail'] is not None else [c(-9,17,-9),c(-14,10,-18),c(-20,0,-24),c(-24,-14,-28),c(-27,-30,-28)],ob('scarf'),q.get('tailh',(0,.2,1)),1.2)
    return m,dict(head=hc,Rh=Rh,chest=cc,Rc=Rc,arm=out,root=root)
# --------------------------------------------------------------- the egg: two legs and a problem
ED=dict(root=(0,62,0),rot=(0,0,0),Ra=(-12,9,0),La=(12,9,0),Rh=(-46,50,8),Lh=(46,50,8),Rel=(-.6,-.6,.1),Lel=(.6,-.6,.1),Rf=(-.6,-.6,.3),Rp=(0,-1,0),Lf=(.6,-.6,.3),Lp=(0,-1,0),Rk='open',Lk='open',Rkn=(-.4,0,1),Lkn=(.4,0,1),Rft=(-22,0,0),Lft=(22,0,0),face={},crack=0,limbs=1,tail=None,lag=(0,0,0),hole=0)
def egface(K,f,ck,hole):
    op=f.get('open',1.); lx,ly=f.get('look',(0,0)); ms=f.get('mouth','flat'); bi,bo=f.get('brow',(0,0))
    for s in(-1,1):
        X=lambda P:[(p[0]*s,*p[1:]) for p in P]; k=max(.1,op); w=X([(math.cos(a)*4.6+8.0,math.sin(a)*6.4*k+4) for a in np.linspace(0,6.283,17)[:-1]]); K.fill([(8.0*s+(x-8.0*s)*1.13,4+(y-4)*1.1) for x,y in w],'#2a1626'); K.fill(w,'#ffffff'); K.clip(w); K.fill([(7.2*s+lx+math.cos(a)*2.0,3.4+ly+math.sin(a)*2.6) for a in np.linspace(0,6,12)],'#2a1626'); K.end(); K.fill(X([(3.0,13.4+bi,1),(8.4,15.4+bo*.6),(14.6,13.6+bo,1),(8.6,13.4+bo*.5)]),'#160d14')
    y=-9.
    if ms=='flat': K.line([(-5,y),(0,y+.4),(5.4,y-.2)],1.0)
    if ms=='wave': K.line([(-7,y-1),(-4,y+1.4),(-1,y-1.2),(2.6,y+1.3),(6.6,y-1)],1.0)
    if ms=='yell': P=[(math.cos(a)*5.0,y-1+math.sin(a)*5.6) for a in np.linspace(0,6.283,15)[:-1]]; K.fill(P,'#5a1626'); K.line(P+[P[0]],.8,taper=False); K.clip(P); K.fill([(-4,y-8,1),(-3,y-3.6),(0,y-2.4),(3,y-3.6),(4,y-8,1)],'#c65a55'); K.end()
    if ms=='smile': K.line([(-6.4,y+1.6),(-2,y-1),(2,y-1),(6.8,y+2.0)],1.0); K.line([(6.4,y+3.4),(7.6,y+2.2),(7.4,y+.8)],.6)
    C_=[[(4,34),(7,26),(2,22),(8,15),(4,10)],[(-20,20),(-14,16),(-16,9),(-9,6)],[(18,-6),(12,-10),(15,-17),(8,-21)],[(-22,-14),(-15,-17),(-16,-24),(-7,-26)],[(8,15),(14,17),(17,12),(24,14)]]
    for i in range(min(5,int(ck))): K.line(C_[i],.8)
def egg(p={},m=None,tag='e'):
    q=dict(ED); q.update(p); m=m or Mod(); ob=lambda n:tag+n; root=V(q['root']); R=rot(*q['rot']); c=lambda x,y,z:root+R@V(x,y,z); g=m.grp(); sh_=[m.ell(c(0,-4,0),R,(29,30,28),SHELL,ob('egg'),'e',g,0),m.ell(c(0,6,0),R,(25.5,36,25),SHELL,ob('egg'),'e',g,6)]; m.decals.append(dict(o=c(0,7.5,0),R=R,prims=sh_,draw=lambda K:egface(K,q['face'],q['crack'],q['hole']),obj=ob('egg'),mats=[SHELL],far=60.)); out={}
    A=np.linspace(0,2*math.pi,27); y0=-15.; m.chain([c(math.sin(a)*27.6,y0+math.sin(2*a)*1.0,math.cos(a)*26.8) for a in A],[4.4*(1+.1*math.sin(3*a)) for a in A],SCARF,ob('scarf'),0,None,0); m.chain([c(math.sin(a)*28.4,y0-6.8+math.sin(2*a+1)*1.0,math.cos(a)*27.4) for a in A],[4.2*(1+.1*math.sin(3*a+2)) for a in A],SCARF,ob('scarf'),1,None,0)
    tail_ribbon(m,q['tail'] if q['tail'] is not None else [c(-22,-15,-18),c(-32,-18,-24),c(-40,-26,-28),c(-46,-38,-28)],ob('scarf'),(0,.2,1),1.2)
    if q['limbs']:
        for s,S in((-1,'R'),(1,'L')):
            s0=c(s*25,2,2); wr=V(q[S+'h']); el=ik(s0,wr,15,15,R@V(q[S+'el'])); u=nz(wr-el); m.cone(s0,el,5.4,5.4,JACK,ob('arm'+S),'u',(g:=m.grp()),0); m.cone(el,el+(wr-el)*.7,5.4,6.0,JACK,ob('arm'+S),'f',g,0,cap=1.2,mat2=DARK); m.cone(el+(wr-el)*.6,el+(wr-el)*.85,5.2,4.9,TRIM,ob('arm'+S),'c',None,0,cap=.8); m.cone(el,wr-u*2,3.8,2.9,SKIN,ob('arm'+S),'w',None,0); hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],ob('hand'+S)); out[S]=(s0,el,wr)
            hp_=c(s*11,-28,0); an=V(q[S+'a']); kn=ik(hp_,an,15,15,R@V(q[S+'kn'])); m.cone(hp_,kn,6.4,5.8,PANT,ob('leg'+S),'t',(g3:=m.grp()),0); m.cone(kn,kn+(an-kn)*.86,5.8,6.9,PANT,ob('leg'+S),'s',g3,0,cap=1.4,mat2=DARK); shoe(m,an,rot(*q[S+'ft']),ob('shoe'+S))
    return m,dict(c=c,R=R,arm=out,root=root)
def shoe(m,an,F,o):
    f=lambda x,y,z:V(an)+F@V(x*1.2,y,z*1.16); g3=m.grp(); m.box(f(0,-6.7,4.0),F,(5.9,1.9,13.4),1.8,SOLE,o,'s',None,0); m.cone(f(0,-3.0,-2.6),f(0,-3.4,10.6),5.3,4.7,SHOE,o,'u',g3,0,1.06,1,F[:,1]); m.cone(f(0,-2,-3.0),f(0,4.4,-2.6),4.7,5.0,SHOE,o,'u',g3,1.5,cap=1.2,mat2=DARK); m.ell(f(0,-4.2,12.0),F,(5.7,3.4,4.9),SOLE,o,'toe',None,0)
    for z,y in((3.4,1.5),(5.6,.5),(7.8,-.2)): m.world([f(x,y-abs(x)**2*.16+.35,z+abs(x)*.12) for x in np.linspace(-2.9,2.9,12)],1.1,2)
# --------------------------------------------------------------- food and boxes
def cupcake(m,o,R=None,k=1.,face=None,obj='cup',arms=0,wob=0.):
    R=np.eye(3) if R is None else R; o=V(o); i0=len(m.P); f=lambda x,y,z:o+R@V(x,y,z); c_=m.cone(f(0,0,0),f(0,15,0),12,17,CASE,obj,'case',None,0,cap=1.0)
    for i in range(16): a=i/16*6.283; d=V(math.sin(a),0,math.cos(a)); m.world([f(*(d*(12.1+4.9*t)+V(0,1+t*13.4,0))) for t in np.linspace(0,1,8)] if k==1. else [o+R@(d*(12.1+4.9*t)+V(0,1+t*13.4,0))*k for t in np.linspace(0,1,8)],.8,1.6*k)
    for i,(y,r,t) in enumerate(((17.5,12.6,6.0),(24,9.0,5.6),(30,5.2,5.0))): A=np.linspace(0,2*math.pi,19); m.chain([f(math.sin(a)*r+wob*i,y+a/6.283*5.4-2.7,math.cos(a)*r) for a in A],[t]*19,ICE,obj+'i',i,None,0)
    m.ell(f(wob*2,24,0),R,(11,12,11),ICE,obj+'i','core',None,0); m.ell(f(wob*3,40,0),R,(5.4,5.2,5.4),CHERRY,obj+'c',0,None,0); m.chain([f(wob*3,44,0),f(2+wob*3,49,-1),f(6+wob*3,53,-2)],[.7,.6,.7],MOUS,obj+'c',1,None,0)
    if face is not None:
        for s in(-1,1): e=f(s*7.0,16.5,14.5); d=R@V(s*.18,.08,1); m.cone(e-nz(d)*4,e+nz(d)*2.4,4.9,5.6,CHROME,obj+'e',s,None,0,cap=.6); m.cone(e+nz(d)*2,e+nz(d)*3.2,4.7,4.4,LAMP,obj+'e',(s,'g'),None,0,cap=.5); m.box(e+R@V(0,face.get('by',5.4),2.0),R@rot(0,0,s*face.get('frown',22)),(6.4,1.4,3.4),.8,RUST,obj+'e',('b',s),None,0)
        op=face.get('open',.0)
        for i,x in enumerate((-7.4,-4.4,-1.4,1.6,4.6,7.6)): m.cone(f(x,8.6+op*2,15.8),f(x,8.6+op*2-3.4,16.4),1.5,.2,STEEL,obj+'t',i,None,0)
        if arms:
            for s in(-1,1): m.cone(f(s*15,10,3),f(s*21,6+arms*5,8),1.5,1.5,STEEL,obj+'a',s,None,0); [m.cone(f(s*21,6+arms*5,8),f(s*(21+math.cos(a)*5),6+arms*5+math.sin(a)*5,11),1.3,.2,STEEL,obj+'a',(s,j),None,0) for j,a in enumerate((-.7,.3,1.3))]
    if k!=1.: rescale(m,i0,k,o)
def celstick(m,a,d,L=24,obj='cels',bite=0):
    a=V(a); d=nz(d); u=nz(np.cross(d,[.1,.2,1.])); w=np.cross(d,u); k=m.cone(a,a+d*L*(1-bite),2.5,2.1,STALK,obj,0,None,0,cap=.5); [m.mark(k,[(.05,x),(.5,x),(.95,x)],.5) for x in(-30,10,50)]
    if not bite: [m.cone(a+d*L*.94,a+d*(L+7+3*(i%2))+u*math.cos(i*1.26)*6+w*math.sin(i*1.26)*6,1.6,2.6,LEAF,obj,('l',i),None,0) for i in range(5)]
def lunchtin(m,o,R,lid=100.,items=(1,1,1,1),k=1.,obj='tin'):
    """lid: degrees open. Four places: celery, egg, chilli, cupcake"""
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z); g=m.grp(); i0=len(m.P); m.box(f(0,6,0),R,(20,6.5,13),3,TIN,obj,'b',g,0); m.box(f(0,9.5,0),R,(18.2,6.5,11.2),2.2,HOLE,obj,'b',g,0,op=1); m.box(f(0,3.6,0),R,(18,1,11),.6,CASE,obj,'in',None,0); m.box(f(-4,7,0),R,(.6,4.4,11),.4,TIN,obj,'d1',None,0); m.box(f(7,7,0),R,(.6,4.4,11),.4,TIN,obj,'d2',None,0)
    A=R@rot(0,-lid,0); h=f(0,12.4,-12.6); L=lambda x,y,z:h+A@V(x,y,z); g=m.grp(); m.box(L(0,1.6,12.6),A,(20,3.0,13),2.6,TIN,obj,'l',g,0); m.box(L(0,-1.6,12.6),A,(18.2,3.0,11.2),2.0,CASE,obj,'l',g,0,op=1); m.box(L(0,1.8,26.2),A,(3.6,2.2,.9),.6,STEEL,obj,'cl',None,0)
    if items[0]: celstick(m,f(-18+3,7.4,8),R@V(.0,.05,-1),17,obj+'ce'); 
    if items[1]: m.ell(f(-9.4,8.6,1),R,(4.6,4.6,6.2),SHELL,obj+'eg',0,None,0)
    if items[2]: pepper3(m,f(4.6,7.2,8.4),R@V(-.25,.02,-1),(0,1,0),12.5,0,obj+'ch',2.3)
    if items[3]: cupcake(m,f(13,4.6,0),R,.42,None,obj+'cu')
    if k!=1.: rescale(m,i0,k,o)
# --------------------------------------------------------------- on the pavement
def mface(K,f):
    if f.get('mouth') in('schrei','o','yell'): h_=4.6 if f['mouth']!='o' else 2.8; w_=4.0 if f['mouth']!='o' else 2.2; K.fill([(math.cos(a)*w_,-13.4+math.sin(a)*h_*.62) for a in np.linspace(0,6,14)],'#4c1020'); K.fill([(-w_*.7,-14.6-h_*.3),(0,-13.6-h_*.2),(w_*.7,-14.6-h_*.3),(0,-15.0-h_*.34)],'#d9686a'); K.line([(math.cos(a)*w_,-13.4+math.sin(a)*h_*.62) for a in np.linspace(0,6.283,18)],.5,taper=False)      # mschrei
    op=f.get('open',1.); lx,ly=f.get('look',(0,0)); bi,bo=f.get('brow',(0,0))
    for s in(-1,1): X=lambda P:[(p[0]*s,*p[1:]) for p in P]; w=X([(math.cos(a)*2.3+4.6,math.sin(a)*3.0*max(.1,op)-3.0) for a in np.linspace(0,6.283,13)[:-1]]); K.fill(w,'#f6f1ea'); K.clip(w); K.fill([(4.6*s+lx+math.cos(a)*1.0,-3.0+ly+math.sin(a)*1.3) for a in np.linspace(0,6,10)],'#241420'); K.end(); K.line(X([(2.0,-2.4),(3.4,-.2*op-.6),(5.8,-.2*op-.6),(7.4,-2.2)]),.7); K.fill(X([(1.8,1.2+bi,1),(4.8,2.6+bo*.5),(8.2,1.6+bo,1),(4.8,1.2+bo*.5)]),'#3a2430')
    K.fill([(-.6,-8.4,1),(-3.4,-8.0),(-7.4,-9.8),(-9.4,-8.4,1),(-7.6,-12.2),(-3.0,-12.0),(0,-10.6),(3.0,-12.0),(7.6,-12.2),(9.4,-8.4,1),(7.4,-9.8),(3.4,-8.0),(.6,-8.4,1)],'#3a2430')
    if f.get('mouth')=='oh': K.fill([(math.cos(a)*1.8,-14.0+math.sin(a)*1.8) for a in np.linspace(0,6,11)],'#4a1626')
def mhair(m,h,Rh,lag,ob):
    g=m.grp(); m.ell(h(0,1.0,-2.0),Rh,(12.1,11.6,12.4),MOUS,ob('hair'),'cap',g,0); m.box(h(0,-9.4,8.6),Rh,(13,12.6,12.5),5,-1,ob('hair'),'cap',g,2,op=1); m.cone(h(0,9,-1),h(1,21,-4),12.6,13.6,HATW,ob('hat'),0,None,0,1,.66,Rh[:,2],cap=1.2); m.box(h(0,9.4,.5),Rh,(13.4,2.4,10),1.8,CARTR,ob('hat'),1,None,0)
def mfront(K):
    K.fill([(-14,14,1),(14,14,1),(14,-22,1),(-14,-22,1)],'#efe6d8'); [K.fill([(x,14,1),(x+2.6,14,1),(x+2.6,-22,1),(x,-22,1)],'#cf4238') for x in(-13,-7.8,-2.6,2.6,7.8)]; K.fill([(-3,13,1),(3,13,1),(1.4,9),(3.6,-2),(0,-6,1),(-3.6,-2),(-1.4,9)],'#3a2430'); K.line([(-14,-3),(-6,-5),(6,-5),(14,-3)],.5)
MAN=dict(facefn=mface,hair=mhair,front=mfront,noscarf=1,mats={SKIN:SKM,JACK:CARTW,TRIM:CARTR,GLOVE:SKM,PANT:MOUS,SHOE:MOUS,SOLE:MOUS,EARIN:SAUS})
def tface(K,f):
    op=f.get('open',1.); lx,ly=f.get('look',(0,0)); ms=f.get('mouth','smile')
    for s in(-1,1): K.fill([(s*4.4+math.cos(a)*2.2,-4.2+math.sin(a)*3.0*max(.12,op)) for a in np.linspace(0,6.283,13)[:-1]],'#241420'); K.fill([(s*4.4+lx-.5+math.cos(a)*.8,-3.0+ly+math.sin(a)*.9) for a in np.linspace(0,6,9)],'#ffffff') if op>.4 else None; K.fill([(s*8.0+math.cos(a)*1.9,-8.4+math.sin(a)*1.2) for a in np.linspace(0,6,11)],'#e08a78',a=150)
    if ms=='smile': K.line([(-2.4,-9.2),(0,-10.6),(2.4,-9.2)],.6)
    if ms=='oh': K.fill([(math.cos(a)*1.3,-10.4+math.sin(a)*1.6) for a in np.linspace(0,6,11)],'#4a1626')
    if ms=='cry': P=[(-4.0,-9.0,1),(0,-8.2),(4.0,-9.0,1),(3.0,-13.4),(0,-14.4),(-3.0,-13.4)]; K.fill(P,'#5a1626'); K.line(P[:3],.5); K.line([P[2][:2],P[3],P[4],P[5],P[0][:2]],.5); [K.fill([(s*5.4,-6.6,1),(s*7.4,-9.4),(s*6.6,-12.6),(s*4.8,-12.0),(s*4.6,-9)],'#bfe6f2') for s in(-1,1)]
def thair(m,h,Rh,lag,ob): m.ell(h(0,1.6,-1.0),Rh,(12.0,12.0,12.4),SKIN,ob('head2'),0,None,0) if 0 else None; m.chain([h(0,11.6,1),h(-1,17,2),h(3,21,2),h(6,18.4,2)],[1.1,1.0,.9,.7],HAIR,ob('hair'),0,None,0)
def tfront(K): K.fill([(-6,2,1),(6,2,1),(6.6,-12),(-6.6,-12)],'#c9982e'); [K.fill([(s*4.6+math.cos(a)*1.3,3.4+math.sin(a)*1.3) for a in np.linspace(0,6,9)],'#efe8da') for s in(-1,1)]
TOD=dict(facefn=tface,hair=thair,front=tfront,noscarf=1,hs=1.5,mats={JACK:ROMP,TRIM:ROMP,GLOVE:SKIN,PANT:ROMP,SHOE:SCB,SOLE:SOLE})
def cone_ice(m,a,up,full=1,obj='ic'): a=V(a); u=nz(up); m.cone(a,a+u*9,.6,3.0,BREAD,obj,0,None,0,cap=.3); (m.ell(a+u*11.5,np.eye(3),(4.0,3.8,4.0),ICE,obj+'b',0,None,0),m.ell(a+u*16.4,np.eye(3),(3.3,3.2,3.3),HATW,obj+'b',1,None,0)) if full else None
def hotcart(m,o,yaw=0,obj='cart',tilt=0,um=1):
    R=rot(yaw,0,tilt); f=lambda x,y,z:V(o)+R@V(x,y,z); m.box(f(0,62,0),R,(62,26,30),5,CARTR,obj,'b',None,0); m.box(f(0,91,0),R,(66,4,34),2.5,CHROME,obj,'top',None,0); m.box(f(0,62,30.6),R,(50,14,1),.6,CARTW,obj,'pan',None,0); [m.box(f(-20+i*20,62,31.6),R@rot(0,0,14),(8.4,2.4,1),1,(SAUS,BREAD,SAUS)[i],obj,('ic',i),None,0) for i in range(3)]
    for x in(-36,36): tyre(m,f(x,22,32),R[:,2],22,6,obj+'w',x,CHROME)
    m.cone(f(-62,80,0),f(-92,88,0),2.4,2.4,CHROME,obj,'h',None,0); m.box(f(28,98,0),R,(22,5,22),2,STEEL,obj,'pot',None,0); [m.cone(f(12+i*8,104,-12),f(12+i*8,104,14),3.0,3.0,SAUS,obj+'s',i,None,0) for i in range(4)]
    if um:
        t=f(-30,94,-8); m.cone(t,t+R@V(0,92,0),1.7,1.7,CHROME,obj,'pole',None,0); q=t+R@V(0,100,0)
        for i in range(8): a=i/8*6.283; b=(i+1)/8*6.283; A=q+R@V(math.sin(a)*66,-26,math.cos(a)*66); B_=q+R@V(math.sin(b)*66,-26,math.cos(b)*66); C_=(A+B_)/2; n_=nz(np.cross(A-q,B_-q)); m.cone(q,C_,2.0,27,CARTR if i%2 else CARTW,obj+'u',i,None,0,1.0,.07,n_,cap=.4)
        m.ell(q+R@V(0,3,0),np.eye(3),(3,4,3),GOLD,obj+'u','k',None,0)
# --------------------------------------------------------------- the boy, as the skip
BSD=dict(SKD,bare=1,root=(0,150,0))
def skipboy(p={},m=None,k=.40):
    """his hair, his scarf, his shoes; the rest is a skip"""
    q=dict(root=(0,0,0),rot=(0,0,0),lid=8,face={},Ra=(-12,9,0),La=(12,9,0),Rft=(-16,0,0),Lft=(16,0,0),y=64,lag=(0,0,0)); q.update(p); m=m or Mod(); o=V(q['root'])+V(0,q['y'],0); i0=len(m.P); mk=len(m.marks); dk=len(m.decals); skip(dict(bare=1,root=tuple(o),rot=q['rot'],lid=q['lid'],frown=q.get('frown',-8),jaw=0),m); rescale(m,i0,k,o); del m.decals[dk:]; R=rot(*q['rot']); f=lambda x,y,z:o+R@V(x,y,z)
    A=R@rot(0,-q['lid'],0); h0=f(0,40*k,-66*k); L=lambda x,y,z:h0+A@V(x,y,z)
    for i in(12,13,14,15,16,17,18,19): a,b,t,r0=LOCKS[i]; u=lambda v:L(v[0]*1.5,26*k+(v[1]-8)*1.45,30+v[2]*1.2); lock(m,m.grp(),[u(a),u(b),u(t)],r0*1.35,'sbhair',i,A@V(q['lag']))
    Z=np.linspace(0,2*math.pi,33); sq=lambda a:(np.sign(math.sin(a))*abs(math.sin(a))**.55*45,np.sign(math.cos(a))*abs(math.cos(a))**.55*31); m.chain([f(sq(a)[0],7+math.sin(2*a),sq(a)[1]) for a in Z],[4.6]*33,SCARF,'sbscarf',0,None,0); m.chain([f(sq(a)[0]*.97,0+math.sin(2*a+1),sq(a)[1]*.97) for a in Z],[4.3]*33,SCARF,'sbscarf',1,None,0); tail_ribbon(m,[f(-30,4,-28),f(-42,2,-34),f(-52,-6,-38),f(-58,-20,-38)],'sbscarf',(0,.2,1),1.2)
    for s,S in((-1,'R'),(1,'L')): hp_=f(s*17,-26,0); an=V(q[S+'a']); m.cone(hp_,hp_+(an-hp_)*.84,6.2,7.2,PANT,'sbleg'+S,0,None,0,cap=1.4,mat2=DARK); m.cone(hp_,an,3.6,3.4,SKIN,'sbank'+S,0,None,0); shoe(m,an,rot(*q[S+'ft']),'sbshoe'+S)
    return m,dict(f=f)
# --------------------------------------------------------------- the little one, drawn for himself
TD=dict(root=(0,17,0),che=(0,0,0),hea=(0,0,0),Rh=(-13,27,13),Lh=(15,17,4),Rf=(.2,.9,.4),Rp=(.5,-.2,-.8),Lf=(.3,-.8,.5),Lp=(-.9,0,.2),Rk='fist',Lk='relax',face={},ice=1,Ra=(-6,4,1),La=(6,4,1),Rft=(-16,0,0),Lft=(16,0,0))
def tot(p={},m=None,tag='o'):
    q=dict(TD); q.update(p); m=m or Mod(); ob=lambda n:tag+n; root=V(q['root']); Rc=rot(*q['che']); Rh=rot(*q['hea']); c=lambda x,y,z:root+Rc@V(x,y,z); hc=c(0,19,0)+Rh@V(0,13.5,1.5); h=lambda x,y,z:hc+Rh@V(x,y,z)
    g=m.grp(); hp=[m.ell(h(0,0,0),Rh,(17.2,15.6,15.6),SKIN,ob('head'),'h',g,0),m.ell(h(0,-6.6,3.6),Rh,(15.2,9.2,12.2),SKIN,ob('head'),'h',g,5)]; m.ell(h(0,-4.6,16.2),Rh,(1.7,1.4,1.4),SKIN,ob('head'),'nose',None,0)
    for s in(-1,1): m.ell(h(s*17.0,-3.4,-.5),Rh@rot(s*20),(1.9,4.0,3.0),SKIN,ob('head'),'e%d'%s,None,0)
    m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f=q['face']:tface(K,f),obj=ob('head'),mats=[SKIN],shade=(.72,.6,.68),sc=1.38)); w=q.get('sway',0); m.chain([h(0,15,0),h(-1-w*.3,20,1),h(2+w*.4,25,1),h(7+w,23,1),h(6+w*1.2,19.6,1)],[1.0,1.0,.9,.8,.6],HAIR,ob('hair'),0,None,0)
    B=ob('body'); g=m.grp(); t=[m.ell(c(0,1,0),Rc,(11.6,11.4,10.6),ROMP,B,'t',g,0),m.cone(c(0,4,0),c(0,15,0),9.6,7.0,ROMP,B,'t',g,4)]; m.decals.append(dict(o=c(0,4,0),R=Rc,prims=t,draw=lambda K:(K.fill([(-5.4,8,1),(5.4,8,1),(6.4,-1),(5.0,-6),(-5.0,-6),(-6.4,-1)],'#f2dc9c'),K.line([(-5.4,8),(-6.4,-1),(-5,-6),(5,-6),(6.4,-1),(5.4,8)],.4,taper=False),[K.fill([(s*4.0+math.cos(a)*1.1,7.6+math.sin(a)*1.1) for a in np.linspace(0,6,9)],'#c9452f') for s in(-1,1)]),obj=B,mats=[ROMP],shade=(.62,.6,.72))); out={}
    for s,S in((-1,'R'),(1,'L')):
        sh=c(s*8.0,12,0); wr=V(q[S+'h']) if q.get('world') else c(*(V(q[S+'h'])-V(TD['root']))); el=ik(sh,wr,7.6,7.4,Rc@V(s,-.7,-.2)); m.cone(sh,el,4.4,4.0,ROMP,B,'a'+S,None,0); m.cone(el,el+(wr-el)*.8,4.0,3.9,ROMP,ob('arm'+S),0,None,0,cap=.8,mat2=DARK); i0=len(m.P); hand(m,wr,Rc@V(q[S+'f']),Rc@V(q[S+'p']),1 if S=='R' else -1,q[S+'k'],ob('hand'+S),SKIN,SKIN,.72); out[S]=(sh,el,wr); an=V(q[S+'a'])+V(root[0],0,root[2]) if not q.get('world') else V(q[S+'a']); hp_=c(s*5.2,-7,0); m.cone(hp_,an+V(0,1.5,0),5.8,5.0,ROMP,B,'l'+S,g,2); F=rot(*q[S+'ft']); F=Rc@F if 0 else F; m.cone(an+F@V(0,-.8,-1),an+F@V(0,-1.0,6.4),3.8,3.6,SCB,ob('shoe'+S),0,None,0,1.0,.8,(0,1,0))
    ic=out['R'][2]+Rc@V(1.6,5.2,3.4)
    if q['ice'] is not None: i0=len(m.P); cone_ice(m,ic-Rc@V(0,7,0),Rc@V(.08,1,.05),q['ice'],ob('ic')); rescale(m,i0,.82,ic)
    return m,dict(head=hc,Rh=Rh,ice=ic+Rc@V(0,5,0),c=c)
