"""OVERDUE 8: the wolf. he has worn it for ninety-nine years and it suits him. there is jam on his nose"""
from od6 import *
WLF,WLFD,WLFL,GWN,GWND,FRL,RBNP,JAM,JAML,SPC,WTNG,WNOS,WEYE,WIRI,ANT,WSP,WSPD,WNG,BRDW,CRST=range(200,220)
ODP8={WLF:('#6d7496','#3a3f66','#98a0c0'),WLFD:('#4c5276','#2a2c50',None),WLFL:('#cfcadc','#8f89ae','#ece8f2'),GWN:('#a9cdea','#6b86bc','#d2e8f6'),GWND:('#7fa6d0','#50689e',None),FRL:('#fbf3e2','#bdaec4',None),RBNP:('#f08aa4','#a84c7c',None),JAM:('#d61f3e','#8e0f3a','#ff6a74'),JAML:('#ff9aa0','#ff9aa0',None),SPC:('#e8b84a','#9a6a34',None),WTNG:('#f07a8a','#b04868','#ffb0b4'),WNOS:('#1c1630','#120e22',None),WEYE:('#fdf8ea','#cfc4d4',None),WIRI:('#e8a22c','#b06a1c',None),ANT:('#2a1c34','#160e20','#5a4668'),WSP:('#f2b82c','#a86c28','#ffe07a'),WSPD:('#2c2030','#181020',None),WNG:('#dceaf4','#a4b4d0',None),BRDW:('#f2d8a4','#b48a68','#fff0cc'),CRST:('#b8743c','#74422e','#d8985c')}
for d,(a,b) in((PALO,(None,None)),(PALN,((.94,.90,1.0),(.84,.80,1.0))),(PALD,((.88,.94,1.08),(.70,.78,1.04))),(PALG,((1.04,.98,.86),(.92,.80,.86)))): d.update(tint(ODP8,a,b) if a else ODP8)
for d in(PALN,PALD,PALG): d[JAM]=ODP8[JAM]; d[JAML]=ODP8[JAML]
WQ=dict(root=(0,94,0),pel=(0,0,0),che=(0,8,0),hea=(0,0,0),neck=(0,0,0),Rh=(-46,86,26),Lh=(46,86,26),Rk='relax',Lk='relax',Rf=(0,-1,.2),Lf=(0,-1,.2),Rp=(1,0,.1),Lp=(-1,0,.1),Rel=(-1,-.3,-.5),Lel=(1,-.3,-.5),Ra=(-17,17,2),La=(17,17,2),Rft=(-10,0,0),Lft=(10,0,0),Rkn=(-.2,0,1),Lkn=(.2,0,1),k=1.,g=0,jaw=0.,open=1.,look=(0,0),brow=(0,0),tongue=None,ears=(1.,1.),jam=1.,cap=1.,spec=1,tail=.2,wag=0.,swg=(0,0),pup=1.,teeth=1,smile=0.,eyes=None,drip=1.,lid=0.,crumb=0)
def wpl(p,x=0,z=0,yaw=0,y=0):
    q=dict(p); R=rot(yaw); T=V(x,y,z)
    for a in('root','Rh','Lh','Ra','La'): q[a]=tuple(R@V(q.get(a,WQ[a]))+T)
    for a in('Rf','Rp','Lf','Lp','Rel','Lel','Rkn','Lkn'): q[a]=tuple(R@V(q.get(a,WQ[a])))
    for a in('pel','che','hea','Rft','Lft'): b=q.get(a,WQ[a]); q[a]=(b[0]+yaw,*b[1:])
    return q
def frill(m,P,R,r,n,mat,tag,g=0,op=0,tw=.35):
    """a ruffle round a ring of points"""
    for i,(p,d) in enumerate(P): m.ell(V(p),frame(nz(V(d)),R[:,1]),(r*(.92+.1*(i%2)),r*1.05,r*tw),mat,tag,('r',i),None,0)
