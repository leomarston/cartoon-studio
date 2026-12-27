"""OVERDUE 6: somebody made him out of several people. the upper half and the lower half have never quite agreed"""
from odgum import *
FSK,FSP,FSL,FSG,FCT,FCTD,FTR,FTRD,FHR,FST1,FST2,THR,SHF,FBT,FBTD=240,241,242,243,244,245,246,247,248,249,250,251,252,253,254
ODP6={FSK:('#e2cd8c','#a08c78','#f6e8b4'),FSP:('#d99a80','#985a62','#f0bc9c'),FSL:('#ab9cc6','#6c5f92','#c8bcdc'),FSG:('#9dba92','#5f7d78','#bcd2ac'),FCT:('#86404e','#522644','#a85c60'),FCTD:('#642c40','#3c1c36',None),FTR:('#6f7a4e','#434a4a','#8c9868'),FTRD:('#545e40','#32383a',None),FHR:('#34304a','#1c1a30','#5a5680'),FST1:('#f2e8d4','#b4a2b2',None),FST2:('#e0a03c','#a06a3e',None),THR:('#e8404a','#a82640',None),SHF:('#efe6d2','#ae9fb2',None),FBT:('#7a5034','#4a2c2c',None),FBTD:('#4c3030','#2e1c26',None)}
for d,(a,b) in((PALO,(None,None)),(PALN,((.94,.90,1.0),(.84,.80,1.0))),(PALD,((.88,.94,1.08),(.70,.78,1.04))),(PALG,((1.04,.98,.86),(.92,.80,.86)))): d.update(tint(ODP6,a,b) if a else ODP6)
for d in(PALN,PALD,PALG): d[THR]=ODP6[THR]
def stit(K,P,w=.5,st=2.3,t=1.15,c='#4a2434'):
    """a seam: the line and what crosses it"""
    P=[V(p[0],p[1],0) for p in P]; K.line([tuple(p[:2]) for p in P],w,taper=False,c=c); a=0.
    for p,q in zip(P,P[1:]):
        L=np.linalg.norm(q-p); u=(q-p)/(L+1e-6); n=V(-u[1],u[0],0)
        while a<L: x=p+u*a; K.line([tuple((x-n*t-u*.2)[:2]),tuple((x+n*t+u*.2)[:2])],w*.95,taper=False,c=c); a+=st
        a-=L
INKF=[0]
def sep(c): return c if not INKF[0] else {'#d99a80':'#dcc9a0','#ab9cc6':'#c4ae86','#9dba92':'#cbb793','#e0a03c':'#b8a27c','#c8343c':'#75624f','#3f9a94':'#8f7a62','#7a5034':'#554440','#a86a34':'#8a745c'}.get(c,c)
def fface(K,f):
    """one eye from here, one eye from there. very good teeth"""
    f={**f,'mw':f.get('mw',1.)*1.25}; bi,bo=f.get('brow',(0,0)); f['brow']=(bi-.2,bo+.2)
    K.fill([(1.5,16,1),(2.4,6.4),(6.2,3.4),(13.6,2.2,1),(14.5,16,1)],sep('#d99a80')); K.fill([(-14,-4.2,1),(-9.6,-6.2),(-6.8,-10.2),(-7.4,-20,1),(-15,-20,1)],sep('#ab9cc6')); K.fill([(5.4,-20,1),(6.6,-14.6),(10.2,-11.4),(14.5,-10.4,1),(14.5,-20,1)],sep('#9dba92'))
    g={k_:v for k_,v in f.items() if k_ not in('lt',)}; face(K,{'iris':('#4a8ac8','#2c5a94','#1a3052') if not INKF[0] else ('#b8a27c','#8f7a62','#4a3c3c'),**g})
    if not f.get('eyes') and f.get('open',1.)>.2:             # the other one is brown
        lx,ly=f.get('look',(0,0)); ps=.55 if f.get('pin') else 1.; X=lambda x,y:(5.0+(x-5.0)*.90,-3.6+(y+3.6)*.88); cx,cy=4.95+lx,-3.55+ly; ry=1.7*ps
        K.fill([X(cx+math.cos(a)*1.62*ps*.86,cy+min(math.sin(a)*1.62*ps*1.06,(f.get('open',1.)-.42)*3.4)) for a in np.linspace(0,6.283,17)[:-1]],sep('#a86a34')); K.fill([X(cx+math.cos(a)*.86*ps,cy+min(math.sin(a)*1.06*ps,(f.get('open',1.)-.42)*3.4)) for a in np.linspace(0,6.283,13)[:-1]],'#140a10'); K.fill([(X(cx,cy)[0]-.68+math.cos(a)*.38,X(cx,cy)[1]+.84+math.sin(a)*.44) for a in np.linspace(0,6.283,11)[:-1]],'#ffffff') if f.get('open',1.)>.6 else None
    if not f.get('nb'):
        for s in(-1,1): K.fill([(s*1.9,.1+bi,1),(s*5.4,1.0+bi*.45+bo*.5),(s*9.6,-.2+bo,1),(s*9.2,1.7+bo),(s*5.4,3.3+bi*.45+bo*.5),(s*1.7,2.5+bi,1)],'#241f34')
    stit(K,[(1.5,16),(2.4,6.4),(6.2,3.4),(13.6,2.2)]); stit(K,[(-14,-4.2),(-9.6,-6.2),(-6.8,-10.2),(-7.4,-18)]); stit(K,[(5.4,-20),(6.6,-14.6),(10.2,-11.4),(14.5,-10.4)])
