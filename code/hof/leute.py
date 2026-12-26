"""leute.py: the yard keeper and the boar, for the pen in ../act3. python3 leute.py -> /tmp/leute.jpg
She's done this job for thirty years and nothing impresses her. He's come for his car"""
import sys,os;D_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D_+'/../act3']
from boy import *
import boy as BO
HSK,HAL,HTS,HGR,HBT,HBS,HMT,KH,KB,KM,KZ,KN,KR,KT,BLE,BLD,GLS=range(60,77);HOS=78
PH={HSK:('#c08a6e','#7b4a48','#deb096'),HAL:('#46566a','#242b42',None),HTS:('#a8553a','#5e2c34',None),HGR:('#9a97a0','#514f62','#c9c7d2'),HBT:('#5a3a2e','#2c1c22','#86604a'),HBS:('#2a2430','#161220',None),HMT:('#b9b4a8','#5f5b66','#e8e4da'),
 KH:('#87675f','#46333b',None),KB:('#b89c76','#74604f',None),KM:('#564650','#2a1f28',None),KZ:('#ded4b8','#94866f','#f4eedd'),KN:('#7a5058','#40292f',None),KR:('#3a141e','#260c14',None),KT:('#b5545c','#7c3440',None),BLE:('#8c3b34','#4a1f2a','#c06a56'),BLD:('#5c5a62','#2f2d3a',None),GLS:('#3c5470','#1f2c46','#7f9ab4'),HOS:('#4c5148','#262b30',None)}
def gesicht(K,f):
    """hers: small eyes that have seen it, a big nose, a mouth like a line"""
    op=f.get('open',.6);bi,bo=f.get('brow',(0,0));lx,ly=f.get('look',(0,0));ms=f.get('mouth','flat')
    for s in(-1,1):
        X=lambda P:[(p[0]*s,*p[1:]) for p in P];h=.5+1.9*op;y=-3.1
        K.fill(X([(2.5,y-.2,1),(3.6,y+h*.55),(5.6,y+h*.62),(7.4,y+h*.2,1),(6.6,y-h*.42),(4.2,y-h*.5)]),'#efe8de');K.clip(X([(2.5,y-.2,1),(3.6,y+h*.55),(5.6,y+h*.62),(7.4,y+h*.2,1),(6.6,y-h*.42),(4.2,y-h*.5)]));cx=4.9+lx*s;K.fill(X([(cx+math.cos(a)*1.05,y+.1+ly+math.sin(a)*1.15) for a in np.linspace(0,6.283,15)[:-1]]),'#3a2a24');K.fill([(cx*s-.35+math.cos(a)*.26,y+.6+ly+math.sin(a)*.3) for a in np.linspace(0,6.283,9)[:-1]],'#ffffff');K.end()
        K.fill(X([(2.1,y-.3,1),(3.5,y+h*.6),(5.7,y+h*.72),(8.0,y+h*.3,1),(8.3,y-.3,1),(7.4,y+h*.1),(5.6,y+h*.4),(3.7,y+h*.34)]),'#1a1018');K.line(X([(3.2,y-1.9),(5.2,y-2.5),(7.2,y-1.7)]),.42);K.line(X([(3.6,y-3.0),(5.4,y-3.5),(6.8,y-3.0)]),.28);K.line(X([(8.9,y+.4),(10.2,y+1.0)]),.3);K.line(X([(8.9,y-.5),(10.3,y-.7)]),.3)
        K.fill(X([(1.3,.2+bi,1),(3.0,1.1+bi*.7+bo*.2),(6.0,1.7+bo*.8),(9.0,.9+bo,1),(6.4,3.3+bo*.8),(3.0,2.8+bi*.6+bo*.3),(1.0,1.9+bi,1)]),'#6b6874');K.line(X([(3.0,-9.4),(4.7,-11.2),(4.9,-13.2)]),.42)
    if bi<-.4: K.line([(-.5,.1),(-.7,-1.4)],.36);K.line([(.6,0),(.7,-1.3)],.32)
    for yy in(5.2,6.6): K.line([(-4.4,yy),(0,yy+.4),(4.2,yy-.1)],.28)
    K.line([(1.0,-5.4),(2.4,-8.0),(1.9,-9.3),(0,-9.8),(-1.8,-9.2)],.5);y=-13.2
    if ms=='flat': K.line([(-3.4,y-.2),(-1,y+.1),(1.4,y),(3.6,y-.35)],.62);K.line([(-1.2,y-1.7),(1.1,y-1.7)],.32)
    if ms=='schief': K.line([(-3.2,y-.4),(-.6,y-.2),(1.8,y+.3),(4.0,y+1.3)],.64);K.line([(3.7,y+1.8),(4.3,y+1.2)],.36);K.line([(-1.2,y-1.7),(1.1,y-1.7)],.32)
    if ms=='zu': K.line([(-2.6,y-.1),(0,y+.4),(2.6,y-.2)],.72);K.line([(-1.6,y+1.4),(1.4,y+1.5)],.3);K.line([(-1.5,y-1.3),(1.4,y-1.3)],.3)
    if ms=='zahn': P_=[(-3.6,y+1.0,1),(0,y+1.1),(3.8,y+1.3,1),(3.2,y-1.0),(0,y-1.3),(-3.0,y-1.1)];K.fill(P_,'#efe6d6');K.clip(P_);K.line([(-4,y),(0,y-.1),(4,y+.1)],.32,taper=False);[K.line([(q,y+2),(q,y-2)],.2,taper=False) for q in(-2.2,-.8,.6,2.0)];K.end();K.line([*P_[:3]],.5);K.line([P_[2][:2],P_[3],P_[4],P_[5],P_[0][:2]],.42)
