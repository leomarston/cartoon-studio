"""episode three: soup, and the man it happens to"""
from cast3 import *
from boy import LOCKS,lock
SOUP,SOUPD,CARR,PASTA,JUMP,JUMPD,CAP2,BOOT,BOOTS,GOLD,BAG,MASK,FOAM,SCAP,THER,THERL,KNOB,BARS,GUARD=range(111,130)
PAL.update({SOUP:('#e8602c','#a8303a','#ffc08a'),SOUPD:('#b8322c','#6d1c36','#f08a5a'),CARR:('#f6a12e','#b8603a',None),PASTA:('#f6e0a0','#c09a6a',None),JUMP:('#2f3a5c','#1a1f3e',None),JUMPD:('#e9e2d2','#a094ac',None),CAP2:('#2c2c40','#171628',None),BOOT:('#8a5230','#4c2834','#d9945a'),BOOTS:('#2b2230','#17121f',None),GOLD:('#f2c23c','#b0742c','#fff0a8'),BAG:('#b9a27c','#75605c',None),MASK:('#1c1a28','#100e1a',None),FOAM:('#f6fbfd','#b4d0e0',None),SCAP:('#e87a9c','#a8486e',None),THER:('#3f8f8a','#24535f','#a4dcd0'),THERL:('#e8c45a','#a87a3c',None),KNOB:('#c3ccd4','#6d7a90','#ffffff'),BARS:('#5d6884','#2f3654',None),GUARD:('#4a6a9c','#2a3a68',None)})
def bits(m,pts,tag,seed=1):
    """what swims in it"""
    r=random.Random(seed)
    for i,(p,n) in enumerate(pts):
        p=V(p); n=nz(n); k=i%3
        if k==0: m.cone(p,p+n*1.5,4.0,3.8,CARR,tag,('c',i),None,0,cap=.5); m.cone(p+n*1.3,p+n*1.75,1.9,1.8,LEM,tag,('cc',i),None,0,cap=.2)
        elif k==1: m.ell(p,np.eye(3),(2.7,2.6,2.7),PEA,tag,('p',i),None,0)
        else: u=nz(np.cross(n,(.3,1,.2))); v=np.cross(n,u); m.chain([p+n*.5+(u*math.cos(a)+v*math.sin(a))*3.2 for a in np.linspace(.3,4.6,8)],[1.15]*8,PASTA,tag,('n',i),None,0)
def souphead(m,o,R,k=1.,face={},tag='sp',hair=1,sq=1.,lag=(0,0,0),g=None,look_=1,bare=0):
    """his head, but soup: his hair is a splash that forgot to come down"""
    o=V(o); h=lambda x,y,z:o+R@(V(x,y*sq,z)*k); i0=len(m.P); g=g or m.grp(); w=k/math.sqrt(max(.4,sq)); hp=[m.ell(h(0,0,0),R,(12.4*w,12.2*k*sq,12.6*w),SOUP,tag,'b',g,0),m.cone(h(0,-4.5,2.4),h(0,-13.,5.6),9.2*w,4.4*w,SOUP,tag,'b',g,5*k,1.08,1,R[:,2])]
    if not bare: m.decals.append(dict(o=o,R=R,prims=hp,draw=lambda K,f=face:sface(K,f),obj=tag,mats=[SOUP],shade=(.74,.62,.66),sc=k))
    if hair:
        L_=R.T@V(lag)
        for i,(a,b,t,r0) in enumerate(LOCKS):
            if i%2 and i>4 and hair<2: continue
            lock(m,g if 0 else m.grp(),[h(*(V(a)*1.0)),h(*(V(b)*1.04)),h(*(V(t)*(1.12,1.12,1.06)))],r0*k*1.12,tag+'h',i,(R@V(lag)*(1. if i>11 else .5)),mat=SOUPD)
            if i in(8,12,15,18) or i%5==0: m.ell(h(*(V(t)*1.24+V(0,1.5,0)+L_*.8)),np.eye(3),(1.9*k,2.1*k,1.9*k),SOUPD,tag+'h',('d',i),None,0)
        m.ell(h(0,3.0,-2.0),R,(12.9*w,11.8*k*sq,13.0*w),SOUPD,tag+'h','cap',(g2:=m.grp()),0); m.box(h(0,-9.4,9.5),R,(13.4*k,14.0*k,11.5*k),5*k,-1,tag+'h','cap',g2,2*k,op=1)
    return h
