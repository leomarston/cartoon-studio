"""OVERDUE 5: a doctor, the same doctor, and what holds them together"""
from odhound import *
JSK,YSK,YSKD,TCO,TCOD,WCO,TRS,TRSD,SHW,CRV,TOP,TOPB,GUM,GUMI,NAIL,WHS=95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110
ODP5={JSK:('#e8b99a','#b07a78','#f8d8bc'),YSK:('#86a860','#4a6a58','#aeca80'),YSKD:('#648a50','#38544c',None),TCO:('#2f6272','#1c3450','#4c8a94'),TCOD:('#234a5c','#152840',None),WCO:('#d09a3c','#8a5a3c',None),TRS:('#8a8298','#544c70',None),TRSD:('#665e7a','#3c3658',None),SHW:('#f8f2e8','#bcb0c8',None),CRV:('#c43a4a','#7c2040',None),TOP:('#3a3048','#1e1830','#5c5270'),TOPB:('#c43a4a','#7c2040',None),GUM:('#ff8cba','#d85a98','#ffd8ea'),GUMI:('#d85a98','#a83c80',None),NAIL:('#e8e0b0','#a89a80',None),WHS:('#b8683c','#6e3638',None)}
for d,(a,b) in((PALO,(None,None)),(PALN,((.94,.90,1.0),(.84,.80,1.0))),(PALD,((.88,.94,1.08),(.70,.78,1.04))),(PALG,((1.04,.98,.86),(.92,.80,.86)))): d.update(tint(ODP5,a,b) if a else ODP5)
for d in(PALN,PALD,PALG): d[GUM]=ODP5[GUM]; d[GUMI]=ODP5[GUMI]
def rotm(m,i0,o,R):
    """turn everything added since snapshot i0 about point o"""
    o=V(o); R=np.asarray(R,float); T_=lambda p:o+R@(V(p)-o)
    for c in m.P[i0[0]:]: c.a[:]=[float(v) for v in T_(c.a[:])]; c.bc[:]=[float(v) for v in T_(c.bc[:])]; Q=R@np.array(c.R[:]).reshape(3,3).T; c.R[:]=[float(v) for v in Q.T.ravel()]
    for d in m.decals[i0[1]:]: d['o']=T_(d['o']); d['R']=R@V(d['R'])
    m.marks[i0[2]:]=[((o+(R@(P_-o).T).T),w) for P_,w in m.marks[i0[2]:]]
def tophat(m,o,R,k=1.,tag='th',sq=1.):
    f=lambda x,y,z:V(o)+R@V(x,y*sq,z)*k; m.cone(f(0,-.8,0),f(0,1.2,0),16.4*k,16.4*k,TOP,tag,'b',None,0,1,.92,R[:,2],cap=.7*k); m.cone(f(0,1,0),f(0,24,0),10.2*k,11.8*k,TOP,tag,'c',None,0,1,.94,R[:,2],cap=1.*k); m.cone(f(0,1.6,0),f(0,6.2,0),10.7*k,10.9*k,TOPB,tag,'r',None,0,1,.94,R[:,2],cap=.5*k)
def jface(K,f):
    """long, kind, and a monocle he cannot see through"""
    face(K,{'iris':('#5a8ab0','#345a80','#1c3450'),**f}); 
    for s in(-1,1): K.fill([(s*13.4,-1,1),(s*11.2,-2.4),(s*10.2,-6),(s*7.8,-11.4),(s*9.6,-12.8),(s*13.4,-8,1)],'#b8683c'); K.line([(s*11.2,-2.4),(s*10.2,-6),(s*7.8,-11.4),(s*9.6,-12.8)],.42); f.get('mouth') in('schrei',) or K.fill([(s*.2,-9.3,1),(s*2.4,-9.9),(s*5.2,-9.4),(s*6.6,-7.9,1),(s*5.4,-10.6),(s*2.2,-11.0),(s*.2,-10.3,1)],'#8c4a2c')
    K.line([(5.1+math.cos(a)*4.9,-3.6+math.sin(a)*4.7) for a in np.linspace(0,6.283,33)],.62,taper=False,c='#8a5a2c'); K.line([(8.8,-7.0),(10.4,-13),(9.4,-19)],.4,taper=False,c='#8a5a2c')
