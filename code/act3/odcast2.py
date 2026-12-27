"""OVERDUE: out of the book. a horse, a horseman with nothing on top, and the library's cat"""
from odcast import *
import sys
HRS,HRSD,GHO,GHOD,HOF,EYG,COT,COTD,LIN,GLVH,BLT,SADL,MAR,MARD,GLB,GLBL,LMPG,WTR,FSH,CRD,CATE,TNT=52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73
ODP2={HRS:('#33406a','#1a1c40','#6078b0'),HRSD:('#20264c','#12122e',None),GHO:('#5fe39a','#1f9f86','#d6ffd8'),GHOD:('#27b08c','#15706e',None),HOF:('#8f9ab8','#4a4a78',None),EYG:('#e8ffb0','#a8f08a',None),COT:('#5a3272','#321a4a','#8c5aa0'),COTD:('#3a2458','#20123a',None),LIN:('#c83a44','#7c1c38',None),GLVH:('#d8d0e4','#8a7ea8',None),BLT:('#d8a24a','#8a5a3c',None),SADL:('#8a4a34','#4c2438',None),MAR:('#f0ebe4','#a99cbc',None),MARD:('#cfc4d0','#8a7a9c',None),GLB:('#4a9ac8','#285a8c',None),GLBL:('#8ab858','#4a7a4c',None),LMPG:('#3aa06a','#1c5c54',None),WTR:('#bfe6f0','#7ab4d0',None),FSH:('#f08a3a','#b04a30',None),CRD:('#f8f0dc','#c4b2ba',None),CATE:('#ffe05a','#e0a030',None),TNT:('#9a62c8','#5c3a92','#c896e8')}
PALO.update(ODP2); PALN.update(tint(ODP2,(.94,.90,1.0),(.84,.80,1.0))); PALG.update(tint(ODP2,(1.04,.98,.86),(.92,.80,.86)))
for k in(GHO,GHOD,EYG): PALN[k]=PALG[k]=ODP2[k]
NRM=(GHO,GHOD,EYG)
def gal(t,A=52,H_=46,st=.30):
    """where a hoof is in its round. t 0..1: first it carries, then it flies"""
    t%=1.
    if t<st: u=t/st; return A*(1-2*u),0.,-10+34*u*u,0.
    u=(t-st)/(1-st); e=u*u*(3-2*u); z=-A+2*A*e; y=H_*math.sin(math.pi*min(1,u*1.02))**.85; return z,y,(70*math.sin(math.pi*u)*(1-u)*1.6-34*max(0,u-.7)/.3*.6),math.sin(math.pi*u)