def sface(K,f):
    """the same face; the eyes may swim: float=(left x,y, right x,y)"""
    f=dict(f); fl=f.pop('float',None)
    if fl is None: face(K,f); return
    for s,(dx,dy) in((-1,fl[:2]),(1,fl[2:])):
        cx,cy=s*4.8+dx,-3.6+dy; K.fill([(cx+math.cos(a)*3.6,cy+math.sin(a)*2.9) for a in np.linspace(0,6,12)],'#f6f1ea'); K.line([(cx+math.cos(a)*3.6,cy+math.sin(a)*2.9) for a in np.linspace(0,6.283,17)],.5,taper=False); lx,ly=f.get('look',(0,0)); K.fill([(cx+lx+math.cos(a)*1.4,cy+ly+math.sin(a)*1.6) for a in np.linspace(0,6,12)],'#a3520e'); K.fill([(cx+lx+math.cos(a)*.75,cy+ly+math.sin(a)*.9) for a in np.linspace(0,6,10)],'#140a10'); K.fill([(cx-3.4,cy+3.6,1),(cx,cy+4.6),(cx+3.4,cy+3.8,1),(cx+3.0,cy+5.0),(cx-2.8,cy+5.0)],'#160d14')
    face(K,dict(f,eyes='keine'))
def neckscarf(m,o,R,r0=9.6,tag='sk',tail=None,n=2):
    """her scarf, whatever he is"""
    o=V(o)
    for j in range(n): m.chain([o+R@V(math.sin(a)*(r0-j*1.2),j*4.2+math.sin(3*a+j)*.5,math.cos(a)*(r0-1-j*1.2)) for a in np.linspace(0,6.283,19)],[3.7]*19,SCARF,tag,'r%d'%j,None,0)
    if tail is not None:
        N=len(tail); g=m.grp()
        for i in range(N-1): m.cone(V(tail[i]),V(tail[i+1])+(V(tail[i+1])-V(tail[i]))*.1,3.0+1.4*i/(N-1),3.0+1.4*(i+1)/(N-1),SCB if N-6<=i<=N-4 else SCARF,tag,'t',g,0,1.35,.34,(0,.2,1))
def column(m,o,top,r0,r1,puddle=0.,f=0,tag='sp',g=None,wob=1.):
    """soup standing up: from a puddle to under his chin"""
    o,top=V(o),V(top); g=g or m.grp(); n=9; ts=np.linspace(0,1,n); up=nz(top-o); sx=nz(np.cross(up,(0,0,1))); o=o+V(0,r0*.86,0) if puddle else o; q=[o+(top-o)*t+sx*math.sin(t*5.2-f*.55)*2.2*wob*math.sin(t*math.pi) for t in ts]; rr=[(r0+(r1-r0)*t**.7)*(1+.07*wob*math.sin(t*9+f*.8)) for t in ts]
    m.chain(q,rr,SOUP,tag,'b',g,3)
    if puddle: puddle_(m,o-V(0,r0*.86,0),puddle,f,tag,g)
    return g,q
def puddle_(m,o,R0,f=0,tag='sp',g=None,flat=1.8,seed=2):
    o=V(o); g=g or m.grp(); r=random.Random(seed); m.cone(o+V(0,.2,0),o+V(0,flat,0),R0,R0*.94,SOUP,tag,'b',g,2.5,1,.72,(0,0,1),cap=.8)
    for i in range(6): a=i*1.05+r.uniform(-.3,.3); d=R0*(.86+.08*math.sin(f*.4+i*2)); q=R0*r.uniform(.22,.38); m.cone(o+V(math.cos(a)*d,.2,math.sin(a)*d*.72),o+V(math.cos(a)*d,flat*.86,math.sin(a)*d*.72),q,q*.9,SOUP,tag,'b',g,3,1,.72,(0,0,1),cap=.7)
    return g