DH=dict(root=(0,84,0),pel=(0,0,0),che=(4,0,0),hea=(2,0,0),Rh=(-32,78,6),Lh=(32,78,6),Rel=(-.6,-.2,-1),Lel=(.6,-.2,-1),Rf=(0,-1,.1),Rp=(1,0,.1),Lf=(0,-1,.1),Lp=(-1,0,.1),Rk='relax',Lk='relax',Ra=(-13,10,0),La=(13,10,0),Rkn=(-.2,0,1),Lkn=(.2,0,1),Rft=(-16,0,0),Lft=(16,0,0),face={})
def hilde(p={},m=None,tag='h'):
    q={**DH,**p};m=m or Mod();ob=lambda n:tag+n;root=V(q['root']);Rp=rot(*q['pel']);Rc=rot(*q['che']);Rh=rot(*q['hea']);waist=root+Rp@V(0,10,0);cc=waist+Rc@V(0,20,1);nb=cc+Rc@V(0,14,-1);hc=nb+Rc@V(0,5,3)+Rh@V(0,11,1.5);h=lambda x,y,z:hc+Rh@V(x,y,z);c=lambda x,y,z:cc+Rc@V(x,y,z);r=lambda x,y,z:root+Rp@V(x,y,z)
    g=m.grp();hp=[m.ell(h(0,0,-.6),Rh,(10.6,11.4,11.6),HSK,ob('head'),'h',g,0),m.box(h(0,-8.6,2.6),Rh,(8.6,6.6,7.2),4.6,HSK,ob('head'),'h',g,4.0,tx=-.10),m.cone(h(0,-3.2,10.4),h(0,-8.0,13.2),1.5,2.4,HSK,ob('head'),'h',g,2.2)];[hp.append(m.ell(h(s*6.0,-7.4,6.2),Rh,(4.4,4.0,3.6),HSK,ob('head'),'h',g,3)) for s in(-1,1)]
    for s in(-1,1): m.ell(h(s*10.9,-3.6,-1.0),Rh@rot(s*24,0,s*-8),(1.7,4.4,2.9),HSK,ob('head'),'e%d'%s,None,0);m.ell(h(s*11.8,-6.4,-.2),Rh,(1.0,1.0,1.0),HMT,ob('head'),'o%d'%s,None,0)
    m.cone(nb+Rc@V(0,-6,-1),h(0,-8,-2.5),6.6,6.2,HSK,ob('neck'),'n',None,0);m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f=q['face']:gesicht(K,f),obj=ob('head'),mats=[HSK,255],shade=(.70,.58,.66)))
    # hair: cropped at the sides, brushed back, a knot
    gh=m.grp();m.ell(h(0,2.8,-2.8),Rh,(11.4,10.6,11.6),HGR,ob('hair'),'cap',gh,0);m.box(h(0,-9.6,8.0),Rh,(13,12.6,9.6),4,-1,ob('hair'),'cap',gh,1.6,op=1)
    for i,x in enumerate((-7,-3.6,0,3.6,7)): lock(m,m.grp(),[h(x,8.0-abs(x)*.25,7.4-abs(x)*.4),h(x*1.05,16.6-abs(x)*.4,3),h(x*.6,9,-11)],3.6,ob('hair'),i,V(0,0,0),tip=.8,mat=HGR)
    m.ell(h(0,7.6,-13.4),Rh,(4.4,4.2,3.8),HGR,ob('hair'),'k',None,0)
    # t-shirt, dungarees
    g=m.grp();tb=[m.box(c(0,1.5,0),Rc,(17.4,13.6,11.0),9.0,HTS,ob('ts'),'t',g,0,tx=.08),m.ell(c(0,-1.5,5.4),Rc,(14.6,9.6,8.4),HTS,ob('ts'),'t',g,4)];g=m.grp();lz=[m.cone(c(0,-9,1.2),r(0,8,1.0),16.6,16.8,HAL,ob('hose'),'b',g,0,1,.80,Rc[:,2],cap=2.0),m.ell(r(0,10,4.6),Rp,(14.6,11.6,11.2),HAL,ob('hose'),'b',g,4),m.ell(r(0,-1,0),Rp,(16.8,11.6,13.0),HAL,ob('hose'),'b',g,4)]
    m.box(c(0,-1.0,9.6),Rc@rot(0,-8,0),(8.4,9.4,3.4),2.0,HAL,ob('latz'),'l',None,0)
    for s in(-1,1): m.chain([c(s*7.2,7.0,12.4),c(s*8.4,12.6,9.6),c(s*9.2,15.8,2),c(s*7.8,13.0,-8.6),c(s*4.0,2,-12.6),c(s*2.4,-8,-13.4)],[1.7]*6,HAL,ob('tr'),s,None,0,1.1,.5,Rc[:,2]);m.ell(c(s*7.2,6.4,13.0),Rc,(1.7,1.7,.9),HMT,ob('kn'),s,None,0)
    def taschen(K): K.line([(-6.6,3.2),(-6.2,-4.6),(0,-6.0),(6.2,-4.6),(6.6,3.2)],.42);K.line([(-6.6,3.2),(6.6,3.2)],.5);K.line([(1.8,3.0),(1.9,-5.4)],.3)
    m.decals.append(dict(o=c(0,-1.0,9.6),R=Rc@rot(0,-8,0),prims=[len(m.P)-1 and i for i,pp in enumerate(m.P) if pp.obj==m.id(ob('latz'))],draw=taschen,obj=ob('latz'),mats=[HAL],shade=(.62,.60,.72)))
    for i in range(3): a=.5*i;m.cone(r(15.6,4.0,5+i*1.2),r(17.4+.8*i,-6.0,5.6+i*2.0),1.0,1.5,HMT,ob('key'),i,None,0,1,.4)
    m.chain([r(15.4+2.2*math.cos(a),4.6+2.4*math.sin(a),6.0) for a in np.linspace(0,6.283,9)],[.5]*9,HMT,ob('key'),'ring',None,0);P_=[]
    for s,S in((-1,'R'),(1,'L')):
        sh=c(s*17.6,8.0,-.4);wr=V(q[S+'h']);el=ik(sh,wr,27,25,Rc@V(q[S+'el']));hi=Rc[:,2];g=m.grp();mid=sh+(el-sh)*.56;so=m.cone(sh,mid,9.0,8.4,HTS,ob('ts'),'u'+S,g,3.0,cap=1.2,mat2=DARK);m.cone(sh+(mid-sh)*.7,el,6.9,5.4,HSK,ob('arm'+S),'o',None,0);ga=m.grp();u=nz(wr-el);m.cone(el,wr-u*2.4,5.2,3.6,HSK,ob('arm'+S),'f',ga,0,1.,.92,hi);m.ell(el+(wr-el)*.34,frame(wr-el,hi),(6.1,10.4,5.6),HSK,ob('arm'+S),'f',ga,2)
        for v0,a0,a1,dv in((.7,-60,40,.08),(.3,-80,10,-.08)): m.mark(so,[(v0,a0),(v0+dv,(a0+a1)/2),(v0+dv*.4,a1)],.8)
        hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],ob('hand'+S),HSK,HSK,1.46);P_.append((sh,el,wr));hp_=r(s*8.4,-4,0);an=V(q[S+'a']);kn=ik(hp_,an,37,36,Rp@V(q[S+'kn']));g=m.grp();th=m.cone(hp_,kn,11.4,8.0,HAL,ob('hose'),'t'+S,g,3);g2=m.grp();sb=m.cone(kn,kn+(an-kn)*.90,7.8,8.0,HAL,ob('hose'),'s'+S,g2,0,cap=1.4,mat2=DARK);m.ell(kn,np.eye(3),(8.0,8.0,8.0),HAL,ob('hose'),'s'+S,g2,.8)
        for t_,L in((th,((.14,-80,10,.10),(.84,-60,50,.06),(.6,20,100,-.07))),(sb,((.10,-60,40,-.05),(.6,-90,-10,.09),(.84,0,80,-.08)))): [m.mark(t_,[(v0,a0),(v0+dv,(a0+a1)/2),(v0+dv*.4,a1)],.8) for v0,a0,a1,dv in L]
        F=rot(*q[S+'ft']);f=lambda x,y,z:an+F@(V(x*1.35,y*1.1,z*1.2));o=ob('schuh'+S);g3=m.grp();m.box(f(0,-6.9,4.0),F,(7.4,2.2,15.4),1.6,HBS,o,'s',None,0);m.cone(f(0,-2.6,-2.6),f(0,-3.0,10.8),6.8,6.6,HBT,o,'u',g3,0,1.06,1,F[:,1]);m.cone(f(0,-2,-2.6),f(0,8,-2.2),6.6,6.8,HBT,o,'u',g3,1.5,cap=1.4,mat2=DARK);m.ell(f(0,-3.4,12.2),F,(8.0,5.0,6.2),HBS,o,'toe',None,0)
    return m,dict(head=hc,Rh=Rh,chest=cc,Rc=Rc,arm=P_,root=root)