HD=dict(o=(0,0,0),yaw=0,k=1.,pit=0,bob=0,ph=None,F=None,neck=0,head=0,turn=0,tail=0,g=0,jaw=0,mane=1.,ear=0,eye=1.,roll=0)
def horse(p={},m=None,tag='hs'):
    """ph: where in the gallop (0..1); or F: four feet (x,y,z,tilt) fore-R, fore-L, hind-R, hind-L"""
    q={**HD,**p}; m=m or Mod(); k=q['k']; Y=rot(q['yaw']); o=V(q['o']); ph=q['ph']; bob=q['bob']; pit=q['pit']
    if ph is not None: bob+=7*math.sin((ph+.62)*6.283); pit+=6.5*math.sin((ph+.02)*6.283)
    B=Y@rot(0,-pit,q['roll']); c0=o+V(0,(146+bob)*k,0); b=lambda x,y,z:c0+B@V(x,y,z)*k; L_=lambda x,y,z:o+Y@V(x,y,z)*k
    if ph is not None: F_=[]; [F_.append((x,*(lambda a:(a[1],z0+a[0],a[2]))(gal(ph-d)))) for x,z0,d in((-12,46,.42),(12,46,.56),(-13,-44,0.),(13,-44,.13))]
    else: F_=q['F'] or [(-12,0,44,0),(12,0,48,0),(-13,0,-50,0),(13,0,-44,0)]
    g=m.grp(); ob=tag+'b'; m.ell(b(0,0,36),B,(21,28,27)*np.array(k),HRS,ob,'b',g,0); m.ell(b(0,-1,0),B,(20*k,23*k,42*k),HRS,ob,'b',g,9*k); m.ell(b(0,3,-38),B,(22*k,27*k,27*k),HRS,ob,'b',g,9*k); m.cone(b(0,4,50),b(0,-8,60),13*k,9*k,HRS,ob,'b',g,8*k)
    nk=q['neck']; N1=B@rot(q['turn']*.5,-nk,0); n0=b(0,10,44); n1=n0+N1@V(0,34,24)*k; n2=n0+N1@V(0,68,38)*k; m.cone(n0,n1,17.5*k,13.5*k,HRS,ob,'n',g,8*k,.72,1.12,B[:,2]); m.cone(n1,n2,13.5*k,10*k,HRS,ob,'n',g,5*k,.76,1.1,B[:,2])
    Hd=B@rot(q['turn'],62-nk*.2+q['head'],0)@np.eye(3); h=lambda x,y,z:n2+Hd@V(x,y,z)*k                  # +z along the nose, +y off the forehead
    gh=m.grp(); oh=tag+'h'; hd=[m.ell(h(0,0,4),Hd,(9.6*k,11.5*k,14*k),HRS,oh,'h',gh,0),m.cone(h(0,1.4,8),h(0,1.0,40),9.0*k,6.2*k,HRS,oh,'h',gh,5*k,.92,1.05,Hd[:,1]),m.ell(h(0,.2,42),Hd,(6.9*k,6.8*k,7.2*k),HRS,oh,'h',gh,4*k)]
    J=Hd@rot(0,10+30*q['jaw'],0); jb=h(0,-6,12); m.cone(jb,jb+J@V(0,-2.4,25)*k,5.2*k,4.2*k,HRSD,oh,'j',None,0,cap=1.6*k)
    for s in(-1,1):
        e_=h(s*6.6,9,-1); m.cone(e_,e_+Hd@rot(s*18,-14-40*q['ear'],0)@V(s*1.6,17,-4)*k,4.0*k,.5*k,HRS,oh,('e',s),None,0,.8,1.2)
        ey=h(s*7.9,4.4,11.5); 
        if q['eye']>.1: m.ell(ey,Hd@rot(0,24,0),(3.0*k,3.6*k*q['eye'],6.4*k),EYG,oh+'y',s,None,0); m.cone(h(s*9.2,8.6,6),h(s*8.6,6.2,18),1.9*k,1.2*k,HRSD,oh+'y',('b',s),None,0)
        m.ell(h(s*4.6,2.2,47.0),Hd,(1.9*k,1.7*k,1.6*k),HRSD,oh,('o',s),None,0)
    m.cone(h(-7.9,-1,31),h(7.9,-1,31),1.6*k,1.6*k,BLT,oh,'bit',None,0) if 0 else None
    # mane and tail: cold fire
    gg=q['g']; M_=q['mane']; w=lambda i,a=1.:math.sin(gg*.62-i*.95)*a
    if M_>0:
        P=[n0*(1-t)+n2*t if 0 else (n0+(n1-n0)*t*2 if t<.5 else n1+(n2-n1)*(t*2-1)) for t in np.linspace(.12,1.04,7)]
        for i,p_ in enumerate(P):
            bk=N1@V(0,.30,-1); r0=(11.5-.6*i)*k; ln=(42+10*math.sin(i*1.9+1)+9*w(i))*k*M_; m.chain([p_+bk*8*k,p_+bk*(8*k+ln*.36)+V(0,(5+3*w(i))*k,0),p_+bk*(8*k+ln*.72)+V(0,(4+6*w(i+1))*k,0)+Y[:,0]*w(i,3)*k,p_+bk*(8*k+ln)+V(0,(11+9*w(i+2))*k,0)],[r0,r0*.86,r0*.48,.5*k],GHO,tag+'m',('m',i%3),None,0)
        m.chain([h(0,9,-3),h(0,17+2*w(3),0),h(0,20+3*w(4),9),h(0,15+4*w(5),18)],[5.4*k,5.6*k,3.8*k,.5*k],GHO,tag+'m','f',None,0)
        tl=q['tail']; T0=b(0,17,-60)
        for i,(dx,dy,r) in enumerate(((0,0,14),(-6,-11,10),(6,9,10))): D_=lambda t,a:T0+Y@V(dx*t*1.6+w(i+t*3,5*t),(16*math.sin(t*2.6)-46*t*t*(1-tl)+dy*t+tl*20*t)+w(i*2+t*4,9*t),-78*t*(1 if a else 1))*k; m.chain([D_(t,1) for t in(0,.25,.5,.75,1.02)],[5*k,r*k,r*.92*k,r*.6*k,.5*k],GHO,tag+'t',i,None,0)
    # legs
    for j,(x,y,z,a) in enumerate(F_):
        s=-1 if x<0 else 1; hd_=j<2; A=Y@rot(0,a,0); hf=L_(x,y,z); fl=hf+A@V(0,15,-5)*k; o_=tag+'l%d'%j; g=m.grp()
        if hd_: S_=b(s*11,-10,40); kn=ik(S_,fl,54*k,54*k,Y@V(0,.1,1)); m.cone(S_,kn,13*k,7.6*k,HRS,o_,'u',g,3*k); m.cone(kn,fl,7.4*k,5.4*k,HRS,o_,'u',g,2*k)
        else:
            S_=b(s*13,-4,-40); hk=fl+A@V(0,42,-15)*k; hk=hk+(S_-hk)*.06; st=ik(S_,hk,44*k,46*k,Y@V(0,0,1)); m.cone(S_,st,17*k,12.5*k,HRS,o_,'u',g,4*k); m.cone(st,hk,12*k,6.6*k,HRS,o_,'u',g,4*k); m.cone(hk,fl,6.8*k,5.4*k,HRS,o_,'u',g,2*k)
        m.cone(fl,hf+A@V(0,9,0)*k,5.6*k,6.2*k,HRS,o_,'p',g,2*k); m.cone(hf+A@V(0,10,0)*k,hf+A@V(0,1,3)*k,6.8*k,9.0*k,HOF,o_,'h',None,0,cap=1.4*k)
        f0=fl+A@V(0,2,-4)*k; m.chain([f0,f0+A@V(0,3+2*w(j),-10)*k,f0+A@V(0,10+4*w(j+2),-19)*k],[6.4*k,4.4*k,.4*k],GHO,o_+'f',0,None,0)
    m.box(b(0,25,-4),B,(15*k,3.4*k,19*k),3*k,SADL,tag+'sd','s',(gs:=m.grp()),0); m.ell(b(0,30,-20),B,(12*k,6*k,5*k),SADL,tag+'sd','s',gs,5*k); m.ell(b(0,31,11),B,(6*k,7*k,5*k),SADL,tag+'sd','s',gs,4*k); m.box(b(0,8,-3),B,(21.6*k,20*k,17*k),6*k,COTD,tag+'sd','c',None,0); m.box(b(0,-9,-3),B,(22.2*k,2.2*k,17.6*k),1.8*k,BLT,tag+'sd','d',None,0)
    return m,dict(seat=b(0,36,-6),B=B,b=b,h=h,Hd=Hd,mouth=h(0,-3,38),stir=[b(s*25,-22,8) for s in(-1,1)],poll=n2)