def wolf(p={},m=None,tag='wf'):
    """hands and ankles in the world. tongue: points as he sees them from the middle of his head (x to his left, y up, z along the snout)"""
    q={**WQ,**p}; m=m or Mod(); k=q['k']; rt=V(q['root']); Rp=rot(*q['pel']); Rc=rot(*(np.array(q['che'],float))); Rh=rot(*q['hea']); G_=q['g']; w=lambda i,a=1.:math.sin(G_*.4-i*.9)*a; r=lambda x,y,z:rt+Rp@V(x,y,z)*k; c=lambda x,y,z:rt+Rp@V(0,6,0)*k+Rc@V(x,y,z)*k
    # the nightgown. it was grandmother's
    ob=tag+'c'; g=m.grp(); sw=V(q['swg'][0],0,q['swg'][1])*k; hem=r(0,-60,2)+sw; m.cone(c(0,0,0),c(0,42,0),23*k,24.5*k,GWN,ob,'g',g,0,1,.80,Rc[:,2]); m.ell(c(0,43,-1),Rc,np.array((30,17,20))*k,GWN,ob,'g',g,9*k); m.cone(hem,c(0,4,0),35*k,23.4*k,GWN,ob,'g',g,8*k,1,.84,Rp[:,2],cap=2*k)
    Dw=nz(hem-c(0,4,0)); H_=frame(-Dw,Rp[:,2]); n=15
    for i in range(n): a=i/n*6.283; u=H_@V(math.sin(a),0,math.cos(a)*.84); m.ell(hem+u*33.5*k+Dw*(3+1.3*math.sin(i*2.2+G_*.3))*k,frame(-Dw,u),(8.0*k,6.4*k,2.6*k),FRL,ob+'h',('h',i),None,0)
    for j in(0,1): m.world([hem+H_@V(math.sin(a)*(34.6-1.6*j),0,math.cos(a)*.84*(34.6-1.6*j))*k-Dw*(9+4*j)*k for a in np.linspace(-1.9,1.9,34)],1.1,1.6) if 0 else None
    # a yoke with little pleats, a bow
    m.box(c(0,45,18.4),Rc@rot(0,-12,0),np.array((14.5,9.5,2.2))*k,2*k,FRL,ob,'y',None,0); [m.world([c(x,52,20.6-.2*abs(x)),c(x,38,21.6-.2*abs(x))],.8,2.2) for x in(-9,-4.6,4.6,9)]
    bw=c(0,53.6,20.4); [m.ell(bw+Rc@V(s*7.4,.6+w(s,.6),0)*k,Rc@rot(0,0,s*22),np.array((7.4,4.8,2.4))*k,RBNP,ob+'b',('b',s),None,0) for s in(-1,1)]; [m.chain([bw,bw+Rc@V(s*4,-8,2)*k,bw+Rc@V(s*6+w(s+3,1.4),-17,1.5)*k],[2.4*k,2.6*k,2.8*k],RBNP,ob+'b',('t',s),None,0,1,.35,Rc[:,2]) for s in(-1,1)]; m.ell(bw,Rc,np.array((2.8,2.8,2.4))*k,RBNP,ob+'b','k',None,0)
    # neck and collar
    nb=c(0,52,2); hc=nb+Rc@V(0,14,9)*k+V(q['neck'])*k+Rh@V(0,9,5)*k; h=lambda x,y,z:hc+Rh@V(x,y,z)*k; g=m.grp(); m.cone(c(0,46,-1),h(0,-2,-9),15.5*k,14.5*k,WLF,tag+'n','n',g,0); [m.cone(nb+Rc@V(s*8,3+3*j,10-2*j)*k,nb+Rc@V(s*(13+2*j),-8+3*j,14-2*j)*k,5.4*k,.7*k,WLFL,tag+'n',('t',s,j),None,0,1,.5,Rc[:,2]) for s in(-1,1) for j in(0,1)]; m.cone(nb+Rc@V(0,4,12)*k,nb+Rc@V(0,-9,17)*k,6*k,.7*k,WLFL,tag+'n','t0',None,0,1,.5,Rc[:,2])
    # head
    gh=m.grp(); oh=tag+'h'; hp=[m.ell(h(0,2,-2),Rh,np.array((21,19,19.5))*k,WLF,oh,'h',gh,0),m.cone(h(0,-3,12),h(0,-5.4,44),12.6*k,7.6*k,WLF,oh,'h',gh,7*k,1,.84,Rh[:,1]),m.ell(h(0,-4.8,46),Rh,np.array((8.4,7.4,7))*k,WLF,oh,'h',gh,4*k)]
    for s in(-1,1):
        m.cone(h(s*15,-6,2),h(s*31,-13+w(s,1),-4),9.4*k,.8*k,WLFL,oh+'ck',(s,0),None,0,1,.5,Rh[:,2]); m.cone(h(s*14,-12,2),h(s*23,-25+w(s+2,1),0),8.6*k,.8*k,WLFL,oh+'ck',(s,1),None,0,1,.5,Rh[:,2]); m.cone(h(s*17,1,0),h(s*33,-1+w(s+4,1),-5),7.8*k,.8*k,WLFL,oh+'ck',(s,2),None,0,1,.5,Rh[:,2])
    m.ell(h(0,.6,51),Rh,np.array((6.6,5.2,5.2))*k,WNOS,oh,'no',None,0)
    # the jaw
    ja=q['jaw']; J=Rh@rot(0,3+36*ja,0); jb=h(0,-11.5,8); j=lambda x,y,z:jb+J@V(x,y,z)*k; m.cone(j(0,-1,2),j(0,-.4,32),9.6*k,6.2*k,WLFL,oh+'j','j',None,0,1,.56,J[:,1])
    if ja>.10: m.cone(j(0,2.6,3),j(0,2.6,30),7.6*k,4.6*k,WTNG if q['tongue'] is None else WNOS,oh+'j','m',None,0,1,.3,J[:,1])
    if q['teeth'] and (ja>.10 or q['smile']>.1): [m.cone(h(s*(9.4-.13*z),-9.2,z),h(s*(9.8-.13*z),-9.2-l,z+.6),1.9*k,.3*k,FRL,oh+'z',(s,z),None,0) for s in(-1,1) for z,l in((14,3.6),(21,3.6),(28,4),(36,6.4))]; [m.cone(j(s*6.6,2,24),j(s*7,8.4,25),1.9*k,.3*k,FRL,oh+'z',('u',s),None,0) for s in(-1,1)] if ja>.1 else None
    if q['tongue'] is not None:
        T_=[h(*u) for u in q['tongue']]; T_=[j(0,3,14)]+T_ if len(T_)<9 else T_; n=len(T_); m.chain(T_,[(5.6+1.6*math.sin(math.pi*min(1.,i/(n-1.)))) *k if i<n-1 else 4.6*k for i in range(n)],WTNG,oh+'t','t',None,0,1.,.46,Rh[:,1])
    # what he thinks of it
    op=q['open']; lx,ly=q['look']; bi,bo=q['brow']; ps=q['pup']
    for s in(-1,1):
        e=h(s*8.6,10.5,14.5); Re=Rh@rot(s*13,-10,0); sh_=0 if q['eyes']!='zu' else 1
        if sh_: m.world([e+Re@V(x*k,(2.6-.10*x*x)*k*(1 if q.get('happy') else -1),6.6*k) for x in np.linspace(-6,6,9)],2.2,1.); m.ell(e,Re,np.array((8.2,8.6,6.2))*k,WLF,oh+'e%d'%s,'w',None,0)
        else:
            pi_=m.ell(e,Re,np.array((8.6,9.6*max(op,.2),6.6))*k,WEYE,oh+'e%d'%s,'w',None,0); X=(lx*4.4-s*.5,ly*4.2)
            def ey9(K,X=X): ci=lambda x,y,r_,c_,q_=1.:K.fill([(x+math.cos(a)*r_,y+math.sin(a)*r_*q_) for a in np.linspace(0,6.283,19)[:-1]],c_); ci(X[0],X[1],4.5*(.72+.28*ps),'#e8a22c',1.08); ci(X[0],X[1],4.5*(.72+.28*ps)-.9,'#c47a1e',1.08) if 0 else None; ci(X[0],X[1],2.7*ps,'#140e20',1.2); ci(X[0]-1.5,X[1]+2.0,1.25,'#ffffff')
            m.decals.append(dict(o=e,R=Re,prims=[pi_],draw=ey9,obj=oh+'e%d'%s,mats=[WEYE],shade=(.80,.74,.84),sc=k))
            op<.92 and m.ell(e+Re@V(0,(3.2+7*op),.4)*k,Re,np.array((9.2,6.4,7.2))*k,WLF,oh+'l%d'%s,'l',None,0)
        m.box(h(s*9.6,20.2+3.6*(bi+bo)/2.,17.5),Rh@rot(s*14,-14,s*(-13*(bi-bo)-6)),np.array((7.6,2.6,3.2))*k,2.1*k,WLFD,oh+'b',s,None,0)
        if q['spec']: a_=h(s*9.6,8.6,24.0); m.chain([a_+Rh@rot(s*10,-22,0)@V(math.cos(a)*9.8*k,math.sin(a)*9.8*k,0) for a in np.linspace(0,6.283,15)],[.85*k]*15,SPC,oh+'sp',('r',s),None,0); s>0 and m.chain([h(-1.4,8.4,26.4),h(0,9.8,27),h(1.4,8.4,26.4)],[.85*k]*3,SPC,oh+'sp','m',None,0); m.cone(h(s*19.,9,21),h(s*20.4,9.,4),.8*k,.8*k,SPC,oh+'sp',('a',s),None,0)
        E_=q['ears'][0 if s<0 else 1]; a=h(s*13.5,18,-6); tp=h(s*(20+13*(1-E_)),25+25*E_,-8-10*(1-E_)); m.cone(a,tp,10.4*k,1.2*k,WLF,oh+'er%d'%s,'o',None,0,1.,.42,Rh[:,2]); m.cone(a+Rh@V(0,3,3.6)*k,a+(tp-a)*.8+Rh@V(0,0,2.6)*k,6.4*k,.8*k,WTNG,oh+'er%d'%s,'i',None,0,1.,.3,Rh[:,2])
    if q['cap']>0:
        cy=16+(1-q['cap'])*0; Rk_=Rh@rot(0,-10,0); m.ell(h(0,cy+8,-9),Rk_,np.array((20,14.5,18.5))*k,FRL,tag+'cap','c',None,0); N_=13
        for i in range(N_): a=i/N_*6.283; u=Rk_@V(math.sin(a),0,math.cos(a)); m.ell(h(0,cy,-7)+u*V(1,1,1)*20.5*k,frame(Rk_@V(0,1,0)+u*.9,u),(6.6*k,5.4*k,2.4*k),FRL,tag+'cap',('f',i),None,0)
        [m.ell(h(0,cy+3.4,-8)+Rk_@V(s*6.2,2.6,20.6)*k,Rk_@rot(0,0,s*26),np.array((5.4,3.4,2))*k,RBNP,tag+'cap',('b',s),None,0) for s in(-1,1)]; m.ell(h(0,cy+3.4,-8)+Rk_@V(0,2,21.4)*k,Rk_,(2.2*k,)*3,RBNP,tag+'cap','k',None,0)
    if q['jam']>0: jam9(m,h,Rh,q['jam']*k,G_,tag+'jm',q['drip'],k)
    # arms: a sleeve with a frill, then a good deal of fur
    for s,S in((-1,'R'),(1,'L')):
        A1,A2=46*k,48*k; sh=c(s*27,45,-1); wr=V(q[S+'h']); el=ik(sh,wr,A1,A2,Rc@V(q[S+'el'])) if 0 else ik(sh,wr,A1,A2,V(q[S+'el'])); u=nz(wr-el); oa=tag+'a'+S; g=m.grp(); m.ell(sh,Rc,np.array((14,14,14))*k,GWN,oa,'u',g,0); e1=sh+(el-sh)*.86; m.cone(sh,e1,13.5*k,13*k,GWN,oa,'u',g,3*k,cap=2*k); F=frame(nz(el-sh),Rc[:,2]); n=8
        for i in range(n): a=i/n*6.283; d_=F@V(math.sin(a),0,math.cos(a)); m.ell(e1+d_*12*k,frame(nz(el-sh),d_),(6*k,4.6*k,2.2*k),FRL,oa,('f',i),None,0)
        g=m.grp(); m.cone(sh+(el-sh)*.7,el,8.6*k,8*k,WLF,oa,'a',g,0); m.cone(el,wr,8.2*k,6.4*k,WLF,oa,'a',g,3*k); [m.cone(el+(wr-el)*t+V(0,0,0),el+(wr-el)*(t-.16)-u*4*k+F[:,2]*-9*k*(1 if s<0 else 1),4.6*k,.6*k,WLFD,oa,('z',t),None,0,1,.5,Rc[:,0]) for t in(.25,.5,.75)]
        hand(m,wr,q[S+'f'],q[S+'p'],1 if s<0 else -1,q[S+'k'],tag+'h'+S,g_mat=WLF,skin=WLFL,sc=2.05*k)
    # legs: only what shows
    for s,S in((-1,'R'),(1,'L')):
        hp_=r(s*10,-14,0); an=V(q[S+'a']); L1,L2=43*k,42*k; kn=ik(hp_,an,L1,L2,V(q[S+'kn'])); F=rot(*q[S+'ft']); f=lambda x,y,z:an+F@V(x,y,z)*k; o=tag+'l'+S; g=m.grp(); m.cone(kn+(an-kn)*.42,f(0,0,-1),8.8*k,7.4*k,WLF,o,'u',g,0); m.box(f(0,-8,9),F,np.array((10.5,7.6,17))*k,5.4*k,WLF,o,'u',g,4*k); [m.ell(f(dx,-9,25+(2 if dx==0 else 0)),F,np.array((4.8,5.6,6.4))*k,WLFL,o,('t',dx),None,0) for dx in(-7.4,0,7.4)]
    if q['tail']>-9:
        T0=r(0,-20,-20); tl=q['tail']; wg=q['wag']*math.sin(G_*1.1); P=[T0+Rp@V(wg*40*t**1.3,(52*tl*t-26*t*(1-abs(tl))+26*t*t*tl),-(54*t-14*t*t))*k for t in np.linspace(0,1,7)]; m.chain(P,[(6+9*math.sin(math.pi*min(1,.1+i/6.*.92)))*k if i<6 else 1.2*k for i in range(7)],WLF,tag+'t','t',None,0); m.chain(P[4:],[12.6*k,10.4*k,.8*k],WLFL,tag+'t','e',None,0)
    return m,dict(h=h,hc=hc,Rh=Rh,c=c,Rc=Rc,r=r,j=j,nose=h(0,3,54),brow=h(0,20,16),hem=hem,sh=c(0,52,0))