# ------------------------------------------------------------------ the boar. y=0 the ground, 215 tall
DK=dict(root=(0,112,0),pel=(0,0,0),che=(22,0,0),hea=(6,0,0),kv=(0,0,0),maul=6,Rh=(-104,92,30),Lh=(104,92,30),Rel=(-.6,0,-1),Lel=(.6,0,-1),Rk='faust',Lk='faust',Rf=(0,-1,.1),Lf=(0,-1,.1),Rp=(1,0,.1),Lp=(-1,0,.1),Ra=(-36,17,0),La=(36,17,0),Rkn=(-.35,0,1),Lkn=(.35,0,1),Rft=(-14,0,0),Lft=(14,0,0),face={})
PFOTE={'faust':([(84,96,60)]*4,[(3.4,2.0,1.2),(4.9,5.2,3.4),(2.9,7.4,5.6),(-.6,7.6,6.2)],0),'offen':([(6,14,10),(0,12,10),(4,14,10),(10,16,12)],[(3.4,1.8,.6),(6.4,4.2,1.6),(8.6,7.0,2.2),(9.8,9.6,2.2)],12),'kralle':HANDS['claw'],'zeig':HANDS['point'],'halt':HANDS['relax'],'spitz':HANDS['pinch']}
def fratze(K,f):
    op=f.get('open',.7);b=f.get('brow',0);w=f.get('weit',0.);lx,ly=f.get('look',(0,0));i_=(1-b)*3.2;a_=-(1-b)*2.6
    for s in(-1,1):
        X=lambda P:[(p[0]*s,*p[1:]) for p in P];lid=(1-op)*7-w*2.4;P_=[(7,6.6+i_*.5-w,1),(13,11.6-lid+i_*.35),(21,14.8-lid*.7+a_*.8,1),(20.4,8.4-w*1.2+a_*.4),(13,5.4-w*1.6)];K.fill(X(P_),'#f0ae2c');K.clip(X(P_));cx=13.6+lx*s;pr=1-.35*w;K.fill(X([(cx+math.cos(t)*1.9*pr,8.8+ly+math.sin(t)*3.8*pr) for t in np.linspace(0,6.283,15)[:-1]]),'#160a10');K.end();K.line(X(P_+[P_[0]]),1.0,taper=False)
        K.fill(X([(4.6,6.4+i_+w*2,1),(12,12.8-lid*.8+i_*.6+w*2.4),(23.6,17.6-lid*.5+a_+w*2.2,1),(23,21-lid*.4+a_+w*2.2),(12,17.4-lid*.8+i_*.6+w*2.4),(4.2,11+i_+w*2,1)]),'#2c1d26');K.line(X([(9,2.6-w),(15,3.0-w),(20,5.6-w)]),.9);K.line(X([(8,-1.0),(13,-1.4)]),.7)
    for y in(1,-4): K.line([(-5,y+1.2),(0,y),(5,y+1.2)],.8)
    if b>.3: K.line([(-2.4,20),(-1.2,11)],1.1);K.line([(2.6,20),(1.4,11)],1.1)
    if b<-.3: K.line([(-7,21),(0,19.4),(7,21)],.9);K.line([(-5,25),(0,23.6),(5,25)],.8)