RD=dict(root=(0,100,0),pel=(0,0,0),che=(0,0,0),Rh=(-40,120,30),Lh=(40,120,30),Rk='fist',Lk='fist',Rf=(0,0,1),Lf=(0,0,1),Rp=(0,-1,0),Lp=(0,-1,0),Ra=(-26,20,10),La=(26,20,10),Rft=(-16,0,0),Lft=(16,0,0),Rel=(-1,-.3,-.6),Lel=(1,-.3,-.6),Rkn=(-.5,0,1),Lkn=(.5,0,1),k=1.,g=0,fire=1.,cape=None,skirt=0.,lean=0)
def rider(p={},m=None,tag='rd'):
    """a very grand coat. and then nothing"""
    q={**RD,**p}; m=m or Mod(); k=q['k']; rt=V(q['root']); Rp=rot(*q['pel']); Rc=rot(*q['che']); g_=q['g']; w=lambda i,a=1.:math.sin(g_*.55-i*.9)*a
    r=lambda x,y,z:rt+Rp@V(x,y,z)*k; cc=rt+Rp@V(0,12,0)*k+Rc@V(0,26,0)*k; c=lambda x,y,z:cc+Rc@V(x,y,z)*k; ob=tag+'c'
    g=m.grp(); m.cone(r(0,2,0),c(0,-6,0),13.5*k,14*k,COT,ob,'t',g,0,1,.74,Rc[:,2]); m.cone(c(0,-6,0),c(0,17,-1),14*k,25*k,COT,ob,'t',g,5*k,1,.60,Rc[:,2],cap=7*k); [m.ell(c(s*24,16,-1),Rc,(12.4*k,10.4*k,11*k),COT,ob,'t',g,5*k) for s in(-1,1)]
    m.box(c(0,2,11.4),Rc@rot(0,-6,0),(6.6*k,18*k,3*k),2*k,LIN,ob,'w',None,0)
    for s in(-1,1):
        m.box(c(s*8.8,7,12.4),Rc@rot(s*14,-6,s*-13),(4.6*k,14*k,1.8*k),1.2*k,COTD,ob,('l',s),None,0); [m.ell(c(s*4.0,y,14.6),Rc,(1.5*k,1.5*k,1.2*k),BLT,ob,('b',s,y),None,0) for y in(10,2,-6)]
        P=[c(s*x,20,-1)+Rc@V(0,0,0) for x in(24,)]; m.cone(c(s*27,20.5,-1),c(s*35,18,-1),8*k,9.6*k,BLT,ob,('e',s),None,0,cap=1.6*k)
    m.cone(r(0,4,0),r(0,-2,0),14.6*k,14.8*k,BLT,ob,'belt',None,0,1,.78,Rp[:,2],cap=1*k); m.box(r(0,1,12.0),Rp,(4*k,3.6*k,1.6*k),.8*k,GLVH,ob,'buckle',None,0)
    # the collar, wide open, and what burns in it
    n=9; cp=[c(math.sin(a)*10.4,24,-2-math.cos(a)*8.6) for a in np.linspace(-2.2,2.2,n)]; tp=[c(math.sin(a)*(20+2*abs(a)),50-7.5*abs(a),-5-math.cos(a)*15) for a in np.linspace(-2.2,2.2,n)]; g=m.grp()
    for i in range(n): m.cone(cp[i],tp[i],5.0*k,7.4*k,LIN,ob+'k','k',g,1.2*k,1,.30,cp[i]-c(0,24,-2)+Rc[:,2]*1e-3,cap=1*k)
    m.ell(c(0,24.5,0),Rc,(9.4*k,3.2*k,8.4*k),GHOD,ob+'n','n',None,0)
    if q['fire']>.05:
        F=q['fire']
        for i,(dx,dz,H_,r0) in enumerate(((0,-2,40,8.6),(-5.5,0,26,6.0),(5.5,0,29,6.0),(0,5,19,5.6))): m.chain([c(dx,25,dz),c(dx+w(i,2),25+H_*.35*F,dz),c(dx+w(i+1,4),25+H_*.72*F,dz-2),c(dx+w(i+2,7),25+H_*F+w(i,3),dz-5)],[r0*k,r0*1.05*k,r0*.55*k,.4*k],GHO,ob+'f',i,None,0)
        F>.05 and m.chain([c(0,25,7),c(w(1,2),25+7*F,8),c(w(2,3),25+16*F+w(3,2),6)],[4.6*k,3.6*k,.4*k],EYG,ob+'f','i',None,0)
    # arms
    for s,S in((-1,'R'),(1,'L')):
        sh=c(s*26,15,-1); wr=V(q[S+'h']); el=ik(sh,wr,34*k,33*k,Rc@V(q[S+'el'])); ga=m.grp(); oa=tag+'a'+S; m.cone(sh,el,9.6*k,7.6*k,COT,oa,'u',ga,2*k); m.cone(el,wr,7.6*k,8.6*k,COT,oa,'u',ga,2*k); u=nz(wr-el); m.cone(wr-u*11*k,wr-u*1*k,9.0*k,11.6*k,COTD,oa,'cf',None,0,cap=1.4*k,mat2=LIN); hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],tag+'h'+S,g_mat=GLVH,skin=GLVH,sc=1.62*k)
    # legs in tall boots
        hp=r(s*8,-4,0); an=V(q[S+'a']); kn=ik(hp,an,41*k,42*k,Rp@V(q[S+'kn'])); g=m.grp(); ol=tag+'l'+S; m.cone(hp,kn,10.5*k,8*k,GLVH,ol,'u',g,0); m.cone(kn+(hp-kn)*.10,an+(kn-an)*.1,9.6*k,6.4*k,COTD,ol,'b',None,0,cap=2*k,mat2=LIN); F=rot(*q[S+'ft']); f=lambda x,y,z:an+F@V(x,y,z)*k; g=m.grp(); m.ell(f(0,-3,0),F,(6.4*k,7.4*k,7*k),COTD,ol,'f',g,0); m.cone(f(0,-8,2),f(0,-9.5,19),6.4*k,4.8*k,COTD,ol,'f',g,4*k,1,.8,F[:,1]); m.box(f(0,-14.4,-4),F,(4.6*k,3.4*k,4.6*k),1*k,SADL,ol,'hl',None,0)
    # coat tails / cape
    C=q['cape']
    if C is None: C=[c(0,16,-13),c(0,-8,-24),r(0,-14,-30)+V(0,0,0),r(0,-44,-34)]
    C=[V(v) for v in C]; t=np.linspace(0,len(C)-1,8); Q=np.stack([np.interp(t,range(len(C)),[v[j] for v in C]) for j in range(3)],1); Q=np.stack([g1(Q[:,j],.8,False) for j in range(3)],1); rs=np.linspace(19,38,8)*k; sd=Rc[:,0]
    for l in(-1,0,1):
        g=m.grp()
        for i in range(7):
            a=Q[i]+sd*l*rs[i]*.62+Rc[:,2]*w(i+l*2,.8*i)*k; b_=Q[i+1]+sd*l*rs[i+1]*.62+Rc[:,2]*w(i+1+l*2,.8*(i+1))*k-((0,1,0) if 0 else 0); up=np.cross(b_-a,sd); m.cone(a,b_,rs[i]*.52,rs[i+1]*.52 if i<6 else rs[i+1]*(.40 if l else .34),COTD,tag+'cp',l,g,2*k,1,.16,up)
    return m,dict(neck=c(0,30,1),Rc=Rc,c=c,r=r)
