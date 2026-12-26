from model import *
SKIN,SHIRT,JACK,TRIM,PANT,SHOE,SOLE,HAIR,SCARF,GLOVE,DARK,SCB,BUCK,EARIN=range(1,15)
PAL={SKIN:('#c4845a','#86493f','#e2a679'),SHIRT:('#2f3557','#1b1c36',None),JACK:('#e0d8c8','#8f8799','#f8f4ea'),TRIM:('#d9812b','#8a3f2e',None),PANT:('#4b5a4c','#2a3040',None),SHOE:('#c93a2f','#701f38','#ee7a5a'),SOLE:('#efe8da','#9a90a0',None),HAIR:('#231a2b','#120c18','#55456b'),SCARF:('#1f9f97','#0e545f','#64d3c3'),GLOVE:('#2f7f88','#154a5c',None),DARK:('#1a1220','#120c18',None),SCB:('#efe3c6','#94899a',None),BUCK:('#d8b04a','#7c5530',None),EARIN:('#9c5a45','#6d3535',None)}
def ik(S,Tg,l1,l2,hint):
    S=V(S);Tg=V(Tg); d=Tg-S; L=np.linalg.norm(d); m=(l1+l2)*.997
    if L>m: k=L/m; l1*=k; l2*=k
    L=max(L,abs(l1-l2)+.5); u=d/(np.linalg.norm(d)+1e-9); h=V(hint); h=h-u*np.dot(h,u); h=nz(h) if np.linalg.norm(h)>1e-3 else nz(np.cross(u,[1,.2,0])); a=(l1*l1-l2*l2+L*L)/(2*L); b=math.sqrt(max(0,l1*l1-a*a)); return S+u*a+h*b
HANDS={ # curls per finger (three bends) and the thumb as points: across, along, towards the palm
 'fist':([(82,98,62)]*4,[(3.4,2.0,1.2),(4.9,5.2,3.4),(2.9,7.4,5.6),(-.6,7.6,6.2)],0),
 'open':([(6,14,10),(0,12,10),(4,14,10),(10,16,12)],[(3.4,1.8,.6),(6.4,4.2,1.6),(8.6,7.0,2.2),(9.8,9.6,2.2)],9),
 'claw':([(8,52,42),(4,52,42),(8,52,42),(14,52,42)],[(3.4,1.8,.8),(6.4,4.0,3.0),(7.6,6.6,5.2),(6.6,8.8,7.2)],10),
 'point':([(4,8,6),(84,98,60),(86,98,60),(88,98,60)],[(3.4,2.0,1.2),(4.9,5.2,3.4),(2.6,7.2,5.4),(-.4,7.6,6.0)],0),
 'pinch':([(48,46,30),(34,40,26),(26,34,22),(18,30,20)],[(3.4,1.8,1.2),(5.2,4.4,4.0),(4.8,7.2,6.8),(3.4,9.6,8.6)],5),
 'relax':([(18,26,16),(22,30,18),(26,32,18),(30,34,20)],[(3.4,1.8,.8),(5.2,4.4,2.4),(5.6,7.2,3.8),(5.0,9.4,4.8)],2)}
def hand(m,W_,Fd,Pn,side,kind,obj,g_mat=GLOVE,skin=SKIN,sc=1.24,nail=None):
    """W_ wrist, Fd where the fingers point, Pn where the palm faces, side +1 = right hand (thumb on local +x)"""
    R=frame(Fd,Pn); f=lambda x,y,z: V(W_)+R@(V(x*side,y,z)*sc); cur,th,spr=HANDS[kind] if isinstance(kind,str) else kind; g=m.grp()
    m.cone(f(0,-1.0,0),f(0,4,0),2.9*sc,3.4*sc,g_mat,obj,'palm',g,2,1.15,.66,R[:,2]); m.box(f(.1,5.0,.1),R,(4.35*sc,4.5*sc,1.85*sc),1.7*sc,g_mat,obj,'palm',g,1.6,tx=.12)
    for x in(2.1,0,-2.1): m.world([f(x*(1-.12*t),8.9-t*2.9,-2.02-.12*t) for t in np.linspace(0,1,8)],.75,1.6)      # knuckles
    m.world([f(x,1.4+.5*math.cos(x),-2.3) for x in np.linspace(-3.1,3.1,10)],.6,1.8)
    ln=[7.8,8.7,8.0,6.4]
    for i in range(4):
        x=3.15-2.12*i; a=math.radians((1.5-i)*spr); p=V(x,8.6-(.9 if i==3 else .25 if i==0 else 0),0); ang=0; pts=[p]; rs=[1.42-(.18 if i==3 else 0)]
        for j,(c,l) in enumerate(zip(cur[i],(.46,.30,.24))): ang+=math.radians(c); d=V(math.sin(a)*math.cos(ang),math.cos(a)*math.cos(ang),math.sin(ang)); p=p+d*ln[i]*l; pts.append(p); rs.append(rs[0]*(.96,.88,.74)[j])
        w=[f(*q) for q in pts]; r=[q*sc for q in rs]; g2=m.grp(); m.cone(w[0],w[1],r[0]*1.04,r[1]*1.04,g_mat,obj,'f%d'%i,g2,.4); k=m.cone(w[1],w[2],r[1],r[2],skin,obj,'f%d'%i,g2,.4); m.cone(w[2],w[3],r[2],r[3],skin,obj,'f%d'%i,g2,.4)
    w=[f(*q) for q in th]; g2=m.grp(); m.cone(w[0],w[1],2.3*sc,1.75*sc,g_mat,obj,'palm',g,2.0); m.cone(w[1],w[2],1.7*sc,1.55*sc,skin,obj,'th',g2,.5); m.cone(w[2],w[3],1.55*sc,1.15*sc,skin,obj,'th',g2,.5)
    return R
