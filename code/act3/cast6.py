"""episode five: the house across the street. Savoury over here, sweet over there"""
from cast5 import *
OHAI,ODRE,OSKN,OLIP,PEAR,OGLA,CLOB,CLOT,CLOP,YBOO,BOBH,BOW,NSKN,PUF,PUFD,LOLA,LOLB,LOLC,STKW,MEA,MEAD,SAUC,HERB,CRM,SPNG,BERR,POPC,POPY,PIPB,SHUA,SHUB,NECK,CARAM=range(151,184)
PAL.update({OHAI:('#d9cfe8','#8f7fae','#ffffff'),ODRE:('#5ab0a8','#2f6a7c','#9adcc8'),OSKN:('#f2cdb0','#b98478',None),OLIP:('#c8304a','#7a1c3a',None),PEAR:('#fdf4ea','#c8b0c0',None),OGLA:('#c8304a','#7a1c3a',None),CLOB:('#fdf4ea','#b8a4c0',None),CLOT:('#e8687a','#a03a62',None),CLOP:('#5a4a7c','#382c58',None),YBOO:('#f2c23c','#b07a34',None),BOBH:('#6a3a2c','#3e2030','#a86a48'),BOW:('#e8485a','#8e2448','#ff9aa0'),NSKN:('#f0bd98','#b07868',None),PUF:('#f7a8c0','#c06a98','#ffd8e2'),PUFD:('#c06a98','#7e4478',None),LOLA:('#8fd8e0','#4a94b4','#d8f8fa'),LOLB:('#f77a90','#b0446e','#ffc0c8'),LOLC:('#fbe9b8','#c8a08a','#ffffff'),STKW:('#e0b888','#9a6a58',None),MEA:('#9a5638','#5a2c30','#d08a58'),MEAD:('#5a2c30','#38202c',None),SAUC:('#d8402c','#8a1e30','#ff8a60'),HERB:('#5fa648','#2c6040','#a0d870'),CRM:('#fdf4ea','#c8a8bc','#ffffff'),SPNG:('#f0c078','#b07a54',None),BERR:('#d92f4c','#7c1638','#ff9a9a'),POPC:('#fff6dc','#d8b48c','#ffffff'),POPY:('#f6c83c','#c08430',None),PIPB:('#f0b0c0','#b06a90',None),SHUA:('#2f6a5c','#1f3f48',None),SHUB:('#fdf4ea','#c8a8c0',None),NECK:('#fdf4ea','#c8b0c0',None),CARAM:('#c8782c','#7e4224','#ffd890')})
def bow(m,o,R,k=1.,tag='bw',flap=0.):
    """it stays on in every shape, so you always know it's her"""
    o=V(o); f=lambda x,y,z:o+R@(V(x,y,z)*k); m.ell(f(0,0,0),R,(2.6*k,2.8*k,2.4*k),BOW,tag,'k',None,0)
    for s in(-1,1): Rs=R@rot(0,0,s*(18+flap*22)); m.cone(f(s*1.4,0,0),f(0,0,0)+Rs@V(s*10.5,1.5,0)*k,1.8*k,5.6*k,BOW,tag,('l',s),None,0,1,.42,R[:,2],cap=1.2*k); m.chain([f(s*1.2,-1,-.6),f(s*4.4,-6.6,-.8),f(s*5.4,-12-2*flap,-1.2)],[1.6*k,2.0*k,1.1*k],BOW,tag,('t',s),None,0)