def mounted(m,hp={},rp={},k=1.):
    """the two of them"""
    _,H_=horse({**hp,'k':k},m); B=H_['B']; st=H_['seat']; yw=hp.get('yaw',0); b=H_['b']; g=hp.get('g',0); an=[b(s*27,-16,10) for s in(-1,1)]
    rp=dict(rp or {}); lean=rp.pop('lean',10); tw=rp.pop('tw',0); R_=rot(yw+tw,lean,0); W_=lambda x,y,z:st+R_@V(x,y,z)*k; rein=H_['h'](0,-3,30); w=lambda i,a=1.:math.sin(g*.5-i)*a
    rp={k_:(v(W_) if callable(v) else v) for k_,v in rp.items()}
    q=dict(root=st+V(0,3,0)*k,pel=(yw+tw*.4,lean*.4,0),che=(yw+tw,lean,0),Ra=an[0],La=an[1],Rft=(yw-14,-12,0),Lft=(yw+14,-12,0),Rkn=(-1.2,.6,1.2),Lkn=(1.2,.6,1.2),Lh=W_(12,24,36),Rh=W_(-12,24,36),Lf=R_@V(-.3,.2,1),Rf=R_@V(.3,.2,1),Lp=R_@V(0,-1,.2),Rp=R_@V(0,-1,.2),k=k,g=g)
    S_=hp.get('wind',.9); T=[W_(0,54,-14),W_(0,40,-34),b(0,40+w(1,5),-62),b(0,34*S_+w(2,9),-108),b(0,40*S_+w(3,13),-150)]; q['cape']=T; q.update({k_:v for k_,v in rp.items()}); _,R9=rider(q,m)
    if rp.get('rein',1):
        for s,hn in((-1,'R'),(1,'L')): a=H_['h'](s*7,-3,34); bb=V(q[hn+'h']); (m.chain([a,(a+bb)/2+V(0,-7*k,0),bb],[1.1*k]*3,BLT,'rein',s,None,0) if np.linalg.norm(a-bb)<120*k else None)
    return H_,R9
