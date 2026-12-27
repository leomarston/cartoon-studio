"""OVERDUE 7: a small round gentleman, what he came in, and somebody who is nine"""
from odfrank import *
from boy import rescale
TWD,TWDD,TWDC,LTH,LTHD,MST,TSK,TNS,GGL,SCF1,SCF2,VLV,VLVD,CRY,CRYD,BRSD,BRSK,KDR,KDRD,KPN,KHR,KHRD,KSH,KSK=130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,151,152,153,154
ODP7={TWD:('#b89a58','#76604a','#d8bc7c'),TWDD:('#8a7046','#54443c',None),TWDC:('#9c8450','#625040',None),LTH:('#8a5434','#50302c','#b07850'),LTHD:('#5c3628','#341e22',None),MST:('#f4ecdc','#b8a8bc',None),TSK:('#eeb898','#b4767a','#fad8bc'),TNS:('#e88a78','#ac5464',None),GGL:('#9adfe4','#5aa8c0','#f0ffff'),SCF1:('#2f8a8c','#1c4e64',None),SCF2:('#f2e4c4','#b09cac',None),VLV:('#b8304a','#6a1a3c','#e0647a'),VLVD:('#8a2240','#4c1432',None),CRY:('#a8f4ff','#58c0e8','#ffffff'),CRYD:('#58c0e8','#2a7ab8',None),BRSD:('#b88434','#704830',None),BRSK:('#7a5430','#48302c',None),KDR:('#5a7cb8','#364a80',None),KDRD:('#3e5890','#26345e',None),KPN:('#fbf4e6','#bcaec4',None),KHR:('#4a3040','#261828','#7a5468'),KHRD:('#382434','#1c1220',None),KSH:('#3a3044','#1e1828',None),KSK:('#f6efe2','#b9a9c0',None)}
for d,(a,b) in((PALO,(None,None)),(PALN,((.94,.90,1.0),(.84,.80,1.0))),(PALD,((.88,.94,1.08),(.70,.78,1.04))),(PALG,((1.04,.98,.86),(.92,.80,.86)))): d.update(tint(ODP7,a,b) if a else ODP7)
for d in(PALN,PALD,PALG): d[CRY]=ODP7[CRY]; d[CRYD]=ODP7[CRYD]
def ringc(m,o,R,r,w,mat,tag,part=0,n=28,g=None):
    """a hoop in the x-y plane of R"""
    P=[V(o)+R@V(math.sin(a)*r,math.cos(a)*r,0) for a in np.linspace(0,6.283,n+1)]; g=m.grp() if g is None else g
    for i in range(n): m.cone(P[i],P[i+1],w,w,mat,tag,part,g,0)
