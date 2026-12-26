"""episode four: the big one from the back table, what he turns into, and who comes to eat him"""
from cast4 import *
CRO,CROD,PIG,PIGD,PIGN,BEAK,PWING,PLEG,JERS,JERW,SKB,TBL,TBLL,TRAY,WHITEB,CHEE,KIDA,KIDB,KIDC,SUGR=range(131,151)
PAL.update({CRO:('#e8a848','#a8622e','#ffe0a0'),CROD:('#c97a32','#7e4028',None),PIG:('#8f9cb4','#5a6488',None),PIGD:('#5e6a8a','#3a4264',None),PIGN:('#3f8f7a','#4a3a78',None),BEAK:('#f0a040','#a8603a',None),PWING:('#b4c0d2','#7a86a8',None),PLEG:('#e86a52','#a03a4a',None),JERS:('#c8402e','#7c1f38','#f0805a'),JERW:('#f2e8d4','#a698a4',None),SKB:('#f0b890','#b87a70',None),TBL:('#f4e6c0','#c0a288',None),TBLL:('#7a8696','#4a5470',None),TRAY:('#e8604a','#9a3646',None),WHITEB:('#f8f2e2','#c8b8b0',None),CHEE:('#f2c23c','#b8843a',None),KIDA:('#4f9a8a','#2c5a68',None),KIDB:('#e89a3c','#9a5a3c',None),KIDC:('#8a6ab0','#4e3a78',None),SUGR:('#ffffff','#c8d4e4',None)})
def buzz_(c_):
    def fn(m,h,Rh,lag,ob): g=m.grp(); m.ell(h(0,2.8,-1.6),Rh,(12.5,11.6,12.8),c_,ob('hair'),'cap',g,0); m.box(h(0,-8.2,9.5),Rh,(13,13.0,11.5),5,-1,ob('hair'),'cap',g,1.4,op=1); m.chain([h(-5,10,8.6),h(0,13.4,8.4),h(5,10.6,8.8)],[2.2,3.4,1.6],c_,ob('hair'),'q',None,0)
    return fn
def bigface(K,f):
    [K.fill([(s*(6.6+dx)+math.cos(a)*.42,-8.0+dy+math.sin(a)*.42) for a in np.linspace(0,5.4,7)],'#b06a4a') for s in(-1,1) for dx,dy in((-1.4,.5),(0,-.4),(1.3,.6))]; face(K,{**dict(iris=('#5a9a6a','#2f6a48','#1c4030')),**f}); K.line([(3.4,2.4),(5.2,3.2)],.9,c=None) if 0 else None
def bigfront(K): K.fill([(-17,-3,1),(17,-3,1),(17,-9,1),(-17,-9,1)],'#f2e8d4'); K.fill([(-6,14,1),(6,14,1),(0,8.4,1)],'#f0b890'); K.line([(-6,14),(0,8.4),(6,14)],.6); K.line([(-17,-3),(17,-3)],.5,taper=False); K.line([(-17,-9),(17,-9)],.5,taper=False)
def belly(m,d): c,ob=d['c'],d['ob']; g=m.grp(); m.ell(c(0,-9,3),d['Rc'],(16.4,14.2,13.2),JERS,ob('jack'),'t2',g,0); m.cone(c(0,-20,1),c(0,-22,1),14,13.4,JERS,ob('jack'),'t2',g,3,1,.86,d['Rc'][:,2],cap=1.5)
BIGK=dict(facefn=bigface,hair=buzz_(HAIRR),front=bigfront,noscarf=1,extra=belly,mats={SKIN:SKB,JACK:JERS,TRIM:JERW,GLOVE:SKB,PANT:PIGD,SHOE:JERW,SOLE:CAP2,EARIN:SAUS})
def bigkid(m,p,tag='bk',k=1.34):
    i0=m.snap(); q=dict(p,tin=0); r=q.get('root',(0,72,0)); _,o=boy(q,m,tag,dict(BIGK)); rescale(m,i0,k,(r[0],0,r[2])); o['k']=k; return o