CT=dict(o=(0,0,0),yaw=0,k=1.,sq=1.,hea=(0,0,0),face={},R=(0,0,0),paws=None,tail=1,g=0,body=1,ear=0,puff=0)
def catface(K,f):
    op=f.get('open',.72); lx,ly=f.get('look',(0,0)); pu=f.get('pup',.45); br=f.get('brow',None); ms=f.get('mouth','cat')
    K.fill([(0,.5,1),(3,-1.6),(8.2,-3.4),(8.8,-7.2),(5,-9.8),(0,-9.6),(-5,-9.8),(-8.8,-7.2),(-8.2,-3.4),(-3,-1.6)],'#f2ece4')
    K.fill([(-.9,9.6,1),(.9,9.6,1),(1.4,0),(-1.4,0)],'#f2ece4')
    for s in(-1,1):
        C=(s*5.2,2.4)
        if op>.12:
            E=[(C[0]+math.cos(a)*4.3,C[1]+math.sin(a)*4.5) for a in np.linspace(0,6.283,21)[:-1]]; K.fill(E,'#ffe05a'); K.clip(E); x,y=C[0]+lx*1.5,C[1]+ly*1.6; K.fill([(x+math.cos(a)*3.0*pu,y+math.sin(a)*3.5) for a in np.linspace(0,6.283,15)[:-1]],'#1a1020'); K.fill([(x-.9+math.cos(a)*.7,y+1.5+math.sin(a)*.8) for a in np.linspace(0,6.283,9)[:-1]],'#ffffff')
            ly_=C[1]+4.6-9*(1-op); K.fill([(C[0]-6,C[1]+7,1),(C[0]+6,C[1]+7,1),(C[0]+6,ly_-(.5 if br is None else br*s*s),1),(C[0]-6,ly_-(.5 if br is None else br),1)],'#3a3448'); K.line([(C[0]-5,ly_-.4),(C[0]+5,ly_-.4)],.9,taper=False); K.end(); K.line([*E,E[0]],.62,taper=False)
        else: K.line([(C[0]-3.8,C[1]-.4),(C[0],C[1]-1.6),(C[0]+3.8,C[1]-.4)],1.0)
        [K.line([(s*6.4,-4.6-j*1.6),(s*13.4,-3.6-j*2.6)],.34) for j in(0,1)]
        if br is not None: K.line([(s*1.8,7.4-br*1.6),(s*8.4,8.0+br*1.2)],1.3)
    K.fill([(-1.7,-2.4),(1.7,-2.4),(0,-4.4,1)],'#e08a92'); K.line([(0,-4.3),(0,-5.8)],.5)
    if ms=='cat': K.line([(-3.4,-6.2),(-1.7,-7.2),(0,-5.8),(1.7,-7.2),(3.4,-6.2)],.62)
    elif ms=='sad': K.line([(-3.2,-7.8),(0,-6.2),(3.2,-7.8)],.7)
    elif ms=='yowl': E=[(math.cos(a)*3.0,-7.4+math.sin(a)*2.7) for a in np.linspace(0,6.283,17)[:-1]]; K.fill(E,'#5a1626'); K.line([*E,E[0]],.5,taper=False); [K.fill([(s*1.0,-5.0,1),(s*2.2,-5.2,1),(s*1.6,-6.8,1)],'#fbf6ec') for s in(-1,1)]
def cat(m,p={},tag='ct'):
    """he was here before the books. sitting: o = the floor under him"""
    q={**CT,**p}; k=q['k']; R=rot(q['yaw'])@rot(*q['R']); o=V(q['o']); sq=q['sq']; w_=1/math.sqrt(max(.3,sq)); f=lambda x,y,z:o+R@V(x*w_,y*sq,z*w_)*k; g_=q['g']; pf=1+q['puff']*.22
    if q['body']:
        g=m.grp(); m.ell(f(0,13,-3),R,(14.2*k*w_*pf,13*k*sq,14.6*k*w_*pf),CATB,tag+'b','b',g,0); m.ell(f(0,25,1),R,(10.6*k*w_*pf,13*k*sq,10.4*k*w_),CATB,tag+'b','b',g,6*k); m.ell(f(0,23,7.6),R,(6.6*k,10*k*sq,5.6*k),CATW,tag+'b','w',None,0)
        P=q['paws'] or [f(-5.4,3,14),f(5.4,3,14)]
        for s,p_ in zip((-1,1),P): p_=V(p_); m.cone(f(s*6.4,20,6),p_,4.8*k,4.0*k,CATB,tag+'p%d'%s,'l',None,0); m.ell(p_+R@V(0,-.4,1.6)*k,R,(4.4*k,3.4*k,5.4*k),CATW,tag+'p%d'%s,'f',None,0); m.ell(f(s*12.4,5,6),R,(5.4*k,5*k*sq,9.4*k),CATB,tag+'b',('h',s),None,0)
        if q['tail']: t=np.linspace(0,1,8); m.chain([f(-6-22*u+3*math.sin(g_*.13+u*3)*u,5+(26*q['tail'])*u*u+3*math.sin(g_*.13+u*4)*u,-14+8*u) for u in t],[(4.4-.6*u)*k*(1+q['puff']) for u in t],CATB,tag+'t','t',None,0); u=1.; m.ell(f(-6-22*u+3*math.sin(g_*.13+u*3)*u,5+(26*q['tail'])*u*u+3*math.sin(g_*.13+u*4)*u,-14+8*u),R,(4.6*k,5*k,4.6*k),CATW,tag+'t','e',None,0)
    Rh=R@rot(*q['hea']); hc=f(0,42,3); h=lambda x,y,z:hc+Rh@V(x,y,z)*k; g=m.grp(); hd=[m.ell(h(0,0,0),Rh,(15.2*k,12.6*k,12.4*k),CATB,tag+'h','h',g,0),m.ell(h(0,-4,4),Rh,(12.6*k,8.8*k,9.8*k),CATB,tag+'h','h',g,5*k)]
    for s in(-1,1): e=q['ear']; m.cone(h(s*8.6,8,-1),h(s*(12+9*e),20-10*e,-2-3*e),6.0*k,.6*k,CATB,tag+'h',('e',s),None,0,1,.55,Rh[:,2]); m.cone(h(s*8.9,9,1.4),h(s*(11.6+8*e),17-8*e,.4-3*e),3.6*k,.5*k,CATN,tag+'h',('i',s),None,0,1,.5,Rh[:,2])
    if q['body']: g=m.grp(); [m.cone(f(math.sin(a)*10.4,33,1+math.cos(a)*9.8),f(math.sin(a+.5)*10.4,33,1+math.cos(a+.5)*9.8),1.7*k,1.7*k,INKR,tag+'c','c',g,0) for a in np.linspace(0,5.8,13)]; m.ell(f(0,30,12.4),R,(2.6*k,2.8*k,2.2*k),BRSS,tag+'c','b',None,0)
    m.decals.append(dict(o=hc,R=Rh,prims=hd,draw=lambda K,f_=q['face']:catface(K,f_),obj=tag+'h',mats=[CATB],far=60*k,sc=k,shade=(.72,.62,.74))); return h