def pepper3(m,a,d,up,L=17,bite=0,obj='chil',r=2.7):
    """a chilli: a = end of the stalk, d = towards the tip"""
    d=nz(d); up=nz(V(up)-d*np.dot(up,d)); a=V(a); q=lambda t,b:a+d*t+up*b; m.chain([q(0,1.0),q(1.6,.5),q(3.4,0)],[.62,.62,.95],22+14,obj,'st',None,0); m.cone(q(2.9,0),q(5.0,0),1.3,2.7,36,obj,'ca',None,0)
    n=12; T_=np.linspace(0,1,n+1)*(1-bite); P_=[q(4.2+t*L,-math.sin(t*2.2)*2.6+t*t*4.2) for t in T_]; m.chain(P_,[r*(1-t**2.6)**.7*(.92+.3*math.sin(t*3))+.22 for t in T_],37,obj,'bo',None,0); return P_[-1]
PINCH=(3.3,9.8,7.4)
def wrist_for(tip,Fd,Pn,side,off=PINCH,sc=1.24):
    R=frame(Fd,Pn); return V(tip)-R@(V(off[0]*side,off[1],off[2])*sc)
def rescale(m,i0,k,o):
    """make everything added since i0 k times as big, seen from point o. i0 = a count of solids, or m.snap() to take faces and folds along"""
    o=V(o); d0=mk=None
    if isinstance(i0,tuple): i0,d0,mk=i0
    for c in m.P[i0:]:
        for i in range(3): c.a[i]=o[i]+(c.a[i]-o[i])*k; c.bc[i]=o[i]+(c.bc[i]-o[i])*k
        c.br*=k; c.k*=k; c.r1*=k
        if c.type in(0,3): c.L*=k
        if c.type in(0,3): c.r2*=k
        if c.type in(1,2):
            for i in range(3): c.e[i]*=k
        if c.type==3: c.e[1]*=k
    if d0 is not None:
        for d in m.decals[d0:]: d['o']=o+(V(d['o'])-o)*k; d['sc']=d.get('sc',1.)*k
        m.marks[mk:]=[(o+(P_-o)*k,w*max(.6,k)) for P_,w in m.marks[mk:]]
def lock(m,g,pts,r0,obj,part,lag,tip=.35,n=12,mat=HAIR):
    p0,p1,p2=[V(p) for p in pts]; t=np.linspace(0,1,n+1)[:,None]; q=(1-t)**2*p0+2*t*(1-t)*p1+t*t*p2; q=q+lag*(t**2); r=r0*np.clip(1-t[:,0]**2.1,0,1)**.8+tip; m.chain([v for v in q],list(r),mat,obj,part,g,0)
LOCKS=[((-8,8,5),(-13,5,10),(-10.2,-2.5,10.2),3.5),((-4.5,10,6),(-8.5,9,14),(-6.4,.2,13.2),3.7),((0,11,6),(-2.5,10.5,16.5),(-1.6,.4,14.6),3.8),((4,10.5,6),(4.6,10,16),(2.6,1.4,14.6),3.7),((8,8.5,5),(11,8,13),(8.0,-.8,12.4),3.6),
 ((-10.5,6,0),(-17,4,2),(-13.2,-7,2.6),3.6),((10.5,6,0),(17,4,2),(13.6,-7,2.6),3.6),((-10,5,-6),(-18,2,-7),(-13.5,-9,-5),3.8),((10,5,-6),(18,2,-7),(13.8,-9,-5),3.8),((-6,6,-9),(-11,3,-17),(-8,-10,-12),4),((6,6,-9),(11,3,-17),(8.5,-10,-12),4),((0,6,-10),(0,2,-19),(0,-11,-13.5),4),
 ((0,12,3),(0,21,7),(6,25,0),3.9),((-5,11,2),(-8,20,6),(-15,24,0),4.1),((5,11,1),(9,20,4),(17,22,-2),4),((-9,9,-1),(-17,14,3),(-24,12,-3),3.9),((9,9,-1),(17,13,2),(24,10,-5),3.9),((0,11,-4),(-3,22,-6),(-6,25,-14),4.2),((-6,9,-6),(-14,16,-9),(-19,18,-18),4.1),((6,9,-6),(12,17,-9),(18,18,-18),4.1),((0,8,-9),(1,13,-19),(3,11,-27),4.2)]