def tentacle(m,a,b,g=None,r0=5.2,r1=4.0,sag=6,tag='sp',hand_=1,f=0,mid=None):
    """an arm. it pours"""
    a,b=V(a),V(b); c=V(mid) if mid is not None else (a+b)/2+V(0,-sag,0); T=np.linspace(0,1,9)[:,None]; q=(1-T)**2*a+2*T*(1-T)*c+T*T*b; m.chain([v for v in q],[r0+(r1-r0)*t for t in T[:,0]],SOUP,tag,'a%g'%round(b[0]),None,0); d=nz(b-c)
    if hand_:
        m.ell(b+d*3,frame(d,(0,0,1)),(5.6,6.4,4.6),SOUP,tag,('h',round(b[0])),(gh:=m.grp()),0); u=nz(np.cross(d,(0,0,1)))
        for s in(-1,0,1): m.cone(b+d*6+u*s*3,b+d*(11.5-abs(s)*1.6)+u*s*5.2,2.6,1.9,SOUP,tag,('h',round(b[0])),gh,1.)
        m.ell(b+d*13+V(0,-5-(f%8)*1.6,0),np.eye(3),(1.6,2.0,1.6),SOUP,tag+'d',round(b[0]),None,0)
SD=dict(o=(0,0,0),hd=(0,64,0),R=(0,0,0),pud=34,k=1.,face={},ra=None,la=None,f=0,r0=15,r1=8.5,sq=1.,lag=(0,0,0),tail=None,hair=1,bits=1)
def soupboy(p={},m=None,tag='sp'):
    """standing up out of his own puddle"""
    q=dict(SD); q.update(p); m=m or Mod(); R=rot(*q['R']); hd=V(q['hd']); k=q['k']; nk=hd-R@V(0,20*k,-1); g,C_=column(m,q['o'],nk,q['r0']*k,q['r1']*k,q['pud'],q['f'],tag); souphead(m,hd,R,k,q['face'],tag,q['hair'],q['sq'],q['lag'],g)
    neckscarf(m,nk-V(0,1,0),np.eye(3),(q['r1']+1.0)*k,tag+'k',q['tail'])
    s0=C_[6]
    for key,s in(('ra',-1),('la',1)):
        if q[key] is not None: tentacle(m,s0+V(s*7*k,0,2),q[key],tag=tag,f=q['f'],r0=5.0*k,r1=4.2*k)
    if q['bits']:
        o=V(q['o']); P_=q['pud']; B=[(o+V(-P_*.62,1.7,P_*.34),(0,1,.2)),(o+V(P_*.58,1.7,P_*.30),(0,1,.2)),(o+V(P_*.1,1.8,P_*.56),(0,1,.2)),(C_[2]+V(3,0,q['r0']*k*.86),(.2,.1,1)),(C_[4]+V(-6,0,(q['r0']*.5+q['r1']*.5)*k*.72),(-.4,.1,1)),(C_[3]+V(-9,3,8*k),(-.5,.2,1))]; bits(m,B if q['pud'] else B[3:],tag+'i')
    return m,dict(head=hd,R=R,g=g,C=C_)
def slug(m,P_,rad,R=None,face={},tag='sp',k=1.,f=0,bits_=1,hair=1,drops=0):
    """soup on its way through something: points from the tail to the head"""
    g=m.grp(); n=len(P_); m.chain([V(v) for v in P_],[rad*(.35+.65*min(1,(i+1)/n*2.2))*(1+.08*math.sin(i*1.1-f*.9)) for i in range(n)],SOUP,tag,'b',g,2); d=nz(V(P_[-1])-V(P_[-3])); hd=V(P_[-1])+d*4*k; R=np.eye(3) if R is None else R; souphead(m,hd,R,k,face,tag,hair,g=g,lag=-d*3)
    if bits_: bits(m,[(V(P_[int(n*t)])+V(0,0,rad*.86),(0,0,1)) for t in(.35,.55,.72)],tag+'i')
    return hd
# ------------------------------------------------ the man with the big boots
def rfront(K):
    for i in range(7): y=15-i*5.2; K.fill([(-17,y,1),(17,y,1),(17,y-2.6,1),(-17,y-2.6,1)],'#e9e2d2')
    K.fill([(-8,16,1),(8,16,1),(6.4,11.8),(0,10.6),(-6.4,11.8)],'#2f3a5c'); K.line([(-6.4,11.8),(0,10.6),(6.4,11.8)],.5)