KIDS=[dict(WOMAN,mats={**WOMAN['mats'],JACK:KIDA,TRIM:KIDA},front=plain('#4f9a8a','#f2e8d4'),hair=longhair(CAP2,.6)),dict(OLDM,facefn=None,hair=buzz_(HAIRB),front=plain('#e89a3c','#f2e8d4'),mats={SKIN:SKD,JACK:KIDB,TRIM:KIDB,GLOVE:SKD,PANT:COATB,SHOE:JERW,SOLE:CAP2,EARIN:SKD}),dict(GIRL,mats={**GIRL['mats'],JACK:KIDC,TRIM:KIDC,SKIN:SKM,GLOVE:SKM},front=plain('#8a6ab0','#f2e8d4'),hair=longhair(HAIRR,.8)),dict(OLDM,facefn=None,hair=buzz_(CAP2),front=plain('#d85a7c','#f2e8d4'),mats={SKIN:SKM,JACK:DRESS,TRIM:DRESS,GLOVE:SKM,PANT:COATG,SHOE:JERW,SOLE:CAP2,EARIN:SAUS})]
def kid(m,i,p,tag,k=.92): return folk(m,KIDS[i%4],p,tag,k)
# ------------------------------------------------ what she had baked
def crescent(m,o,R,k=1.,bend=1.,sq=1.,tag='cr',bites=(),n=9,flake=0):
    """a croissant on end: horns down, the middle on top. bites: angles (degrees from the top) where somebody has been"""
    o=V(o); f=lambda x,y,z=0:o+R@(V(x,y*sq,z)*k); C_=[]; n=7 if n==9 else n; T_=np.linspace(-1,1,n); A=1.62*bend; ctr=lambda t:(math.sin(t*A)*(33-3*abs(t)),math.cos(t*A)*32-13)
    order=sorted(range(n),key=lambda i:-abs(T_[i]))           # the middle roll lies on top
    for i in order:
        t=T_[i]; a=t*A; x,y=ctr(t); r_=(20.5*(1-abs(t)**1.9*.74)); d=V(math.cos(a),-math.sin(a),0); s_=0 if t==0 else (1 if t>0 else -1); w=(8.6-2.2*abs(t))*(1.0 if n==7 else 1.5)
        if any(abs(math.degrees(a)-b)<11 for b in bites): r_*=.45
        p=f(x,y,2.4*(1-abs(t))); m.cone(p-R@d*w*k,p+R@d*w*k,r_*k*(1. if s_<=0 else 1.10) if s_ else r_*k,r_*k*(1. if s_>=0 else 1.10) if s_ else r_*k,CRO,tag,i,None,0,1,.84,R[:,2],cap=r_*.52*k); C_.append((p,r_*k))
        if n==7 and s_: q=p-R@d*w*1.05*k*s_; m.cone(q-R@d*1.0*k,q+R@d*1.0*k,r_*k*1.10,r_*k*1.10,CROD,tag,('d',i),None,0,1,.80,R[:,2],cap=.9*k)
    if n==7:
        def ridges(K):
            for t0,wd in((-.86,2.4),(-.62,3.0),(-.40,3.4),(-.20,3.0),(.20,3.0),(.40,3.4),(.62,3.0),(.86,2.4)):
                s_=1 if t0>0 else -1; r_=20.5*(1-abs(t0)**1.9*.74); P=[]
                for q,side in [(v,1) for v in np.linspace(-1,1,6)]+[(v,-1) for v in np.linspace(1,-1,6)]:
                    a=t0*A+s_*(.10*q)+(side*wd*(1-q*q)*.5+.0)/33.; rr=33-3*abs(t0)+r_*.98*q; P.append((math.sin(a)*rr,(math.cos(a)*rr-13)*sq))
                K.fill(P,'#c67a35')
            for t0 in(-.51,-.30,.30,.51): r_=20.5*(1-abs(t0)**1.9*.74); K.fill([(math.sin(t0*A+u)*(33+r_*v),(math.cos(t0*A+u)*(33+r_*v)-13)*sq) for u,v in((-.05,.30),(-.02,.62),(.05,.66),(.06,.34))],'#f7d08a')
        m.decals.append(dict(o=o,R=R,prims=[],draw=ridges,obj=tag,mats=[CRO],shade=(.72,.58,.62),far=60*k,sc=k))
    for s in(-1,1): x,y=ctr(s*1.0); m.cone(f(x,y),f(x-s*9,y-9),6.4*k,2.2*k,CRO,tag,('h',s),None,0,1,.9,R[:,2],cap=2*k)
    return f,C_