def yface(K,f):
    """the same eyes. everything else is more"""
    ms=f.get('mouth','flat'); mw=f.get('mw',1.); face(K,{'iris':('#ffd23a','#c87a1e','#7a3a14'),**f,'mouth':'none'}); bi,bo=f.get('brow',(0,0))
    for s in(-1,1): K.fill([(s*.3,-2.2+bi,1),(s*2.8,-.5+bi*.7+bo*.2),(s*6.0,.9+bo*.7),(s*11.4,1.4+bo,1),(s*9.4,3.6+bo),(s*7.6,3.0+bo,1),(s*5.8,4.4+bo*.7),(s*4.2,2.8+bo*.4,1),(s*2.4,3.0+bi*.6),(s*.2,.9+bi,1)],'#3a2430')
    K.fill([(-3.2,-8.2),(-1.8,-6.4),(0,-5.6),(1.8,-6.4),(3.2,-8.2),(1.6,-9.2),(-1.6,-9.2)],'#648a50'); K.line([(-3.2,-8.2),(-1.8,-6.4),(0,-5.6),(1.8,-6.4),(3.2,-8.2),(1.6,-9.2),(-1.6,-9.2),(-3.2,-8.2)],.42)
    y=-13.; w=7.4*mw; T9=lambda x,h,d=1:(K.fill([(x-1.1,y-.2*d,1),(x+1.1,y-.2*d,1),(x+.3,y+h*d,1)],'#fbf6e2'),K.line([(x-1.1,y-.2*d),(x+.3,y+h*d),(x+1.1,y-.2*d)],.36))
    if ms in('flat','smirk','grit'):
        c=1.6 if ms=='smirk' else -1.2 if ms=='flat' else -.4; P=[(x*w,y+c*(abs(x)**2)) for x in np.linspace(-1,1,13)]
        if ms=='grit': K.fill([(-w,y+1.4,1),(w,y+1.4,1),(w*.9,y-1.8),(-w*.9,y-1.8)],'#fbf6e2'); [K.line([(x*w,y+1.4),(x*w,y-1.8)],.32,taper=False) for x in np.linspace(-.8,.8,7)]; K.line([(-w,y-.1),(w,y-.1)],.32,taper=False); K.line([(-w,y+1.4),(w,y+1.4),(w*.9,y-1.8),(-w*.9,y-1.8),(-w,y+1.4)],.55)
        else: K.line(P,.72); T9(-4.4*mw,3.2); T9(4.4*mw,3.2)
    elif ms=='o': K.fill([(math.cos(a)*2.6*mw,y+math.sin(a)*2.8) for a in np.linspace(0,6.283,17)[:-1]],'#4c1828'); K.line([(math.cos(a)*2.6*mw,y+math.sin(a)*2.8) for a in np.linspace(0,6.283,21)],.6,taper=False)
    elif ms=='schrei':
        h=5.4*f.get('mh',1.); P=[(-w,y+2.4,1),(-w*.4,y+3.),(w*.4,y+3.),(w,y+2.4,1),(w*.95,y-h*.5),(w*.4,y-h),(-w*.4,y-h),(-w*.95,y-h*.5)]; K.fill(P,'#4c1020'); K.clip(P); K.fill([(-w*.7,y-h-2,1),(-w*.6,y-h*.45),(0,y-h*.3),(w*.6,y-h*.45),(w*.7,y-h-2,1)],'#d9686a'); K.end()
        for x in(-.8,-.45,-.1,.25,.6): K.fill([(x*w,y+3.,1),(x*w+w*.3,y+3.,1),(x*w+w*.15,y+.9,1)],'#fbf6e2')
        for x in(-.62,.62): K.fill([(x*w-1.3,y-h*.72,1),(x*w+1.3,y-h*.72,1),(x*w,y-h*.72+3.8,1)],'#fbf6e2')
        K.line([(p[0],p[1]) for p in P]+[(P[0][0],P[0][1])],.62,taper=False)