def rface(K,f):
    K.fill([(-13,-.2,1),(-6,1.2),(0,.2),(6,1.2),(13,-.2,1),(13,-6.6,1),(6.5,-7.6),(1.6,-5.4),(-1.6,-5.4),(-6.5,-7.6),(-13,-6.6,1)],'#1c1a28'); f2=dict(f); f2.setdefault('iris',('#7a92b4','#3f5478','#1f2a48')); bi,bo=f.get('brow',(0,0)); face(K,f2)
    K.line([(-4.6,-14.4),(-4.0,-15.6)],.34); K.line([(-1.4,-15.2),(-1.2,-16.4)],.34); K.line([(2.2,-15.2),(2.2,-16.4)],.34); K.line([(5.0,-14.2),(4.6,-15.6)],.34)
def rcap(m,h,Rh,lag,ob): m.ell(h(0,5.2,-1.6),Rh,(13.0,10.2,13.4),CAP2,ob('hat'),0,None,0); m.chain([h(math.sin(a)*13.2,3.4,-1.6+math.cos(a)*13.4) for a in np.linspace(0,6.283,19)],[2.7]*19,CAP2,ob('hat'),1,None,0); m.ell(h(0,16.2,-2),Rh,(3.4,3.2,3.4),CAP2,ob('hat'),2,None,0); m.chain([h(0,-7.4,13.4),h(.4,-8.2,17.0),h(.2,-10.6,18.6)],[2.0,2.3,1.9],SKM,ob('nose'),0,None,0)
def boots_x(m,d):
    q=d['q']
    for s,S in((-1,'R'),(1,'L')):
        if S in q.get('noboot',''): continue
        an=V(q[S+'a']); F=rot(*q[S+'ft']); f=lambda x,y,z:an+F@V(x,y,z); g=m.grp(); m.cone(f(0,-2,-1),f(0,19,-1),8.4,9.8,BOOT,d['ob']('bo'+S),'s',g,0,1,1.04,F[:,2],cap=1.4,mat2=DARK); m.cone(f(0,-3,-3),f(0,-3.6,15),8.4,8.2,BOOT,d['ob']('bo'+S),'s',g,3,1.02,.92,F[:,1]); m.ell(f(0,-3.4,18),F,(8.8,7.4,8.0),BOOT,d['ob']('bo'+S),'t',g,2); m.box(f(0,-9.6,7),F,(9.2,1.9,19.6),1.7,BOOTS,d['ob']('bo'+S),'so',None,0); m.cone(f(0,17.4,-1),f(0,20.6,-1),11.0,11.0,BOOTS,d['ob']('bo'+S),'cu',None,0,1,1.04,F[:,2],cap=.8,mat2=DARK); m.chain([f(-2.6,15,8.6),f(0,24,11.6),f(2.6,15,8.6)],[1.0]*3,BOOTS,d['ob']('bo'+S),'lp',None,0)
ROB=dict(facefn=rface,hair=rcap,front=rfront,noscarf=1,extra=boots_x,mats={SKIN:SKM,JACK:JUMP,TRIM:JUMP,GLOVE:MASK,PANT:CAP2,SHOE:BOOT,SOLE:BOOTS,EARIN:SAUS})
def rob(m,p,tag='rb',k=1.16):
    i0=m.snap(); q=dict(p,tin=0); r=q.get('root',(0,72,0)); q['root']=(r[0],r[1]+2.2,r[2]); 
    for S in 'RL':
        if S+'a' in q: a=q[S+'a']; q[S+'a']=(a[0],a[1]+2.2,a[2])
    _,o=boy(q,m,tag,dict(ROB)); 
    if k!=1.: rescale(m,i0,k,(r[0],0,r[2]))
    o['k']=k; return o