# ------------------------------------------------ the other grandmother: tall, narrow, never a hair out of place
OD=dict(root=(0,66,0),che=(0,2,0),hea=(0,0,0),Rh=(-20,72,14),Lh=(20,72,14),Rel=(-1,-.4,-.5),Lel=(1,-.4,-.5),Rf=(.1,-.8,.6),Rp=(.8,0,.2),Lf=(-.1,-.8,.6),Lp=(-.8,0,.2),Rk='relax',Lk='relax',face={},slide=0)
def oface(K,f):
    sm=f.get('smile',0.); br=f.get('brow',0); ov=f.get('over',0); lx,ly=f.get('look',(0,0)); ms=f.get('mouth')
    if ov or not f.get('lens',1):
        for s in(-1,1): X=lambda P:[(p[0]*s,*p[1:]) for p in P]; w=X([(1.6,.4,1),(3.2,2.6),(5.6,3.0),(8.0,1.8,1),(5.2,-.6),(3.0,-.6)]); K.fill(w,'#f6f1ea'); K.clip(w); K.fill([(4.6*s+lx+math.cos(a)*1.4,1.0+ly+math.sin(a)*1.6) for a in np.linspace(0,6,11)],'#2c4a5c'); K.fill([(4.6*s+lx+math.cos(a)*.7,1.0+ly+math.sin(a)*.8) for a in np.linspace(0,6,9)],'#140a18'); K.end(); K.line(X([(1.5,.4),(3.2,2.8),(5.6,3.3),(8.6,2.2)]),1.0)
    for s in(-1,1): K.line([(s*2.2,5.2+br*(1 if s<0 else .4)),(s*4.8,7.6+br*(1 if s<0 else .4)),(s*8.8,6.6+br*.5)],.7)
    if ms=='o': K.fill([(math.cos(a)*2.0,-9.4+math.sin(a)*2.4) for a in np.linspace(0,6,13)],'#c8304a'); K.fill([(math.cos(a)*1.2,-9.4+math.sin(a)*1.5) for a in np.linspace(0,6,11)],'#4c1020')
    else: K.fill([(-3.2,-9.0+sm*1.4,1),(-1.2,-8.0),(0,-8.5),(1.2,-8.0),(3.2,-9.0+sm*1.4,1),(1.4,-10.6),(-1.4,-10.6)],'#c8304a'); K.line([(-3.4,-9.0+sm*1.5),(0,-9.3),(3.4,-9.0+sm*1.5)],.42)
    K.fill([(4.4+math.cos(a)*.5,-6.4+math.sin(a)*.5) for a in np.linspace(0,6,8)],'#5a3440'); K.line([(-6.4,-3.8),(-5.6,-7.0)],.34); K.line([(6.6,-3.8),(6.2,-5.4)],.34)
