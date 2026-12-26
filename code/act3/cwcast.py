"""Night Wash. a heron who does everything properly, a capybara who does everything, and whatever drives in"""
from cast8 import *
FUR,FURD,FURN,DUNG,DUNGD,TOWL,TOWW,GLV,FEA,FEAD,FEAW,BEA,BEAD,VEST,VESTD,BOOT,EYEW,PUPL,LIDF,LIDC,SPNG_,SPNH,ICE1,ICE2,DIRT,DIRTD,MINT,PINK9,PINKD,TILE9,BRSR,BRSB,BRST,CHR9,CARY,CARYD,GLAS,HAIRL,SKNL,STAR9=range(200,240)
CWP={FUR:('#b27a4c','#8a5a40',None),FURD:('#8f5e3e','#6e4638',None),FURN:('#4a3038','#3a2430',None),DUNG:('#3f8f96','#2f6c7c',None),DUNGD:('#2f6c7c','#245264',None),TOWL:('#ef7a4a','#c0563e',None),TOWW:('#f6ead2','#cdbcb0',None),GLV:('#f7cf4a','#cf9a3c',None),FEA:('#8fa3c4','#6c7ca6',None),FEAD:('#3a4266','#2a3050',None),FEAW:('#e6ebf2','#b8c0d6',None),BEA:('#f2a03c','#c8762e',None),BEAD:('#d8812e','#a85e28',None),VEST:('#d4495c','#a0344e',None),VESTD:('#f6ead2','#cdbcb0',None),BOOT:('#f7cf4a','#cf9a3c',None),EYEW:('#fbf7ec','#d8d4dc',None),PUPL:('#241a2c','#241a2c',None),LIDF:('#7d8fb4','#6c7ca6',None),LIDC:('#9c6842','#8a5a40',None),SPNG_:('#f2c24a','#c8923c',None),SPNH:('#5aa86a','#3e7c58',None),ICE1:('#a8e4f0','#74b8dc',None),ICE2:('#e8fbff','#b4e0f0',None),DIRT:('#7a6a78','#5a4c62',None),DIRTD:('#5e5064','#463a50',None),MINT:('#8fd0b8','#5fa098',None),PINK9:('#f0a0b0','#c07490',None),PINKD:('#c8647e','#96486a',None),TILE9:('#dfeee6','#aac8c4',None),BRSR:('#e2504e','#a83648',None),BRSB:('#4a8fd0','#34669c',None),BRST:('#f7cf4a','#cf9a3c',None),CHR9:('#c4ccd8','#8a94ac',None),CARY:('#f2b84a','#c48438',None),CARYD:('#c48438','#94602e',None),GLAS:('#b8dce8','#88b0c8',None),HAIRL:('#e4dcec','#b0a4c4',None),SKNL:('#c99ab0','#9c708e',None),STAR9:('#fff2a8','#ffd860',None)}
CD0=dict(root=(0,52,0),R=(0,0,0),hea=(0,0,0),k=1.,sq=1.,Rh=(-40,36,14),Lh=(40,36,14),Rel=(-1,-.4,-.3),Lel=(1,-.4,-.3),Rk='relax',Lk='relax',Rf=None,Lf=None,Rp=(0,0,-1),Lp=(0,0,-1),Ra=(-15,7,0),La=(15,7,0),Rft=(-8,0,0),Lft=(8,0,0),face={},straw=1,towel=1,tag='ca',glove=3,jaw=0.)
def capy(p={},m=None):
    """nothing surprises him. he was already here when the desert came"""
    q=dict(CD0); q.update(p); m=m or Mod(); t=q['tag']; k=q['k']; sq=q['sq']; w=1/math.sqrt(max(.35,sq)); R=rot(*q['R']); o=V(q['root']); f=lambda x,y,z:o+R@V(x*k*w,y*k*sq,z*k*w); fc=q['face']
    g=m.grp(); pr=[m.ell(f(0,2,0),R,(29*k*w,33*k*sq,27*k*w),FUR,t+'b','b',g,0),m.ell(f(0,-8,1),R,(31*k*w,27*k*sq,29*k*w),FUR,t+'b','b',g,10*k)]
    m.box(f(0,-24,1),R,(27*k*w,16*k*sq,25*k*w),15*k,DUNG,t+'d','d',(gd:=m.grp()),0); m.ell(f(0,-12,1),R,(32.4*k*w,18*k*sq,30.4*k*w),DUNG,t+'d','d',gd,6*k); m.box(f(0,8,25.4),R@rot(0,-8,0),(14*k*w,12*k*sq,4.4*k),3*k,DUNG,t+'d','p',gd,4*k); m.box(f(0,6,30.6),R@rot(0,-8,0),(8*k*w,6*k*sq,1.4*k),1.2*k,DUNGD,t+'d','q',None,0)
    for s in(-1,1): m.chain([f(s*11,18,26),f(s*15,29,16),f(s*16,31,-4),f(s*13,20,-24)],[3*k]*4,DUNG,t+'d',('s',s),None,0); m.ell(f(s*11,17,29.6),R,(2.4*k,2.4*k,1.6*k),GLV,t+'d',('k',s),None,0)
    Rh_=R@rot(*q['hea']); hc=f(0,36,4); h=lambda x,y,z:hc+Rh_@V(x*k,y*k,z*k)
    g=m.grp(); hd=[m.ell(h(0,20,-3),Rh_,(20*k,17.5*k,19*k),FUR,t+'head2','h',g,0),m.box(h(0,13,15),Rh_,(15.5*k,14.5*k,20*k),11.5*k,FUR,t+'head2','h',g,7*k),m.ell(h(0,4,-3),Rh_,(20*k,15*k,18*k),FUR,t+'head2','h',g,8*k)]
    m.ell(h(0,24.5,31.5),Rh_,(10.4*k,5.6*k,6.2*k),FURD,t+'head2','n',None,0)
    for s in(-1,1): m.ell(h(s*17,35,-8),Rh_@rot(s*30,0,s*-24),(5.6*k,7*k,3.4*k),FUR,t+'head2',('e',s),None,0); m.ell(h(s*17.4,35,-5.6),Rh_@rot(s*30,0,s*-24),(3.2*k,4.6*k,2.4*k),FURD,t+'head2',('i',s),None,0)
    [m.chain([h(x,36,-2),h(x*1.5,43,-4),h(x*2+4,47,-7)],[1.5*k,1.4*k,.5*k],FURN,t+'tuft',x,None,1) for x in(-4,0,4)]
    op=fc.get('open',.5); lx,ly=fc.get('look',(0,0))
    for s in(-1,1):                                         # small eyes, wide apart, half shut
        e=h(s*15.2,27,13.4); d=nz(Rh_@V(s*.55,.10,1)); F=frame(nz(Rh_@V(0,1,-.1)),d); m.ell(e,Rh_,(5.2*k,5.4*k,4.6*k),EYEW if op>.08 else LIDC,t+'eye%d'%s,'w',None,0)
        if op>.08: pd=nz(d+Rh_@V(lx*.55,ly*.5,0)); m.ell(e+pd*3.6*k,Rh_,(2.3*k,2.6*k,1.8*k),PUPL,t+'eye%d'%s,'p',None,0); (m.ell(e+Rh_@V(0,1.4+op*7.2,.0)*k,Rh_,(5.9*k,5.4*k,5.3*k),LIDC,t+'lid%d'%s,'l',None,0) if op<.95 else None)
    ms=fc.get('mouth','flat'); b=fc.get('bend',0.); J=q['jaw']
    def mou(K):
        for s in(-1,1): K.fill([(s*4.2+math.cos(a)*1.5,24.6+math.sin(a)*1.0) for a in np.linspace(0,6,9)],'#3a2430')
        if ms=='o': K.fill([(math.cos(a)*4.2,8+math.sin(a)*(3+J*4)) for a in np.linspace(0,6.283,15)[:-1]],'#3a2430')
        else: K.line([(0,19),(0,13)],.8); K.line([(-11,9.4+b*4-1),(-5,10.6-b),(0,12.6-b),(5,10.6-b),(11,9.4+b*4-1)],1.0)
    m.decals.append(dict(o=hc,R=Rh_,prims=hd,draw=mou,obj=t+'head2',mats=[FUR,FURD],far=60*k,sc=k))
    if q['straw']: m.cone(h(9,9.5,32),h(24,7+q.get('sw',0),48),.9*k,.9*k,SPNG_,t+'st','s',None,0)
    if q['towel']: m.chain([f(math.sin(a)*22,33+2*math.cos(a),2+math.cos(a)*21) for a in np.linspace(-2.6,2.6,15)],[5.4*k]*15,TOWL,t+'tw','r',None,0); [m.chain([f(s*13,31,22),f(s*13.5,20,28.6),f(s*14,8+s*3,31)],[5*k,5.6*k,5.4*k],TOWL,t+'tw',('e',s),None,0,) for s in(-1,1)]; [m.chain([f(s*13.9,11+s*3,30.8),f(s*14,8.4+s*3,31.2)],[5.9*k,5.9*k],TOWW,t+'tw',('f',s),None,0) for s in(-1,1)]
    out={}
    for s,S in((-1,'R'),(1,'L')):
        sh=f(s*25,17,3); wr=V(q[S+'h']); L=max(18*k,np.linalg.norm(wr-sh)*.52); el=ik(sh,wr,L,L*.96,R@V(q[S+'el'])); ga=m.grp(); m.cone(sh,el,9*k,7.4*k,FUR,t+'a'+S,'u',ga,3); m.cone(el,wr,7.4*k,6*k,FUR,t+'a'+S,'u',ga,3); gm=GLV if q['glove']&(1 if s<0 else 2) else FUR; fd=nz(wr-el) if q[S+'f'] is None else q[S+'f']; hand(m,wr,fd,q[S+'p'],1 if S=='R' else -1,q[S+'k'],t+'h'+S,g_mat=gm,skin=gm,sc=1.42*k); (m.cone(wr+nz(fd)*6*k,wr-nz(fd)*7*k,7.0*k,9*k,GLV,t+'h'+S,'cf',None,0,cap=1.2*k,mat2=PUPL) if gm==GLV else None); out[S]=(sh,el,wr)
        an=V(q[S+'a']); hp=f(s*13,-26,0); gl=m.grp(); m.cone(hp,an+V(0,5,0)*k,11*k,8.6*k,DUNG,t+'l'+S,'l',gl,2); F=rot(q['R'][0]+q[S+'ft'][0],*q[S+'ft'][1:]); m.ell(an+F@V(0,-1.6,5)*k,F,(9*k,5.6*k,13.6*k),FURD,t+'l'+S,'f',None,0)
    return m,dict(f=f,h=h,head=h(0,20,0),Rh=Rh_,mouth=h(0,9,36),arm=out)
