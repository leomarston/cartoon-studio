"""episode eight: somebody nobody ever coloured in"""
from cast8 import *
BL0=218; BLN=6; HOL,HOLH,CLEAN_=224,225,226
PAPER='#f6f1e6'
PAL.update({**{BL0+i:(PAPER,PAPER,None) for i in range(BLN)},HOL:(PAPER,PAPER,None),HOLH:('#2a2030','#2a2030',None),CLEAN_:('#f6f1e6','#e4dccc',None)})
BLK=[*range(BL0,BL0+BLN)]
def whiten(m,i0=(0,0),keep=()):
    """everything added since i0 becomes a drawing without colour"""
    for c in m.P[i0[0]:]:
        if c.mat not in(255,-1) and c.mat not in keep and c.mat>=0: c.mat=BL0+c.mat%BLN
        if c.mat2 not in(255,-1) and c.mat2 not in keep and c.mat2>=0: c.mat2=BL0+c.mat2%BLN
    for d in m.decals[i0[1]:]: d['mats']=[BL0+x%BLN if (x not in(255,-1) and x not in keep and x>=0) else x for x in d['mats']]; d['blank']=1
def hface(K,f):
    """two round eyes, one mouth. that is all there is"""
    lx,ly=f.get('look',(0,0)); op=f.get('open',1.); mw,mh=f.get('mw',8.),f.get('mh',1.2); my=f.get('my',-17.); br=f.get('brow',0.); es=f.get('es',1.); E=lambda x,y,a,b,n=19:[(x+math.cos(t)*a,y+math.sin(t)*b) for t in np.linspace(0,6.283,n+1)[:-1]]
    for s in(-1,1):
        a,b=7.4*es,8.6*es*max(.10,op); c=E(s*12.5,4,a,b); K.fill(c,'#fffdf6') if op>.16 else None; K.line(c+[c[0]],.62,taper=False) if op>.16 else K.line([(s*12.5-7,4),(s*12.5,2.4-2*f.get('froh',0)+f.get('froh',0)*4),(s*12.5+7,4)],.8)
        if op>.16: K.clip(c); K.fill(E(s*12.5+lx*3.6,4+ly*3.6,2.5*f.get('pup',1.),2.9*f.get('pup',1.)),'#231c2a'); K.end()
        if br: K.line([(s*(12.5-6),14+3*es-br*3.4),(s*(12.5+6),14+3*es+br*2.4)],1.0)
    if f.get('lach'): q=[(-mw,my+3,1),(0,my+1.6),(mw,my+3,1),(mw*.72,my-mh*.8),(0,my-mh*1.25),(-mw*.72,my-mh*.8)]; K.fill(q,'#231c2a'); K.line([(-mw*1.12,my+4.4),(0,my+1.6),(mw*1.12,my+4.4)],.9)
    elif mh<2: b=f.get('smile',0.); K.line([(-mw,my+b*mw*.28),(-mw*.4,my-b*mw*.12),(mw*.4,my-b*mw*.12),(mw,my+b*mw*.28)],.85)
    else:
        o=E(0,my,mw,mh,24); K.fill(o,'#231c2a'); g=f.get('g',0)
        if f.get('suck'):                                     # what goes in turns round the hole
            K.clip(o)
            for i,c in enumerate(f['suck']):
                a0=i/len(f['suck'])*6.283-g*.55; t=np.linspace(0,1,12); P_=[(math.cos(a0+q*3.6)*mw*1.1*(1-q),my+math.sin(a0+q*3.6)*mh*1.1*(1-q)) for q in t]; P2=[(math.cos(a0+.34+q*3.6)*mw*1.1*(1-q),my+math.sin(a0+.34+q*3.6)*mh*1.1*(1-q)) for q in t[::-1]]; K.fill(P_+P2,c)
            K.end()
        K.line(o+[o[0]],.8,taper=False)
        if f.get('pull',1): [K.line([(math.cos(a)*mw*1.12,my+math.sin(a)*mh*1.12),(math.cos(a)*(mw*1.12+3.4),my+math.sin(a)*(mh*1.12+3.4))],.5) for a in np.linspace(.2,6.1,11)]