def jam9(m,h,Rh,a,g,tag,drip=1.,k=1.):
    """raspberry. it sits on the top of his nose, where no tongue has ever been"""
    gg=m.grp(); m.ell(h(0,5.6,42),Rh,np.array((8.6,4.6,8.6))*a,JAM,tag,'j',gg,0); m.ell(h(-5.6,3.2,45),Rh,np.array((4.6,4.4,5.4))*a,JAM,tag,'j',gg,3*k); m.ell(h(5.8,3.4,40),Rh,np.array((4.8,4.6,6))*a,JAM,tag,'j',gg,3*k); m.ell(h(1.4,8.4,39.4),Rh,np.array((5.4,4.4,5.4))*a,JAM,tag,'j',gg,3*k); m.ell(h(-.6,5.2,48.6),Rh,np.array((5.4,3.2,3.8))*a,JAM,tag,'j',gg,2*k)
    if drip: d=1+.25*math.sin(g*.13); m.cone(h(-8.2,2.4,43),h(-9.6,-11*d,43.4),2.7*a,1.5*a,JAM,tag,'j',gg,2*k); m.ell(h(-9.6,-13*d,43.4),Rh,np.array((2.7,3.6,2.7))*a,JAM,tag,'j',gg,1.6*k); m.cone(h(8.4,2,36),h(9.8,-5.4,36),2.7*a,1.7*a,JAM,tag,'j',gg,2*k); m.ell(h(9.8,-7.2,36),Rh,np.array((2.4,3.,2.4))*a,JAM,tag,'j',gg,1.4*k)
    [m.ell(h(x,y,z),Rh,(r_*a,)*3,JAML,tag,('l',i),None,0) for i,(x,y,z,r_) in enumerate(((-1.6,12.0,42.6,1.5),(3.2,11.8,41.4,.9),(-6.8,7.0,48.0,1.)))]