GQ=dict(hy=0.,root=(0,104,0),pel=(0,0,0),che=(0,0,0),hea=(0,0,0),Rh=(-26,92,10),Lh=(26,92,10),Rk='relax',Lk='relax',Rf=(0,-1,.2),Lf=(0,-1,.2),Rp=(1,0,.1),Lp=(-1,0,.1),Ra=(-9,12,0),La=(9,12,0),Rft=(-14,0,0),Lft=(14,0,0),Rel=(-1,-.4,-.7),Lel=(1,-.4,-.7),Rkn=(-.3,0,1),Lkn=(.3,0,1),face={},hat=1,hatd=(0,0,0),g=0,tail=None,fl=0.,k=1.)
def gent(p={},m=None,tag='jk'):
    """hy 0: the doctor. hy 1: the doctor. root, hands and ankles are in the world"""
    q={**GQ,**p}; m=m or Mod(); hy=q['hy']; X=lambda a,b:a+(b-a)*hy; k=q['k']; rt=V(q['root']); Rp=rot(*q['pel']); Rc=rot(*q['che']); Rh=rot(*q['hea']); w=lambda i,a=1.:math.sin(q['g']*.5-i*.9)*a; big=hy>.5; SK=YSK if big else JSK
    r=lambda x,y,z:rt+Rp@V(x,y,z)*k; cc=rt+Rp@V(0,X(12,16),0)*k+Rc@V(0,X(24,30),X(0,6))*k; c=lambda x,y,z:cc+Rc@V(x,y,z)*k; ob=tag+'c'; i0=m.snap()
    sw=X(14,42); g=m.grp()
    m.cone(r(0,0,0),c(0,-4,0),X(10,21)*k,X(11,29)*k,TCO,ob,'t',g,0,1,X(.76,.84),Rc[:,2]); m.cone(c(0,-4,0),c(0,X(14,20),X(-1,-4)),X(11,30)*k,X(15,37)*k,TCO,ob,'t',g,4*k,1,X(.62,.78),Rc[:,2],cap=X(5,14)*k); [m.ell(c(s*sw,X(12,17),X(-1,-3)),Rc,np.array((X(6.4,19),X(6,18),X(6.4,19)))*k,TCO,ob,'t',g,X(3,10)*k) for s in(-1,1)]
    # shirt front, waistcoat, lapels, cravat: all the same clothes, only one of them grew
    zf=X(8.8,27); m.box(c(0,X(3,2),zf-X(1.6,4)),Rc@rot(0,X(-3,-8),0),np.array((X(6.4,17),X(18,23),X(2.6,7)))*k,X(2,5)*k,WCO,ob,'w',None,0); m.box(c(0,X(12,14),zf-X(1.0,2.6)),Rc@rot(0,X(-6,-14),0),np.array((X(4.2,10),X(8,10),X(2.6,6.4)))*k,X(1.6,3)*k,SHW,ob,'s',None,0)
    [m.ell(c(0,y,zf+X(1.2,3.4)-X(0,.06)*abs(y)),Rc,np.array((X(1.1,1.8),)*3)*k,BLT,ob,('b',y),None,0) for y in((0,-6,-12) if not big else (-2,-14))]
    for s in(-1,1): m.box(c(s*X(6.4,17),X(6,9),zf-X(.8,2.6)),Rc@rot(s*X(20,24),X(-4,-10),s*X(-14,-22)),np.array((X(3.6,8.4),X(12,17),X(1.4,3)))*k,X(1,2)*k,TCOD,ob,('l',s),None,0); m.ell(c(s*X(3.0,6),X(19.4,21),zf+X(.4,1.2)),Rc@rot(0,0,s*18),np.array((X(3.6,6),X(2.4,4),X(1.8,3)))*k,CRV,ob,('cv',s),None,0)
    m.ell(c(0,X(19.4,21),zf+X(1.2,2.4)),Rc,np.array((X(1.8,3),X(2,3.4),X(1.8,3)))*k,CRV,ob,'ck',None,0)
    # head
    nb=c(0,X(20,24),X(0,14)); hs=X(1.24,1.42)*k; hc=nb+Rc@V(0,X(9,4),X(1,10))*k+Rh@V(0,X(13,6),X(1,3))*k; h=lambda x,y,z:hc+Rh@V(x,y,z)*hs; m.cone(c(0,X(12,14),X(-2,2)),h(0,-8,-3),X(5.2,19)*k,X(4.8,14)*k,SK,tag+'n','n',None,0) ; m.cone(c(0,X(17,20),0),c(0,X(23,24),X(1,5)),X(7.4,20)*k,X(6.6,17)*k,SHW,tag+'n','col',None,0,1,.9,Rc[:,2],cap=.8*k)
    g=m.grp(); oh=tag+'h'; hp=[m.ell(h(0,X(1,0),0),Rh,np.array((X(10.8,12.6),X(13,11.4),X(11.8,12.6)))*hs,SK,oh,'h',g,0),m.cone(h(0,X(-5,-6),X(3.2,3)),h(0,X(-16,-13.6),X(6.8,7)),X(7.8,10.6)*hs,X(3.4,8.4)*hs,SK,oh,'h',g,4.5*hs,X(1.08,1.16),1,Rh[:,2])]
    if not big: hp.append(m.cone(h(0,-3.6,11),h(0,-7.6,15.4),1.1*hs,1.7*hs,SK,oh,'h',g,2.4*hs))
    else: hp.append(m.box(h(0,-13.4,6.6),Rh,np.array((9.6,4.6,6.4))*hs,3.6*hs,SK,oh,'h',g,4*hs))
    m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f=q['face']:(yface if big else jface)(K,f),obj=oh,mats=[SK,37,255],shade=(.72,.60,.68),sc=hs))
    for s in(-1,1): E_=Rh@rot(s*24,0,s*X(-8,-30)); m.ell(h(s*X(11.0,13.4),X(-3.4,.6),-.6),E_,np.array((1.8,X(4.4,6.4),X(3,3.6)))*hs,SK,oh,'e%d'%s,None,0); big and m.cone(h(s*13.4,2,-1),h(s*18.4,10,-3),3.*hs,.5*hs,SK,oh,'e%d'%s,None,0,1,.5,Rh[:,2])
    g=m.grp(); m.ell(h(0,X(4.4,3.2),-2),Rh,np.array((X(11.6,13.4),X(11.2,10.8),X(12.2,13.2)))*hs,WHS,tag+'hr','c',g,0); m.box(h(0,X(-7.6,-8.4),10.),Rh,np.array((14,X(14.4,13.6),X(12.2,12.)))*hs,5*hs,-1,tag+'hr','c',g,2.*hs,op=1)
    for i,(a,b_,t,r0) in enumerate((((-10,4,-2),(-14,0,-3),(-13,-9,1),3.0),((10,4,-2),(14,0,-3),(13,-9,1),3.0)) if not big else (((-9,6,-3),(-18,8,-6),(-25,2+w(1),-8),4.),((9,6,-3),(18,8,-6),(25,2+w(2),-8),4.),((-8,0,-8),(-16,-4,-13),(-22,-13+w(3),-12),4.),((8,0,-8),(16,-4,-13),(22,-13+w(4),-12),4.),((-4,9,6),(-6,13,14),(-11,10,17),2.8),((4,9,6),(3,14,15),(8,12,18),2.8))): lock(m,m.grp(),[h(*a),h(*b_),h(*t)],r0*hs,tag+'hr',i,V(0,0,0),tip=.4*hs,mat=WHS)
    if q['hat']: hd=V(q['hatd']); tophat(m,h(hd[0],X(9.6,11)+hd[1],-1+hd[2]),Rh@rot(0,X(-4,-6),X(-4,10)),X(1.02,.98)*k,tag+'ht')
    # arms: his are the length they should be. his are not
    A1,A2=X(31,52)*k,X(30,50)*k
    for s,S in((-1,'R'),(1,'L')):
        sh=c(s*X(15.4,46),X(12.4,16),X(-1,-2)); wr=V(q[S+'h']); el=ik(sh,wr,A1,A2,Rc@V(q[S+'el'])); u=nz(wr-el); oa=tag+'a'+S; g=m.grp(); m.cone(sh,el,X(5.8,18)*k,X(4.6,13.4)*k,TCO,oa,'u',g,2*k); sl=X(.90,.44); e2=el+(wr-el)*sl; m.cone(el,e2,X(4.6,13.4)*k,X(4.6,12.6)*k,TCO,oa,'u',g,2*k)
        if not big: m.cone(wr-u*5.6*k,wr-u*1.4*k,4.5*k,4.7*k,SHW,oa,'cf',None,0,cap=.8*k); hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],tag+'h'+S,g_mat=SHW,skin=SHW,sc=1.36*k)
        else:
            for j in range(5): a=j/5*6.283; F=frame(u,Rc[:,2]); d_=F@V(math.sin(a),0,math.cos(a)); m.cone(e2+d_*9.6*k-u*3*k,e2+d_*11.4*k+u*(8+3*(j%2))*k,5.*k,.6*k,TCO,oa,('z',j),None,0,1,.4,d_)
            m.cone(el+(wr-el)*.2,wr-u*2*k,11.4*k,9.*k,YSK,oa,'f',None,0); hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],tag+'h'+S,g_mat=YSK,skin=YSK,sc=2.7*k)
        hp_=r(s*X(5.4,13),-2,0); an=V(q[S+'a']); L1,L2=X(47,30)*k,X(48,30)*k; kn=ik(hp_,an,L1,L2,Rp@V(q[S+'kn'])); g=m.grp(); ol=tag+'l'+S; m.cone(hp_,kn,X(6.8,16)*k,X(5.4,13)*k,TRS,ol,'u',g,0); F=rot(*q[S+'ft']); f=lambda x,y,z:an+F@V(x,y,z)*k
        if not big: i=m.cone(kn,an+V(0,2,0)*k,5.4*k,5.2*k,TRS,ol,'u',g,2*k); m.mark(i,[(.05,20),(.95,20)],.7); g=m.grp(); m.ell(f(0,-4,0),F,np.array((4.8,5.6,5.6))*k,TOP,ol,'f',g,0); m.cone(f(0,-7.4,2),f(0,-8.6,17),4.9*k,3.4*k,TOP,ol,'f',g,3*k,1,.8,F[:,1]); m.box(f(0,-9.4,-3),F,np.array((3.6,2.4,3.6))*k,.8*k,TOPB,ol,'hl',None,0); m.box(f(0,-3,1),F,np.array((5.2,3.,6.))*k,2*k,SHW,ol,'sp',None,0)
        else:
            e3=kn+(an-kn)*.46; m.cone(kn,e3,13*k,12.4*k,TRS,ol,'u',g,2*k); [m.cone(e3+frame(nz(an-kn),F[:,2])@V(math.sin(a)*9*k,-3*k,math.cos(a)*9*k),e3+frame(nz(an-kn),F[:,2])@V(math.sin(a)*11*k,(9+3*(j%2))*k,math.cos(a)*11*k),4.8*k,.5*k,TRS,ol,('z',j),None,0,1,.45,frame(nz(an-kn),F[:,2])@V(math.sin(a),0,math.cos(a))) for j,a in enumerate(np.linspace(0,6.283,6)[:-1])]
            m.cone(kn+(an-kn)*.3,an,10*k,8*k,YSK,ol,'s',None,0); g=m.grp(); m.ell(f(0,-3,-2),F,np.array((9,9.4,10.4))*k,YSK,ol,'f',g,0); m.box(f(0,-6.6,12),F,np.array((11.4,5.2,13.6))*k,4*k,YSK,ol,'f',g,4*k,tx=.1); [(m.ell(f(dx,-7.6,26),F,np.array((4.6,4.2,5.4))*k,YSK,ol,('t',dx),None,0),m.ell(f(dx,-6.2,30.4),F,np.array((2.6,1.6,2.2))*k,NAIL,ol,('n',dx),None,0)) for dx in(-8.4,0,8.4)]
    # tails
    fl=q['fl']; T_=q['tail'] or [V(0,0,0),Rp@V(0,-22,-7-12*fl),Rp@V(0,-46+22*fl,-12-28*fl)]
    for s in(-1,1): P=[r(s*X(5,11),X(4,6),X(-7,-17))+V(v)*X(1,1.15)*k+Rp@V(s*1.5*i+w(i+s,1.6*i),0,w(i,1.2*i))*k for i,v in enumerate(T_)]; m.chain(P,[X(7,10)*k,X(7.4,9.4)*k,X(4.6,4.4)*k],TCOD,tag+'tl',s,None,2*k,1,.34,Rp[:,2])
    return m,dict(c=c,h=h,r=r,hc=hc,Rh=Rh,Rc=Rc,back=c(0,X(4,8),X(-9,-28)),brow=h(0,X(5,4),13),hs=hs)