def eber(p={},m=None,tag='k'):
    q={**DK,**p};m=m or Mod();ob=lambda n:tag+n;root=V(q['root']);Rp=rot(*q['pel']);Rc=rot(*q['che']);Rh=rot(*q['hea']);M_=root+Rp@V(0,30,0);cc=M_+Rc@V(0,46,0);c=lambda x,y,z:cc+Rc@V(x,y,z);r=lambda x,y,z:root+Rp@V(x,y,z);hc=c(*(V(0,34,50)+V(q['kv'])));h=lambda x,y,z:hc+Rh@V(x,y,z);I=np.eye(3)
    g=m.grp();m.ell(c(0,0,-2),Rc,(76,58,50),KH,ob('leib'),'r',g,0);m.ell(c(0,32,-20),Rc,(68,42,42),KH,ob('leib'),'r',g,16);m.ell(M_,Rp,(50,44,40),KH,ob('leib'),'r',g,20);ghos=m.grp();m.ell(r(0,2,0),Rp,(55,41,47),HOS,ob('shorts'),'hu',ghos,0);m.cone(r(0,20,0),r(0,31,1),55,53,HOS,ob('shorts'),'bund',None,0,1,.84,Rp[:,2],cap=2.0)
    g=m.grp();ba=[m.ell(c(0,-14,12),Rc,(50,56,43),KB,ob('bauch'),'b',g,0),m.ell(M_+Rp@V(0,-4,12),Rp,(38,38,34),KB,ob('bauch'),'b',g,14)]
    for s in(-1,1): m.ell(c(s*31,10,32),Rc@rot(s*20,-8,s*-8),(35,27,24),KB,ob('bauch'),'p%d'%s,None,0);m.ell(c(s*56,-18,-8),Rc@rot(0,0,s*-14),(25,48,38),KH,ob('leib'),'l%d'%s,None,0);m.cone(c(s*58,40,-4),c(s*10,48,30),24,19,KH,ob('leib'),'t%d'%s,None,0);m.ell(c(s*33,20,-46),Rc@rot(s*-20,12,s*10),(26,32,17),KH,ob('leib'),'sb%d'%s,None,0);m.ell(M_+Rc@V(s*16,12,-34),Rc,(14,44,14),KH,ob('leib'),'rk%d'%s,None,0);m.ell(r(s*20,-5,-16),Rp,(26,26,24),HOS,ob('shorts'),'hu',ghos,8)
    m.decals.append(dict(o=cc+Rc@V(0,-30,12),R=Rc,prims=ba,draw=lambda K:[K.line([(-24+3*i,-6-13*i),(-10,-10-13*i),(10,-10-13*i),(24-3*i,-6-13*i)],1.3) for i in range(3)]+[K.line([(0,14),(-.6,-2)],1.1)],obj=ob('bauch'),mats=[KB],shade=(.62,.62,.68),far=90.))
    # skin: folds and scars that go round the body
    for (x0,y0,z0,x1,y1,z1,b_) in((-60,6,-34,-66,-24,-22,-6),(-54,-6,-40,-58,-36,-30,-6),(60,6,-34,66,-24,-22,6),(54,-6,-40,58,-36,-30,6)): m.world([c(x0+(x1-x0)*t+b_*math.sin(math.pi*t),y0+(y1-y0)*t,z0+(z1-z0)*t) for t in np.linspace(0,1,12)],1.0,9)
    for i,(a,b) in enumerate((((0,54,24),(0,86,30)),((0,68,4),(0,110,0)),((0,69,-20),(0,116,-42)),((0,58,-42),(0,96,-80)),((0,38,-56),(0,60,-100)),((0,12,-60),(0,18,-98)),((0,-14,-54),(0,-20,-86)))):
        for s in(-1,0,1): g=m.grp();A=V(*a)+V(s*9,-4*abs(s),0);B=V(*b)*1.0+V(s*15,-12*abs(s),4*s);m.chain([c(*A),c(*((A+B)/2+V(0,0,-3))),c(*B)],[11,8,.6],KM,ob('mane'),(i,s),g,0,.75,1.1,Rc[:,2])
    # head
    m.cone(c(0,24,14),hc,34,25,KH,ob('hals'),'n',None,0);g=m.grp();hp=[m.box(h(0,4,14),Rh,(23,20,23),10,KH,ob('kopf'),'k',g,0,tx=-.08),m.box(h(0,-8,44),Rh,(16.4,12,23),7,KH,ob('kopf'),'k',g,7,tz=0),m.ell(h(0,9,34),Rh,(12,7,16),KH,ob('kopf'),'k',g,6)];[hp.append(m.ell(h(s*20,-9,18),Rh,(12,16,18),KH,ob('kopf'),'k',g,7)) for s in(-1,1)]
    m.decals.append(dict(o=h(0,0,0),R=Rh,prims=hp,draw=lambda K,f=q['face']:fratze(K,f),obj=ob('kopf'),mats=[KH],shade=(.66,.58,.64),far=90.));m.box(h(0,-5.6,69),Rh@rot(0,-6,0),(14.4,11.4,4.4),4,KN,ob('nase'),'n',None,0)
    for s in(-1,1):
        m.ell(h(s*6,-5.2,73),Rh,(2.8,4.0,2.2),HOL,ob('nase'),'l%d'%s,None,0);g=m.grp();E0,E1=h(s*22,17,0),h(s*(50),34+q.get('ohr',0)*8,-16);m.chain([E0,(E0+E1)/2+Rh@V(0,4,0),E1],[10,9,1.0],KH,ob('ohr'),s,g,0,1,.40,Rh@V(0,.2,1));m.chain([E0+Rh@V(s*4,0,3),E1+Rh@V(-s*5,-1,3)],[6,.8],KN,ob('ohr'),'i%d'%s,None,0,1,.4,Rh@V(0,.2,1))
    Rj=Rh@rot(0,q['maul'],0);jo=h(0,-14,4);j=lambda x,y,z:jo+Rj@V(x,y,z);g=m.grp();m.box(j(0,-7,32),Rj,(16.4,6.6,27),5,KH,ob('kief'),'k',g,0,tz=0);m.box(j(0,-9,8),Rj,(19,8,15),5,KH,ob('kief'),'k',g,5);m.box(h(0,-16,34),Rh,(14.6,5.4,26),3,KR,ob('rach'),'o',None,0);m.box(j(0,-1.6,28),Rj,(14,2.6,25),2,KR,ob('rach'),'u',None,0);m.ell(j(0,2,34),Rj,(9.4,4.2,21),KT,ob('rach'),'z',None,0)
    for s in(-1,1):
        m.chain([j(s*15.4,-3,50),j(s*24,8,56),j(s*24,28,53)],[5.2,4.4,.7],KZ,ob('hau%d'%s),'h',None,0)
        for i in range(3): m.box(h(s*(4+7*i),-20,64-3.4*i*i),Rh@rot(s*i*22,0,0),(3.1,4.2,1.7),1.2,KZ,ob('zo'),(s,i),None,0,tx=-.2);m.box(j(s*(3.6+6.4*i),1.6,57-2.6*i*i),Rj@rot(s*i*20,0,0),(2.9,4.4,1.6),1.1,KZ,ob('zu'),(s,i),None,0,tx=.2)
        for i in range(2): m.box(h(s*14.6,-20,50-11*i),Rh,(1.8,3.8,4.0),1.2,KZ,ob('zo'),(s,5+i),None,0)
    P_=[]
    for s,S in((-1,'R'),(1,'L')):
        up=q.get('sch'+S,0.);sh=c(s*(76+up*5),30+up*13,-2);wr=V(q[S+'h']);el=ik(sh,wr,64,66,GF_(q)@V(q[S+'el']));hi=nz(np.cross(wr-el,el-sh)+V(0,0,.01));u=nz(wr-el);m.ell(sh+V(0,-3,0),Rc,(34,35,34),KH,ob('arm'+S),'d',None,0);ga=m.grp();m.cone(sh,el,24,19,KH,ob('arm'+S),'o',ga,0);m.ell(sh+(el-sh)*.55+nz(wr-sh)*4,frame(el-sh,nz(wr-sh)),(20,27,21),KH,ob('arm'+S),'o',ga,6);gb=m.grp();fo=m.cone(el,wr,20,24,KH,ob('arm'+S),'u',gb,0,1,.94,-hi);m.ell(el+(wr-el)*.36,frame(wr-el,-hi),(26,30,24),KH,ob('arm'+S),'u',gb,6)
        for v0 in(.22,.40,.58,.76,.92): m.mark(fo,[(v0,-150),(v0+.05,-120),(v0,-92),(v0+.04,-66)],1.0,3.2);m.mark(fo,[(v0,150),(v0+.05,120),(v0,92),(v0+.04,66)],1.0,3.2)
        hand(m,wr+u*3,q[S+'f'],q[S+'p'],1 if S=='R' else -1,PFOTE[q[S+'k']],ob('hand'+S),KH,KH,5.0);P_.append((sh,el,wr));hp_=r(s*26,-10,0);an=V(q[S+'a']);kn=ik(hp_,an,52,50,GF_(q)@V(q[S+'kn']));m.cone(hp_,kn,30,22,KH,ob('bein'+S),'t',None,0);sb_=m.cone(hp_,hp_+(kn-hp_)*.80,37,32,HOS,ob('shorts'),'b'+S,ghos,14,1,1,GF_(q)@V(q[S+'kn']),cap=1.5,mat2=DARK);[m.mark(sb_,[(v0,a0),(v0+dv,(a0+a1)/2),(v0+dv*.4,a1)],1.) for v0,a0,a1,dv in((.45,-70,20,.10),(.75,-40,60,-.08),(.6,70,150,.09))];g2=m.grp();m.cone(kn,an,21,15,KH,ob('bein'+S),'s',g2,0);m.ell(kn+(an-kn)*.34-nz(GF_(q)@V(q[S+'kn']))*7,frame(kn-an,GF_(q)@V(q[S+'kn'])),(16,21,15),KH,ob('bein'+S),'s',g2,5);m.ell(kn+nz(GF_(q)@V(q[S+'kn']))*11,I,(14,16,11),KH,ob('bein'+S),'kn',None,0);F=rot(*q[S+'ft']);f=lambda x,y,z:an+F@V(x,y,z);m.box(f(0,-7,8),F,(18,9,24),6,KH,ob('fuss'+S),'f',None,0);[m.box(f(x,-9,36),F,(8.4,7.6,11),3.4,KM,ob('fuss'+S),x,None,0,tz=-.2) for x in(-9.4,9.4)]
    return m,dict(head=hc,Rh=Rh,chest=cc,Rc=Rc,arm=P_,root=root)