def croboy(p={},m=None,tag='cr'):
    """the big one, golden brown"""
    q=dict(root=(0,76,0),R=(0,0,0),k=1.25,bend=1.,sq=1.,Rh=(-58,70,16),Lh=(58,70,16),Rk='open',Lk='open',Ra=(-14,10,0),La=(14,10,0),Rft=(-14,0,0),Lft=(14,0,0),Rkn=(-.4,.2,1),Lkn=(.4,.2,1),face={},bites=()); q.update(p); m=m or Mod(); o=V(q['root']); R=rot(*q['R']); k=q['k']; f,C_=crescent(m,o,R,k,q['bend'],q['sq'],tag,q['bites']); mid=f(0,17,0); ip=[i for i,c in enumerate(m.P)][-2:]
    m.decals.append(dict(o=mid,R=R,prims=[],draw=lambda K,fc=q['face']:croface(K,fc),obj=tag,mats=[CRO,CROD],shade=(.76,.64,.66),far=40,sc=1.22*k))
    for i,(x0,y0,z0,l) in enumerate(((0,30,5,13),(-5,29,4,8),(5,29,4,8))): m.chain([f(x0,y0-3,z0),f(x0*1.1,y0+l*.55,z0+2),f(x0*1.3+2,y0+l,z0+7)],[4.4*k,3.6*k,1.0*k],HAIRR,tag+'qf',i,None,0)   # his own quiff stays on
    for s,S in((-1,'R'),(1,'L')):                              # legs in his own trousers, small arms
        hp=f(s*7,-4,0); an=V(q[S+'a']); kn=ik(hp,an,25*k,24*k,R@V(q[S+'kn'])); g=m.grp(); m.cone(hp,kn,8.6*k*.8,6.4*k*.8,PIGD,tag+'p','t'+S,g,3); m.cone(kn,an+V(0,5,0),6.0*k*.8,6.2*k*.8,PIGD,tag+'p','t'+S,g,2,cap=1.2,mat2=DARK); F=rot(*q[S+'ft']); fz=lambda x,y,z:an+F@(V(x,y,z)*1.25); o_=tag+'s'+S; m.box(fz(0,-6.0,4),F,(7.4,2.2,16),2,CAP2,o_,'s',None,0); m.cone(fz(0,-2.4,-2.6),fz(0,-3,12),7,6.4,JERW,o_,'u',(g3:=m.grp()),0,1.06,1,F[:,1]); m.cone(fz(0,-1,-3),fz(0,6,-2.6),6.4,6.6,JERW,o_,'u',g3,1.5,cap=1.2,mat2=DARK)
        sh=f(s*24,8,8); wr=V(q[S+'h']); el=ik(sh,wr,20*k*.8,19*k*.8,(s*.8,-.4,-.4)); m.cone(sh,el,5.4,4.6,CRO,tag+'a'+S,'u',(ga:=m.grp()),2); m.cone(el,wr,4.6,3.8,CRO,tag+'a'+S,'u',ga,2); hand(m,wr,nz(wr-el),(0,0,-1) if q[S+'k']=='open' else (0,-1,0),1 if S=='R' else -1,q[S+'k'],tag+'h'+S,g_mat=CRO,skin=CRO,sc=1.35)
    return m,dict(mid=mid,R=R,f=f)