HO=dict(root=(0,62,0),R=(0,0,0),k=1.,sq=1.,fat=1.,Rh=(-70,30,20),Lh=(70,30,20),Rel=(-1,-.3,-.3),Lel=(1,-.3,-.3),Ra=(-24,0,4),La=(24,0,4),face={},lean=0.,tag='ho',body=HOL,fing=1.)
def hollow(p={},m=None):
    """big, soft, hungry. drawn, but never finished. height 190*k"""
    q=dict(HO); q.update(p); m=m or Mod(); t=q['tag']; k=q['k']; R=rot(*q['R']); o=V(q['root']); sq=q['sq']; w=1/math.sqrt(max(.3,sq)); ft=q['fat']; f=lambda x,y,z:o+R@V((x*w)*k,y*sq*k,z*w*k); M_=q['body']
    g=m.grp(); prims=[m.ell(f(0,0,0),R,(50*w*k*ft,44*k*sq*(.5+.5*ft),46*w*k*ft),M_,t,'b',g,0),m.ell(f(0,40+4*ft,4+q['lean']*.3),R,(41*w*k*(.7+.3*ft),40*k*sq,38*w*k*(.7+.3*ft)),M_,t,'b',g,20*k),m.ell(f(0,78,6+q['lean']),R,(37*w*k,35*k*sq,34*w*k),M_,t,'b',g,20*k)]
    [m.chain([f(x,108,2+q['lean']),f(x*1.4+3,119,0+q['lean']),f(x*2+9,122+abs(x)*.3,-4+q['lean'])],[1.8*k,1.6*k,.6*k],M_,t+'hr',x,None,1) for x in(-5,1,7)]
    m.decals.append(dict(o=f(0,76,6+q['lean']),R=R,prims=prims,draw=lambda K,fc=q['face']:hface(K,fc),obj=t,mats=[M_],shade=(1,1,1),far=60*k,sc=k*1.06))
    out={}
    for s,S in((-1,'R'),(1,'L')):
        sh=f(s*38*ft**.4,46,4); wr=V(q[S+'h']); L=max(58*k,np.linalg.norm(wr-sh)*.53); el=ik(sh,wr,L,L*.95,R@V(q[S+'el'])); ga=m.grp(); m.cone(sh,el,14*k,10.5*k,M_,t,'a'+S,ga,6*k); m.cone(el,wr,10.5*k,12*k,M_,t,'a'+S,ga,6*k); u=nz(wr-el); F=frame(u,(0,0,1) if abs(u[2])<.8 else (0,1,0)); m.ell(wr+u*9*k,F,(16*k,17*k,12*k),M_,t,'h'+S,ga,4*k)
        for i in(-1,0,1): m.cone(wr+u*16*k+F[:,0]*i*9*k,wr+u*(30*k*q['fing'])+F[:,0]*i*(13 if q['fing']>.8 else 8)*k,6.6*k,5.6*k,M_,t,'h'+S,ga,3*k)
        m.cone(wr+u*4*k-F[:,0]*s*9*k,wr+u*13*k-F[:,0]*s*22*k,6.2*k,5.2*k,M_,t,'h'+S,ga,3*k); out[S]=(sh,el,wr)
        an=V(q[S+'a']); hp=f(s*22*w,-26,0); gl=m.grp(); m.cone(hp,an+V(0,13,0)*k,19*k,15*k,M_,t,'l'+S,gl,6*k); m.ell(an+rot(q['R'][0]+s*10)@V(0,9*k,9*k),rot(q['R'][0]+s*10),(17*k,10*k,23*k),M_,t,'l'+S,gl,6*k)
    return m,dict(f=f,mouth=f(0,59,42+q['lean']),arm=out,belly=f(0,2,46*ft),R=R)