def anchor(K,k=1.):
    c='#3a4a86' if not INKF[0] else '#554440'; K.line([(0,5*k),(0,-5*k)],.8,taper=False,c=c); K.line([(-2.6*k,2.6*k),(2.6*k,2.6*k)],.7,taper=False,c=c); K.line([(-4.4*k,-1.6*k),(-3.4*k,-4.4*k),(0,-5.4*k),(3.4*k,-4.4*k),(4.4*k,-1.6*k)],.8,taper=False,c=c); K.line([(math.cos(a)*1.2*k,6.2*k+math.sin(a)*1.2*k) for a in np.linspace(0,6.283,13)],.6,taper=False,c=c)
def cutface(m,o,R,rx,rz,s=1,tag='cu',g=0,thr=1.):
    """where he comes apart: paper, all the way through. s=1 looks up, s=-1 looks down"""
    o=V(o); m.cone(o-R[:,1]*1.6*s,o+R[:,1]*1.5*s,rx,rx,CRD,tag,'c',None,0,1,rz/rx,R[:,2],cap=.6)
    for q in(.72,.44,.18): m.world([o+R@V(math.sin(a)*rx*q,s*2.3,math.cos(a)*rz*q) for a in np.linspace(0,6.283,25)],.9,2.2)
    for i in range(int(7*thr)):
        a=i/7.*6.283+.3; b=o+R@V(math.sin(a)*rx*.92,s*.5,math.cos(a)*rz*.92); w=math.sin(g*.45+i*2.1); n_=R@V(math.sin(a),0,math.cos(a)); m.chain([b,b+n_*2.4+R[:,1]*s*(2.4)+V(0,-1.5,0),b+n_*(4+w)+V(0,-6-2*(i%3),0)+R[:,0]*w*1.4],[.75,.7,.5],THR,tag+'t',i,None,0)