def face_more(K,f):
    """the other mouths and eyes: squeezed, sly, round, wavy, tongue out, cheeks full, screaming"""
    ey=f.get('eyes'); ms=f.get('mouth'); mw=f.get('mw',1.); bi,bo=f.get('brow',(0,0)); y=-11.6; done=0
    if ey=='zu':                                             # squeezed shut: > <
        for s in(-1,1): K.fill([(s*1.6,-3.7,1),(s*8.6,-.9,1),(s*8.9,-1.9,1),(s*4.2,-3.8),(s*8.8,-5.9,1),(s*8.4,-6.8,1)],'#160d14'); K.fill([(s*.8,-1.7+bi,1),(s*3.6,-.1),(s*8.6,1.9+bo,1),(s*8.2,3.0+bo,1),(s*3.2,1.5),(s*.7,.2+bi,1)],'#160d14')
        K.line([(-1.2,-1.6),(-.4,-3.0)],.34); K.line([(1.1,-1.6),(.4,-3.0)],.34); done|=1
    if ey=='froh':                                           # happy arcs
        for s in(-1,1): K.fill([(s*1.7,-4.9,1),(s*3.4,-2.3),(s*5.4,-1.6),(s*7.4,-2.4),(s*8.8,-4.6,1),(s*7.3,-3.5),(s*5.3,-2.8),(s*3.4,-3.5)],'#160d14'); K.fill([(s*1.6,-.2+bi,1),(s*4,1.5+bo*.5),(s*8.6,1.2+bo,1),(s*6.2,2.7+bo*.6),(s*3.0,2.4),(s*1.2,1.0+bi,1)],'#160d14')
        done|=1
    if ms=='o': w=1.5*mw; h=2.0*f.get('mh',1.); K.fill([(math.cos(a)*w,y-.2+math.sin(a)*h) for a in np.linspace(0,6.283,15)[:-1]],'#5a1626'); K.line([(math.cos(a)*w,y-.2+math.sin(a)*h) for a in np.linspace(0,6.283,19)],.5,taper=False); done|=2
    if ms=='welle': K.line([(x,y+math.sin(x*2.1)*.55) for x in np.linspace(-3.6*mw,3.6*mw,22)],.55); done|=2
    if ms=='zunge': K.line([(-3.4,y+.2),(0,y-.3),(3.6,y+.5)],.55); K.fill([(-.2,y-.2,1),(.1,y-2.2),(1.5,y-2.9),(2.8,y-2.0),(3.0,y+.1,1)],'#d9686a'); K.line([(-.2,y-.2),(.1,y-2.2),(1.5,y-2.9),(2.8,y-2.0),(3.0,y+.1)],.42); K.line([(1.4,y-.4),(1.5,y-1.9)],.3); done|=2
    if ms=='voll':                                           # cheeks full
        K.line([(-1.3,y-.1),(0,y+.35),(1.3,y-.1)],.6); K.line([(-.9,y-1.3),(.9,y-1.3)],.34)
        for s in(-1,1): K.line([(s*9.6,y+4.4),(s*10.6,y+1.6),(s*9.2,y-1.4),(s*6.6,y-2.4)],.55); K.line([(s*3.4,y+1.6),(s*2.8,y+.2),(s*3.2,y-1.2)],.4)
        done|=2
    if ms=='schrei':                                         # everything he has
        w=4.6*mw; P=[(-w,-9.0,1),(-w*.4,-8.6),(w*.4,-8.6),(w,-9.0,1),(w*.95,-13.2),(w*.4,-15.8),(-w*.4,-15.8),(-w*.95,-13.2)]; K.fill(P,'#4c1020'); K.clip(P); K.fill([(-w,-8,1),(w,-8,1),(w*.9,-10.1),(0,-10.5),(-w*.9,-10.1)],'#f2ebe0'); K.fill([(-w*.8,-17,1),(-w*.7,-13.8),(-.2,-12.9),(0,-13.4),(.2,-12.9),(w*.7,-13.8),(w*.8,-17,1)],'#d9686a'); K.end(); K.line(P[:4],.5); K.line([P[3][:2],P[4],P[5],P[6],P[7],P[0][:2]],.5); done|=2
    if ms=='grins': K.fill([(-4.6*mw,y+1.7,1),(-1.6,y+.7),(1.6,y+.7),(4.6*mw,y+1.7,1),(3.6*mw,y-.6),(0,y-1.7),(-3.6*mw,y-.6)],'#f2ebe0'); K.line([(-5.2*mw,y+2.2),(-4.6*mw,y+1.7),(-1.6,y+.7),(1.6,y+.7),(4.6*mw,y+1.7),(5.2*mw,y+2.2)],.5); K.line([(-4.6*mw,y+1.7),(-3.6*mw,y-.6),(0,y-1.7),(3.6*mw,y-.6),(4.6*mw,y+1.7)],.45); done|=2
    if f.get('rot'): [K.line([(s*(5.4+k*1.5)+.5,-7.4),(s*(5.4+k*1.5)-.4,-9.0)],.38,c='#c4523f') if 0 else K.line([(s*(5.4+k*1.5)+.5,-7.4),(s*(5.4+k*1.5)-.4,-9.0)],.38) for s in(-1,1) for k in(0,1,2)]
    if f.get('schweiss'): x=9.6; K.fill([(x,2.6,1),(x+1.5,-.4),(x+.9,-1.9),(x-.7,-1.9),(x-1.3,-.4)],'#d9f0f6'); K.line([(x,2.6),(x+1.5,-.4),(x+.9,-1.9),(x-.7,-1.9),(x-1.3,-.4),(x,2.6)],.34,taper=False)
    return done