def sack(m,o,R=None,k=1.,full=1.,tag='sa'): R=np.eye(3) if R is None else R; o=V(o); f=lambda x,y,z:o+R@(V(x,y,z)*k); g=m.grp(); m.ell(f(0,16*full,0),R,(17*k*(.6+.4*full),17*full*k,15*k*(.6+.4*full)),BAG,tag,'b',g,0); m.cone(f(0,28*full,0),f(0,40*full+4,0),9*k,4.4*k,BAG,tag,'b',g,5); m.cone(f(0,40*full+4,0),f(0,48*full+4,0),4.2*k,8.4*k,BAG,tag,'m',None,0,cap=1,mat2=DARK); m.chain([f(math.sin(a)*5,40*full+4,math.cos(a)*5) for a in np.linspace(0,6.283,11)],[1.1*k]*11,BOOTS,tag,'r',None,0); m.ell(f(0,16*full,14.4*k),R,(6*k,6*k,1.4*k),GOLD,tag,'c',None,0)
def bar(m,o,R=None,k=1.,tag='g'): R=np.eye(3) if R is None else R; o=V(o); m.box(o+R@V(0,3.4*k,0),R,(10*k,3.4*k,4.6*k),.8*k,GOLD,tag[0] if isinstance(tag,tuple) else tag,tag,None,0,tx=.10,tz=.16)
def goldpile(m,o,n=5,tag='gp',seed=1,yaw=0):
    o=V(o); R0=rot(yaw)
    for j in range(n):
        for i in range(n-j): bar(m,o+R0@V((i-(n-j-1)/2)*21.5,j*6.9,0),R0@rot(0 if j%2==0 else 0),1.,(tag,j,i)); 
        if j<n-1: [bar(m,o+R0@V((i-(n-j-1)/2)*21.5,j*6.9,-10),R0,1.,(tag,j,i,'h')) for i in range(n-j)]
def vdoor(m,ang=0.,c=(0,128,-258),k=1.,spin=0.,tag='vd'):
    """the round door on its hinge at the left. ang: degrees open"""
    c=V(c); hg=c+V(-104,0,4); A=rot(-ang); f=lambda x,y,z:hg+A@V(x+104,y,z); m.cone(f(0,0,2),f(0,0,20),96*k,96*k,KNOB,tag,'d',None,0,cap=3); m.cone(f(0,0,20),f(0,0,24),74,70,BARS,tag,'i',None,0,cap=2); m.cone(f(0,0,23),f(0,0,27),40,36,THERL,tag,'h',None,0,cap=1.5)
    for a in np.linspace(0,6.283,13)[:-1]: q=f(math.cos(a)*84,math.sin(a)*84,20); m.cone(q,q+A@V(0,0,3.4),5.4,4.6,THERL,tag,('b',a),None,0,cap=.8)
    for i in range(3): a=spin+i*math.pi/3; d=V(math.cos(a)*34,math.sin(a)*34,32); m.cone(f(*(-d*(1,1,-1))),f(*d),2.6,2.6,KNOB,tag,('w',i),None,0); [m.ell(f(s*d[0],s*d[1],32),np.eye(3),(5,5,5),FEYE,tag,('k',i,s),None,0) for s in(-1,1)]
    m.ell(f(0,0,33),A,(8,8,5),THERL,tag,'c',None,0)
    for y in(-46,46): m.cone(hg+V(0,y-13,4),hg+V(0,y+13,4),6.5,6.5,THERL,tag,('g',y),None,0)
def flask(m,o,R=None,k=1.,lid=1,tag='fk'):
    R=np.eye(3) if R is None else R; o=V(o); f=lambda x,y,z:o+R@(V(x,y,z)*k); m.cone(f(0,0,0),f(0,23,0),7.2*k,7.0*k,THER,tag,'b',None,0,cap=1.4*k); m.cone(f(0,6,0),f(0,10,0),7.7*k,7.7*k,SCB,tag,'s',None,0,cap=.5*k); m.cone(f(0,1,0),f(0,2.6,0),7.8*k,7.8*k,THERL,tag,'r',None,0,cap=.4*k); m.cone(f(0,23,0),f(0,27,0),6.0*k,5.2*k,KNOB,tag,'n',None,0,cap=.8*k,mat2=SOUP)
    if lid: m.cone(f(0,24.6,0),f(0,34,0),6.6*k,6.0*k,THERL,tag,'l',None,0,cap=1.2*k)
def ladle(m,o,d,k=1.,full=1,tag='la'):
    """o: the bowl. d: where the handle goes"""
    o,d=V(o),nz(d); g=m.grp(); m.ell(o,np.eye(3),(9*k,7*k,9*k),KNOB,tag,'b',g,0); m.box(o+V(0,8.2*k,0),np.eye(3),(12*k,7*k,12*k),.5,-1,tag,'b',g,.5,op=1)
    if full: m.ell(o+V(0,.6*k,0),np.eye(3),(8.4*k,2.6*k,8.4*k),SOUP,tag,'s',None,0)
    m.chain([o+V(0,1,0)+d*(8.4*k)*(1,0,1),o+d*22*k+V(0,3,0)*k,o+d*62*k],[1.5*k,1.4*k,1.7*k],KNOB,tag,'h',None,0)