def rosa(p={},m=None,tag='q'):
    q=dict(OD); q.update(p); m=m or Mod(); ob=lambda n:tag+n; root=V(q['root']); Rc=rot(*q['che']); Rh=rot(*q['hea']); c=lambda x,y,z:root+Rc@V(x,y,z); nb=c(0,40,0); hc=nb+Rc@V(0,7,2)+Rh@V(0,10.5,1.5); h=lambda x,y,z:hc+Rh@V(x,y,z)
    g=m.grp(); hp=[m.ell(h(0,0,0),Rh,(10.4,12.8,11.2),OSKN,ob('head'),'h',g,0),m.cone(h(0,-4,3),h(0,-12.6,5.4),8.2,3.4,OSKN,ob('head'),'h',g,4)]; m.cone(h(0,-1.6,10.8),h(0,-5.0,14.0),1.2,1.7,OSKN,ob('head'),'nose',None,0)
    m.cone(nb+Rc@V(0,-4,-1),h(0,-8,-2),4.0,3.8,OSKN,ob('neck'),0,None,0); [m.ell(nb+Rc@rot(a)@V(0,.6,5.4),np.eye(3),(1.7,1.7,1.7),PEAR,ob('pearl'),i,None,0) for i,a in enumerate(range(-75,76,25))]
    for s in(-1,1): m.ell(h(s*10.6,-2,-1),Rh@rot(s*24),(1.5,3.6,2.6),OSKN,ob('head'),'e%d'%s,None,0); m.ell(h(s*11.8,-7.4,-.4),Rh,(1.9,1.9,1.9),PEAR,ob('ear'),s,None,0)
    m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f=q['face']:oface(K,f),obj=ob('head'),mats=[OSKN],shade=(.80,.64,.68)))
    g=m.grp(); m.ell(h(0,3.6,-2.2),Rh,(11.8,12.4,11.8),OHAI,ob('hair'),'cap',g,0); m.box(h(0,-7.6,9.0),Rh,(14,13,10.5),6,-1,ob('hair'),'cap',g,2,op=1); 
    for i,(y,r_) in enumerate(((13.6,9.6),(19.6,7.8),(25.2,5.8),(30.2,3.6))): m.ell(h((-1)**i*.8,y,-3.4),Rh@rot(0,0,(-1)**i*9),(r_,4.4-i*.4,r_),OHAI,ob('hair'),'s%d'%i,None,0)       # piped on, like cream
    m.cone(h(.6,32.6,-3.4),h(2.6,37.4,-3.6),1.8,.4,OHAI,ob('hair'),'tip',None,0); d=-3.0*q['slide']
    for s in(-1,1):
        o=h(s*5.0,.6+d,10.4); F_=Rh@rot(s*12,4,s*10)
        if q['face'].get('lens',1): m.ell(o,F_,(4.3,3.3,.5),LENS,ob('gla'),('l',s),None,0)
        m.chain([o+F_@V(math.cos(a)*4.7,math.sin(a)*3.7,.2) for a in np.linspace(0,6.283,15)],[.8]*15,OGLA,ob('gla'),('r',s),None,0); m.cone(o+F_@V(s*3.6,2.6,.2),o+F_@V(s*7.6,5.2,-.6),1.2,.4,OGLA,ob('gla'),('w',s),None,0)
    m.cone(h(-1.0,.8+d,11.6),h(1.0,.8+d,11.6),.6,.6,OGLA,ob('gla'),'b',None,0)
    B=ob('body'); g=m.grp(); t=[m.ell(c(0,24,0),Rc,(12.4,16,9.6),ODRE,B,'t',g,0),m.cone(c(0,12,0),V(root[0],root[1]-52,root[2]),9.4,20,ODRE,B,'t',g,6,1,.80,Rc[:,2],cap=1.4,mat2=DARK)]
    def ap(K): K.fill([(-6.4,12,1),(6.4,12,1),(7.4,-2),(9.6,-12,1),(14.5,-60,1),(-14.5,-60,1),(-9.6,-12,1),(-7.4,-2)],'#fdf4ea'); [K.line([(s*6.4,12),(s*7.4,-2),(s*9.6,-12),(s*14.5,-60)],.6,taper=False) for s in(-1,1)]; K.line([(-6.4,12),(6.4,12)],.6); K.fill([(-10.6,-11,1),(10.6,-11,1),(10.8,-14.4,1),(-10.8,-14.4,1)],'#e8687a'); K.line([(-10.6,-11),(10.6,-11)],.5,taper=False); K.line([(-10.8,-14.4),(10.8,-14.4)],.5,taper=False); [K.fill([(x+math.cos(a)*1.5,y+math.sin(a)*1.5) for a in np.linspace(0,6,8)],'#e8687a') for x,y in((-6,-24),(4,-30),(-3,-42),(8,-48),(-9,-54))]
    m.decals.append(dict(o=c(0,16,0),R=Rc,prims=t,draw=ap,obj=B,mats=[ODRE],shade=(.72,.62,.78),far=60.)); out={}
    for s,S in((-1,'R'),(1,'L')):
        sh=c(s*11.4,32,0); wr=V(q[S+'h']); el=ik(sh,wr,22,21,Rc@V(q[S+'el'])); g3=m.grp(); m.cone(sh,el,5.6,4.0,ODRE,B,'u'+S,g,3); m.cone(el,el+(wr-el)*.62,3.9,4.6,ODRE,ob('slv'+S),0,g3,0,cap=1,mat2=DARK); m.ell(el,np.eye(3),(4.0,4.0,4.0),ODRE,ob('slv'+S),0,g3,.6); m.cone(el,wr-nz(wr-el)*2,2.9,2.3,OSKN,ob('arm'+S),0,None,0); hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],ob('hand'+S),OSKN,OSKN,1.08); out[S]=(sh,el,wr)
        m.cone(V(root[0]+s*6,root[1]-61,root[2]+2),V(root[0]+s*7,root[1]-62.5,root[2]+13),4.4,3.2,OLIP,ob('shoe'+S),0,None,0,1.0,.9,(0,1,0))
    return m,dict(head=hc,Rh=Rh,arm=out,c=c)