def wasp(m,o,yaw=0,g=0,k=1.,tag='wp',pit=0,fly=1):
    """not well brought up"""
    R=rot(yaw,pit,0); f=lambda x,y,z:V(o)+R@V(x,y,z)*k; m.ell(f(0,0,5.6),R,np.array((3.2,3.1,3))*k,WSPD,tag,'h',None,0); m.ell(f(0,.2,1.2),R,np.array((3.2,3.4,3.6))*k,WSP,tag,'t',None,0); P=[f(0,-.4,-2.4),f(0,-1.2,-6),f(0,-3.,-10),f(0,-5.2,-13.4)]
    for i,(a,b,ra,rb,c_) in enumerate(((0,1,2.4,4.2,WSP),(1,2,4.2,3.6,WSPD),(2,3,3.6,1.6,WSP))): m.cone(P[a],P[b],ra*k,rb*k,c_,tag,('b',i),None,0)
    m.cone(P[3],f(0,-7,-16.4),1.*k,.2*k,WSPD,tag,'s',None,0)
    for s in(-1,1): m.ell(f(s*2.1,1,7.4),R,np.array((1.5,1.9,1.4))*k,WEYE,tag,('e',s),None,0); m.ell(f(s*2.1,1,8.5),R,np.array((.7,.9,.6))*k,WNOS,tag,('p',s),None,0); a=(70*math.sin(g*2.7+s) if fly else 12); m.ell(f(s*5.4,5.4,-.6),R@rot(s*-24,0,s*(28+a*.5)),np.array((6.4,.5,2.9))*k,WNG,tag,('w',s),None,0); m.box(f(s*2.2,3.4,7.),R@rot(0,0,s*-24),np.array((1.8,.6,.7))*k,.3*k,WSPD,tag,('b',s),None,0); m.world([f(s*1.1,2.6,7.4),f(s*2.4,5.6,9.4),f(s*3.6,6,10.6)],1.4,1.2)
if __name__=='__main__':
    import sys; cam=Cam((0,150,460),(0,112,0),46) if len(sys.argv)<2 else Cam((-60,182,190),(-62,178,0),46); im=olib(cam,.8,0,1.3); m=Mod()
    wolf(wpl(dict(Rh=(-30,120,46),Rk='open',Rf=(.2,.9,.2),Rp=(0,-.2,1),Lh=(50,96,20),Lk='fist',look=(-.3,-.4),brow=(.6,1.2),hea=(26,4,0),che=(8,6,0),g=4),-150,0,16),m); 
    wolf(wpl(dict(jaw=.7,tongue=[(2,-14,40),(10,-14,56),(16,-2,60),(14,10,54)],look=(0,-.5),brow=(1.4,1.4),hea=(-30,0,6),che=(-10,10,0),g=9,pup=.6),30,-20,-10),m,'w2'); wasp(m,(120,190,60),-50,3,1.6); G(m,170,40,-20,face=dict(mouth='flat',look=(-.6,.6),brow=(1.4,.4)),Rh=(-22,104,24),Lh=(24,96,24))
    im=show(im,m,cam,LK(pal=PALN,lw=4.8)); cv2.imwrite('/tmp/a.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