TQ=dict(root=(0,96,0),che=(0,0,0),hea=(0,0,0),Rh=(-58,82,14),Lh=(52,72,14),Rk='relax',Lk='relax',Rf=(0,-1,.2),Lf=(0,-1,.2),Rp=(1,0,.1),Lp=(-1,0,.1),Rel=(-1,-.2,-.7),Lel=(1,-.2,-.7),face={},g=0,cut=1,thr=1.,k=1.,hw=0.,neck=(0,0,0))
def ftop(p={},m=None,tag='fr'):
    """root: where the cut is. hands are in the world"""
    q={**TQ,**p}; m=m or Mod(); k=q['k']; rt=V(q['root']); Rc=rot(*q['che']); Rh=rot(*q['hea']); G_=q['g']; w=lambda i,a=1.:math.sin(G_*.4-i*.9)*a; c=lambda x,y,z:rt+Rc@V(x,y,z)*k; ob=tag+'c'
    if q['cut']: cutface(m,c(0,-1.5,0),Rc,17.5*k,13.6*k,-1,tag+'k',G_,q['thr'])
    # shirt first: it was somebody's best
    g=m.grp(); m.cone(c(0,-1,0),c(0,26,0),17.2*k,20.6*k,SHF,ob,'s',g,0,1,.78,Rc[:,2],cap=1.2*k); m.cone(c(0,26,0),c(0,46,0),20.4*k,22*k,SHF,ob,'s',g,4*k,1,.76,Rc[:,2],cap=8*k)
    # the coat was somebody else's, and he was smaller
    g=m.grp(); m.cone(c(0,13,-2.4),c(0,30,-2),21.4*k,25*k,FCT,ob,'t',g,0,1,.76,Rc[:,2]); m.cone(c(0,30,-2),c(0,54,-3),25*k,30*k,FCT,ob,'t',g,5*k,1,.70,Rc[:,2],cap=11*k); [m.ell(c(s*(29 if s<0 else 27),(50 if s<0 else 51),-3),Rc,np.array((14.5,13,13) if s<0 else (11,11,11.4))*k,FCT,ob,'t',g,8*k) for s in(-1,1)]
    m.box(c(0,27,17.6),Rc@rot(0,-2,0),np.array((10.6,21,6.6))*k,4*k,SHF,ob,'f',None,0); m.box(c(0,48,16.2),Rc@rot(0,-16,0),np.array((7.6,8,6))*k,3*k,SHF,ob,'f2',None,0)
    m.decals.append(dict(o=c(0,30,19),R=Rc,prims=[len(m.P)-2],draw=lambda K:(K.fill([(-9,-4,1),(1.6,-2.6),(2.6,-15,1),(-9,-17,1)],sep('#e0a03c')),stit(K,[(-9,-4),(1.6,-2.6),(2.6,-15),(-9,-17)],.55,2.6,1.2),[K.fill([(5.6+math.cos(a)*1.5,y+math.sin(a)*1.5) for a in np.linspace(0,6.283,11)[:-1]],sep(c_)) for y,c_ in((10,'#c8343c'),(1,'#3f9a94'),(-9,'#7a5034'))],[K.line([(5.6+math.cos(a)*1.5,y+math.sin(a)*1.5) for a in np.linspace(0,6.283,13)],.36,taper=False) for y in(10,1,-9)]),obj=ob,mats=[SHF],shade=(.74,.64,.72),sc=k))
    for s in(-1,1): m.box(c(s*13.6,38,16.4),Rc@rot(s*22,-9,s*-13),np.array((5.8,16.5,1.8))*k,1.4*k,FCTD,ob,('l',s),None,0); m.box(c(s*9.6,57,9),Rc@rot(s*30,-14,s*24),np.array((8,5.4,3))*k,2*k,FCTD,ob,('lc',s),None,0)
    m.box(c(16.5,20,15.6),Rc@rot(26,0,4),np.array((6,5.6,1.6))*k,1.2*k,FSG,ob,'pt',None,0)
    # head
    nk=V(q['neck']); hs=1.62*k; nb=c(0,56,2); hc=nb+Rc@V(0,10,3)*k+Rh@V(0,18.5,3)*k+nk; h=lambda x,y,z:hc+Rh@V(x,y,z)*hs; m.cone(c(0,48,0),h(0,-8,-2.5),12.6*k,11.4*k,FSL,tag+'n','n',None,0); g=m.grp(); oh=tag+'h'
    hp=[m.ell(h(0,2,0),Rh,np.array((12.2,13.4,12.2))*hs,FSK,oh,'h',g,0),m.box(h(0,-11.6,3.0),Rh,np.array((11.2,9.4,9.8))*hs,5.0*hs,FSK,oh,'h',g,4.0*hs,tx=.04)]; hp.append(m.cone(h(0,-2.8,12.),h(0,-7.8,16.8),1.4*hs,2.5*hs,FSK,oh,'h',g,2.6*hs))
    m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f=q['face']:fface(K,f),obj=oh,mats=[FSK,37,255],shade=(.72,.62,.70),sc=hs))
    for s,mt in((-1,FSP),(1,FSK)): E_=Rh@rot(s*30,0,s*-8); m.ell(h(s*12.4,-3.8,-1.2),E_,np.array((2.3,5.8 if s<0 else 7.2,4.))*hs,mt,oh,'e%d'%s,None,0)
    ho=tag+'hr'; g=m.grp(); m.ell(h(0,4.8,-2.2),Rh,np.array((13.4,13,12.8))*hs,FHR,ho,'c',g,0); m.box(h(0,-8.4,10.6),Rh,np.array((11.6,14.8,12.6))*hs,4.6*hs,-1,ho,'c',g,2.*hs,op=1); hw=q['hw']
    L=[((-2,15,4),(-13,13,11),(-15.5,-1+w(1),7.5),4.2),((2,15,4),(11,15,12),(15.5,1+w(2),8),4.2),((-9,11,-4),(-18,2,-3),(-16.5-3*hw,-19+w(3)+9*hw,-4),4.6),((9,11,-4),(18,2,-3),(16.5+3*hw,-20+w(4)+9*hw,-4),4.6),((-6,9,-9),(-12,-6,-15),(-9-2*hw,-25+w(5)+9*hw,-13),4.8),((6,9,-9),(12,-6,-15),(9+2*hw,-25+w(6)+9*hw,-13),4.8),((0,9,-10),(0,-8,-18),(0,-27+w(7)+9*hw,-15),5.),((1,14.5,7),(4,13.5,15),(1.6+w(2,.6),5.6,15.6),2.6)]
    for i,(a,b_,t_,r0) in enumerate(L): lock(m,m.grp(),[h(*a),h(*b_),h(*t_)],r0*hs,ho,i,V(0,0,0),tip=.5*hs,mat=FHR)
    # one arm from a sailor, one from somebody who played the piano
    for s,S in((-1,'R'),(1,'L')):
        big=s<0; A1,A2=((44,43) if big else (45,47)); A1*=k; A2*=k; sh=c(s*(33 if big else 30),50,-2); wr=V(q[S+'h']); el=ik(sh,wr,A1,A2,Rc@V(q[S+'el'])); u=nz(wr-el); oa=tag+'a'+S; F=frame(u,Rc[:,2]); g=m.grp(); r0,r1,r2=(13.6,11.6,8.6) if big else (9.4,7.2,5.0); SKa=FSP if big else FSL
        m.cone(sh,el,r0*k,r1*k,FCT,oa,'u',g,2*k); e2=el+(wr-el)*(.18 if big else .44); m.cone(el,e2,r1*k,(r1+.8)*k,FCT,oa,'u',g,2*k)
        if big:
            for j in range(6): a=j/6*6.283; d_=F@V(math.sin(a),0,math.cos(a)); m.cone(e2+d_*7.4*k-u*3*k,e2+d_*9*k+u*(6+3*(j%2))*k,4.6*k,.6*k,FCT,oa,('z',j),None,0,1,.4,d_)
            i=m.cone(el+(wr-el)*.1,wr-u*1.5*k,(r1-.6)*k,r2*k,SKa,oa,'f',None,0); pv=-1; m.decals.append(dict(o=el+(wr-el)*.62,R=frame(u,Rc[:,2]*.8+Rc@V(s*.5,0,0)),prims=[i],draw=lambda K:anchor(K,1.05),obj=oa,mats=[SKa],shade=(.72,.62,.70),sc=k)); [m.mark(i,[(v-.03,a),(v+.03,a)],.8) for v in(.90,) for a in range(-150,180,30)]; m.mark(i,[(.90,a) for a in range(-170,180,20)],.8); hand(m,wr,q[S+'f'],q[S+'p'],1,q[S+'k'],tag+'h'+S,g_mat=FSK,skin=FSK,sc=2.42*k)
        else:
            i=m.cone(e2-u*2*k,wr-u*6*k,5.4*k,5.*k,SHF,oa,'sl',None,0); m.cone(wr-u*8*k,wr-u*1.*k,5.*k,8.6*k,SHF,oa,'cf',None,0,1,.8,Rc[:,2],cap=.8*k); m.cone(wr-u*3*k,wr+u*2.*k,4.8*k,4.4*k,SKa,oa,'w',None,0); hand(m,wr+u*1.*k,q[S+'f'],q[S+'p'],-1,q[S+'k'],tag+'h'+S,g_mat=SKa,skin=SKa,sc=1.9*k)
    return m,dict(c=c,h=h,hc=hc,Rh=Rh,Rc=Rc,brow=h(0,8.4,12.4),hs=hs,cut=c(0,-2,0))