# ------------------------------------------------------------------ a sledge for years
def tmach(m,o,yaw=0,g=0,spin=0.,k=1.,tag='tm',R0=None,lev=(0.,0.),glow_=1.,wob=0.):
    """o: the floor under its middle. +z is where the driver looks. gives: seat, lever knobs, foot rest"""
    R=(rot(yaw)@R0) if R0 is not None else rot(yaw); f=lambda x,y,z:V(o)+R@V(x,y,z)*k; t=tag
    for s in(-1,1):                                            # two runners, curled in front
        P=[(s*26,14,-62),(s*26,5,-54),(s*26,4,-20),(s*26,4,24),(s*26,6,50),(s*26,14,64),(s*26,25,68),(s*26,31,60),(s*26,27,54)]; T=np.linspace(0,8,25); Q=np.stack([g1(np.interp(T,range(9),[p[j] for p in P]),1.1,False) for j in range(3)],1); m.chain([f(*q) for q in Q],[3.2*k]*25,BRSS,t+'r%d'%s,'r',None,0)
        for z,h_ in((-34,30),(16,30)): m.cone(f(s*26,4,z),f(s*19,h_,z*.8),2.4*k,2.2*k,BRSD,t+'r%d'%s,('p',z),None,0); m.ell(f(s*26,5,z),R,(4.4*k,)*3,BRSS,t+'r%d'%s,('k',z),None,0)
    m.box(f(0,31,-4),R,(20*k,3*k,38*k),2*k,LTHD,t+'b','d',None,0); m.box(f(0,35,-4),R,(21.4*k,1.6*k,39.6*k),1.2*k,BRSS,t+'b','e',None,0)
    # the armchair. buttoned. he wouldn't have gone without it
    g_=m.grp(); m.box(f(0,45,-14),R,(17*k,8*k,17*k),5*k,VLV,t+'s','s',g_,0); g_=m.grp(); m.box(f(0,70,-31),R@rot(0,-9,0),(17.4*k,24*k,6.4*k),5.4*k,VLV,t+'s','b',g_,0); m.cone(f(-14,94,-35),f(14,94,-35),7.2*k,7.2*k,VLV,t+'s','b',g_,5*k)
    for s in(-1,1): m.cone(f(s*18.4,57,-26),f(s*18.4,57,2),5.8*k,6.2*k,VLV,t+'s',('a',s),None,0); m.cone(f(s*18.4,57,1.6),f(s*18.4,57,3.6),6.6*k,6.6*k,BRSS,t+'s',('ac',s),None,0,cap=1*k); m.box(f(s*17.4,48,-12),R,(3*k,8*k,14*k),2*k,VLVD,t+'s',('ab',s),None,0)
    [m.ell(f(x,y,-24.4-(y-62)*.16),R,(1.5*k,1.5*k,1.1*k),BRSS,t+'s',('bt',x,y),None,0) for y,xs in((82,(-8,8)),(72,(0,)),(62,(-8,8))) for x in xs]
    # the desk in front: two levers, a dial
    m.cone(f(0,33,30),f(0,52,34),5*k,4*k,BRSD,t+'c','p',None,0); m.box(f(0,57,35),R@rot(0,-24,0),(17*k,7*k,6*k),3*k,LTH,t+'c','b',None,0); m.box(f(0,57,35),R@rot(0,-24,0),(18*k,1.6*k,6.8*k),1.2*k,BRSS,t+'c','r',None,0); D9=R@rot(180,24,0); dc=f(0,59.4,28.6); m.cone(dc,dc+D9@V(0,0,1.6)*k,5.8*k,5.6*k,BRSS,t+'c','d',None,0,cap=.6*k); m.cone(dc,dc+D9@V(0,0,2.2)*k,4.4*k,4.4*k,MST,t+'c','df',None,0,cap=.4*k)
    a=g*.0+lev[1]*2.; m.world([dc+D9@V(0,0,2.9)*k,dc+D9@V(math.sin(a)*3.4,math.cos(a)*3.4,2.9)*k],1.2,3)
    kn=[]
    for s,l in((-1,lev[0]),(1,lev[1])): b0=f(s*10,62,34); L_=R@rot(0,-6-34*l,0); tp=b0+L_@V(0,21,0)*k; m.cone(b0,tp,1.7*k,1.4*k,BRSS,t+'l%d'%s,'s',None,0); m.ell(tp+L_@V(0,3.2,0)*k,R,(4.2*k,4.6*k,4.2*k),CRY if s<0 else VLV,t+'l%d'%s,'k',None,0); kn.append(tp+L_@V(0,3.2,0)*k)
    # the wheel. that is what does it
    W0=f(0,82,-52); RW=R@rot(0,-4,wob*3); S9=RW@rot(0,0,-spin); r=46*k; ringc(m,W0,RW,r,3.6*k,BRSS,t+'w','o',36); ringc(m,W0,RW,r*.60,2.2*k,BRSD,t+'w','i',26)
    for j in range(12): a=j/12*6.283; u=S9@V(math.sin(a),math.cos(a),0); m.cone(W0+u*8*k,W0+u*r,1.5*k,1.1*k,BRSS,t+'w',('s',j),None,0); (j%2==0) and m.ell(W0+u*(r+5.4*k),S9,(3.4*k,)*3,CRY if j%4==0 else VLV,t+'w',('g',j),None,0)
    m.ell(W0,RW,(10*k,10*k,6*k),BRSS,t+'w','h',None,0); m.ell(W0+RW@V(0,0,4)*k,RW,(6.4*k,6.4*k,5*k),CRY,t+'w','c',None,0)
    for s in(-1,1): m.cone(f(s*14,34,-40),W0+RW@V(0,0,0),2.6*k,2.6*k,BRSD,t+'b',('w',s),None,0)
    # one lamp, on a neck
    P=[f(20,36,28),f(27,56,34),f(25,76,38),f(18,84,42)]; m.chain(P,[1.6*k]*4,BRSD,t+'lp','n',None,0); m.cone(f(18,86,40),f(16,80,48),2.4*k,7*k,BRSS,t+'lp','h',None,0,cap=.8*k,mat2=CRY)
    return dict(f=f,R=R,seat=f(0,55,-12),kn=kn,wheel=W0,foot=f(0,37,18),lamp=f(16,80,48))