def croface(K,f): face(K,{**dict(iris=('#5a9a6a','#2f6a48','#1c4030')),**f})
# ------------------------------------------------ they come for the crumbs
def pigeon(m,o,yaw=0,k=1.,flap=None,step=0.,bob=0.,look_=0,peck=0.,pitch=0.,tag='pg',mat=PIG,head=1,pup=(0,0),boss=0,wide=1.):
    """flap: None = walking, else -1..1. peck: 0..1. look_: the head's own yaw"""
    R=rot(yaw,pitch); o=V(o); f=lambda x,y,z:o+R@(V(x,y,z)*k); i0=m.snap(); g=m.grp(); up=13 if flap is None else 0; b=f(0,up,0); Rb=R@rot(0,-14 if flap is None else 4,0); m.ell(b,Rb,(7.6*wide*k,7.2*k,11.5*k),mat,tag,'b',g,0); hz=8.5+bob*3+peck*5; hy=up+13.5-peck*17 if flap is None else 6; nk=f(0,hy-5,hz-1.5); m.cone(f(0,up+3,6),nk,6.0*k,4.6*k,PIGN if mat==PIG else mat,tag,'n',None,0); Rh=R@rot(look_,(14 if flap is None else 0)+peck*50); hd=f(0,hy,hz); m.ell(hd,Rh,(5.0*k,5.0*k,5.4*k),mat,tag+'h','h',None,0); i=len(m.P)-1
    m.cone(hd+Rh@V(0,-.8,4.6)*k,hd+Rh@V(0,-1.8,10)*k,1.7*k,.5*k,BEAK,tag+'h','bk',None,0)
    m.decals.append(dict(o=hd,R=Rh@rot(0,0,0),prims=[i],draw=lambda K:None,obj=tag+'h',mats=[mat],far=2))
    for s in(-1,1): e=hd+Rh@V(s*4.0,1.0,2.6)*k; m.ell(e,Rh@rot(s*58),(2.5*k,2.6*k,1.2*k),FOAM,tag+'h',('e',s),None,0); m.ell(e+Rh@(rot(s*58)@V(pup[0]*.6,pup[1]*.6,1.0))*k,Rh,(1.1*k,1.2*k,1.0*k),CAP2,tag+'h',('p',s),None,0)
    if boss: m.chain([hd+Rh@V(0,4,0)*k,hd+Rh@V(0,9,-1)*k,hd+Rh@V(2,12,-4)*k],[1.2*k,1.4*k,.6*k],PIGD,tag+'h','q',None,0); m.chain([hd+Rh@V(-5,3.4,4)*k,hd+Rh@V(0,2.4,6)*k,hd+Rh@V(5,3.4,4)*k],[.9*k]*3,CAP2,tag+'h','w',None,0)
    m.box(b+Rb@V(0,1.2,-14)*k,Rb@rot(0,-6,0),(4.6*k,1.2*k,7.4*k),.9*k,PIGD if mat==PIG else mat,tag,'t',None,0)
    if flap is None:
        for s in(-1,1): m.ell(b+Rb@V(s*6.6*wide,1.4,-2.6)*k,Rb@rot(0,-6,0),(2.4*k,5.4*k,10.4*k),PWING if mat==PIG else mat,tag+'w%d'%s,'w',None,0); ph=step+(0 if s<0 else math.pi); lz=math.sin(ph)*5; ly=max(0,math.cos(ph))*4; m.chain([f(s*3.2,7,0),f(s*3.2,3.4+ly*.5,lz*.6-1),f(s*3.2,.8+ly,lz)],[1.0*k]*3,PLEG,tag+'l%d'%s,'l',None,0); [m.cone(f(s*3.2,.7+ly,lz),f(s*3.2+dx,.7+ly*.8,lz+4.4),.8*k,.5*k,PLEG,tag+'l%d'%s,('z',dx),None,0) for dx in(-2,1.8)]
    else:
        for s in(-1,1): a=flap*62; Rw=Rb@rot(0,0,s*a); c1=b+Rb@V(s*5.6,4,1)*k; m.ell(c1+Rw@V(s*9,0,0)*k,Rw,(10*k,1.5*k,7.2*k),PWING if mat==PIG else mat,tag+'w%d'%s,'w',None,0); Rv=Rb@rot(s*14,0,s*(a*1.3-flap*20)); m.ell(c1+Rw@V(s*18,0,0)*k+Rv@V(s*7,0,-2)*k,Rv,(9.4*k,1.2*k,5.6*k),PIGD if mat==PIG else mat,tag+'w%d'%s,'w2',None,0)
    return hd