LQ=dict(root=(0,96,0),pel=(0,0,0),Ra=(-17,17,0),La=(14,11,2),Rft=(-12,0,0),Lft=(16,0,0),Rkn=(-.25,0,1),Lkn=(.25,0,1),cut=1,thr=1.,g=0,k=1.)
def flegs(p={},m=None,tag='fl'):
    """one leg ploughed. the other one was at the ballet"""
    q={**LQ,**p}; m=m or Mod(); k=q['k']; rt=V(q['root']); Rp=rot(*q['pel']); r=lambda x,y,z:rt+Rp@V(x,y,z)*k; ob=tag+'p'; g=m.grp()
    m.cone(r(0,-13,0),r(0,2,0),17.8*k,17.2*k,FTR,ob,'p',g,0,1,.80,Rp[:,2],cap=1.4*k); m.ell(r(0,-11,-1),Rp,np.array((17,9,13.4))*k,FTR,ob,'p',g,3*k); m.cone(r(0,-2.6,0),r(0,2.2,0),18.2*k,18*k,FBTD,ob,'b',None,0,1,.80,Rp[:,2],cap=.8*k); m.box(r(0,-.2,14.6),Rp,np.array((3.8,3.2,1.2))*k,.8*k,BRSS,ob,'bk',None,0)
    m.box(r(0,-10,11.),Rp@rot(0,4,0),np.array((10.4,6.6,3.6))*k,2*k,FTR,ob,'ff',None,0); [m.ell(r(s*7,-6.8,15.2),Rp,np.array((1.9,1.9,1.1))*k,BRSS,ob,('bt',s),None,0) for s in(-1,1)]
    if q['cut']: cutface(m,r(0,3.4,0),Rp,16.8*k,13.2*k,1,tag+'k',q['g'],q['thr'])
    for s,S in((-1,'R'),(1,'L')):
        big=s<0; hp=r(s*8.6,-11,0); an=V(q[S+'a']); L1,L2=(41*k,40*k) if big else (42*k,42*k); kn=ik(hp,an,L1,L2,Rp@V(q[S+'kn'])); u=nz(an-kn); F=rot(*q[S+'ft']); f=lambda x,y,z:an+F@V(x,y,z)*k; o=tag+'l'+S; g=m.grp()
        if big:
            m.cone(hp,kn,11.8*k,9.8*k,FTR,o,'u',g,0); m.cone(kn,kn+(an-kn)*.52,9.8*k,10.4*k,FTR,o,'u',g,3*k); m.box(kn+frame(u,F[:,2])@V(0,1,8.6)*k,frame(u,F[:,2])@rot(0,0,8),np.array((6,6.4,2.2))*k,1.2*k,FST2,o,'pt',None,0)
            g=m.grp(); m.cone(kn+(an-kn)*.42,kn+(an-kn)*.56,12.4*k,11.6*k,FBTD,o,'cf',None,0,cap=1.6*k); m.cone(kn+(an-kn)*.5,f(0,-4,-1),10.4*k,9.2*k,FBT,o,'b',g,0); m.ell(f(0,-8,4),F,np.array((9.6,8.6,12))*k,FBT,o,'b',g,4*k); m.box(f(0,-10.4,14),F,np.array((9.8,6.,11))*k,5*k,FBT,o,'b',g,4*k); m.box(f(0,-15.4,6),F,np.array((10,1.8,19.6))*k,1.4*k,FBTD,o,'so',None,0); [m.world([f(x,y,z_) for x in np.linspace(-6,6,9)],1.2,2.4) for y,z_ in((-1.2,14.6),(2.4,11.4))]
        else:
            m.cone(hp,kn,10*k,7.2*k,FTR,o,'u',g,0); m.cone(kn-nz(kn-hp)*1.5*k,kn+u*4*k,7.7*k,7.3*k,THR,o,'rb',None,0,cap=1.2*k); [m.ell(kn+u*1.*k+Rp@V(7.6,y_,2+z_)*k,Rp@rot(0,0,a),np.array((3.6,1.9,1.5))*k,THR,o,('bw',a),None,0) for y_,z_,a in((2.2,0,40),(-2.2,0,-40))]
            N_=6; g=m.grp(); 
            for j in range(N_): t0,t1=.05+.95*j/N_,.05+.95*(j+1)/N_; b=lambda t:(6.2-1.9*t+2.2*math.sin(min(1.,t*1.35)*math.pi))*k; m.cone(kn+(an-kn)*t0,kn+(an-kn)*t1,b(t0),b(t1),(FST1,FST2)[j%2],o,('s',j),g,.3)
            g=m.grp(); m.ell(f(0,-5.2,-1),F,np.array((4.9,5.6,6.4))*k,TOP,o,'f',g,0); m.cone(f(0,-7.8,2),f(0,-9.6,17),5.2*k,3.5*k,TOP,o,'f',g,3*k,1,.8,F[:,1]); m.box(f(0,-10.4,-3.6),F,np.array((3.6,3.,3.6))*k,.8*k,THR,o,'hl',None,0); m.box(f(0,-3.6,8.6),F@rot(0,24,0),np.array((3.9,3.4,1.2))*k,.9*k,BRSS,o,'bu',None,0); m.ell(f(0,-3,3),F,np.array((4.4,3.6,5.4))*k,FST1,o,'in',None,0)
    return m,dict(r=r,Rp=Rp,cut=r(0,4,0))
