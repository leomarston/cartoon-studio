"""episode seven: a bulb of garlic, and the one person who minds"""
from cast7 import *
CAPE,CAPR2,VSKN,VHAI,VVES,GARL,GARP,GROO,MIRR,MIRD,DESK,VINY,PEG,BOWLG,PUNC,BATB,TUX=range(200,217)
PAL.update({CAPE:('#2c2448','#17102c','#5a4c8a'),CAPR2:('#c42a48','#6e1636',None),VSKN:('#c8d4c0','#8492a0',None),VHAI:('#231c38','#120c20','#5a5488'),VVES:('#8a2c4a','#501a38',None),GARL:('#f6efe0','#b8a4c0','#ffffff'),GARP:('#a87ab0','#6a4a84',None),GROO:('#e0cfa8','#9c8280',None),MIRR:('#cfe0f4','#7c8cc0','#ffffff'),MIRD:('#8a9ac8','#56609c',None),DESK:('#5a4a8a','#36285e',None),VINY:('#241c30','#140e1c',None),PEG:('#e8b868','#a87848',None),BOWLG:('#bfe4ea','#7ea6c4',None),PUNC:('#e85a78','#a03058',None),BATB:('#3a2f5c','#1f1638',None),TUX:('#f4eefa','#aaa0c8',None)})
def vface(K,f):
    ey=f.get('eyes'); ms=f.get('mouth','smirk'); bi,bo=f.get('brow',(0,0)); lx,ly=f.get('look',(0,0)); op=f.get('open',1.); y=-11.4
    for s in(-1,1):
        X=lambda P:[(p[0]*s,*p[1:]) for p in P]; K.fill(X([(1.2,-1.4,1),(4.6,1.6),(9.4,1.0,1),(8.8,-5.8),(4.6,-7.6),(1.6,-5.4)]),'#7a6a90')
        if ey=='zu': K.fill(X([(1.6,-3.7,1),(8.6,-.9,1),(8.9,-1.9,1),(4.2,-3.8),(8.8,-5.9,1),(8.4,-6.8,1)]),'#160d1c')
        elif ey=='froh': K.fill(X([(1.7,-4.9,1),(3.4,-2.3),(5.4,-1.6),(7.4,-2.4),(8.8,-4.6,1),(7.3,-3.5),(5.3,-2.8),(3.4,-3.5)]),'#160d1c')
        else:
            h=3.0*op; w=X([(1.9,-3.6,1),(3.2,-3.4+h*.55),(5.6,-3.4+h*.62),(8.6,-2.8,1),(7.0,-5.0-h*.2),(4.2,-5.6-h*.2)]); K.fill(w,'#fdf6da'); K.clip(w); r_=1.5 if not f.get('pin') else .8; K.fill([(5.0*s+lx+math.cos(a)*r_,-3.7+ly+math.sin(a)*r_*1.15) for a in np.linspace(0,6,11)],'#c8243c'); K.fill([(5.0*s+lx+math.cos(a)*r_*.45,-3.7+ly+math.sin(a)*r_*.55) for a in np.linspace(0,6,9)],'#1c0a14'); K.end(); K.line(X([(1.7,-3.5),(3.2,-3.2+h*.6),(5.6,-3.2+h*.68),(9.0,-2.6)]),.75)
        K.fill(X([(.8,-.6+bi,1),(3.6,2.4+bi*.4),(9.8,4.6+bo,1),(10.2,3.4+bo,1),(4.4,1.0+bi*.4),(1.4,-1.8+bi,1)]),'#1c1430')
    K.line([(1.2,-6.0),(1.6,-8.2),(.2,-8.8)],.42); K.line([(-6.2,-7.0),(-5.2,-9.8)],.3); K.line([(6.2,-7.0),(5.2,-9.8)],.3)
    fang=lambda x,t,l=1.9: K.fill([(x-.75,t,1),(x+.75,t,1),(x,t-l,1)],'#ffffff')
    if ms=='smirk': K.line([(-4.2,y+.6),(-1,y-.4),(2.6,y),(5.2,y+1.7)],.62); fang(-2.3,y,1.7); fang(2.7,y+.1,1.7)
    if ms=='grins': P=[(-5.4,y+1.8,1),(-1.8,y+.8),(1.8,y+.8),(5.4,y+1.8,1),(3.6,y-1.4),(0,y-2.2),(-3.6,y-1.4)]; K.fill(P,'#4c1020'); fang(-2.8,y+1.0,2.3); fang(2.8,y+1.0,2.3); K.line([p[:2] for p in P]+[P[0][:2]],.5)
    if ms=='schrei': P=[(-4.4,y+2.4,1),(0,y+3.0),(4.4,y+2.4,1),(4.0,y-3.2),(0,y-5.4),(-4.0,y-3.2)]; K.fill(P,'#4c1020'); K.clip(P); K.fill(ellk(0,y-4.8,2.8,1.8),'#d9686a'); K.end(); fang(-2.6,y+2.5,2.4); fang(2.6,y+2.5,2.4); K.line([p[:2] for p in P]+[P[0][:2]],.5)
    if ms=='o': K.fill(ellk(0,y,1.7,2.2),'#4c1020')
    if ms=='flat': K.line([(-3.4,y),(0,y-.3),(3.6,y)],.6); fang(-2.0,y,1.5); fang(2.0,y,1.5)
    if ms=='welle': K.line([(x,y+math.sin(x*2.1)*.6) for x in np.linspace(-3.8,3.8,22)],.6); fang(-2.4,y,1.4); fang(2.4,y,1.4)
    if f.get('peg'): K.fill([(-1.6,-4.0,1),(1.6,-4.0,1),(1.9,-10.0,1),(-1.9,-10.0,1)],'#e8b868'); K.line([(-1.6,-4.0),(1.6,-4.0),(1.9,-10.0),(-1.9,-10.0),(-1.6,-4.0)],.5,taper=False); K.line([(-1.8,-7.4),(1.8,-7.4)],.6,taper=False)