def face(K,f):
    """drawn on the front of the head, x to his left, y up, centre of the skull = 0"""
    op=f.get('open',1.); lx,ly=f.get('look',(0,0)); bi,bo=f.get('brow',(0,0)); ms=f.get('mouth','flat'); mw=f.get('mw',1.); dn=face_more(K,f); wide=f.get('wide',0.); eyec=f.get('iris',('#e8951e','#a3520e','#6d2c08'))
    for s in(-1,1) if not dn&1 else ():
        X=lambda P:[((5.0+(p[0]-5.0)*.90)*s,-3.6+(p[1]+3.6)*.88,*p[2:]) for p in P]
        if op>.18:
            lid=(1-op)*3.6-wide*.8; low=-(wide*.5)+max(0,(.6-op))*1.2
            top=[(1.75,-4.3+0*lid),(2.9,-1.9-lid*.75),(5.2,-1.05-lid),(7.6,-1.9-lid*.8),(8.6,-3.4-lid*.3)]; bot=[(7.6,-5.6+low),(5.0,-6.35+low),(2.9,-5.9+low)]
            w=[(*top[0],1),*top[1:4],(*top[4],1),*bot]; K.fill(X(w),'#f6f1ea'); K.clip(X(w)); cx,cy=(4.95+lx*s,-3.55+ly) ; 
            ps=.55 if f.get('pin') else 1.; 
            for r,c in((2.15*ps,eyec[2]),(1.75*ps,eyec[0])): K.fill(X([(cx+math.cos(a)*r*.86,cy+math.sin(a)*r*1.06) for a in np.linspace(0,6.283,17)[:-1]]),c)
            K.fill(X([(cx-2,cy+2.4,1),(cx+2,cy+2.4,1),(cx+2,cy+.55),(cx,cy+.3),(cx-2,cy+.55)]),eyec[1]) if False else None
            K.fill(X([(cx+math.cos(a)*.86*ps,cy+math.sin(a)*1.06*ps) for a in np.linspace(0,6.283,13)[:-1]]),'#140a10'); K.fill([((5.0+(cx-5.0)*.9)*s-.68+math.cos(a)*.38,-3.6+(cy+3.6)*.88+.84+math.sin(a)*.44) for a in np.linspace(0,6.283,11)[:-1]],'#ffffff')
            K.fill(X([(0,1,1),(10,1,1),(10,-3.0-lid*.6),(8,-2.7-lid*.9),(5,-1.85-lid),(2.6,-2.8-lid*.7),(0,-4.6)]),'#b9a4a8',a=120); K.end()
            K.fill(X([(1.35,-4.6,1),(2.7,-1.8-lid*.75),(5.2,-.75-lid),(7.9,-1.55-lid*.8),(9.5,-2.5-lid*.25,1),(8.8,-3.6-lid*.25,1),(7.4,-2.5-lid*.8),(5.2,-1.75-lid),(3.0,-2.7-lid*.75)]),'#160d14')
            K.line(X([(7.9,-5.9+low),(6.0,-6.75+low),(3.8,-6.6+low)]),.32)
        else: K.line(X([(1.6,-4.6),(3.6,-5.3),(6.2,-5.2),(8.8,-4.0)]),.95)
        K.fill(X([(.9,-1.9+bi,1),(2.9,-.2+bi*.7+bo*.2),(6.0,1.2+bo*.7),(9.4,1.3+bo,1),(6.6,2.55+bo*.7),(3.2,1.55+bi*.6+bo*.3),(.75,.1+bi,1)]),'#160d14')
    if bi<-.3 and not dn&1: K.line([(-.5,-1.4),(-.7,-2.6)],.34); K.line([(.6,-1.5),(.65,-2.5)],.3)
    K.line([(1.5,-7.2),(1.2,-8.4),(.1,-8.7)],.42); K.line([(-1.4,-8.0),(-1.0,-8.5)],.34)
    y=-11.6
    if ms=='flat': K.line([(-3.1*mw,y+.1),(-1,y-.25),(1.4,y-.2),(3.3*mw,y+.35)],.55); K.line([(3.0*mw,y+.9),(3.5*mw,y+.3),(3.4*mw,y-.3)],.36); K.line([(-.9,y-1.7),(.9,y-1.7)],.3)
    if ms=='smirk': K.line([(-2.4,y-.4),(0,y-.7),(2.4,y-.2),(4.3,y+1.1)],.58); K.line([(3.9,y+1.7),(4.5,y+1.1),(4.5,y+.5)],.38); K.line([(-.9,y-1.9),(.9,y-1.9)],.3)
    if ms in('grit','yell','bite'):
        h={'grit':1.35,'yell':2.7,'bite':2.0}[ms]*f.get('mh',1.); w=(3.9 if ms!='yell' else 3.3)*mw; P=[(-w,y+h*.55,1),(-w*.4,y+h*.62),(w*.4,y+h*.62),(w,y+h*.75,1),(w*.86,y-h*.55),(0,y-h),(-w*.86,y-h*.6)]
        K.fill(P,'#5a1626' if ms!='grit' else '#f2ebe0'); K.clip(P)
        if ms!='grit': K.fill([(-w,y+h,1),(w,y+h,1),(w*.9,y+h*.62-1.0),(0,y+h*.62-1.15),(-w*.9,y+h*.62-1.0)],'#f2ebe0'); K.fill([(-w*.6,y-h*1.2,1),(-w*.5,y-h*.45),(0,y-h*.25),(w*.5,y-h*.45),(w*.6,y-h*1.2,1)],'#c65a55')
        else:
            K.line([(-w*1.1,y-.05),(0,y-.2),(w*1.1,y+.15)],.3,taper=False)
            for q in(-.6,-.28,.05,.38,.7): K.line([(w*q,y+2),(w*q,y-2)],.2,taper=False)
        K.end(); K.line([*P[:4]],.5); K.line([P[3][:2],P[4],P[5],P[6],P[0][:2]],.42)