# ------------------------------------------------ her granddaughter
def bobhair(m,h,Rh,lag,ob):
    g=m.grp(); m.ell(h(0,2.6,-1.8),Rh,(13.4,12.6,13.4),BOBH,ob('hair'),'cap',g,0); m.box(h(0,-9.4,9.5),Rh,(12.4,12.0,11.5),4,-1,ob('hair'),'cap',g,1.4,op=1)
    m.box(h(0,3.4,11.6),Rh@rot(0,-10,0),(9.8,3.0,2.2),1.6,BOBH,ob('hair'),'fr',None,0,tx=-.10)                                              # a fringe cut with a ruler
    for s in(-1,1): q=Rh@(-lag*.4); m.cone(h(s*11.4,3,0),h(s*13.6,-11.5,1.4)+V(lag)*.4,6.2,7.0,BOBH,ob('hair'),('s',s),None,0,.62,1.25,Rh[:,2],cap=1.6)
    m.cone(h(0,2,-7),h(0,-12,-7)+V(lag)*.5,11.6,12.6,BOBH,ob('hair'),'bk',None,0,1.05,.72,Rh[:,2],cap=1.6); bow(m,h(7.6,13.6,2.0),Rh@rot(16,-14,-18),.92,ob('bow'))
def nface(K,f): face(K,{**dict(iris=('#4a8ab8','#2c5a88','#1a3450')),**f}); [K.line([(s*8.9,-2.4),(s*10.8,-1.2)],.6) for s in(-1,1)] if f.get('eyes') not in('zu','froh') and f.get('open',1.)>.18 else None
def nfront(K):
    K.fill([(-9.5,15,1),(9.5,15,1),(6,8),(0,4.8,1),(-6,8)],'#e8687a'); K.line([(-9.5,15),(-6,8),(0,4.8),(6,8),(9.5,15)],.5); [K.fill([(math.cos(a)*1.2,y+math.sin(a)*1.2) for a in np.linspace(0,6,9)],'#e8687a') for y in(0,-6,-12)]; [K.line([(math.cos(a)*1.2,y+math.sin(a)*1.2) for a in np.linspace(0,6.3,11)],.3) for y in(0,-6,-12)]