def ellk(x,y,a,b,n=13): return [(x+math.cos(q)*a,y+math.sin(q)*b) for q in np.linspace(0,6.283,n+1)[:-1]]
def vhair(m,h,Rh,lag,ob):
    g=m.grp(); m.ell(h(0,3.2,-2.2),Rh,(12.4,12.2,12.8),VHAI,ob('hair'),'cap',g,0); m.box(h(0,-8.4,9.5),Rh,(13,13.0,11.5),4,-1,ob('hair'),'cap',g,1.4,op=1); m.cone(h(0,10.4,8.2),h(0,3.4,12.0),5.2,.4,VHAI,ob('hair'),'wp',None,0,1,.5)
    for s in(-1,1): m.cone(h(s*12.0,-3,-1),h(s*15.4,6.4,-3.4),2.6,.4,SKIN,ob('head'),('ear',s),None,0,.7,1.2)
def vfront(K):
    K.fill([(-8.4,15,1),(8.4,15,1),(9.0,6),(5,-20,1),(-5,-20,1),(-9.0,6)],'#f4eefa'); K.fill([(-9,4,1),(-3.4,-4,1),(0,-7),(3.4,-4,1),(9,4,1),(8,-20,1),(-8,-20,1)],'#8a2c4a'); K.line([(-9,4),(-3.4,-4),(0,-7),(3.4,-4),(9,4)],.5); K.fill([(0,11,1),(-5.6,14,1),(-5.6,8,1)],'#c42a48'); K.fill([(0,11,1),(5.6,14,1),(5.6,8,1)],'#c42a48'); [K.fill(ellk(0,y,.9,.9),'#f0c860') for y in(-10,-14,-18)]