# ------------------------------------------------------------------ him
TV=dict(root=(0,46,0),pel=(0,0,0),che=(0,0,0),hea=(0,0,0),Rh=(-34,48,8),Lh=(34,48,8),Rk='relax',Lk='relax',Rf=(0,-1,.2),Lf=(0,-1,.2),Rp=(1,0,.1),Lp=(-1,0,.1),Ra=(-10,11,0),La=(10,11,0),Rft=(-16,0,0),Lft=(16,0,0),Rel=(-1,-.4,-.7),Lel=(1,-.4,-.7),Rkn=(-.4,0,1),Lkn=(.4,0,1),face={},hat=1,hatd=(0,0,0),hatr=(0,0,0),g=0,k=1.,mw=0.,scf=None,wind=0.,up=0)
def vface(K,f):
    """goggles, and what is behind them. the moustache does the rest"""
    ey=f.get('eyes'); op=f.get('open',1.); lx,ly=f.get('look',(0,0)); bi,bo=f.get('brow',(0,0)); ms=f.get('mouth','none'); wd=f.get('wide',0)
    if ms=='o': E=[(math.cos(a)*2.5,-13.6+math.sin(a)*2.8) for a in np.linspace(0,6.283,17)[:-1]]; K.fill(E,'#4c1828'); K.line([*E,E[0]],.55,taper=False)
    elif ms=='smile': K.fill([(-4.6,-11.6,1),(4.6,-11.6,1),(3.2,-15.2),(0,-16.2),(-3.2,-15.2)],'#4c1828'); K.fill([(-2.6,-14.6),(0,-13.4),(2.6,-14.6),(0,-16)],'#d9686a'); K.line([(-4.6,-11.6),(-3.2,-15.2),(0,-16.2),(3.2,-15.2),(4.6,-11.6)],.55)
    elif ms=='flat': K.line([(-2.6,-14.4),(2.6,-14.4)],.6)
    for s in(-1,1):
        C=(s*5.3,-1.2); E=lambda r,n=25:[(C[0]+math.cos(a)*r,C[1]+math.sin(a)*r*.98) for a in np.linspace(0,6.283,n)]
        K.fill(E(5.7)[:-1],'#8a5434'); K.fill(E(5.1)[:-1],'#e8b84a'); K.fill(E(4.1)[:-1],'#c8f0f0' if not f.get('fog') else '#e8f0f0')
        if f.get('fog'): K.fill([(C[0]-2.6,C[1]+1.6),(C[0]-.4,C[1]+2.6),(C[0]-1.6,C[1]+.2)],'#ffffff')
        elif ey=='zu': K.line([(C[0]-2.6,C[1]+.9),(C[0]+(1.4)*s,C[1]-.2),(C[0]-2.6,C[1]-1.4)] if s>0 else [(C[0]+2.6,C[1]+.9),(C[0]-1.4,C[1]-.2),(C[0]+2.6,C[1]-1.4)],.8)
        elif ey=='froh': K.line([(C[0]-2.6,C[1]-.8),(C[0],C[1]+1.3),(C[0]+2.6,C[1]-.8)],.9)
        else:
            K.clip(E(4.1)[:-1]); r=2.9+.7*wd; K.fill([(C[0]+lx*.6+math.cos(a)*r,C[1]+ly*.5+math.sin(a)*r*1.08) for a in np.linspace(0,6.283,21)[:-1]],'#fffdf4'); pr=1.35 if not f.get('pin') else .75; K.fill([(C[0]+lx*2.0+math.cos(a)*pr,C[1]+ly*1.9+math.sin(a)*pr*1.1) for a in np.linspace(0,6.283,15)[:-1]],'#20141c'); K.fill([(C[0]+lx*2.0-.5+math.cos(a)*.42,C[1]+ly*1.9+.6+math.sin(a)*.42) for a in np.linspace(0,6.283,9)[:-1]],'#ffffff')
            if op<.95: y=C[1]+4.4-8.4*(1-op); K.fill([(C[0]-5,C[1]+6,1),(C[0]+5,C[1]+6,1),(C[0]+5,y,1),(C[0]-5,y,1)],'#dba088'); K.line([(C[0]-4.4,y),(C[0]+4.4,y)],.7,taper=False)
            K.end()
        K.line([(C[0]-2.8,C[1]+1.6),(C[0]-1.6,C[1]+2.9)],.7,c='#ffffff'); K.line(E(5.7),.55,taper=False); K.line(E(4.1),.45,taper=False)
        bx=lambda x,y:(s*x,5.8+y+bi*(1-(x-1.4)/8)+bo*(x-1.4)/8); K.fill([(*bx(1.4,-.6),1),bx(5,1.0),(*bx(10.2,-.8),1),bx(9.4,2.4),bx(5,3.6),(*bx(1.2,2.0),1)],'#f4ecdc'); K.line([bx(1.4,-.6),bx(5,1.0),bx(10.2,-.8),bx(9.4,2.4),bx(5,3.6),bx(1.2,2.0),bx(1.4,-.6)],.5)