HOL=77;PH[HOL]=('#12080e','#0a0408',None)
def GF_(q): return rot(q['pel'][0],0,0)
def tuer(m,o,Rt,beule=0.,tag='t',knick=0.):
    """a car door, 96 wide, 60 high, the window above. o: its middle, z outwards. beule: how far a fist's come through, towards the back"""
    f=lambda x,y,z:V(o)+Rt@V(x,y,z);g=m.grp();m.box(f(0,-14,0),Rt,(48,31,5.4),4.5,BLE,tag+'b','b',g,0)
    if beule>0: m.ell(f(-2,-8,-2-beule*17),Rt,(21,20,5+beule*13),BLE,tag+'b','b',g,7)
    [m.cone(f(*a),f(*b),2.7,2.7,BLE,tag+'r',i,None,0) for i,(a,b) in enumerate((((-46,14,0),(-30,50,0)),((-30,50,0),(40,52,0)),((40,52,0),(46,14,0))))]
    m.box(f(26,3,6.4),Rt,(8.4,2.0,1.6),1.0,BLD,tag+'g','g',None,0);m.box(f(0,-31,5.2),Rt,(47,2.2,1.6),.9,BLD,tag+'l','l',None,0)
    if beule>0:
        for a in np.linspace(.3,6.0,8): m.world([f(-2+math.cos(a)*k,-8+math.sin(a)*k*.92,-5.8-beule*10*max(0,1-(k-20)/12.)) for k in np.linspace(20,33,6)],1.2,5)
    return f