def cape(m,d):
    c,Rc,ob,q=d['c'],d['Rc'],d['ob'],d['q']; sw=q.get('sway',0.); lift=q.get('lift',0.); hem=q.get('hem',-84); g=m.grp(); m.cone(c(0,9,-3.6),c(sw*14,hem+22*lift,-12-16*abs(sw)-20*lift),13.6,31+10*lift,CAPE,ob('cape'),'b',g,0,1.06,.62,Rc[:,2],cap=1.4); m.cone(c(0,0,18),c(sw*14,hem-14,14),11,31,CAPR2,ob('cape'),'b',g,0,1.0,1.0,Rc[:,2],cap=1.,op=1)
    for s in(-1,1): m.box(c(s*9.6,19.5,-3.6),Rc@rot(s*-34,-12,s*-16),(8.4,12.5,1.5),.9,CAPE,ob('col'),s,None,0,tx=.32); m.box(c(s*9.0,19.0,-2.2),Rc@rot(s*-34,-12,s*-16),(7.0,11.0,1.0),.7,CAPR2,ob('col'),('i',s),None,0,tx=.32)
    if q.get('wings'):
        for i,s in((0,-1),(1,1)): sh,el,wr=d['arm'][i]; [m.cone(a,c(s*(8+k*7),-48-8*k+10*lift,-6),2.4,11.5,CAPE,ob('wing%d'%s),k,None,0,1.0,.16,Rc[:,2],cap=.6) for k,a in enumerate((el,wr))]
VAM=dict(facefn=vface,hair=vhair,front=vfront,noscarf=1,extra=cape,mats={SKIN:VSKN,JACK:VHAI,TRIM:VHAI,GLOVE:TUX,PANT:VHAI,SHOE:CAP2,SOLE:CAP2,EARIN:VVES})
def vamp(m,p,tag='vp',k=1.34):
    i0=m.snap(); q=dict(p,tin=0); r=q.get('root',(0,76,0)); _,o=boy(q,m,tag,dict(VAM)); rescale(m,i0,k,(r[0],0,r[2])); o['k']=k; o['c0']=V(r[0],0,r[2]); return o
def bat(m,o,g=0,k=1.,yaw=0,face=1,tag='bat',peg=0):
    R=rot(yaw); o=V(o); f=lambda x,y,z:o+R@(V(x,y,z)*k); m.ell(o,R,(8*k,8.6*k,7.4*k),BATB,tag,'b',None,0); fl=math.sin(g*1.5)
    for s in(-1,1):
        m.cone(f(s*4.4,6,0),f(s*7.4,14.6,-1),3.2*k,.4*k,BATB,tag,('e',s),None,0,1,.5); a1=fl*38; Rw=R@rot(0,0,s*(a1+8)); e1=f(s*6,1,-2)+Rw@V(s*17,0,0)*k; Rv=R@rot(0,0,s*(a1*1.6-18)); m.cone(f(s*5,1,-2),e1,5.2*k,8.0*k,BATB,tag+'w%d'%s,'a',None,0,1.,.12,R[:,2],cap=.4); m.cone(e1,e1+Rv@V(s*18,-2,0)*k,8.0*k,1.4*k,BATB,tag+'w%d'%s,'b',None,0,1.,.12,R[:,2],cap=.4)
        m.ell(f(s*3.2,1.6,6.2),R,(2.5*k,2.9*k,1.6*k),FOAM,tag+'y',s,None,0); m.ell(f(s*2.8,1.4,7.6),R,(1.0*k,1.2*k,.8*k),VVES,tag+'y',('p',s),None,0); m.cone(f(s*1.7,-3.2,6.8),f(s*1.7,-6.0,7.2),.9*k,.15*k,FOAM,tag+'y',('f',s),None,0)
    if peg: m.box(f(0,-.8,8.6),R,(1.3*k,3.4*k,1.2*k),.3*k,PEG,tag+'p','p',None,0)