def gp9(p,x=0,z=0,yaw=0,y=0):
    """put him somewhere"""
    q={**GQ,**p}; hy=q['hy']>.5
    if hy and 'root' not in p: q['root']=(0,64,0)
    if hy: [q.__setitem__(a,p.get(a,b)) for a,b in dict(Rh=(-66,36,26),Lh=(66,36,26),Ra=(-22,13,0),La=(22,13,0),che=(0,24,0),Rk='claw',Lk='claw',Rel=(-1,.2,-.6),Lel=(1,.2,-.6)).items()]
    R=rot(yaw); T=V(x,y,z)
    for a in('root','Rh','Lh','Ra','La'): q[a]=tuple(R@V(q[a])+T)
    for a in('Rf','Rp','Lf','Lp','Rel','Lel','Rkn','Lkn'): q[a]=tuple(R@V(q[a]))
    for a in('pel','che','hea','Rft','Lft'): b=q[a]; q[a]=(b[0]+yaw,*b[1:])
    return q
# ------------------------------------------------------------------ gum
def gob(m,c,r,seed=0,g=0,tag='gm',n=5):
    """a lump of it"""
    rn=np.random.default_rng(900+seed); gg=m.grp(); c=V(c); m.ell(c,np.eye(3),(r,r*.86,r*.94),GUM,tag,'g',gg,0); [m.ell(c+nz(rn.normal(0,1,3)+V(0,-.2,0))*r*.72*(1+.06*math.sin(g*.3+i*2)),np.eye(3),(r*rn.uniform(.34,.56),)*3,GUM,tag,'g',gg,r*.34) for i in range(n)]