SHOW_OLD=dict(OLDM,hair=lambda m,h,Rh,lag,ob:(m.ell(h(0,6.2,-1),Rh,(14.6,11.0,14.6),SCAP,ob('hat'),0,None,0),m.chain([h(math.sin(a)*14.0,1.6+math.sin(a*9)*.8,-1+math.cos(a)*14.0) for a in np.linspace(0,6.283,37)],[1.8]*37,SCAP,ob('hat'),1,None,0)),front=lambda K:None,mats={SKIN:SKM,JACK:SKM,TRIM:SKM,GLOVE:SKM,PANT:SKM,SHOE:SKM,SOLE:SKM,EARIN:SAUS})

def booteye(m,an,F,look_=(0,0),blink=0,side=1,tag='be',k=1.):
    """he's in there. one eye to a boot"""
    f=lambda x,y,z:V(an)+F@V(x,y,z); o=f(0,22,9); g=m.grp(); m.ell(o,F,(8.6*k,8.0*k,7.2*k),SOUP,tag,'b',g,0); m.ell(f(5,17,10),F,(4,5,4),SOUP,tag,'b',g,3); i=len(m.P)-2
    for j,(x,y) in enumerate(((-5,8),(0,10.5),(5.5,7.6))): m.cone(f(x*.6,26,7),f(x*1.3,26+y,5+j),3.0,.6,SOUPD,tag+'h',j,None,0)
    m.decals.append(dict(o=o,R=F,prims=[i],draw=lambda K:[K.fill([(math.cos(a)*5.4,.2+math.sin(a)*4.9*(1-blink)) for a in np.linspace(0,6,14)],'#f6f1ea') if blink<.7 else K.line([(-5,.4),(0,-1.2),(5,.4)],1.0),K.line([(math.cos(a)*5.4,.2+math.sin(a)*4.9) for a in np.linspace(0,6.283,17)],.6,taper=False) if blink<.7 else None,K.fill([(look_[0]*2+math.cos(a)*2.3,.2+look_[1]*1.6+math.sin(a)*2.5) for a in np.linspace(0,6,12)],'#a3520e') if blink<.7 else None,K.fill([(look_[0]*2+math.cos(a)*1.2,.2+look_[1]*1.6+math.sin(a)*1.4) for a in np.linspace(0,6,10)],'#140a10') if blink<.7 else None,K.fill([(-6*side,7.4,1),(0,7.0),(6*side,5.0,1),(6*side,6.4,1),(0,8.6),(-6*side,8.9,1)],'#160d14')],obj=tag,mats=[SOUP],far=24))

def eyeball(m,o,k=1.,look_=(0,0),blink=0.,s=1,tag='eb',brow=0.,tilt=0.,yaw=0.):
    """an eye that sits on the soup like a fried egg. look_: x right, y up"""
    o=V(o); R=rot(yaw); g=m.grp(); m.ell(o,np.eye(3),(6.2*k,(6.2*(1-.62*blink)+.6)*k,5.6*k),FOAM if blink<.8 else SOUP,tag,'b',g,0); i=len(m.P)-1
    if blink<.8:
        m.decals.append(dict(o=o,R=R,prims=[i],draw=lambda K:[K.fill([(look_[0]*2.6*k+math.cos(a)*2.7*k,(.4+look_[1]*2.2)*k+math.sin(a)*2.8*k*(1-blink*.7)) for a in np.linspace(0,6,14)],'#d9791a'),K.fill([(look_[0]*2.6*k+math.cos(a)*1.45*k,(.4+look_[1]*2.2)*k+math.sin(a)*1.6*k*(1-blink*.7)) for a in np.linspace(0,6,12)],'#140a10'),K.fill([((look_[0]*2.6-1.1)*k+math.cos(a)*.6*k,(1.6+look_[1]*2.2)*k+math.sin(a)*.6*k) for a in np.linspace(0,6,8)],'#ffffff')],obj=tag,mats=[FOAM],far=12*k))
    m.chain([o+R@(V(-6*s,7.6+brow*3-tilt*2.2,2.)*k),o+R@(V(0,9.6+brow*3.6,2.6)*k),o+R@(V(6*s,7.6+brow*3+tilt*2.2,2.)*k)],[1.5*k,1.9*k,1.1*k],CAP2,tag+'w','w',None,0)