def garlicboy(p={},m=None,tag='gl'):
    """the whole bulb"""
    q=dict(LD9,root=(0,64,0)); q.update(p); m=m or Mod(); o=V(q['root']); R=rot(*q['R']); k=q['k']; sq=q['sq']; w=1/math.sqrt(max(sq,.3)); f=lambda x,y,z:o+R@V(x*k*w,y*k*sq,z*k*w)
    m.ell(f(0,-2,-4),R,(24*k*w,25*k*sq,22*k*w),GARL,tag,'core',None,0)
    for i,a in enumerate((0,62,-62,124,-124,180)): r_=math.radians(a); d=V(math.sin(r_),0,math.cos(r_)); g=m.grp(); Ra=R@rot(a); b=1.18 if i==0 else 1.; m.ell(f(d[0]*15,-3,d[2]*13),Ra@rot(0,-6,0),(17*b*k*w,24*k*sq,14*k*w),GARL,tag,('c',i),g,0); m.cone(f(d[0]*9,14,d[2]*8),f(d[0]*3,37,d[2]*3-1),12*k*w,3.4*k,GARL,tag,('c',i),g,9*k)
    m.cone(f(0,32,-1),f(0,46,-1),4.4*k,2.6*k,GARL,tag+'n','n',None,0,cap=.6*k); [m.chain([f(0,43,-1),f(s*4,56,0),f(s*(9+3*i),66-6*i,2)],[2.2*k,1.9*k,.4*k],HERB,tag+'s',i,None,0) for i,s in enumerate((-.6,1.,-1.2))]
    for x0,s0 in((-9,-.7),(9,.7),(0,0)): 
        if x0: m.world([f(x0*(1.9-.012*(y+20)),y,24-.012*(y+4)**2) for y in np.linspace(-18,26,12)],.7,2.2)
    for i in range(9): a=i/9*6.283; m.cone(f(math.sin(a)*8,-24,math.cos(a)*8+2),f(math.sin(a)*13,-33-3*(i%2),math.cos(a)*12+3),1.5*k,.4*k,GROO,tag+'r',i,None,0)
    m.decals.append(dict(o=f(0,-1,8),R=R,prims=[],draw=lambda K,fc=q['face']:([K.fill([(x-1.3,24,1),(x+1.3,24,1),(x*1.5+1.0,8),(x*1.5-.4,8,1)],'#a87ab0') for x in(-7,0,7)],face(K,fc)),obj=tag,mats=[GARL],shade=(.74,.64,.78),far=34*k,sc=1.22*k))
    if q['limb']: limbs(m,q,f,o,k,tag,GARL,SHOE,PANT,ax=25,ay=-4,lx=8,ly=-24,ar=4.4,lr=5.0,al=20)
    m.chain([f(math.sin(a)*13.4,24+1.2*math.sin(a*2),math.cos(a)*12.6) for a in np.linspace(0,6.283,19)],[4.0*k]*19,SCARF,tag+'k','r',None,0); e=f(10,22,9); lg=V(q.get('lag',(0,0,0))); m.chain([e,e+R@V(5,-8,8)*k+lg*.4,e+R@V(7,-19,9)*k+lg],[3.8*k,4.2*k,4.6*k],SCARF,tag+'k','t',None,0); return m,dict(f=f,R=R)
def mball(m,o,r=22,g=0,k=1.,tag='mir'):
    o=V(o); m.ell(o,np.eye(3),(r,r,r),MIRR,tag,'b',None,0); m.cone(o+V(0,r,0),o+V(0,r+60,0),.7,.7,MIRD,tag,'w',None,0); sp=g*.05
    for i in range(12): a=i/12*3.1416+sp%(math.pi/12); m.world([o+V(math.sin(t)*math.cos(a),math.cos(t),math.sin(t)*math.sin(a))*(r+.15) for t in np.linspace(0,6.283,40)],.34,1.2)
    for e in(-.95,-.6,-.28,.05,.38,.7,1.02): m.world([o+V(math.cos(e)*math.cos(t),math.sin(e),math.cos(e)*math.sin(t))*(r+.15) for t in np.linspace(0,6.283,40)],.34,1.2)