# ------------------------------------------------------------------ things
def bust(m,o,R,k=1.,tag='mb'):
    """a stern old marble gentleman. o = under his neck"""
    f=lambda x,y,z:V(o)+R@V(x,y,z)*k; g=m.grp(); m.cone(f(0,0,0),f(0,10,1),9*k,6.4*k,MAR,tag,'h',g,0); H_=[m.ell(f(0,24,0),R,(11.4*k,13*k,13*k),MAR,tag,'h',g,3*k),m.cone(f(0,20,4),f(0,11,8),8*k,4.4*k,MAR,tag,'h',g,4*k)]; m.cone(f(0,24,12),f(0,18.6,15.6),1.8*k,2.6*k,MAR,tag,'h',g,2*k); g=m.grp()
    [m.ell(f(math.sin(a)*11.6*c_,24+math.sin(b_)*12.4,-2+math.cos(a)*11.6*c_*-1),R,(4.6*k,4.4*k,4.6*k),MARD,tag,'c',g,1*k) for b_ in(.1,.62,1.15) for c_ in(math.cos(b_),) for a in np.linspace(-1.9,1.9,6)]
    def dr(K):
        for s in(-1,1): K.fill([(s*2,1.6,1),(s*8,3.6,1),(s*8,2),(s*2,-.6)],'#8a7a9c'); K.line([(s*2.4,-1.8),(s*5,-1),(s*7.6,-2)],.7); K.line([(s*2.6,-3.2),(s*5,-4),(s*7.4,-3)],.5)
        K.line([(-3.4,-12.6),(0,-11.6),(3.4,-12.6)],.8); K.line([(-5,-9),(-6,-11.6)],.4); K.line([(5,-9),(6,-11.6)],.4)
    m.decals.append(dict(o=f(0,24,0),R=R,prims=H_,draw=dr,obj=tag,mats=[MAR],far=60*k,sc=k))
def plinth(m,x,z,h=92,tag='pl'): m.box((x,h*.5,z),np.eye(3),(13,h*.42,13),1.5,MAR,tag,'s',None,0); m.box((x,h*.045,z),np.eye(3),(17,h*.045,17),1.5,MARD,tag,'b',None,0); m.box((x,h*.96,z),np.eye(3),(17,h*.045,17),1.5,MARD,tag,'t',None,0)
def globe(m,o,R,k=1.,spin=0,tag='gl',stand=1):
    o=V(o); c=o+R@V(0,20,0)*k; S_=R@rot(spin,0,0); e=[m.ell(c,R,(15*k,15*k,15*k),GLB,tag,'g',None,0)]
    for a,b_,rx,ry in((-150,14,6.4,8),(-172,-24,4.4,7),(-20,20,7,6),(-6,-14,5,8),(50,26,10,6),(92,-22,5.4,4.4),(120,30,6,5)): F=S_@rot(a,-b_,0); m.ell(c+F@V(0,0,11.4)*k,F,(rx*k,ry*k,4.4*k),GLBL,tag,'l',None,0)
    if stand: m.cone(o,o+R@V(0,2.4,0)*k,8*k,7*k,BLT,tag+'s','b',None,0,cap=1*k); m.chain([c+R@V(math.sin(a)*17.4,-math.cos(a)*17.4,0)*k for a in np.linspace(-.2,3.0,14)],[1.5*k]*14,BLT,tag+'s','r',None,0)