def bowlr(m,o,R,k=1.,tag='bw',sq=1.):
    f=lambda x,y,z:V(o)+R@V(x,y*sq,z)*k; g=m.grp(); m.cone(f(0,-.6,0),f(0,1.0,0),17.6*k,17.6*k,LTH,tag,'b',None,0,1,.94,R[:,2],cap=.8*k); m.ell(f(0,2,0),R,(12.6*k,13.6*k*sq,12.4*k),LTH,tag,'c',g,0); m.cone(f(0,.8,0),f(0,4.6,0),12.9*k,12.7*k,SCF1,tag,'r',None,0,1,.96,R[:,2],cap=.5*k); m.ell(f(9.8,4.4,7.4),R,(2.2*k,3.6*k,2.2*k),BRSS,tag,'g',None,0)
def trav(p={},m=None,tag='tv'):
    """mostly coat. root, hands and ankles in the world; standing he comes up to her chin"""
    q={**TV,**p}; m=m or Mod(); k=q['k']; rt=V(q['root']); Rp=rot(*q['pel']); Rc=rot(*q['che']); Rh=rot(*q['hea']); G_=q['g']; w=lambda i,a=1.:math.sin(G_*.45-i*.9)*a; r=lambda x,y,z:rt+Rp@V(x,y,z)*k; c=lambda x,y,z:rt+Rp@V(0,6,0)*k+Rc@V(x,y-6,z)*k; ob=tag+'c'
    g=m.grp(); m.ell(c(0,20,0),Rc,(26*k,28*k,23.4*k),TWD,ob,'t',g,0); m.cone(r(0,8,0),r(0,-15,0),24.6*k,29*k,TWD,ob,'t',g,6*k,1,.90,Rp[:,2],cap=2*k); i0=len(m.P)-2
    # it's a check
    for y,rr in((2,25.6),(18,27.2),(32,24.)): m.world([c(math.sin(a)*rr,y,math.cos(a)*rr*.90) for a in np.linspace(-1.5,1.5,19)],.7,3)
    for a in(-1.05,-.52,.52,1.05): m.world([c(math.sin(a)*26.6*math.cos(b),20+28.4*math.sin(b),math.cos(a)*24*math.cos(b)) for b in np.linspace(-.9,.85,13)],.7,3)
    m.box(c(0,12,22.6),Rc@rot(0,3,0),(3.4*k,24*k,2.4*k),1.4*k,TWDC,ob,'pl',None,0); [m.ell(c(0,y,25.6-abs(y-16)*.10),Rc,(2.1*k,2.1*k,1.3*k),BRSS,ob,('b',y),None,0) for y in(30,18,6)]
    P=[c(-12,24,20.4),c(-15,16,21.6),c(-8,13,24.),c(-1,17,25.4)]; m.chain(P,[.8*k]*4,BRSS,ob,'wc',None,0)
    # little cape
    g=m.grp(); m.cone(c(0,46,0),c(0,27,-1),13*k,31*k,TWDD,ob+'k','k',g,0,1,.88,Rc[:,2],cap=2.4*k)
    for a in np.linspace(-2.6,2.6,7): m.world([c(math.sin(a)*(14+16*t),45-17*t,math.cos(a)*(12+15*t)) for t in np.linspace(.2,1,6)],.7,2.5)
    # head
    hs=1.34*k; nb=c(0,47,1); hc=nb+Rc@V(0,4,2)*k+Rh@V(0,12.4,1)*k; h=lambda x,y,z:hc+Rh@V(x,y,z)*hs; g=m.grp(); oh=tag+'h'
    hp=[m.ell(h(0,0,0),Rh,np.array((13,12.6,12.2))*hs,TSK,oh,'h',g,0),m.ell(h(0,-7,1.6),Rh,np.array((12.2,9.2,10.6))*hs,TSK,oh,'h',g,4*hs)]
    m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f=q['face']:vface(K,f),obj=oh,mats=[TSK,37,255],shade=(.76,.64,.74),sc=hs)); m.ell(h(0,-5.2,13.4),Rh,np.array((3.7,3.5,3.4))*hs,TNS,oh,'n',None,0)
    for s in(-1,1): m.ell(h(s*13.,-2.6,-1),Rh@rot(s*26,0,s*-8),np.array((2.2,4.8,3.4))*hs,TSK,oh,'e%d'%s,None,0)
    AA=np.linspace(math.radians(52),math.radians(308),17); SP_=[h(math.sin(a)*13.3,-.4,math.cos(a)*12.5) for a in AA]; g=m.grp(); [m.cone(SP_[j],SP_[j+1],1.7*hs,1.7*hs,LTHD,oh+'s','s',g,0,1,.6) for j in range(16)]
    mw=q['mw']; mu=q['up']                                     # the moustache is most of his acting
    for s in(-1,1): m.chain([h(s*1.2,-8.0,12.6),h(s*6.4,-9.4+w(s,.5)*mw,12.8),h(s*12.2,-10.6+2.4*mu+w(s+1,1.4)*mw,9.6),h(s*17.4,-6.2+4.4*mu+w(s+2,2.6)*mw,7.6),h(s*18.6,-1.6+5*mu+w(s+3,3.4)*mw,7.8)],[4.*hs,4.5*hs,3.5*hs,2.*hs,.6*hs],MST,oh+'m',('m',s),None,1.*hs)
    m.ell(h(0,-9,-7),Rh,np.array((13.4,6.4,8.))*hs,MST,oh+'w','w',None,0)
    if q['hat']: hd=q['hatd']; bowlr(m,h(hd[0],7.6+hd[1],-1+hd[2]),Rh@rot(*q['hatr'])@rot(0,-6,5),1.10*k,tag+'ht')
    # scarf
    g=m.grp(); [m.cone(c(math.sin(a)*12.6,46.5-2.2*math.cos(a),1+math.cos(a)*11.6),c(math.sin(a+.49)*12.6,46.5-2.2*math.cos(a+.49),1+math.cos(a+.49)*11.6),4.6*k,4.6*k,(SCF1,SCF2)[j%2],tag+'sc',('r',j),None,0) for j,a in enumerate(np.linspace(0,5.8,13))]
    wd=q['wind']; S0=c(-9,44,10)
    P=q['scf'] or [S0,c(-14,34,17)+Rc@V(-2,4,-10)*wd*k,c(-15,20,20+w(1,1.5))+Rc@V(-6,16,-34)*wd*k,c(-16,6,20+w(2,2.5))+Rc@V(-8,32+w(1,4),-60)*wd*k,c(-15,-8,20+w(3,3.5))+Rc@V(-8,48+w(2,8),-86)*wd*k]
    P=[V(v) for v in P]; T=np.linspace(0,len(P)-1,11); Q=np.stack([np.interp(T,range(len(P)),[v[j] for v in P]) for j in range(3)],1); Q=np.stack([g1(Q[:,j],.9,False) for j in range(3)],1)
    for j in range(10): m.cone(Q[j],Q[j+1]+(Q[j+1]-Q[j])*.05,5.*k,5.*k,(SCF1,SCF2)[(j//1)%2],tag+'sc',('t',j),None,0,1,.34,Rc[:,2]*.9+Rc[:,1]*.2*wd,cap=.8*k)
    for s,S in((-1,'R'),(1,'L')):
        sh=c(s*23,35,1); wr=V(q[S+'h']); el=ik(sh,wr,25*k,24*k,Rc@V(q[S+'el'])); u=nz(wr-el); oa=tag+'a'+S; g=m.grp(); m.cone(sh,el,9.6*k,8.*k,TWD,oa,'u',g,2*k); m.cone(el,wr-u*5*k,8.*k,7.4*k,TWD,oa,'u',g,2*k); m.cone(wr-u*9*k,wr-u*1.*k,6.4*k,8.2*k,LTHD,oa,'cf',None,0,cap=1.2*k,mat2=LTH); hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],tag+'h'+S,g_mat=LTH,skin=LTH,sc=1.5*k)
        hp_=r(s*10,-8,0); an=V(q[S+'a']); kn=ik(hp_,an,20*k,20*k,Rp@V(q[S+'kn'])); g=m.grp(); ol=tag+'l'+S; m.cone(hp_,kn,9.6*k,8.*k,TWDD,ol,'u',g,0); m.cone(kn,an+V(0,2,0)*k,7.*k,5.6*k,MST,ol,'s',None,0); F=rot(*q[S+'ft']); f=lambda x,y,z,an=an,F=F:an+F@V(x,y,z)*k; g=m.grp(); m.ell(f(0,-4,0),F,np.array((6.4,6.2,7))*k,LTHD,ol,'f',g,0); m.cone(f(0,-6,2),f(0,-6.4,14),6.4*k,5.8*k,LTHD,ol,'f',g,3*k,1,.86,F[:,1]); m.box(f(0,-10,4),F,np.array((6.6,1.3,13.4))*k,1*k,LTH,ol,'so',None,0)
    return m,dict(c=c,h=h,r=r,hc=hc,Rh=Rh,Rc=Rc,brow=h(0,6,12.6),hs=hs)
def tpl(p,x=0,z=0,yaw=0,y=0):
    q=dict(p); R=rot(yaw); T=V(x,y,z)
    for a in('root','Rh','Lh','Ra','La'): q[a]=tuple(R@V(q.get(a,TV[a]))+T)
    for a in('Rf','Rp','Lf','Lp','Rel','Lel','Rkn','Lkn'): q[a]=tuple(R@V(q.get(a,TV[a])))
    for a in('pel','che','hea','Rft','Lft'): b=q.get(a,TV[a]); q[a]=(b[0]+yaw,*b[1:])
    if q.get('scf'): q['scf']=[tuple(R@V(v)+T) for v in q['scf']]
    return q
# ------------------------------------------------------------------ nine years old
def pig(m,h,Rh,s,sw,rib,tag):
    """one plait. rib 0: the ribbon has gone and so has the plait"""
    b0=h(s*10.4,2.4,-5); 
    if rib:
        P=[b0,h(s*17,3+.4*sw,-6),h(s*21,-4+.8*sw,-6),h(s*22.5+sw*.6,-13+1.2*sw,-5.4),h(s*22+sw*1.2,-21+1.6*sw,-4.6)]; T=np.linspace(0,4,9); Q=np.stack([g1(np.interp(T,range(5),[v[j] for v in P]),.8,False) for j in range(3)],1)
        for i in range(8): u=nz(Q[min(8,i+1)]-Q[i]); sd=nz(np.cross(u,Rh[:,2])); m.ell(Q[i]+sd*(1.3 if i%2 else -1.3),frame(nz(u+sd*(.5 if i%2 else -.5)),Rh[:,2]),(3.9-.22*i,4.6-.2*i,3.5-.2*i),KHR,tag+'p%d'%s,i,None,0)
        u=nz(Q[-1]-Q[-2]); kn=Q[-1]; bow(m,kn,Rh,1.,tag+'b%d'%s); m.chain([kn+u*1,kn+u*5,kn+u*9],[2.2,3.2,.5],KHR,tag+'p%d'%s,'e',None,0)
    else:
        for j,(dx,dy,L_) in enumerate(((0,0,1.),(3.4,1.6,.86),(-2.4,.6,.9))): m.chain([b0,h(s*(16+dx),-1+dy+.5*sw,-6),h(s*(19+dx)+sw*.5,-12*L_+dy+sw,-5),h(s*(17+dx*1.6)+sw*1.2,-23*L_+dy+sw*1.4,-3)],[4.4,4.6,3.4,.5],KHR,tag+'p%d'%s,('l',j),None,0)
def bow(m,o,R,k=1.,tag='bow',tl=1):
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k
    for s in(-1,1): m.ell(f(s*5.4,1.6,1),R@rot(0,0,s*24),(5.6*k,3.4*k,2.*k),INKR,tag,('w',s),None,0); tl and m.chain([f(s*1,-.6,1.4),f(s*3.6,-5,1.8),f(s*4.6,-10,1.4)],[1.5*k,2.3*k,2.1*k],INKR,tag,('t',s),None,0,1,.4,R[:,2])
    m.ell(f(0,.4,2),R,(2.2*k,2.4*k,2.2*k),INKR,tag,'k',None,0)
KDS=dict(ribR=1,ribL=1,sw=0.)
def khair(m,h,Rh,lag,ob):
    g=m.grp(); m.ell(h(0,2.4,-1.6),Rh,(12.8,12.4,12.8),KHR,ob('hair'),'cap',g,0); m.box(h(0,-9.4,10),Rh,(13,12.2,11.6),4.4,-1,ob('hair'),'cap',g,2.0,op=1); m.world([h(0,14.6*math.cos(a)+.6,-1.6-13*math.sin(a)) for a in np.linspace(-.7,1.3,9)],.8,2)
    for i,(a,b,t,r0) in enumerate((((-2,12,6),(-7,9.6,13.4),(-10.8,1.6,10.4),3.4),((-.6,12,7),(-2.4,9.4,14.6),(-4.6,2.8,13.4),3.2),((1,12,7),(2.4,9.4,14.6),(1.6,3.2,14.),3.),((2,12,6),(7.4,9.6,13.4),(8,2.6,12.4),3.4),((4,11,4),(12,7,9),(12.2,-1,7.6),3.))): lock(m,m.grp(),[h(*a),h(*b),h(*t)],r0,ob('hair'),i,Rh@lag*.4,mat=KHR)
    pig(m,h,Rh,-1,KDS['sw'],KDS['ribR'],ob('pg')); pig(m,h,Rh,1,-KDS['sw'],KDS['ribL'],ob('pg'))
def kface(K,f):
    g={k_:v for k_,v in f.items()}; face(K,{'iris':('#8a5a34','#5a3424','#2c1816'),**g})
    [K.fill([(s*x+math.cos(a)*.5,y+math.sin(a)*.5) for a in np.linspace(0,6.283,8)[:-1]],'#b8603c') for s in(-1,1) for x,y in((5.6,-7.6),(7.2,-8.6))]
    if f.get('gap'): K.fill([(-1.3,-9.7,1),(1.3,-9.7,1),(1.2,-12.0,1),(-1.2,-12.0,1)],'#4c1828')
    K.fill([(6.2,.8,1),(9.8,2.2,1),(9.2,4.2,1),(5.6,2.8,1)],'#f2dcb8') if f.get('pl') else None
def kfront(K):
    K.fill([(-9,12,1),(9,12,1),(10.6,-20,1),(-10.6,-20,1)],'#fbf4e6'); K.line([(-9,12),(-10.6,-20)],.5,taper=False); K.line([(9,12),(10.6,-20)],.5,taper=False); K.line([(-9,12),(9,12)],.5,taper=False)
    for s in(-1,1): K.fill([(s*.4,14,1),(s*5.4,16),(s*10.4,13),(s*9,8.4),(s*3,8.8),(s*.6,11)],'#fbf6ec'); K.line([(s*.4,14),(s*.6,11),(s*3,8.8),(s*9,8.4),(s*10.4,13)],.45)
    K.fill([(-5,-6,1),(5,-6,1),(4.6,-13),(-4.6,-13)],'#e8dcc8'); K.line([(-5,-6),(-4.6,-13),(4.6,-13),(5,-6)],.45,taper=False); K.fill([(-3,-2.8),(-1.2,-2.4),(-.8,-6,1),(-2.8,-6,1)],'#d8343c')
def kextra(m,d):
    c,r,h,Rc,Rp,q,ob=d['c'],d['r'],d['h'],d['Rc'],d['Rp'],d['q'],d['ob']; g=m.grp(); lagk=V(q.get('sk',(0,0,0)))
    m.ell(r(0,0,0),Rp,(10.4,8,8.8),KDR,ob('sk'),'p',g,0); i=m.cone(r(0,7,0),r(0,-22,0)+lagk,10.6,21+q.get('skw',0),KDR,ob('sk'),'s',g,2,1,.86,Rp[:,2],cap=1.4,mat2=KDRD); [m.mark(i,[(.40,an),(.72,an+3),(.98,an+2)],.9) for an in np.linspace(-150,150,9)]
    m.cone(r(0,6,1.0),r(0,-17,2.2)+lagk*.9,10.4,18.4,KPN,ob('ap'),'a',None,0,1,.90,Rp[:,2],cap=.8) if q.get('apr',1) else None
    for s,S in((-1,'R'),(1,'L')):
        hp_=r(s*5.4,-4,0); an=V(q[S+'a']); kn=ik(hp_,an,34,33,Rp@V(q[S+'kn'])); g=m.grp(); m.cone(hp_,kn,6.4,5.2,SKIN,ob('lg'+S),'t',g,1); m.cone(kn,an,5.0,3.9,SKIN,ob('lg'+S),'t',g,1); e=kn+(an-kn)*.34; g=m.grp(); m.cone(e,an,5.4,4.6,KSK,ob('lg'+S),'s',g,0); m.cone(e-(e-an)*0+nz(kn-an)*1.4,e-nz(kn-an)*1.6,6.0,6.0,KSK,ob('lg'+S),'c',None,0,cap=.8)
        S=='R' and m.box(kn+nz(np.cross(Rp[:,0],nz(an-kn)))*-4.6,frame(nz(kn-an),Rp[:,2]),(3.6,2.,1.2),.6,CRD,ob('lg'+S),'pl',None,0)
        F=rot(*q[S+'ft']); f=lambda x,y,z:an+F@V(x,y,z); o=ob('sh'+S); g=m.grp(); m.ell(f(0,-4,-1),F,(5.4,5.4,6.4),KSH,o,'u',g,0); m.cone(f(0,-5.6,2),f(0,-6,11),5.6,5.,KSH,o,'u',g,2,1,.84,F[:,1]); m.box(f(0,-10,4),F,(5.6,1.2,11.6),1.,BTSD,o,'p',None,0); m.box(f(0,-.6,4),F@rot(0,16,0),(5.6,3.6,1.4),1.,KSH,o,'st',None,0)
SPK=dict(hair=khair,facefn=kface,front=kfront,extra=kextra,noscarf=1,hs=1.44,mats={3:KDR})
def kid(p={},m=None,tag='kd',k=.76,o=(0,0,0)):
    """she. k makes her small, towards o"""
    q={**dict(legs=0,tin=0,Ra=(-7,12,0),La=(7,12,0),root=(0,79,0),Rh=(-24,76,4),Lh=(24,76,4),Rft=(-10,0,0),Lft=(10,0,0)),**p}; m=m or Mod(); i0=m.snap(); KDS.update(ribR=q.get('ribR',1),ribL=q.get('ribL',1),sw=q.get('swg',0.)); q['neck']=tuple(V(q.get('neck',(0,0,0)))+V(0,-2.5,0)); boy(q,m,tag,SPK); mp={BOY.JACK:KDR,BOY.TRIM:KPN,BOY.DARK:KDRD,BOY.GLOVE:SKIN}
    for c in m.P[i0[0]:]: c.mat=mp.get(c.mat,c.mat); c.mat2=mp.get(c.mat2,c.mat2)
    for d in m.decals[i0[1]:]: d['mats']=[mp.get(x,x) for x in d['mats']]
    rescale(m,i0,k,o); return m
if __name__=='__main__':
    cam=Cam((60,150,430),(20,84,0),44); im=olib(cam,.95,1,1.); m=Mod(); T_=tmach(m,(-170,0,-60),34,3,10); 
    trav(tpl(dict(face=dict(look=(.2,0),brow=(.6,.2)),Rh=(-44,66,20),Lh=(30,104,24),Lk='open',Lf=(.2,1,.2),Lp=(0,0,1),mw=1,g=4),-20,30,8),m)
    girl(gplace(dict(face=dict(mouth='smirk')),84,0,-10),m); kid(gplace(dict(ribL=0,face=dict(mouth='froh' if 0 else 'smirk',gap=0,look=(-.3,.2))),0,0,0),m,k=.76,o=(0,0,0)) if 0 else None
    q=gplace(dict(ribL=0,root=(0,79,0),Ra=(-7,12,0),La=(7,12,0),Rh=(-24,76,4),Lh=(24,76,4),face=dict(mouth='smirk',look=(-.3,.2))),170/.76,20/.76,-12); kid(q,m,k=.76)
    im=show(im,m,cam,LK(pal=PALO,lw=4.6)); cv2.imwrite('/tmp/a.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