def desk(m,x,z,g=0,tag='dj',yaw=0): m.box((x,44,z),rot(yaw),(52,44,20),2,DESK,tag,'b',None,0); m.box((x,90,z),rot(yaw),(56,3,24),1,MIRD,tag,'t',None,0); [ (m.cone((x+s*27,93,z),(x+s*27,95,z),17,17,VINY,tag+'r%d'%s,'d',None,0,cap=.3),m.cone((x+s*27,95,z),(x+s*27,95.8,z),5.4,5.4,CARTR,tag+'r%d'%s,'l',None,0,cap=.2),m.world([(x+s*27+math.cos(g*.4+t)*12,95.3,z+math.sin(g*.4+t)*12) for t in np.linspace(0,1.1,8)],.8,1.2)) for s in(-1,1)]
def punch(m,x,z,tag='pu'): m.box((x,62,z),np.eye(3),(46,3,22),1.4,CRM,tag,'t',None,0); m.box((x,46,z),np.eye(3),(45,15,21),1.4,CRM,tag,'c',None,0); [m.cone((x+sx*38,60,z+sz*16),(x+sx*38,0,z+sz*16),2,2,WOODD,tag+'l',(sx,sz),None,0) for sx in(-1,1) for sz in(-1,1)]; m.cone((x-14,65,z),(x-14,82,z),12,18,BOWLG,tag+'b','b',None,0,cap=1.,mat2=PUNC); [m.cone((x+12+i*10,65,z+4*(i%2)),(x+12+i*10,74,z+4*(i%2)),3,4,CARTR if i%2 else CARTW,tag+'g%d'%i,'g',None,0,cap=.4,mat2=PUNC) for i in range(3)]
if __name__=='__main__':
    from ep9 import *; from sets7 import *
    N9=tint(PAL,(.92,.88,1.04),(.58,.50,.86)); L9=lambda **k:look(**{**dict(l=(-.1,.8,.5),g0=0,lw=4.8,rim=((.5,.3,-.75),.62,'#ffc8f0',.8),pal=N9),**k}); T=[]
    cam=Cam((0,100,330),(0,96,0),44); im=dots(gym(cam),cam,10); m=Mod(); vamp(m,place(dict(root=(0,76,0),Rh=(-26,92,20),Lh=(30,78,14),Rk='open',Lk='relax',face=dict(mouth='smirk',brow=(-1,.6))),-120,-20,14)); vamp(m,place(dict(root=(0,76,0),che=(0,-6,0),wings=1,lift=.3,Rh=(-58,120,6),Lh=(58,120,6),Rk='claw',Lk='claw',face=dict(mouth='schrei',open=1.,brow=(-1.4,1.))),20,-60,0),'v2'); garlicboy(tr(dict(root=(0,64,0),Rh=(-50,50,16),Lh=(50,72,14),Ra=(-11,9,0),La=(11,9,0),face=dict(mouth='grins',brow=(0,.8))),130,20,-10),m); bat(m,(70,170,0),3,1.2); im=show(im,m,cam,L9(ground=0.)); T.append(im)
    cam=Cam((0,120,360),(0,130,-60),50); im=dots(gym(cam),cam,30); m=Mod(); mball(m,(0,262,-60),24,5); desk(m,-150,-150); punch(m,170,-60); im=show(im,m,cam,L9(ground=0.)); T.append(wash(im,'#ff80c0',.25))
    T=[cv2.resize(grade(t),(960,540),interpolation=cv2.INTER_AREA) for t in T]; cv2.imwrite('/tmp/c8.jpg',cv2.cvtColor(np.hstack(T),cv2.COLOR_RGB2BGR),[1,92])