if __name__=='__main__':
    BO.PAL.update(PH);lk=Look(BO.PAL,lw=4.4,light=(-.55,.72,.45),thr=.10,rim=((.8,.25,-.5),.6,'#7f9ad8',.8),ground=0.);bg=np.zeros((H,W,3),np.uint8);bg[:]=(24,30,56);L=[]
    for fn,p,cam in((hilde,dict(pel=(-24,0,0),che=(-24,4,0),hea=(-20,0,0)),Cam((0,110,430),(0,84,0),27)),(eber,dict(pel=(26,0,0),che=(28,20,0),hea=(30,8,0),maul=24,Rk='offen',Rh=(-60,150,120),Rf=(.2,.6,1)),Cam((60,90,620),(10,112,0),27)),(hilde,dict(pel=(150,0,0),che=(150,4,0),hea=(120,0,0)),Cam((0,110,430),(0,84,0),27)),(hilde,dict(face=dict(open=.5,brow=(-.6,0))),Cam((40,160,150),(0,150,0),24))): m,_=fn(p);a=draw(m,cam,lk);L.append(cv2.resize(over(bg,a[0] if isinstance(a,tuple) else a),(960,540),interpolation=3))
    cv2.imwrite('/tmp/leute.jpg',np.vstack([np.hstack(L[:2]),np.hstack(L[2:])])[...,::-1])