def lampg(m,o,R,k=1.,on=1,tag='lp'):
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; m.cone(f(0,0,0),f(0,3,0),9*k,8*k,BLT,tag,'b',None,0,cap=1*k); m.cone(f(0,3,0),f(0,26,0),1.6*k,1.6*k,BLT,tag,'s',None,0); m.ell(f(0,25,0),R,(5*k,4*k,5*k),EYG if on else MARD,tag,'u',None,0); m.cone(f(0,27,0),f(0,37,0),19*k,11*k,LMPG,tag+'h','h',None,0,1,.62,R[:,2],cap=2.4*k,mat2=EYG if on else MARD); m.cone(f(0,38,0),f(0,42,0),2*k,1.4*k,BLT,tag,'t',None,0)
def bowl(m,o,R,k=1.,g=0,tag='fb',face=0):
    """round glass, and somebody at home"""
    o=V(o); c=o+R@V(0,16,0)*k; p=[m.ell(c,R,(16*k,15*k,16*k),WTR,tag,'g',None,0)]; m.cone(o+R@V(0,28,0)*k,o+R@V(0,31.5,0)*k,11.4*k,12.4*k,MAR,tag,'r',None,0,cap=1.2*k,mat2=GLB)
    def dr(K):
        x=3*math.sin(g*.13); y=-1+1.4*math.sin(g*.2); K.fill([(-13.4,7.4,1),(13.4,7.4,1),(11,10),(0,11),(-11,10)],'#f2fbff',a=190); K.line([(-13.4,7.4),(0,6.4),(13.4,7.4)],.5); K.fill([(x-8,y,1),(x-13,y+4+math.sin(g*.8),1),(x-12,y,),(x-13,y-4+math.sin(g*.8),1)],'#e0682a'); K.line([(x-8,y),(x-13,y+4+math.sin(g*.8)),(x-12,y),(x-13,y-4+math.sin(g*.8)),(x-8,y)],.5)
        E=[(x+math.cos(a)*8.6,y+math.sin(a)*6.4) for a in np.linspace(0,6.283,19)[:-1]]; K.fill(E,'#f08a3a'); K.line([*E,E[0]],.7,taper=False)
        for s in(-1,1): E=[(x+1.2+s*3.2+math.cos(a)*2.7,y+1.8+math.sin(a)*2.9) for a in np.linspace(0,6.283,13)[:-1]]; K.fill(E,'#ffffff'); K.line([*E,E[0]],.42,taper=False); K.fill([(x+1.2+s*3.2+math.cos(a)*1.1,y+1.8+math.sin(a)*1.3) for a in np.linspace(0,6.283,9)[:-1]],'#1a1020')
        E=[(x+1.2+math.cos(a)*(1.5 if face else 1.1),y-3.1+math.sin(a)*(1.7 if face else .8)) for a in np.linspace(0,6.283,11)[:-1]]; K.fill(E,'#7a2030'); K.line([*E,E[0]],.36,taper=False); [K.line([(9.5+math.cos(a)*r_,-5+j*4+math.sin(a)*r_) for a in np.linspace(0,6.283,11)],.34,taper=False) for j,r_ in((0,1.0),(1,.7),(2,1.2))]; K.fill([(-10.6,3),(-8.6,6),(-7.6,5.4),(-9.4,2)],'#ffffff',a=200)
    m.decals.append(dict(o=c,R=R,prims=p,draw=dr,obj=tag,mats=[WTR],far=60*k,sc=k))
def cardhead(m,o,R,k=1.,g=0,tag='cd',up=1.):
    """what she drew: a gentleman, more or less"""
    o=V(o); c=o+R@V(0,17,0)*k; p=[m.box(c,R,(15*k,16*k,1.1*k),1.0*k,CRD,tag,'c',None,0)]; 
    def dr(K):
        K.fill([(math.cos(a)*12.6,.4+math.sin(a)*13) for a in np.linspace(0,6.283,17)[:-1]],'#f6c49a'); K.line([(math.cos(a)*12.6+.3*math.sin(a*7),.4+math.sin(a)*13) for a in np.linspace(0,6.4,33)],.7,taper=False,c='#6a3a5a')
        K.fill([(-12.4,3,1),(-12,9),(-6,14.4),(2,14.8),(9,12.8),(12.6,6),(12,2.6,1),(9.4,7.4),(4,9),(-3,8.4),(-9,8.4)],'#7a4a9a'); [K.line([(x,13.2-abs(x)*.25),(x+1.4,9.4-abs(x)*.1)],.5,c='#4a2a6a') for x in(-9,-5,-1,3,7)]
        for s,r_ in((-1,3.4),(1,2.9)): E=[(s*4.8+math.cos(a)*r_,1.8+math.sin(a)*r_*1.1) for a in np.linspace(0,6.283,15)[:-1]]; K.fill(E,'#ffffff'); K.line([*E,E[0]],.6,taper=False); K.fill([(s*4.8+.5+math.cos(a)*1.3,1.4+math.sin(a)*1.5) for a in np.linspace(0,6.283,9)[:-1]],'#2a1a3a')
        K.line([(-7.8,6.6),(-4.8,7.4),(-2,6.4)],.9,c='#4a2a6a'); K.line([(2.2,6.8),(5,8),(8,6.8)],.9,c='#4a2a6a'); K.line([(-.4,1),(1.6,-2.4),(-.8,-2.6)],.6,c='#6a3a5a')
        for s in(-1,1): K.fill([(0,-3.6,1),(s*3,-3.2),(s*6.6,-5.2),(s*9.8,-3.0,1),(s*8.4,-6.8),(s*4,-6.8),(0,-5.0,1)],'#4a2a6a'); K.fill([(s*8.6+math.cos(a)*1.9,-1.6+math.sin(a)*1.5) for a in np.linspace(0,6.283,11)[:-1]],'#f08a8a')
        K.fill([(-5,-7.4,1),(0,-8),(5,-7.0,1),(3.4,-11),(0,-11.8),(-3.4,-11)],'#c8343c'); K.fill([(-3.6,-7.7,1),(0,-8),(3.8,-7.3,1),(3.2,-8.8),(0,-9.4),(-3,-9)],'#ffffff'); K.line([(-5.4,-7),(-5,-7.4),(0,-8),(5,-7.0),(5.6,-6.4)],.6)
    m.decals.append(dict(o=c+R@V(0,0,0),R=R,prims=p,draw=dr,obj=tag,mats=[CRD],far=60*k,sc=k)); m.box(o+R@V(0,-3,-.4)*k,R,(2.2*k,8*k,.8*k),.6*k,BRSS,tag,'st',None,0)