D=dict(root=(0,76,0),pel=(0,0,0),che=(0,0,0),hea=(0,0,0),neck=(0,0,0),Rh=(-24,72,4),Lh=(24,72,4),Rel=(-.6,-.3,-1),Lel=(.6,-.3,-1),Rf=(0,-1,.15),Rp=(1,0,.1),Lf=(0,-1,.15),Lp=(-1,0,.1),Rk='relax',Lk='relax',Ra=(-9,9,0),La=(9,9,0),Rkn=(-.15,0,1),Lkn=(.15,0,1),Rft=(-14,0,0),Lft=(14,0,0),face={},lag=(0,0,0),tail=None,legs=1)
def boy(p={},m=None,tag='',sp=None):
    sp=sp or {}; q=dict(D); q.update(p); m=m or Mod(); i0=len(m.P); d0=len(m.decals); ob=lambda n:tag+n
    root=V(q['root']); Rp=rot(*q['pel']); Rc=rot(*q['che']); Rh=rot(*q['hea']); waist=root+Rp@V(0,9,0); cc=waist+Rc@V(0,17,1); nb=cc+Rc@V(0,12.5,-1.5); hc=nb+Rc@V(0,6,2.0)+Rh@V(0,12.5,1.5)+V(q['neck'])
    h=lambda x,y,z:hc+Rh@V(x,y,z); c=lambda x,y,z:cc+Rc@V(x,y,z); r=lambda x,y,z:root+Rp@V(x,y,z)
    # head
    g=m.grp(); hp=[m.ell(h(0,0,0),Rh,(11.6,12.4,12.6),SKIN,ob('head'),'h',g,0), m.cone(h(0,-4.5,3.2),h(0,-14.2,7.4),8.6,2.5,SKIN,ob('head'),'h',g,4.5,1.08,1,Rh[:,2]), m.ell(h(4.6,-8.5,6.6),Rh,(4.6,4.6,4.2),SKIN,ob('head'),'h',g,3), m.ell(h(-4.6,-8.5,6.6),Rh,(4.6,4.6,4.2),SKIN,ob('head'),'h',g,3), m.cone(h(0,-4.2,11.4),h(0,-7.3,13.6),.7,1.0,SKIN,ob('head'),'h',g,2.4)]
    for s in(-1,1):
        E_=Rh@rot(s*24,0,s*-8); m.ell(h(s*12.0,-3.4,-.6),E_,(1.7,4.3,2.9),SKIN,ob('head'),'e%d'%s,None,0); m.ell(h(s*13.0,-3.2,.2),E_,(1.0,2.7,1.7),EARIN,ob('head'),'e%d'%s,None,0)
    m.cone(nb+Rc@V(0,-6,-1),h(0,-8,-2.5),5.0,4.7,SKIN,ob('neck'),'n',None,0)
    m.decals.append(dict(o=hc,R=Rh,prims=hp,draw=lambda K,f=q['face']:(sp.get('facefn') or face)(K,f),obj=ob('head'),mats=[SKIN,37,255],shade=(.72,.60,.68)))
    lag=Rh.T@V(q['lag']); gh=m.grp()
    if sp.get('hair'): sp['hair'](m,h,Rh,lag,ob)
    else: m.ell(h(0,2.2,-1.8),Rh,(12.7,12.2,12.8),HAIR,ob('hair'),'cap',gh,0)
    if not sp.get('hair'): m.box(h(0,-9.8,9.5),Rh,(13,13.3,11.5),5,-1,ob('hair'),'cap',gh,2.0,op=1)
    if sp.get('hs'):
        for c_ in m.P[i0:]: pass
        rescale(m,i0,sp['hs'],nb); hc=nb+(hc-nb)*sp['hs']; m.decals[-1]['o']=hc; m.decals[-1]['sc']=sp['hs']
    for i,(a,b,t,r0) in enumerate(LOCKS if not sp.get('hair') else ()): lock(m,m.grp(),[h(*a),h(*b),h(*t)],r0,ob('hair'),i,Rh@lag*(1.0 if i>11 else .45))
    if not sp.get('hair'): m.band=getattr(m,'band',[])+[(ob('hair'),hc+Rh@V(0,1,-1),Rh)]
    # jacket
    g=m.grp(); jb=[m.box(c(0,0,0),Rc,(13.2,12.6,8.6),7.8,JACK,ob('jack'),'t',g,0,tx=.12,tz=-.06), m.cone(c(0,-5,0),r(0,9.5,.3),11.2,10.6,JACK,ob('jack'),'t',g,5,1,.76,Rc[:,2],cap=1.5)]
    jb.append(m.cone(r(0,7.2,.2),r(0,2.2,.4),12.2,11.6,TRIM,ob('jack'),'hem',None,0,1,.80,Rp[:,2],cap=1.0,mat2=DARK))
    P_=[]
    for s,S in((-1,'R'),(1,'L')):
        if S in q.get('noarm',''): P_.append((c(s*13.2,7.4,-.6),)*3); continue
        sh=c(s*13.2,7.4,-.6); wr=V(q[S+'h']); wr=wr if q.get('world',1) else c(*wr); el=ik(sh,wr,23,22,Rc@V(q[S+'el'])); hi=Rc[:,2]; u=nz(wr-el); so=m.cone(sh,el,7.0,5.6,JACK,ob('jack'),'u'+S,g,3.2); g2=m.grp(); mid=el+(wr-el)*.50; i1=m.cone(el-u*0,mid,5.6,6.5,JACK,ob('jack'),'l'+S,g2,0,1,1,hi,cap=1.2,mat2=DARK); m.ell(el,np.eye(3),(5.7,5.7,5.7),JACK,ob('jack'),'l'+S,g2,.6); m.cone(mid-u*1.6,mid+u*1.6,5.2,4.9,TRIM,ob('jack'),'c'+S,None,0,1,1,hi,cap=.8,mat2=DARK)
        ga=m.grp(); m.cone(el,wr-u*2.6,4.3,2.85,SKIN,ob('arm'+S),'f',ga,0,1.0,.9,hi); m.ell(el+(wr-el)*.42,frame(wr-el,hi),(4.6,8.5,4.1),SKIN,ob('arm'+S),'f',ga,2)
        # creases where cloth gathers
        for k,(v0,a0,a1,dv) in enumerate(((.80,-60,30,.07),(.90,-20,75,-.06),(.16,-70,10,.12))): m.mark(so,[(v0,a0),(v0+dv,(a0+a1)/2),(v0+dv*.4,a1)],.8)
        for k,(v0,a0,a1,dv) in enumerate(((.22,-80,0,.10),(.42,10,90,.10),(.66,-60,20,-.08))): m.mark(i1,[(v0,a0),(v0+dv,(a0+a1)/2),(v0+dv*.4,a1)],.8)
        hand(m,wr,q[S+'f'],q[S+'p'],1 if S=='R' else -1,q[S+'k'],ob('hand'+S)); P_.append((sh,el,wr))
    def front(K):
        K.fill([(-4.6,14,1),(4.6,14,1),(5.2,6),(3.4,-4),(2.6,-20,1),(-2.0,-20,1),(-3.0,-4),(-5.2,6)],'#2f3557'); 
        for s in(-1,1): K.fill([(s*4.4,14,1),(s*8.4,12),(s*9.0,6.6),(s*5.6,1.6,1),(s*5.0,7)],'#d9812b'); K.line([(s*4.4,14),(s*8.4,12),(s*9.0,6.6),(s*5.6,1.6)],.42); K.line([(s*4.4,13),(s*5.2,6),(s*3.4,-4),(s*2.4,-20)],.5,taper=False)
        K.line([(7.2,-6.4),(10.6,-3.0)],.5); K.line([(-7.2,-6.4),(-10.6,-3.0)],.5); K.line([(-9.5,-14),(-6,-15.4),(-3.6,-14.6)],.36); K.line([(10,-13),(6.6,-15),(4,-14.4)],.36); K.line([(-11,3),(-9.4,-1),(-10.4,-5)],.34)
    m.decals.append(dict(o=cc,R=Rc,prims=jb,draw=sp.get('front') or front,obj=ob('jack'),mats=[JACK],shade=(.62,.60,.72)))
    # scarf: two turns and a tail
    for j,(y0,R0,R1,tu,tl,ph) in enumerate(((11.2,9.6,8.8,3.7,(10,4),.4),(15.0,8.2,7.6,3.5,(-6,-6),1.7)) if not sp.get('noscarf') else ()):
        A=np.linspace(0,2*math.pi,19)+ph; T_=Rc@rot(0,tl[0],tl[1]); pts=[c(0,y0,.3)+T_@V(math.sin(a)*R0,math.sin(3*a+j)*.35,math.cos(a)*R1) for a in A]; m.chain(pts,[tu*(1+.10*math.sin(2*a+j*2)) for a in A],SCARF,ob('scarf'),'r%d'%j,None,0)
        for a0,da,b0,b1 in((.2,.5,-1.0,.6),(1.3,.45,-.7,1.0),(-.9,.5,.9,-.8),(2.6,.5,-.9,.7),(-2.2,.5,-.8,.9),(3.6,.4,.8,-.8)):
            pp=[]
            for t in np.linspace(0,1,14):
                a=a0+da*t; bb=b0+(b1-b0)*t; pp.append(c(0,y0,.3)+T_@(V(math.sin(a)*R0,0,math.cos(a)*R1)+(V(math.sin(a),0,math.cos(a))*math.cos(bb)+V(0,math.sin(bb),0))*(tu+.35)))
            m.world(pp,.8)
    tail=q['tail'] if q['tail'] is not None else [c(-7,13,-8),c(-11,8,-14),c(-15,0,-17),c(-18,-10,-18),c(-20,-20,-18)]
    n=len(tail); gt=m.grp(); tq=curve([tuple(v) for v in [np.r_[t[:2]] for t in tail]],False,1.0) if False else None; tt=np.linspace(0,n-1,(n-1)*3+1); TT=np.array(tail,float); C_=[np.interp(tt,range(n),TT[:,k]) for k in range(3)]; C_=np.stack([g1(c_,1.2,False) for c_ in C_],1); N_=len(C_)
    for i in range(N_-1 if not sp.get('noscarf') else 0):
        u=i/(N_-1); w0=2.9+1.5*u; w1=2.9+1.5*(i+1)/(N_-1); mt=SCB if N_-7<=i<=N_-5 else SCARF; m.cone(C_[i],C_[i+1]+(C_[i+1]-C_[i])*(0 if i==N_-2 else .12),w0,w1,mt,ob('scarf'),'tail',gt,0,1.35,.34,q.get('tailh',(0,.2,1)),cap=.35 if i>=N_-2 else None)
    # trousers and shoes
    if q['legs']:
        g=m.grp(); m.ell(r(0,-1.0,0),Rp,(10.9,8.6,8.6),PANT,ob('pant'),'p',g,0)
        for s,S in((-1,'R'),(1,'L')):
            hp_=r(s*5.8,-4,0); an=V(q[S+'a']); kn=ik(hp_,an,34,33,Rp@V(q[S+'kn'])); th=m.cone(hp_,kn,8.3,5.7,PANT,ob('pant'),'t'+S,g,3); g2=m.grp(); e=kn+(an-kn)*.86; sh=m.cone(kn,e,5.3,6.9,PANT,ob('pant'),'s'+S,g2,0,cap=1.4,mat2=DARK); m.ell(kn,np.eye(3),(5.75,5.75,5.75),PANT,ob('pant'),'s'+S,g2,.8); ck=kn+(an-kn)*.33-nz(Rp@V(q[S+'kn']))*1.6; m.ell(ck,frame(kn-an,Rp@V(q[S+'kn'])),(5.6,9.5,5.8),PANT,ob('pant'),'s'+S,g2,3); m.cone(kn,an,4.6,3.4,SKIN,ob('leg'+S),'l',None,0)
            for (v0,a0,a1,dv) in((.12,-80,10,.10),(.86,-50,50,.05),(.7,20,100,-.07)): m.mark(th,[(v0,a0),(v0+dv,(a0+a1)/2),(v0+dv*.4,a1)],.8)
            for (v0,a0,a1,dv) in((.10,-60,40,-.05),(.55,-90,-10,.09),(.8,0,80,-.08)): m.mark(sh,[(v0,a0),(v0+dv,(a0+a1)/2),(v0+dv*.4,a1)],.8)
            F=rot(*q[S+'ft']); f=lambda x,y,z:an+F@(V(x*1.2,y*1.0,z*1.16)); g3=m.grp(); o=ob('shoe'+S)
            m.box(f(0,-6.7,4.0),F,(5.9,1.9,13.4),1.8,SOLE,o,'s',None,0); m.cone(f(0,-3.0,-2.6),f(0,-3.4,10.6),5.3,4.7,SHOE,o,'u',g3,0,1.06,1,F[:,1]); m.cone(f(0,-2,-3.0),f(0,4.4,-2.6),4.7,5.0,SHOE,o,'u',g3,1.5,cap=1.2,mat2=DARK); m.cone(f(0,-1.6,1.4),f(0,4.8,.2),3.2,3.0,SHOE,o,'u',g3,1.6)
            m.ell(f(0,-4.2,12.0),F,(5.7,3.4,4.9),SOLE,o,'toe',None,0)
            for z,y in((3.4,1.5),(5.6,.5),(7.8,-.2)): m.world([f(x,y-abs(x)**2*.16+.35,z+abs(x)*.12) for x in np.linspace(-2.9,2.9,12)],1.1,2)
    if q.get('tin',0 if sp else 1):                          # her lunch tin on a strap, on his right hip
        T_=Rp@rot(-84,4,6); o_=r(-15.5,1.5,1.5); i1=len(m.P); g=m.grp(); m.box(o_,T_,(10.4,6.6,3.9),2.0,74 if 0 else 71,ob('tin'),'b',g,0); m.box(o_+T_@V(0,1.4,0),T_,(10.9,.7,4.4),.5,BUCK,ob('tin'),'rim',None,0); m.box(o_+T_@V(0,2.4,4.2),T_,(1.9,1.9,.7),.4,SOLE,ob('tin'),'cl',None,0)
        for pts in([c(9.5,12.5,3.5),c(4.5,6,10.2),c(-3,-4,10.6),c(-9.5,-12.5,8.8),r(-13.6,8,5.4),o_+T_@V(5,6,0)],[c(9.5,12.5,3.5),c(8.5,8,-8.6),c(-1,-3,-9.8),c(-9,-12,-8.8),r(-13.8,7.5,-4.5),o_+T_@V(-5,6,0)]):
            P0=curve([tuple(v[:2]) for v in pts],False,1.)[0] if 0 else None; tt=np.linspace(0,len(pts)-1,16); PP=np.stack([g1(np.interp(tt,range(len(pts)),[v[k] for v in pts]),1.,False) for k in range(3)],1); [m.cone(PP[i],PP[i+1],1.7,1.7,13 if 0 else 11,ob('strap'),0,gg_,0,1,.5,PP[i]-cc) for gg_ in (m.grp(),) for i in range(15)]
    if sp.get('extra'): sp['extra'](m,dict(c=c,r=r,h=h,Rc=Rc,Rp=Rp,Rh=Rh,arm=P_,ob=ob,q=q))
    mp=sp.get('mats')
    if mp:
        for c_ in m.P[i0:]: c_.mat=mp.get(c_.mat,c_.mat); c_.mat2=mp.get(c_.mat2,c_.mat2)
        for d_ in m.decals[d0:]: d_['mats']=[mp.get(x,x) for x in d_['mats']]
    return m,dict(head=hc,Rh=Rh,chest=cc,Rc=Rc,arm=P_,root=root,wrist={('R','L')[i]:P_[i][2] for i in(0,1)})