def sewn(m,o,R,n,k=1.,tag='sw',N_=9,rx=18.4,rz=14.8,h=4.6):
    """n of the stitches round his middle, front first"""
    o=V(o); od=[0,1,-1,2,-2,3,-3,4,-4]
    for i in range(int(n)):
        a=od[i%N_]*6.283/N_; P=lambda a_,y:o+R@V(math.sin(a_)*rx,y,math.cos(a_)*rz)*k; m.cone(P(a-.10,-h),P(a+.10,h),1.75*k,1.75*k,THR,tag,('a',i),None,0)
def frank(p={},m=None,tag='fr',sew=9):
    """in one piece"""
    m=m or Mod(); m,L=flegs({**p,'cut':0},m,tag+'l'); q={**TQ,**p}; m,T_=ftop({**p,'root':tuple(L['r'](0,2.5,0)),'cut':0},m,tag); R=rot(*(np.array(p.get('pel',(0,0,0)))*.5+np.array(p.get('che',(0,0,0)))*.5)); sew and sewn(m,L['r'](0,4.6,0),R,sew,q['k'],tag+'s'); return m,{**L,**T_}
def fpl(p,x=0,z=0,yaw=0,y=0):
    q=dict(p); R=rot(yaw); T=V(x,y,z); d={**TQ,**LQ}
    for a in('root','Rh','Lh','Ra','La'): q[a]=tuple(R@V(q.get(a,d[a]))+T)
    for a in('Rf','Rp','Lf','Lp','Rel','Lel','Rkn','Lkn'): q[a]=tuple(R@V(q.get(a,d[a])))
    for a in('pel','che','hea','Rft','Lft'): b=q.get(a,d[a]); q[a]=(b[0]+yaw,*b[1:])
    return q
if __name__=='__main__':
    cam=Cam((0,150,390),(0,104,0),46); im=olib(cam,.8,0,1.3); m=Mod()
    frank(fpl(dict(face=dict(mouth='smirk',look=(.2,0),brow=(1.,1.4)),Rh=(-62,80,16),Lh=(40,150,34),Lk='open',Lf=(.2,1,.2),Lp=(0,0,1),hea=(4,4,4)),-130,0,14),m)
    ftop(fpl(dict(root=(0,40,0),Rh=(-46,8,24),Lh=(44,9,24),Rk='relax',Lk='relax',Rf=(0,-.4,1),Lf=(0,-.4,1),Rp=(0,-1,0),Lp=(0,-1,0),che=(0,8,0),hea=(0,-10,0),face=dict(mouth='flat',brow=(1.8,.6),look=(.5,-.2)),g=5),30,0,10),m,'t2')
    flegs(fpl(dict(La=(44,60,30),Lft=(30,40,0),pel=(0,-6,-6),Lkn=(.4,.6,1),g=4),140,0,-24),m,'l2')
    im=show(im,m,cam,LK(pal=PALN,lw=4.8)); cv2.imwrite('/tmp/a.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