def smock(m,d): cc,Rc,ob=d['c'],d['Rc'],d['ob']; m.cone(cc(0,-2,0),cc(0,-33,1.5),10.6,17.5,CLOB,ob('jack'),'sm',None,0,1,.74,Rc[:,2],cap=1.4,mat2=DARK); [m.cone(cc(0,-28.6,1.4),cc(0,-31.2,1.4),16.9,17.5,CLOT,ob('jack'),'sm2',None,0,1,.75,Rc[:,2],cap=.6)]
NIN=dict(facefn=nface,extra=smock,hair=bobhair,front=nfront,noscarf=1,mats={SKIN:NSKN,JACK:CLOB,TRIM:CLOT,GLOVE:NSKN,PANT:CLOP,SHOE:YBOO,SOLE:CAP2,EARIN:CLOT})
def nina(m,p,tag='n',k=.98): return folk(m,NIN,p,tag,k)
# ------------------------------------------------ what the two lunches do
def limbs(m,q,f,o,k,tag,skin,shoe,sock,al=19.,ll=21.,ax=20.,ay=4.,lx=9.,ly=-20.,ar=4.4,lr=5.4,sc=1.3):
    R=rot(*q['R'])
    for s,S in((-1,'R'),(1,'L')):
        hp=f(s*lx,ly,0); an=V(q[S+'a']); kn=ik(hp,an,ll*k,ll*k*.96,R@V(q[S+'kn'])); g=m.grp(); m.cone(hp,kn,lr*k,lr*.86*k,sock,tag+'p'+S,'t',g,2); m.cone(kn,an+V(0,4,0),lr*.86*k,lr*.8*k,sock,tag+'p'+S,'t',g,2); F=rot(*q[S+'ft']); fz=lambda x,y,z:an+F@(V(x,y,z)*1.2*sc/1.3); m.box(fz(0,-6.0,4),F,(7.4,2.2,16),2,CAP2,tag+'s'+S,'s',None,0); m.cone(fz(0,-2.4,-2.6),fz(0,-3,12),7,6.4,shoe,tag+'s'+S,'u',(g3:=m.grp()),0,1.06,1,F[:,1]); m.cone(fz(0,-1,-3),fz(0,6,-2.6),6.4,6.6,shoe,tag+'s'+S,'u',g3,1.5,cap=1.2,mat2=DARK)
        sh=f(s*ax,ay,2); wr=V(q[S+'h']); el=ik(sh,wr,al*k,al*k*.95,R@V(s*.8,-.4,-.4)); m.cone(sh,el,ar*k,ar*.86*k,skin,tag+'a'+S,'u',(ga:=m.grp()),2); m.cone(el,wr,ar*.86*k,ar*.74*k,skin,tag+'a'+S,'u',ga,2); hand(m,wr,nz(wr-el) if q[S+'f'] is None else q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],tag+'h'+S,g_mat=skin,skin=skin,sc=sc)
LD9=dict(root=(0,70,0),R=(0,0,0),k=1.,sq=1.,Rh=(-50,60,16),Lh=(50,60,16),Rk='open',Lk='open',Rf=None,Lf=None,Rp=(0,0,-1),Lp=(0,0,-1),Ra=(-13,9,0),La=(13,9,0),Rft=(-14,0,0),Lft=(14,0,0),Rkn=(-.4,.2,1),Lkn=(.4,.2,1),face={},limb=1,stuck=0,spin=0)
def meatboy(p={},m=None,tag='mb'):
    """brown, round, forty kilos"""
    q=dict(LD9); q.update(p); m=m or Mod(); o=V(q['root']); R=rot(*q['R']); k=q['k']; sq=q['sq']; w=1/math.sqrt(max(sq,.3)); f=lambda x,y,z:o+R@V(x*k*w,y*k*sq,z*k*w); Rb=R@rot(0,q['spin'],0); fb=lambda x,y,z:o+Rb@V(x*k*w,y*k*sq,z*k*w); g=m.grp(); b=[m.ell(o,R,(33*k*w,31*k*sq,32*k*w),MEA,tag,'b',g,0)]; r=random.Random(4)
    for i in range(17): v=nz(V(r.uniform(-1,1),r.uniform(-.9,.8),r.uniform(-1,1))); b.append(m.ell(fb(*(v*V(29,27,28))),Rb,(8.5*k,7.5*k,8.5*k),MEA,tag,'b',g,5*k))
    g2=m.grp(); m.ell(fb(0,14,0),Rb,(28*k*w,18.4*k*sq,27*k*w),SAUC,tag+'q','q',g2,0); [m.chain([fb(math.sin(a)*24,20,math.cos(a)*23),fb(math.sin(a)*32.4,8,math.cos(a)*31.4),fb(math.sin(a)*33.4,8-l,math.cos(a)*32.6)],[5*k,5.4*k,4.2*k],SAUC,tag+'q','q',g2,4*k) for a,l in((.95,9),(1.9,15),(2.9,8),(4.0,14),(5.35,10))]
    for i in range(3): a=i*2.1+.4; m.ell(fb(math.sin(a)*7,33.6,math.cos(a)*7),Rb@rot(math.degrees(a),-30,0),(3.4*k,1.4*k,7.4*k),HERB,tag+'l',i,None,0)
    if not q['spin']: m.decals.append(dict(o=f(0,-1,0),R=R,prims=[],draw=lambda K,fc=q['face']:face(K,fc),obj=tag,mats=[MEA],shade=(.62,.5,.56),far=44*k,sc=1.5*k))
    if q['limb']: limbs(m,q,f,o,k,tag,MEA,SHOE,PANT,ax=29,ay=-2,lx=10,ly=-24,ar=5.4)
    m.chain([f(math.sin(a)*25,-25.5+1.5*math.sin(a*2),math.cos(a)*24) for a in np.linspace(0,6.283,21)],[5.2*k]*21,SCARF,tag+'k','r',None,0); e=f(18,-28,17); lg=V(q.get('lag',(0,0,0))); m.chain([e,e+R@V(4,-8,6)*k+lg*.4,e+R@V(6,-19,5)*k+lg],[5*k,5.4*k,5.8*k],SCARF,tag+'k','t',None,0); return m,dict(f=f,R=R)