def gstr(m,A,B,r=9.,sag=0.,thin=.34,g=0,tag='gm',n=9,ends=1.):
    """a string of it: thick where it holds on, thin where it is unhappy"""
    A,B=V(A),V(B); t=np.linspace(0,1,n); wb=[math.sin(g*1.4+x*9)*1.6*math.sin(math.pi*x) for x in t]; P=[A+(B-A)*x+V(0,-sag*4*x*(1-x)+wb[i],0) for i,x in enumerate(t)]; rs=[r*(thin+(1-thin)*abs(2*x-1)**2.4) for x in t]; gg=m.grp(); m.chain(P,rs,GUM,tag,'s',gg,0); ends and [m.ell(p_,np.eye(3),(r*1.5*ends,r*1.35*ends,r*1.5*ends),GUM,tag,'s',gg,r*.6) for p_ in(A,B)]; return P
def bubble9(im,cam,c,r,a=.42,wob=0.,g=0,ice=0.):
    """what you get when he breathes out"""
    s,_,z=cam.pr(V(c)); K=cam.F/z; R_=r*K; fx=Fx(); x,y=s; E_=lambda q,dx=0,dy=0:[(x+dx+math.cos(b)*R_*q*(1+wob*math.sin(b*2+g*.5)),y+dy+math.sin(b)*R_*q*(1-wob*math.sin(b*2+g*.5))) for b in np.linspace(0,6.283,61)[:-1]]
    c1=mixh('#ff8cba','#d0f0fa',ice); fx.blob(E_(1.),c1,int(255*a)); fx.blob(E_(.86,-R_*.05,-R_*.05),mixh('#ffb8d6','#eefaff',ice),int(255*a*.55)); fx.ink(E_(1.)+[E_(1.)[0]],max(4.,5.2),'#5a1a4a' if ice<.5 else '#3a4a7a')
    h=lambda a0,a1,q,w_:fx.ink([(x+math.cos(b)*R_*q,y+math.sin(b)*R_*q) for b in np.linspace(a0,a1,14)],w_,'#ffffff',225); h(-2.7,-1.9,.80,max(3,R_*.045)); h(-1.72,-1.6,.80,max(3,R_*.04)); h(.5,1.0,.86,max(2,R_*.02)); return lay(im,fx)
def mixh(a,b,t): f=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]; return '#%02x%02x%02x'%tuple(int(round(p+(q-p)*t)) for p,q in zip(f(a),f(b)))
if __name__=='__main__':
    cam=Cam((0,130,430),(0,112,0),46); im=olib(cam,.62,0,1.3); m=Mod()
    _,J=gent(gp9(dict(face=dict(mouth='smirk',brow=(.6,1.2),look=(.3,0)),Rh=(-34,150,26),Rk='open',Rf=(-.3,1,.2),hea=(6,0,4)),-190,0,12),m); _,Y=gent(gp9(dict(hy=1.,face=dict(mouth='grit',brow=(-1.4,.6),look=(-.3,0)),hea=(-10,6,0)),60,0,-14),m,'yd'); gstr(m,J['back'],Y['back'],8,30)
    girl(gplace(dict(face=dict(mouth='flat')),230,40,-20),m); im=show(im,m,cam,LK(pal=PALD,lw=4.8)); im=bubble9(im,cam,(-40,240,-60),50); cv2.imwrite('/tmp/a.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