HE0=dict(root=(0,86,0),R=(0,0,0),hd=None,hea=(0,0,0),k=1.,Rh=(-30,74,12),Lh=(30,74,12),Rel=(-1,-.5,-.5),Lel=(1,-.5,-.5),Rk='relax',Lk='relax',Rf=None,Lf=None,Rp=(0,0,-1),Lp=(0,0,-1),Ra=(-10,10,0),La=(10,10,0),Rft=(-14,0,0),Lft=(14,0,0),Rkn=(-.2,0,1),Lkn=(.2,0,1),face={},bk=0.,crest=0.,tag='he',bend=1.,twist=0.)
def longneck(m,P,k,t):
    """after a visit from a small black hole"""
    E=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; S=[]
    for i in range(1,len(E)-2):
        n=max(4,int(np.linalg.norm(E[i+1]-E[i])/14)); a,b,c,d=E[i-1:i+3]
        for u in np.linspace(0,1,n+1)[:-1]: S.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    S.append(P[-1]); m.chain(S,[5.6*k]*len(S),FEA,t+'n','n',None,0)
def heron(p={},m=None):
    """he has a system. it has eleven points"""
    q=dict(HE0); q.update(p); m=m or Mod(); t=q['tag']; k=q['k']; R=rot(*q['R']); o=V(q['root']); f=lambda x,y,z:o+R@(V(x,y,z)*k); fc=q['face']
    g=m.grp(); b=[m.ell(f(0,4,0),R@rot(0,14,0),(18*k,24*k,17*k),VEST,t+'b','b',g,0)]; m.cone(f(0,-10,-6),f(0,-20,-26),10*k,3*k,FEAD,t+'t','t',(gt:=m.grp()),0); m.ell(f(0,-15,0),R,(16*k,11*k,15*k),FEA,t+'u','u',gt,5*k); m.cone(f(0,22,3),f(0,27,4),10*k,8*k,FEAW,t+'col','c',None,0,cap=1.4*k)
    for s in(-1,1): m.cone(f(0,22,13),f(s*9,24+q.get('bow',0)*s,14),1.6*k,4.6*k,FEAD,t+'bow',s,None,0,1,.5,R[:,2],cap=1*k)
    m.ell(f(0,22,14),R,(2.6*k,2.6*k,2.4*k),FEAD,t+'bow','k',None,0); [m.ell(f(0,10-i*11,17.6-i*.6),R,(1.6*k,1.6*k,1.2*k),GLV,t+'b',('kn',i),None,0) for i in range(2)]
    base=f(0,24,3); hd=V(q['hd']) if q['hd'] is not None else f(0,84,10); Rh_=R@rot(*q['hea']); u=hd-base; L=np.linalg.norm(u); Bz=R[:,2]*(18*q['bend'])*k; Bx=R[:,0]*q['twist']*k
    c1=base+u*.30+Bz*1.15+Bx; c2=base+u*.68-Bz*1.25-Bx; T=np.linspace(0,1,13); C_=[(1-a)**3*base+3*(1-a)**2*a*c1+3*(1-a)*a*a*c2+a**3*hd for a in T]; (m.chain(C_,[(7.6-2.4*math.sin(a*2.4)*1.0)*k for a in T],FEA,t+'n','n',None,0) if q.get('npts') is None else longneck(m,[base]+[V(z) for z in q['npts']]+[hd],k*q.get('nr',1.),t))
    h=lambda x,y,z:hd+Rh_@(V(x,y,z)*k); g=m.grp(); hp=[m.ell(h(0,2,0),Rh_,(11*k,10.6*k,12.4*k),FEA,t+'hd','h',g,0),m.ell(h(0,-1,8),Rh_,(8*k,7*k,9*k),FEA,t+'hd','h',g,4*k)]
    A=q['bk']; up_=Rh_@rot(0,-A*18,0); lo=Rh_@rot(0,A*26,0); b0=h(0,-1,14); m.cone(b0,b0+up_@V(0,1.2,40)*k,5.6*k,.9*k,BEA,t+'bk','u',None,0,1.05,.62,up_[:,1]); m.cone(b0-Rh_@V(0,2.6,0)*k,b0+lo@V(0,-1.8,36)*k,4.6*k,.8*k,BEAD,t+'bk','l',None,0,1.05,.55,lo[:,1])
    cr=q['crest']; [m.chain([h(s*2,11,-4),h(s*3,15+cr*16,-15+cr*9),h(s*3.4,10+cr*34-i*3,-32+cr*20-i*4)],[2.6*k,2.4*k,.6*k],FEAD,t+'cr',(i,s),None,1) for i,s in enumerate((-1,1,0))]
    op=fc.get('open',1.); es=fc.get('es',1.); lx,ly=fc.get('look',(0,0)); ps=fc.get('pup',1.); br=fc.get('brow',(0,0))
    for s in(-1,1):
        e=h(s*7.4,8.4+1.5*(es-1),5.6); r=6.8*es*k; d=nz(Rh_@V(s*.42,.06,1)); m.ell(e,Rh_,(r,r*1.08,r),EYEW if op>.1 else LIDF,t+'e%d'%s,'w',None,0)
        if op>.1: pd=nz(d+Rh_@V(lx*.8,ly*.7,0)); m.ell(e+pd*(r-1.1*k),Rh_,(2.2*k*ps,2.6*k*ps,1.6*k),PUPL,t+'e%d'%s,'p',None,0); (m.ell(e+Rh_@V(0,.9*k+op*r*1.5,0),Rh_,(r*1.12,r*1.05,r*1.12),LIDF,t+'li%d'%s,'l',None,0) if op<.95 else None)
        z=e+Rh_@V(0,r*1.25+2.2*k+br[0]*2.2*k,2.*k); m.cone(z+Rh_@V(-s*4.4,-br[1]*2.6,2.2)*k,z+Rh_@V(s*5.4,br[1]*2.6,-1.5)*k,1.7*k,1.4*k,FEAD,t+'br%d'%s,'b',None,0)
    out={}
    for s,S in((-1,'R'),(1,'L')):
        sh=f(s*15,15,2); wr=V(q[S+'h']); L=max(25*k,np.linalg.norm(wr-sh)*.52); el=ik(sh,wr,L,L*.96,R@V(q[S+'el'])); ga=m.grp(); m.cone(sh,el,5.4*k,4.6*k,FEA,t+'a'+S,'u',ga,2); m.cone(el,wr,4.6*k,3.6*k,FEA,t+'a'+S,'u',ga,2); hand(m,wr,nz(wr-el) if q[S+'f'] is None else q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],t+'h'+S,g_mat=FEAW,skin=FEAW,sc=1.24*k); out[S]=(sh,el,wr)
        an=V(q[S+'a']); hp=f(s*8,-20,0); kn=ik(hp,an+V(0,10,0),32*k,31*k,R@V(q[S+'kn'])); m.cone(hp,kn,3.4*k,2.6*k,BEA,t+'l'+S,'l',(gl:=m.grp()),1); m.cone(kn,an+V(0,14,0),2.6*k,2.4*k,BEA,t+'l'+S,'l',gl,1); F=rot(q['R'][0]+q[S+'ft'][0],*q[S+'ft'][1:]); fz=lambda x,y,z:an+F@(V(x,y,z)*k); m.cone(fz(0,16,-1),fz(0,-2,-1),8.4*k,6.4*k,BOOT,t+'b'+S,'s',(g3:=m.grp()),0,cap=1.6*k,mat2=PUPL); m.cone(fz(0,-4,-2),fz(0,-5,13),6.4*k,6.4*k,BOOT,t+'b'+S,'s',g3,3*k,1.05,.9,F[:,1])
    return m,dict(f=f,h=h,head=hd,Rh=Rh_,beak=b0+up_@V(0,0,40)*k,arm=out)
def cwplace(p,x=0,z=0,yaw=0,base=None):
    q=dict(base) if base is not None else {}; q.update(p); R=rot(yaw); T=V(x,0,z); a=q['R']; q['R']=(a[0]+yaw,a[1],a[2])
    for k_ in('root','Rh','Lh','Ra','La','hd'):
        if q.get(k_) is not None: q[k_]=tuple(R@V(q[k_])+T)
    for k_ in('Rf','Lf','Rp','Lp'):
        if q.get(k_) is not None: q[k_]=tuple(R@V(q[k_]))
    return q
def CA(p,x=0,z=0,yaw=0): return cwplace(p,x,z,yaw,CD0)
def HE(p,x=0,z=0,yaw=0): return cwplace(p,x,z,yaw,HE0)