def puffgirl(p={},m=None,tag='pf'):
    """candy floss: enormous, weighs nothing"""
    q=dict(LD9); q.update(p); m=m or Mod(); o=V(q['root']); R=rot(*q['R']); k=q['k']; sq=q['sq']; w=1/math.sqrt(max(sq,.3)); f=lambda x,y,z:o+R@V(x*k*w,y*k*sq,z*k*w); g=m.grp(); r=random.Random(7); wb=q.get('f',0)
    m.ell(f(0,6,0),R,(33*k*w,30*k*sq,28*k*w),PUF,tag,'b',g,0)
    for i,(x,y,z,s) in enumerate(((-30,2,2,17),(30,0,2,18),(-22,26,0,18),(20,28,-2,19),(0,38,-4,19),(-20,-16,2,16),(20,-18,2,16),(-36,18,-8,13),(37,17,-8,13),(0,-20,8,15),(8,14,-26,20),(-12,10,-26,20))): t=1+.045*math.sin(wb*.7+i*1.9); m.ell(f(x*t,y*t,z),R,(s*k*t,s*.94*k*t,s*k*t),PUF,tag,'b',g,3*k)
    m.decals.append(dict(o=f(0,6,0),R=R,prims=[],draw=lambda K,fc=q['face']:nface(K,fc),obj=tag,mats=[PUF,PUFD],shade=(.8,.6,.74),far=46*k,sc=1.42*k))
    if q['limb']: limbs(m,q,f,o,k,tag,PUF,YBOO,STKW,ax=34,ay=0,lx=6,ly=-28,ar=4.6,lr=2.6,al=20,ll=22)
    bow(m,f(16,47,8),R@rot(10,0,-16),1.35*k,tag+'bw',q.get('flap',0)); return m,dict(f=f,R=R)