def tome(m,o,R,op=0.,k=1.,tag='bk',c=INKR,web=0,t=1.):
    """the book. o = middle of its spine's underside, lying down; op 0..1 the lid (left side) swings over"""
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; w,h_,th=22,30,8*t; m.box(f(w*.5,1.2,0),R,(w*.5+1.4,1.2,h_*.5+1.4)*np.array(k),.8*k,c,tag,'u',None,0); m.box(f(w*.5-.4,2.2+th*.5,0),R,(w*.5-.6,th*.5,h_*.5)*np.array(k),.5*k,CRD,tag,'p',None,0); [m.world([f(w-.9,3.4+j*th/5,-h_*.5),f(w-.9,3.4+j*th/5,h_*.5)],.5,2) for j in range(5)]
    a=op*180; A=R@rot(0,0,0)@np.array([[math.cos(math.radians(a)),-math.sin(math.radians(a)),0],[math.sin(math.radians(a)),math.cos(math.radians(a)),0],[0,0,1]]).astype(float); hv=o+R@V(0,3.2+th,0)*k if op<.02 else o+R@V(0,(3.2+th)*(1-op)+2.2*op,0)*k; m.box(hv+A@V(w*.5,0,0)*k,A,(w*.5+1.4,1.2,h_*.5+1.4)*np.array(k),.8*k,c,tag,'l',None,0); m.cone(f(-.6,th*.5+2,-h_*.5-1),f(-.6,th*.5+2,h_*.5+1),(th*.5+2.4)*k,(th*.5+2.4)*k,c,tag,'s',None,0,.5,1,R[:,1],cap=.6*k)
    [m.cone(f(-.9,th*.5+2,z-1),f(-.9,th*.5+2,z+1),(th*.5+3)*k,(th*.5+3)*k,BLT,tag,('r',z),None,0,.5,1,R[:,1],cap=.4*k) for z in(-9,9)]
    if op<.02: m.cone(f(w*.5,th+4,0),f(w*.5,th+4.9,0),5*k,5*k,BLT,tag,'m',None,0,cap=.3*k)
    return A
def trolley(m,o,yaw=0,k=1.,tilt=0,g=0,load=1,tag='tr',roll=0):
    """two shelves on four castors. it has seen worse"""
    R=rot(yaw,tilt,roll); o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; [m.box(f(0,y,0),R,(17*k,1.8*k,34*k),1*k,BTS,tag,('d',y),None,0) for y in(16,48,80)]
    for x in(-15.4,15.4):
        for z in(-32,32): m.cone(f(x,10,z),f(x,88,z),1.8*k,1.8*k,BLT,tag,('p',x,z),None,0); m.cone(f(x-1.6,5,z),f(x+1.6,5,z),5*k,5*k,WHL,tag,('w',x,z),None,0,cap=.8*k)
    m.cone(f(-15.4,92,34),f(15.4,92,34),2.2*k,2.2*k,WHL,tag,'h',None,0); [m.cone(f(x,82,33),f(x,92,34),1.6*k,1.6*k,BLT,tag,('q',x),None,0) for x in(-15.4,15.4)]
    if load:
        rng=np.random.default_rng(5); cs=(INKR,GLB,BLT,LMPG,COT,TG2,CDGD,SKT)
        for y0,n in((17.8,9),(49.8,9),(81.8,0 if load==1 else 7)):
            z=-30 if y0<80 else -4
            if y0>80: n=min(n,5)
            for i in range(n): t=rng.uniform(2.2,3.8); h_=rng.uniform(9,12.6); m.box(f(rng.uniform(-1,1),y0+h_,z+t),R,(9*k,h_*k,t*.94*k),.6*k,cs[(i*3+n)%8],tag+'b',('b',y0,i),None,0); z+=t*2
    return f,R
if __name__=='__main__':
    import cv2; cam=Cam((40,150,560),(0,130,0),46); im=np.full((H,W,3),(92,84,128),np.uint8); m=Mod(); I=np.eye(3)
    if len(sys.argv)>1:
        for i,fn in enumerate((bust,globe,lampg,bowl,cardhead)): plinth(m,-190+i*70,-20); fn(m,(-190+i*70,92,-20),rot(8),1.1)
        trolley(m,(160,0,0),40); tome(m,(-100,0,130),rot(20),0,2.); tome(m,(20,0,130),rot(0),1.,2.); cam=Cam((40,220,560),(0,90,0),46)
    else: mounted(m,dict(o=(-120,0,0),yaw=62,ph=.30,g=4,neck=-6),dict(lean=16)); rider(dict(root=(130,102,20),Rh=(80,120,50),Lh=(176,170,40),Lk='open',Lf=(0,1,.2),Lp=(0,0,1),Ra=(116,20,34),La=(146,20,26)),m,'r2'); girl(gplace({},210,60,-20),m,'gg')
    im=show(im,m,cam,LL(nosh=NRM,norim=NRM)); cv2.imwrite('/tmp/od2.jpg' if len(sys.argv)<2 else '/tmp/od3.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