def pigcro(m,o,yaw=0,k=1.,flap=0.,tag='pc',look_=0,pup=(0,0),roll=0.):
    """a pigeon that has eaten her croissant"""
    R=rot(yaw,0,roll); o=V(o); f,_=crescent(m,o,R@rot(0,0,0),.36*k,1.,1.,tag,n=5); Rh=R@rot(look_); hd=o+R@V(0,11,3)*k; m.ell(hd,Rh,(5*k,5*k,5.4*k),PIG,tag+'h','h',None,0); m.cone(hd+Rh@V(0,-.8,4.6)*k,hd+Rh@V(0,-1.8,10)*k,1.7*k,.5*k,BEAK,tag+'h','bk',None,0)
    for s in(-1,1):
        e=hd+Rh@V(s*4.0,1.0,2.6)*k; m.ell(e,Rh@rot(s*50),(2.8*k,3.0*k,1.2*k),FOAM,tag+'h',('e',s),None,0); m.ell(e+Rh@(rot(s*50)@V(pup[0]*.6,pup[1]*.6,1.1))*k,Rh,(1.1*k,1.2*k,1.0*k),CAP2,tag+'h',('p',s),None,0)
        a=flap*60; Rw=R@rot(0,0,s*a); m.ell(o+R@V(s*7,4,-3)*k+Rw@V(s*8,0,0)*k,Rw,(9*k,1.3*k,5.6*k),PWING,tag+'w%d'%s,'w',None,0)
    return hd
# ------------------------------------------------ tables, trays, and the saddest sandwich in the world
def table(m,x,z,yaw=0,L=110,tag='tb'):
    R=rot(yaw); f=lambda a,b,c:V(x,0,z)+R@V(a,b,c); m.box(f(0,60,0),R,(L,2.6,26),1.8,TBL,tag,'t',None,0); m.box(f(0,57,0),R,(L-3,1.4,24),1,TBLL,tag,'u',None,0); [m.cone(f(sx*(L-16),58,sz*16),f(sx*(L-12),0,sz*20),2.2,2.2,TBLL,tag,('l',sx,sz),None,0) for sx in(-1,1) for sz in(-1,1)]
    for sz in(-1,1): m.box(f(0,34,sz*46),R,(L-6,2.4,9),1.6,WOOD,tag+'b%d'%sz,'s',None,0); [m.box(f(sx*(L-26),16,sz*46),R,(3,16,8),1,TBLL,tag+'b%d'%sz,sx,None,0) for sx in(-1,1)]
def sandwich(m,o,R=None,k=1.,half=0,tag='sw',droop=0):
    R=np.eye(3) if R is None else R; o=V(o); f=lambda x,y,z:o+R@(V(x,y,z)*k); w=11 if not half else 5.5; m.box(f(0,1.6,0),R,(w*k,1.6*k,9.5*k),1.2*k,WHITEB,tag,'a',None,0); m.box(f(.4,3.9,.5),R,(w*k*.96,.55*k,9.2*k),.4*k,CHEE,tag,'c',None,0); m.box(f(0,6.0,0),R@rot(0,2,-3),(w*k,1.6*k,9.5*k),1.2*k,WHITEB,tag,'b',None,0)
def tray(m,o,R=None,k=1.,tag='ty'): R=np.eye(3) if R is None else R; m.box(V(o),R,(20*k,1.3*k,14*k),1.1*k,TRAY,tag,'t',None,0)