def lollygirl(p={},m=None,tag='ly'):
    """an ice lolly on one leg"""
    q=dict(LD9,root=(0,66,0)); q.update(p); m=m or Mod(); o=V(q['root']); R=rot(*q['R']); k=q['k']; sq=q['sq']; w=1/math.sqrt(max(sq,.3)); f=lambda x,y,z:o+R@V(x*k*w,y*k*sq,z*k*w)
    for i,(y,h_,mt,c) in enumerate(((-13,14,LOLA,0),(12,13,LOLC,0),(38,18,LOLB,1))):
        if c: g=m.grp(); m.box(f(0,34,0),R,(23*k*w,10*k*sq,11*k*w),5*k,mt,tag,i,g,0); m.ell(f(0,42,0),R,(23*k*w,20*k*sq,11*k*w),mt,tag,i,g,3*k)
        else: m.box(f(0,y,0),R,(23*k*w,h_*k*sq,11*k*w),4.6*k if i==0 else 1.4*k,mt,tag,i,None,0)
    m.decals.append(dict(o=f(0,31,0),R=R,prims=[],draw=lambda K,fc=q['face']:nface(K,fc),obj=tag,mats=[LOLB,LOLC],shade=(.8,.62,.74),far=30*k,sc=1.36*k))
    [m.box(f(s*10,-6,10.6),R,(2.6*k,17*k*sq,1.8*k),1.6*k,LOLA,tag+'r',s,None,0) for s in(-1,1)]
    an=V(q.get('foot',o+R@V(0,-58,0)*k*sq)); m.cone(f(0,-22,0),an,4.4*k,4.4*k,STKW,tag+'st',0,None,0,1.15,.5,R[:,2],cap=2.2*k)
    for s,S in((-1,'R'),(1,'L')): sh=f(s*22,8,0); wr=V(q[S+'h']); el=ik(sh,wr,19*k,18*k,R@V(s*.8,-.4,-.4)); g=m.grp(); m.cone(sh,el,4.4*k,3.8*k,LOLC,tag+'a'+S,'u',g,2); m.cone(el,wr,3.8*k,3.3*k,LOLC,tag+'a'+S,'u',g,2); hand(m,wr,nz(wr-el) if q[S+'f'] is None else q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],tag+'h'+S,g_mat=LOLC,skin=LOLC,sc=1.3)
    bow(m,f(14,60,2),R@rot(6,0,-20),1.25*k,tag+'bw',q.get('flap',0)); return m,dict(f=f,R=R)
def cakebox(m,o,R=None,k=1.,lid=0.,tag='cb'):
    R=np.eye(3) if R is None else R; o=V(o); f=lambda x,y,z:o+R@(V(x,y,z)*k); m.cone(f(0,0,0),f(0,16,0),15*k,15*k,PIPB,tag,'b',None,0,cap=1.4*k); Rl=R@rot(0,-lid,0); g=lambda x,y,z:f(0,16,-15)+Rl@(V(x,y,z+15)*k); m.cone(g(0,-1,0),g(0,5,0),16.4*k,16.4*k,CRM,tag,'l',None,0,cap=1.4*k)
    if lid<5: [m.box(f(0,10.4,0)+R@rot(a)@V(0,0,16.2)*k,R@rot(a),(2*k,10.4*k,.7*k),.4*k,BOW,tag+'r',a,None,0) for a in(0,90,180,270)]; bow(m,f(0,22.6,4),R,.86*k,tag+'w')
def shutters(m,sd,op=1.,tag='sh'):
    """over the big window. op 0 shut, 1 thrown wide"""
    from sets5 import HX,WZ,WY0,WY1,WW
    c=SHUA if sd<0 else SHUB; hh=(WY1-WY0)/2+6
    for s in(-1,1):
        a=math.radians(172*op); hinge=V(sd*(HX-3),(WY0+WY1)/2,WZ+s*(WW/2+4)); d=V(-sd*math.sin(a),0,-s*math.cos(a)); n_=V(-sd*math.cos(a),0,s*math.sin(a)) ; w_=WW/4+3; R=np.stack([d,V(0,1,0),np.cross(d,V(0,1,0))],1); m.box(hinge+d*w_,R,(w_,hh,2.2),1.0,c,tag+'%d%d'%(sd,s),'b',None,0)
        for y in(-.52,.0,.52): m.box(hinge+d*w_+V(0,y*hh,0),R,(w_*.72,hh*.20,3.0),.8,DARK if 0 else c,tag+'%d%d'%(sd,s),('p',y),None,0)
