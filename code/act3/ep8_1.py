# first half of ep8.py (GitHub limit); the second is ep8_2.py: cat ep8_1.py ep8_2.py > ep8.py
"""The Other Grandmother"""
from ep7 import *
from cast6 import *
from sets5 import *
DUSK.update(tint(PAL)); KP.update(tint(PAL,(1.04,.96,.86),(.92,.74,.86)))
EVE=tint(PAL,(1.03,.97,.92),(.84,.74,.96)); E5={}
def shot5(name,n):
    def d(fn): E5[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
def LE(**k): return look(**{**dict(l=(.1,.72,.62),g0=0,lw=4.8,rim=((-.2,.5,-.8),.64,'#ffd9a0',.8),pal=EVE),**k})
for k_ in('g0',): pass
# ---------------------------------------------------------------- the two windows
def wpoly(cam,sd): 
    P_=[V(sd*HX,y,z) for y,z in((WY1,WZ-WW/2),(WY1,WZ+WW/2),(WY0,WZ+WW/2),(WY0,WZ-WW/2))]; 
    if min((q-cam.p)@cam.f for q in P_)<10: return None
    return cam.pr(np.array(P_))[0]
def atw(sd,v,back=26,k=1.25): 
    """her own left, up from the sill, out towards the street -> the world"""
    return V(sd*(HX+back),WY0,WZ)+rot(-90*sd)@(V(v)*k)
def wgran(m,sd,p,back=26,k=1.25,tag=None):
    """one of them behind her sill. the pose is in her own directions, 0 = the sill"""
    q=dict(p); R9=rot(-90*sd); fn=gran if sd<0 else rosa; y=q.pop('y',18 if sd<0 else 4); lean=q.pop('lean',0); tw=q.pop('tw',0); hd=q.pop('hd',(0,0,0)); B=V(sd*(HX+back),WY0,WZ); o=lambda v:tuple(B+R9@V(v)); a=dict(root=o((q.pop('x',0),y,q.pop('zz',0))),che=(-90*sd+tw,lean,0),hea=(-90*sd+hd[0],hd[1],hd[2]))
    for h in('Rh','Lh'): a[h]=o(q.pop(h,((-20 if h=='Rh' else 20),y+22,16)))
    for h in('Rf','Lf','Rp','Lp'):
        if h in q: a[h]=tuple(R9@V(q.pop(h)))
    dd=GD if sd<0 else OD
    for h in('Rf','Lf','Rp','Lp','Rel','Lel'): 
        if h not in a: a[h]=tuple(R9@V(dd[h]))
    a.update(q); i0=m.snap(); fn(a,m,tag or('g' if sd<0 else 'q')); rescale(m,i0,k,B) 
def sill(m,sd): m.box((sd*(HX-8),WY0-4,WZ),np.eye(3),(13,3.4,WW/2+14),1.2,APRON if sd<0 else CRM,'sill%d'%sd,0,None,0)
def spot(m,sd,g=0,out=16,x=0,lid=0,k=1.,dy=0): 
    """her pot"""
    o=V(sd*HX,WY0,WZ)+rot(-90*sd)@V(x,dy,out); m.cone(o,o+V(0,24,0)*k,19*k,20*k,COATB,'pt','b',None,0,cap=2*k,mat2=SAUC); [m.chain([o+rot(-90*sd)@V(s*19,17,-4)*k,o+rot(-90*sd)@V(s*25,18,0)*k,o+rot(-90*sd)@V(s*19,17,4)*k],[1.8*k]*3,MOUS,'pt',s,None,0) for s in(-1,1)]; 
    if lid>=0: m.cone(o+V(0,25+lid,0)*k,o+V(0,30+lid,0)*k,20.4*k,8*k,COATB,'pl','l',None,0,cap=1.*k); m.ell(o+V(0,33+lid,0)*k,np.eye(3),(3*k,3*k,3*k),MOUS,'pl','k',None,0)
    return o+V(0,24,0)*k
def scake(m,sd,out=16,x=0,n=9,big=0.,k=1.,dy=0):
    o=V(sd*HX,WY0,WZ)+rot(-90*sd)@V(x,dy,out); R9=rot(-90*sd); m.cone(o,o+V(0,3,0)*k,8*k,17*k,CRM,'ck','s',None,0,cap=1); 
    for i,(r_,h_,y_,mt) in enumerate(((16,12,4,PUF),(11.5,10,16,CRM),(7,9,26,PUF))): m.cone(o+V(0,y_,0)*k,o+V(0,y_+h_,0)*k,r_*k,r_*k,mt,'ck',i,None,0,cap=1.4*k)
    for i in range(n): a=math.radians(-72+i*18); m.ell(o+R9@V(math.sin(a)*16,17,math.cos(a)*16)*k,np.eye(3),(2.7*k,2.9*k,2.7*k),CRM,'ckd',i,None,0)
    m.ell(o+V(0,38,0)*k,np.eye(3),(3.6*k,3.6*k,3.6*k),BERR,'ckb',0,None,0)
    if big: m.ell(o+R9@V(0,29,8)*k,np.eye(3),(4.6*big*k,4.2*big*k,3.6*big*k),CRM,'ckd','big',None,0)
    return o
def pbag(m,tip,back,k=1.,sq=0.): tip,back=V(tip),V(back); u=nz(back-tip); m.cone(tip,tip+u*6*k,1.2*k,2.6*k,CHROME,'bg','t',None,0,cap=.4); m.cone(tip+u*5*k,tip+u*24*k,3.0*k,(8.4-sq*2)*k,CRM,'bg','b',(g_:=m.grp()),0); m.ell(tip+u*25*k,np.eye(3),((8.6-sq*2.4)*k,)*3,CRM,'bg','b',g_,2); m.cone(tip+u*30*k,tip+u*39*k,2.8*k,4.8*k,CRM,'bg','e',None,0,cap=1)
def swood(m,h,d,k=1.): h=V(h); d=nz(d); m.cone(h-d*10*k,h+d*17*k,1.3*k,1.2*k,WOOD,'sp','h',None,0); m.ell(h+d*22*k,frame(d,(1,0,0)),(4.6*k,6.6*k,2.0*k),WOOD,'sp','b',None,0)
def twoh(im,cam,A,B,lk,front=None,sh_=(1.,1.)):
    """both windows with whoever is in them, the wall in front of them, then what stands on the sill"""
    if sh_[0]>.02 or sh_[1]>.02:
        m=Mod(); [wgran(m,sd,p) for sd,p in((-1,A),(1,B)) if p is not None]
        if m.P:
            lk1=LE(lw=lk.lw,ground=None); a=comp(im,m,cam,lk1)[0]; M_=np.zeros((H,W),np.uint8)
            for sd in(-1,1):
                q=wpoly(cam,sd); 
                if q is not None: cv2.fillPoly(M_,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4)
            M_=M_[...,None]/255.; im=(im*(1-M_)+a*M_).astype(np.uint8)
    m=Mod(); [ (sill(m,sd),shutters(m,sd,s)) for sd,s in((-1,sh_[0]),(1,sh_[1]))]
    if front: front(m)
    return comp(im,m,cam,LE(lw=lk.lw,ground=None))[0]
def glint(fx,p,r): star(fx,p[0],p[1],r,n=4,cols=(('#ffffff',1.),),seed=.2)
@shot5('a1',78)
def a1_8(f):
    """two windows"""
    g=two(f); cam=Cam((0,170+10*E_('io',f/78.),452-34*E_('io',f/78.)),(0,240,-300),54); im=bgk('w1',pair,Cam((0,176,310),(0,254,-300),56)) if 0 else pair(cam); s1=keys(g,[(0,0.),(8,0.),(13,1.06,'in'),(18,1.,'io')]); s2=keys(g,[(0,0.),(26,0.),(31,1.06,'in'),(36,1.,'io')]); py=keys(g,[(12,40),(18,0,'in'),(20,4,'out'),(22,0,'in')]) if g>=12 else 40; cy=keys(g,[(30,40),(38,0,'io')]) if g>=30 else 40; lk=(0,10,0) if g<46 else (0,-2,0)
    A=dict(lean=8,hd=keys(g,[(0,(0,18,0)),(42,(0,18,0)),(48,(0,-2,0),'snap')]),Rh=(-20,34+py,30),Lh=(20,34+py,30),Rk='claw',Lk='claw',Rf=(.7,0,.6),Lf=(-.7,0,.6)) if g<30 else dict(lean=8,hd=keys(g,[(0,(0,18,0)),(42,(0,18,0)),(48,(0,-2,0),'snap')]),Rh=(-24,30,20),Lh=(24,30,20))
    B=dict(lean=4,hd=keys(g,[(0,(0,20,0)),(46,(0,16,0)),(52,(0,-4,0),'snap')]),Rh=(-18,28+cy,26),Lh=(18,28+cy,26),Rk='open',Lk='open',Rf=(.5,.3,.8),Lf=(-.5,.3,.8))
    def fr(m): (spot(m,-1,dy=py) if g>=12 else None,scake(m,1,dy=cy) if g>=30 else None)
    im=twoh(im,cam,A if g>=9 else None,B if g>=27 else None,LE(lw=4.2),fr,(s1,s2)); fx=Fx(); p=cam.pr(V(-HX+16,WY0+34,WZ))[0]
    if g>=22: steam(fx,[(x,y,s*.55) for x,y,s in jet(p[0]+4,p[1],.08,-1,170,g,n=6,r0=6,r1=30)])
    if 58<=g<66: k=(1-abs(g-61)/5.)*70; [glint(fx,cam.pr(atw(sd,(4,y,34)))[0],k) for sd,y in((-1,72),(1,66))]
    return grade(lay(im,fx),shake(f,13,6,6,1) if f<26 else shake(f,31,6,6,2))
@shot5('a2',74)
def a2_8(f):
    """onions"""
    g=two(f); cam=Cam((8,280,-88),(-330,281,-100),26,roll=-1.5); im=bgk('w2',pair,cam); sl=E_('snap',(g-40)/5.) if g>=40 else 0; st=g*.42 if g<34 else 34*.42; hx_,hz=math.cos(st)*8-12,math.sin(st)*6; A=dict(y=16,lean=10,hd=keys(g,[(0,(0,20,0)),(30,(0,20,0)),(37,(0,4,0),'io'),(40,(0,4,0)),(46,(0,12,0),'io'),(74,(0,13,0))]),Rh=(-8+hx_,46,32+hz),Rf=(.3,-.2,.6),Rk='fist',Lh=(24,30,24),Lk='claw',Lf=(-.7,-.1,.6),slide=sl,face=dict(smile=-.6 if g>30 else .4,brow=-1.6*sl,over=1 if g>=41 else 0,lens=1,look=(0,.2)))
    def fr(m): t=spot(m,-1,lid=-1); h=atw(-1,(-8+hx_,46,32+hz)); swood(m,h,V(.05,-1,-.05),1.25)
    im=twoh(im,cam,A,None,LE(lw=5.4),fr); fx=Fx(); p=cam.pr(V(-HX+16,WY0+28,WZ))[0]; steam(fx,jet(p[0]-150,p[1],-.10,-1,420,g,n=8,r0=14,r1=56))
    return grade(lay(im,fx))
@shot5('a3',74)
def a3_8(f):
    """vanilla. she doesn't look at her hands"""
    g=two(f); cam=Cam((-8,284,-88),(330,284,-100),26,roll=1.5); im=bgk('w3',pair,cam); n=min(8,int(g/5)) if g<42 else 8; sq=(1 if g%5<2 else 0) if g<42 else keys(g,[(46,0),(54,1.,'io'),(56,0,'snap')]); bg=keys(g,[(46,.1),(56,1.5,'out'),(59,1.2,'io')]) if g>=46 else 0; i=min(8,n); a=math.radians(-72+i*18); tp=V(math.sin(a)*16,21,math.cos(a)*16+16) if g<44 else V(0,34,25)*(1-0)+V(0,5*(1-bool(bg)),0); 
    if 40<=g<46: t=E_('io',(g-40)/6.); tp=V(math.sin(a)*16,21,math.cos(a)*16+16)*(1-t)+V(0,38,27)*t
    tp=tp if g<60 else tp*(1-E_('io',(g-60)/7.))+V(-30,46,22)*E_('io',(g-60)/7.); bk=tp+V(-7,30,-10)
    B=dict(y=2,lean=2,hd=(0,1+1.*math.sin(g*.3),keys(g,[(56,0),(62,-7,'io')]) if g>56 else 0),Rh=tuple((tp+V(-5,22,-8)+V(0,0,26*1.25*0))/1.25+V(0,0,21)),Rf=(.3,-.3,.6),Rk='claw',Lh=(20,22,20),Lk='claw',Lf=(-.7,-.1,.6),face=dict(lens=0,over=1,smile=keys(g,[(0,0),(56,0),(62,1.6,'io')]),brow=keys(g,[(0,0),(58,0),(63,1.6,'snap')]),look=(0,-.1)))
    def fr(m): scake(m,1,n=n,big=bg); w=lambda v:V(HX,WY0,WZ)+rot(-90)@V(v); pbag(m,w(tp),w(bk),1.15,sq)
    return grade(twoh(im,cam,None,B,LE(lw=5.4),fr))
@shot5('a4',44)
def a4_8(f):
    """shut"""
    g=two(f); cam=Cam((0,180,418),(0,240,-300),54); im=bgk('w4',pair,cam); s=keys(g,[(0,1.),(12,1.),(16,0.,'in')]); up_=keys(g,[(0,0),(6,0),(11,-46,'in')]); A=dict(lean=8,hd=(0,-2,0),Rh=(-24,30,20-min(0,up_)*-.3),Lh=(24,30,20)); B=dict(lean=4,hd=(0,-4,0),Rh=(-18,28,20),Lh=(18,28,20))
    def fr(m): (spot(m,-1,out=16+up_),scake(m,1,out=16+up_)) if g<10 else None
    im=twoh(im,cam,A if g<16 else None,B if g<16 else None,LE(lw=4.2),fr,(s,s)); fx=Fx()
    if 16<=g<24: [ploing(fx,*cam.pr(V(sd*HX,293,WZ))[0],110+(g-16)*9,9,9) for sd in(-1,1)]
    if g>=20: r=random.Random(4); [fx.poly([(x+dx,y+dy) for dx,dy in((-7,0),(0,-4),(7,0),(0,4))],c) for i in range(12) for sd in(-1,1) for q in [cam.pr(V(sd*(HX-10-r.uniform(0,50)),380-(g-20)*r.uniform(3,7)+40*math.sin(i),WZ+r.uniform(-70,70)))[0]] for x,y in [(q[0]+6*math.sin(g*.5+i),q[1])] for c in [('#c9824e' if sd<0 else '#f0c8c0')]]
    return grade(lay(im,fx),shake(f,16,14,10,3))
# ---------------------------------------------------------------- the two of them
def carry(p,k=0): return dict(p,Rh=(-15,84,27),Lh=(15,84,27),Rf=(.5,.1,.8),Lf=(-.5,.1,.8),Rp=(0,1,0) if 0 else (.6,0,-.6),Lp=(-.6,0,-.6),Rk='claw',Lk='claw')
def btin(m,x,z,yaw,y=0): lunchtin(m,V(x,0,z)+rot(yaw)@V(0,72+y,38),rot(yaw),0,(0,0,0,0),.80)
def bwalk(m,x,z,g,yaw=70,face=None,hea=(-14,0,0)):
    btin(m,x,z,yaw,1.2*math.sin(g*.52)); q=carry(dict(walk(g,24),tin=0),0); q.update(face=face or dict(open=.8,mouth='smirk',brow=(-.2,.6)),hea=hea or (0,0,0)); boy(place(q,x,z,yaw),m)
def nwalk(m,x,z,g,yaw=-70,face=None,hea=(14,-10,0),per=24):
    q=carry(dict(walk(g,per),tin=0)); q['hea']=hea; q['face']=face or dict(open=.45,mouth='smirk',brow=(.6,.8)); p=place(q,x,z,yaw); nina(m,p); cakebox(m,V(x,0,z)+rot(yaw)@(V(0,76+1.2*math.sin(g*.52),40)*.98),rot(yaw),.80)
def nstand(m,x,z,yaw,face,hea=(0,0,0),y=0,box=1,**k):
    q=carry(dict(root=(0,74+y,0),tin=0,hea=hea,face=face)); q.update(k); nina(m,place(q,x,z,yaw)); cakebox(m,V(x,0,z)+rot(yaw)@(V(0,76+y,40)*.98),rot(yaw),.80) if box else None
def bstand(m,x,z,yaw,face,hea=(0,0,0),y=0,**k):
    btin(m,x,z,yaw,y); q=carry(dict(root=(0,74+y,0),tin=0,hea=hea,face=face)); q.update(k); boy(place(q,x,z,yaw),m)
@shot5('b1',96)
def b1_8(f):
    """in the middle of the road"""
    g=two(f); cam=Cam((0,44,300-30*E_('io',f/96.)),(0,96,-80),50,roll=-1); im=pair(cam); m=Mod(); t=min(g,58); d=30; xb=-(d+(58-t)*5.4); xn=d+(58-t)*5.4
    if g<58: bwalk(m,xb,-20,g,70,dict(open=.8,mouth='grins',brow=(0,.8),look=(0,0))); nwalk(m,xn,-20,g+3,-70)
    else:
        k=E_('out',(g-58)/5.) if g<68 else 1-E_('io',(g-68)/8.); fb=dict(open=1.,wide=.8,mouth='o',brow=(1.4,1.4)) if g<72 else dict(open=.7,mouth='flat',brow=(-1.4,.2)); fn=dict(open=1.,wide=.8,mouth='o',brow=(1.4,1.4)) if g<72 else dict(open=.6,mouth='flat',brow=(-1.2,.6)); bstand(m,-d-10*k,-20,70,fb,(-14,-14*k,0)); nstand(m,d+8*k,-20,-70,fn,(14,-14*k,0))
    im=show(im,m,cam,LE(ground=0.)); fx=Fx()
    if 58<=g<66: c=cam.pr(V(0,108,-20))[0]; ploing(fx,c[0],c[1],70,8,8)
    return grade(lay(im,fx))
@shot5('b2',96)
def b2_8(f):
    """after you. no, after me"""
    g=two(f); cam=Cam((0,92,186),(0,98,-20),38,roll=0); im=bgk('w6',pair,Cam((0,92,240),(0,110,-160),46),1.6); m=Mod(); dz=keys(g,[(0,0),(34,0),(39,34,'io'),(48,34),(53,-34,'io'),(62,-34),(66,30,'io'),(71,30),(75,0,'io')]); hp=6*abs(math.sin((g-34)/5.*math.pi)) if 34<=g<39 else 6*abs(math.sin((g-48)/5.*math.pi)) if 48<=g<53 else 0; cl=keys(g,[(76,0),(82,1,'snap')]) if g>=76 else 0
    lb=keys(g,[(0,(0,0,0)),(4,(0,18,0),'io'),(18,(0,18,0)),(24,(0,0,0),'io'),(76,(0,0,0)),(82,(0,14,0),'snap')]); ln=keys(g,[(0,(0,-6,0)),(10,(0,16,0),'io'),(24,(0,16,0)),(30,(0,-4,0),'io'),(76,(0,-4,0)),(82,(0,14,0),'snap')]); ang=dict(open=.62,mouth='grit',brow=(-1.8,.4)) if g>=78 else dict(open=.8,mouth='flat',brow=(-.9,.5),look=(0,-1. if 4<=g<20 else 0)); an=dict(open=.62,mouth='grit',brow=(-1.8,.4)) if g>=78 else dict(open=.7,mouth='smirk' if 12<=g<30 else 'flat',brow=(-.7,.8),look=(0,-1. if 10<=g<26 else 0))
    bstand(m,-34+3*cl,-20+dz,64,ang,(lb[0]-8+18*cl,lb[1],lb[2]),hp,che=(0,12*cl,0)); nstand(m,34-3*cl,-20+dz,-64,an,(ln[0]+8-18*cl,ln[1],ln[2]),hp,che=(0,12*cl,0)); im=show(im,m,cam,LE(ground=0.,lw=5.2)); fx=Fx()
    if g>=80:
        c=cam.pr(V(0,121,-18))[0]; r=random.Random(g); 
        for i in range(3): a=[(c[0]-70+k*28,c[1]+r.uniform(-30,30)) for k in range(6)]; fx.ink(np.array(a),5,('#fff6c8','#ffd45a','#ffffff')[i])
        glint(fx,c,46+r.uniform(0,20))
    return grade(lay(im,fx),shake(f,82,4,5,1))
def split(A,B,k=1.,w=13,cx=W/2,sl=150):
    """two pictures and one slash between them"""
    P_=np.array([(cx+sl,-10),(W+20,-10),(W+20,H+20),(cx-sl,H+20)],np.float32); M_=np.zeros((H,W),np.uint8); cv2.fillPoly(M_,[np.round(P_*16).astype(np.int32)],255,cv2.LINE_AA,4); M_=M_[...,None]/255.; o=(A*(1-M_)+B*M_).astype(np.uint8); cv2.line(o,(int(cx+sl),-10),(int(cx-sl),H+20),(28,20,36),w+12,cv2.LINE_AA); cv2.line(o,(int(cx+sl),-10),(int(cx-sl),H+20),(255,250,236),w,cv2.LINE_AA); return o
def offs(im,dx): return cv2.warpAffine(im,np.float32([[1,0,dx],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
@shot5('b3',56)
def b3_8(f):
    """two generals"""
    g=two(f); nod=keys(g,[(0,0),(18,0),(22,-12,'io'),(27,18,'in'),(34,0,'io')]); arm=keys(g,[(0,0),(8,0),(14,1,'back')]); c1=Cam((-40,250,-100),(-330,276,-100),30); c2=Cam((40,250,-100),(330,282,-100),30); a=bgk('w7',pair,c1); b=bgk('w8',pair,c2)
    A=dict(lean=4,hd=(0,nod,0),Rh=(-26,34+34*arm,22),Rf=(0,1,.1),Rk='fist',Lh=(20,26,18),face=dict(smile=-.8,brow=-1.)); B=dict(lean=2,hd=(0,nod,0),Rh=(-24,30+38*arm,20),Rf=(0,1,.1),Rk='fist',Lh=(18,24,18),face=dict(smile=-.4,brow=.4))
    a=twoh(a,c1,A,None,LE(lw=5.4),lambda m:swood(m,atw(-1,(-26,34+34*arm,22)),(0,1,.05),1.2)); b=twoh(b,c2,None,B,LE(lw=5.4),lambda m:whisk(m,atw(1,(-24,30+38*arm,20)),(0,1,.05)))
    fx=Fx(); 
    if 27<=g<33: k=(1-abs(g-29)/5.)*110; glint(fx,(W*.27,H*.40),k); glint(fx,(W*.74,H*.36),k)
    return grade(lay(split(offs(a,-430),offs(b,430)),fx),shake(f,27,5,5,1))
def whisk(m,h,d,k=1.2):
    h=V(h); d=nz(d); F_=frame(d,(1,0,0)); m.cone(h-d*9*k,h+d*8*k,1.5*k,1.2*k,OLIP,'wk','h',None,0); [m.chain([h+d*8*k+F_@V(math.cos(a)*math.sin(t)*5.4,(1-math.cos(t))*9.5,math.sin(a)*math.sin(t)*5.4)*k for t in np.linspace(0,math.pi,9)]+[],[.5*k]*9,CHROME,'wk',('l',a),None,0) for a in(0,1.05,2.1)]

# ---------------------------------------------------------------- round one
def cu(k,x,look_=(0,104,0),fov=34): return Cam((x,106,150),(x*.4,look_[1],-20),fov)
def eatb(m,g,food,hold=30,bite_=36):
    """tin open, up it comes, in it goes"""
    ty=keys(g,[(6,0.),(14,1.,'io')]); mz=keys(g,[(bite_-10,0.),(bite_,1.,'in')]) if g>bite_-10 else 0; ph=V(-20,84,30)*(1-ty)+V(-24,104,34)*ty; ph=ph*(1-mz)+V(-12,103,31)*mz; gone=g>=bite_
    boy(place(dict(root=(0,74,0),tin=0,che=(0,6,0),hea=keys(g,[(0,(0,20,0)),(10,(0,8,0),'io'),(bite_-8,(0,-6,0),'io'),(bite_,(0,6,0),'in'),(bite_+6,(0,0,0),'io')]),Rh=tuple(ph),Rf=(.55,.5,-.1),Rp=(0,0,1),Rk='fist',Lh=(16,68,30),Lf=(-.7,.1,.6),Lk='claw',face=keys(g,[(0,dict(open=.7,mouth='smirk',brow=(-.8,.6),look=(0,-1))),(bite_-10,dict(open=.8,mouth='schrei',brow=(-.4,.8)),'snap'),(bite_,dict(eyes='zu',mouth='voll'),'snap'),(bite_+8,dict(open=1.,wide=1.,pin=1,mouth='voll',brow=(1.6,1.6)),'snap')])),0,0,0),m); lunchtin(m,(6,58,34),rot(0),96,(0,0,0,0),.86)
    if food=='ball':
        tip=ph+V(9,13,-2); m.cone(ph,tip,.9,.8,CHROME,'fork','h',None,0); [m.cone(tip+V(d,0,0),tip+V(d+1.6,7,0),.6,.4,CHROME,'fork',d,None,0) for d in(-2,0,2)]; (m.ell(tip+V(2,8,0),np.eye(3),(8.4,8.,8.4),MEA,'ball','b',None,0),m.ell(tip+V(2,10.6,0),np.eye(3),(7.2,6.2,7.2),SAUC,'ballq','q',None,0)) if not gone else None
    elif food=='chil' and not gone: pepper3(m,ph+V(4,2,0),(.5,.86,0),V(0,0,1),24,0,'ch9',4.2)
def eatn(m,g,food,bite_=36):
    ty=keys(g,[(6,0.),(14,1.,'io')]); mz=keys(g,[(bite_-10,0.),(bite_,1.,'in')]) if g>bite_-10 else 0; ph=V(20,84,30)*(1-ty)+V(26,100,32)*ty; ph=ph*(1-mz)+V(15,94,32)*mz; gone=g>=bite_
    nina(m,place(dict(root=(0,74,0),tin=0,che=(0,4,0),hea=keys(g,[(0,(0,18,0)),(10,(0,2,0),'io'),(bite_-8,(0,-8,0),'io'),(bite_,(0,6,0),'in'),(bite_+6,(0,0,0),'io')]),Lh=tuple(ph),Lf=(-.3,.9,-.1),Lp=(0,0,1),Lk='fist',Rh=(-16,68,30),Rf=(.7,.1,.6),Rk='claw',face=keys(g,[(0,dict(open=.6,mouth='smirk',brow=(.4,.8),look=(0,-1))),(bite_-10,dict(eyes='froh',mouth='schrei'),'snap'),(bite_,dict(eyes='zu',mouth='voll'),'snap'),(bite_+8,dict(open=1.,wide=1.,pin=1,mouth='voll',brow=(1.6,1.6)),'snap')])),0,0,0)); cakebox(m,(-4,54,34),None,.8,100)
    t=ph*.98+V(-2,10,0); m.cone(ph*.98-V(0,6,0),t+V(-1,6,0),1.0,1.0,STKW,'stk',0,None,0)
    if food=='floss': g_=m.grp(); s_=1. if not gone else .72; [m.ell(t+V(x*s_-1,y*s_+8,z*s_),np.eye(3),(r_*s_,)*3,PUF,'fls','b',g_,2) for x,y,z,r_ in((0,8,0,11),(-8,4,2,7),(8,4,2,7),(-5,15,0,7),(6,15,0,7))] if not gone else None
    elif not gone: m.box(t+V(-1,14,0),np.eye(3),(6.4,11,3.2),2.4,LOLB,'fls','b',None,0); m.box(t+V(-1,5,0),np.eye(3),(6.5,4,3.3),1.6,LOLA,'fls','c',None,0)
def round_(g,food,bite_=36):
    c1=Cam((8,96,150),(0,102,-10),36); a=bgk('v1',pair,Cam((40,96,190),(-190,130,-200),50),2.); b=bgk('v2',pair,Cam((-40,96,190),(190,130,-200),50),2.); m=Mod(); eatb(m,g,food[0],0,bite_); a=show(a,m,c1,LE(lw=5.4,ground=None)); m=Mod(); eatn(m,g,food[1],bite_); b=show(b,m,Cam((-8,96,150),(0,102,-10),36),LE(lw=5.4,ground=None,l=(-.3,.72,.62))); return split(offs(a,-440),offs(b,440))
@shot5('c1',58)
def c1_8(f):
    """bite"""
    g=two(f); im=round_(g,('ball','floss')); fx=Fx()
    if 36<=g<40: star(fx,W*.27,H*.47,150,seed=1,cols=(('#fff6c8',1.),)); star(fx,W*.73,H*.47,150,seed=3,cols=(('#fff0f6',1.),))
    return grade(lay(im,fx),shake(f,36,7,6,1) if f<44 else shake(f,46,5,12,2))
PINK9=('#fff0f4','#f790b0','#9a3a7e'); ICE9=('#f0ffff','#7ad0e4','#2c4a9a'); FIRE9=('#fff6c8','#ffb03c','#d8481e'); BROWN9=('#ffe8b0','#e88a3c','#7e2c2c')
def morph(g,k0,A,B,cols,n0=(10,30)):
    """crouch, rays, tall, squashed, burst: two at once"""
    out=[]
    for i,(before,after,c) in enumerate(((lambda m:boy(dict(CROUCH,tin=0),m),A,cols[0]),(lambda m:nina(m,dict(CROUCH,tin=0)),B,cols[1]))):
        im=hot(g+i*7,c,spin=2.4 if i==0 else -2.4); cam=Cam((0,50,250),(0,70,0),44,roll=-3 if i==0 else 3) if cols[0] is not FIRE9 or i or g<n0[0] else Cam((0,60,330),(0,106,0),46,roll=-3); m=Mod(); p=[(60,.5),(112,1.6),(64,.62),(92,1.2),(80,1.)][min(4,max(0,(g-n0[0])//4))]
        before(m) if g<n0[0] else after(m,p[0],p[1]); cel,T,O=draw(m,cam,look(ground=None),lines=False); fx=Fx(); c0=(W/2,H*.52); rays(fx,c0[0],c0[1],g+i*50,30,380,1700,'#ffffff',(4,16),a=170); 
        if n0[0]<=g<n0[0]+4: star(fx,c0[0],c0[1],620,seed=g,n=15,cols=((c[1],1.),(c[0],.7),('#ffffff',.4)))
        im=over(lay(im,fx),sil(cel,'#fffdf4',(c[1],6))); out.append(offs(im,-440 if i==0 else 440))
    return split(*out)
def aft_meat(m,y,sq): meatboy(dict(root=(0,y,0),sq=sq,Rh=(-70,120,0) if sq>1.1 else (-62,64,10),Lh=(70,120,0) if sq>1.1 else (62,64,10),Ra=(-18,9,0),La=(18,9,0)),m)
def aft_puff(m,y,sq): puffgirl(dict(root=(0,y+8,0),sq=sq,k=.95,Rh=(-70,130,0) if sq>1.1 else (-66,80,10),Lh=(70,130,0) if sq>1.1 else (66,80,10),Ra=(-10,9,0),La=(10,9,0)),m)
def aft_chil(m,y,sq): chilli(dict(HP,root=(0,y+16,0)),m)
def aft_loll(m,y,sq): lollygirl(dict(root=(0,y,0),sq=sq,k=.95,Rh=(-60,110,0) if sq>1.1 else (-54,60,10),Lh=(60,110,0) if sq>1.1 else (54,60,10),foot=(0,8,0)),m)
@shot5('c2',36)
def c2_8(f): g=two(f); im=morph(g,0,aft_meat,aft_puff,(BROWN9,PINK9),(8,28)); im=cv2.addWeighted(im,1-(f-32)/4.*.9,np.full_like(im,255),(f-32)/4.*.9,0) if f>=33 else im; return grade(im,((g//2%2*2-1)*6,(g//4%2*2-1)*4))
def mb(p,x,z=0,yaw=0,tag='mb',m=None): R=rot(yaw); q=dict(p); r=q.get('root',(0,70,0)); return meatboy(tr(q,x,z,yaw),m,tag)
def tr(q,x,z,yaw):
    q=dict(LD9,**{k:v for k,v in q.items()}); R=rot(yaw); T=V(x,0,z); a=q['R']; q['R']=(a[0]+yaw,a[1],a[2])
    for k in('root','Rh','Lh','Ra','La','foot'): 
        if q.get(k) is not None: q[k]=tuple(R@V(q[k])+T)
    for k in('Rf','Lf','Rp','Lp'): 
        if q.get(k) is not None: q[k]=tuple(R@V(q[k]))
    for k in('Rft','Lft'): a=q[k]; q[k]=(a[0]+yaw,a[1],a[2])
    return q
@shot5('c3',88)
def c3_8(f):
    """one falls, the other one arrives"""
    g=two(f); cam=Cam((0,40,264),(0,94,-40),50,roll=-2); im=bgk('v3',pair,cam); m=Mod(); by=keys(g,[(0,360),(7,40,'in'),(12,96,'out'),(18,50,'in'),(23,64,'out'),(26,60,'io')]); sq=keys(g,[(0,1.25),(7,.55,'in'),(12,1.15,'out'),(18,.8,'in'),(24,1.,'io')]); st=E_('io',(g-52)/6.)
    fb=keys(g,[(0,dict(open=1.,mouth='schrei')),(20,dict(open=.7,mouth='grins',brow=(-1.4,.6))),(40,dict(open=.8,mouth='flat',brow=(-.6,.8),look=(1.,.8)),'io'),(58,dict(open=.6,mouth='grit',brow=(-1.8,.4),look=(1.,0)),'snap')]); fist=g>=56
    meatboy(tr(dict(root=(0,by,0),sq=sq,R=(0,0,0),Rh=keys(g,[(0,(-64,by+50,0)),(7,(-60,by+10,0)),(20,(-54,58,18),'io'),(52,(-54,58,18)),(58,(-14,33+4*(g//2%2),42),'io')]),Lh=keys(g,[(0,(64,by+50,0)),(7,(60,by+10,0)),(20,(54,58,18),'io'),(52,(54,58,18)),(58,(14,36-4*(g//2%2),40),'io')]),Rk='fist' if fist else 'open',Lk='claw' if fist else 'open',Ra=(-16,9 if g>=7 else by-50,0),La=(16,9 if g>=7 else by-50,0),face=fb),-86,-10,keys(g,[(40,10),(50,48,'io')])),m)
    if g>=16:
        t=min(1,(g-16)/44.); y=330-(330-84)*E_('out',t); x=88+34*math.sin((g-16)*.17)*(1-t); ro=16*math.sin((g-16)*.17+1.2)*(1-t); up_=1-t; yn=keys(g,[(66,0),(70,1,'io'),(78,1),(82,0,'io')]) if g>=66 else 0
        puffgirl(tr(dict(root=(0,y,0),R=(0,0,ro),f=g,flap=math.sin(g*.5)*up_,Rh=(-60,y+34*up_-6,10) if not yn else (-60+44*yn,y-6+16*yn,10+36*yn),Lh=(60,y+34*up_-6,10),Ra=(-7,y-75+4*math.sin(g*.3)*up_,-6*up_),La=(7,y-73-4*math.sin(g*.3)*up_,4*up_),Rft=(-6,30*up_,0),Lft=(6,30*up_,0),face=dict(eyes='froh',mouth='smirk') if t<.9 else dict(eyes='zu',mouth='o',mw=1.3,mh=1.2) if .5<yn else dict(open=.6,mouth='smirk',brow=(.6,.9),look=(-1.,0))),x,-10,keys(g,[(50,-8),(60,-40,'io')])),m)
    im=show(im,m,cam,LE(ground=0.,lw=5.)); fx=Fx(); c=cam.pr(V(-86,4,-10))[0]
    if 7<=g<20: k=(g-7)/13.; steam(fx,[(c[0]+s*(110+240*E_('out',k)+j*46),c[1]-10-j*10*math.sin(k*3),(34-j*8)*(1-k)) for s in(-1,1) for j in range(3)],('#d9cbd6','#8f7fa0'))
    return grade(lay(im,fx),shake(f,7,20,14,1))
@shot5('c4',84)
def c4_8(f):
    """ram"""
    g=f; cam=Cam((14,64,262),(14,82,-20),46,roll=1.5); im=bgk('v4',pair,cam); m=Mod(); hit=36; x=keys(g,[(0,-120),(10,-120),(20,-136,'io'),(26,-136),(hit,58,'in')]); ro=0 if g<8 else -(g-8)**1.75*3.2; spin=g>=8 and g<hit; bu=keys(g,[(hit,1.),(hit+3,1.38,'out'),(hit+9,.92,'io'),(hit+14,1.10,'io'),(hit+19,1.,'io')]) if g>=hit else 1.; px=96+keys(g,[(hit,0),(hit+4,40,'out'),(hit+18,0,'io')]) if g>=hit else 96; g2=two(f)
    if g<8: mb(dict(root=(0,60-4*g/2,0),sq=1-.03*g,Rh=(-50,56,16),Lh=(50,56,16),face=dict(open=.5,mouth='grit',brow=(-1.8,.4))),x,-10,62,m=m)
    elif g<hit: meatboy(dict(root=(x,38+(2*abs(math.sin(g)) if g<26 else 0),-10),R=(90,ro%360 if 0 else 0,0),spin=ro,limb=0,k=.98),m)
    poke=g2>=60; fp=dict(open=.55,mouth='smirk',brow=(.6,.9),look=(-1.,0)) if g2<hit else dict(open=1.,wide=1.,mouth='o',brow=(1.6,1.6),pin=1) if g2<hit+14 else dict(open=.9,mouth='flat',brow=(.8,1.),look=(-.4,-1.)) if g2<66 else dict(eyes='froh',mouth='grins',rot=1)
    puffgirl(tr(dict(root=(0,84,0),R=(0,0,keys(g,[(hit,0),(hit+3,-16,'out'),(hit+14,4,'io'),(hit+20,0,'io')]) if g>=hit else 0),f=g2,sq=1/bu**.5 if 0 else 1.+(bu-1)*.5,k=1.+(bu-1)*.6+(.10 if g>=hit else 0),Rh=(-62,80,14) if g2<56 else keys(g2,[(56,(-62,80,14)),(60,(-40,70,46),'io'),(63,(-26,70,50),'snap'),(66,(-42,70,46),'io'),(69,(-26,70,50),'snap')]),Lh=(62,80,14),Rk='open' if g2<56 else 'point' if 0 else 'fist',face=fp,flap=.6*math.sin(g*.8) if hit<=g<hit+16 else 0),px,-10,-22),m)
    if g2>=hit+2:                                            # what's left of him
        for s in(-1,1): an=V(px-58+6*math.sin(g*(.7 if g<60 else .2)+s),78+s*11,16); F=rot(-90,-20+s*14+(18*math.sin(g*.9+s) if g<64 else 0)); m.cone(V(px-30,82+s*7,4),an,6,5.4,PANT,'lg%d'%s,'l',None,0); fz=lambda a,b,c:an+F@(V(a,b,c)*1.2); m.box(fz(0,-5,6),F@rot(0,90) if 0 else F,(7.4,2.2,14),2,CAP2,'sh%d'%s,'s',None,0); m.cone(fz(0,-1.6,-1),fz(0,-2,13),7,6.4,SHOE,'sh%d'%s,'u',None,0,1.06,1,F[:,1])
    im=show(im,m,cam,LE(ground=0.,lw=5.)); fx=Fx()
    if 10<=g<26: c=cam.pr(V(x-34,6,-10))[0]; steam(fx,jet(c[0],c[1],-1,-.24,210,g,n=7,r0=8,r1=44))
    if 27<=g<hit: c=cam.pr(V(x,40,-10))[0]; [fx.ink(np.array([(c[0]-90-60*i,c[1]-60+34*i),(c[0]-420,c[1]-60+34*i)]),(9,.5),'#fff3e0',200) for i in range(4)]
    if hit<=g<hit+12:
        r=random.Random(6); c=cam.pr(V(66,84,20))[0]; t=(g-hit)/12.
        for i in range(16): a=r.uniform(1.6,4.7); d=80+r.uniform(120,420)*E_('out',t); rr=r.uniform(10,28)*(1-t); steam(fx,[(c[0]+math.cos(a)*d,c[1]-math.sin(a)*d*.8+120*t*t,rr)],('#ffd8e2','#f7a8c0'))
    return grade(lay(im,fx),shake(f,hit,9,8,1))
@shot5('c5',76)
def c5_8(f):
    """a sheep"""
    g=two(f); cam=Cam((40,66,250),(46,80,-20),46,roll=-1.5); im=bgk('v5',pair,cam); m=Mod(); t=g/10.; pop=6; x=keys(g,[(pop,0),(18,110,'out')]) if g>=pop else 0; y=keys(g,[(pop,86),(12,112,'out'),(18,58,'in'),(22,66,'out'),(26,60,'io')]) if g>=pop else 0; sh=36<=g<58; w=math.sin(f*2.2)*26 if sh else 0; nf=0 if g<58 else 1
    puffgirl(tr(dict(root=(0,84,0),f=g,k=1.+.12*(g<pop)*math.sin(g*1.6)-(.0 if g<pop else .04),Rh=(-62,80,14) if g<26 else (-30,58,44),Lh=(62,80,14) if g<26 else (30,56,44),face=dict(open=1.,wide=1.,mouth='voll',brow=(1.6,1.6)) if g<pop else dict(open=1.,mouth='o',brow=(1.2,1.2),look=(1.,0)) if g<26 else dict(eyes='froh',mouth='schrei',rot=1),R=(0,(6*math.sin(g*1.1) if g>=26 else 0),0)),-34,-20,20),m)
    if g>=pop:
        f_=keys(g,[(pop,dict(eyes='zu',mouth='schrei')),(20,dict(open=1.,mouth='flat',mw=.6,brow=(1.,1.),look=(0,0)),'snap'),(28,dict(open=1.,mouth='welle',brow=(1.4,.4),look=(-.6,-1.)),'io'),(36,dict(eyes='zu',mouth='grit',brow=(-1.6,0)),'snap'),(58,dict(open=.6,mouth='grit',brow=(-1.8,.4),look=(-1.,0)),'snap')]); m2=Mod() if 0 else m; q=tr(dict(root=(0,y,0),R=(w,0,0),Rh=(-56+w*.3,70 if not sh else 84,14),Lh=(56+w*.3,70 if not sh else 84,14),Ra=(-14,9 if g>=18 else y-50,0),La=(14,9 if g>=18 else y-50,0),face=f_),40+x,-6,-14); _,o=meatboy(q,m)
        if not nf:
            G_=m.grp(); r=random.Random(3); fl=1. if g<38 else max(0.,1-(g-38)/20.)
            for i in range(15): a=i*2.4; e=r.uniform(-.3,1.2); s_=r.uniform(9,14)*fl; v=V(math.cos(e)*math.sin(a),math.sin(e),math.cos(e)*math.cos(a)); 
            for i in range(15):
                a=i*2.4; e=(-.35+1.6*((i*7)%15)/15.); v=V(math.cos(e)*math.sin(a),math.sin(e),math.cos(e)*math.cos(a)); s_=(10+(i*5)%6)*fl
                if s_>2.5 and not(v[2]>.55 and abs(v[1])<.55): m.ell(o['f'](*(v*V(31,29,30))),np.eye(3),(s_,s_,s_),PUF,'wool','b',G_,2)
    im=show(im,m,cam,LE(ground=0.,lw=5.)); fx=Fx()
    if 38<=g<62:
        r=random.Random(8); c=cam.pr(V(150,64,0))[0]
        for i in range(26):
            t0=38+i*.7; t=(g-t0)/14.
            if 0<=t<1: a=r.uniform(.3,2.9); d=120+r.uniform(160,460)*E_('out',t); steam(fx,[(c[0]+math.cos(a)*d,c[1]-math.sin(a)*d*.7+260*t*t,r.uniform(8,22)*(1-t*.6))],('#ffd8e2','#f7a8c0'))
    if pop<=g<pop+4: c=cam.pr(V(20,86,0))[0]; star(fx,c[0],c[1],260,seed=2,cols=(('#f7a8c0',1.),('#fff0f4',.6)))
    return grade(lay(im,fx),shake(f,18,10,8,1))
@shot5('c6',48)
def c6_8(f):
    """one all"""
    g=two(f); c1=Cam((-40,250,-100),(-330,276,-100),30); c2=Cam((40,250,-100),(330,282,-100),30); a=bgk('w7',pair,c1); b=bgk('w8',pair,c2); w=math.sin(g*1.2); cl=abs(math.sin(g*.8))
    A=dict(lean=8,hd=(6*w,6,0),Rh=(-30,50+8*w,30),Rf=(0,1,.1),Rk='fist',Lh=(22,30,22),face=dict(smile=-1.,brow=-1.8,over=1),slide=1.); B=dict(lean=2,hd=(0,-6+2*w,0),Rh=(-3-8*cl,31,30),Lh=(3+8*cl,31,30),Rf=(.1,.9,.2),Lf=(-.1,.9,.2),Rp=(1,0,0),Lp=(-1,0,0),Rk='open',Lk='open',face=dict(smile=1.6,brow=1.2)); a=twoh(a,c1,A,None,LE(lw=5.4)); b=twoh(b,c2,None,B,LE(lw=5.4)); return grade(split(offs(a,-430),offs(b,430)))

# ---------------------------------------------------------------- round two
@shot5('d1',56)
def d1_8(f):
    """and again, quicker"""
    g=two(f)
    if g<26: im=round_(g+12,('chil','lolly'),32); fx=Fx(); (star(fx,W*.27,H*.47,150,seed=1,cols=(('#fff6c8',1.),)),star(fx,W*.73,H*.47,150,seed=3,cols=(('#f0ffff',1.),))) if 20<=g<24 else None; return grade(lay(im,fx),shake(f,20,7,6,1))
    k=g-26; im=morph(k,0,aft_chil,aft_loll,(FIRE9,ICE9),(6,26)); im=cv2.addWeighted(im,1-(f-53)/3.*.9,np.full_like(im,255),(f-53)/3.*.9,0) if f>=54 else im; return grade(im,((k//2%2*2-1)*6,(k//4%2*2-1)*4))
def cplace(p,x,z,yaw): return place(p,x,z,yaw,base=HD)
def lolly_at(m,g,x,z,yaw,face,hopy=0,lean=0,Rh=(-54,60,10),Lh=(54,60,10),sq=1.,k=.95,tag='ly'): return lollygirl(tr(dict(root=(0,66+hopy,0),R=(0,lean,0),sq=sq,k=k,Rh=(Rh[0],Rh[1]+hopy,Rh[2]),Lh=(Lh[0],Lh[1]+hopy,Lh[2]),foot=(0,8+hopy,-10*math.sin(math.radians(lean))),face=face),x,z,yaw),m,tag)
@shot5('d2',84)
def d2_8(f):
    """hot. cold"""
    g=f; g2=two(f); cam=Cam((0,70,300),(0,104,-30),50,roll=-1); im=bgk('d2',pair,cam); m=Mod(); blow=16<=g; ln=keys(g2,[(0,0),(4,0),(14,-22,'io'),(17,20,'snap'),(84,24)]); sh_=1.4*math.sin(f*2.4) if blow else 0
    _,o=chilli(cplace(P(HP,root=(sh_,84,0),pel=(0,4,0),che=(0,ln*.6,0),hea=(-6,ln*.5,0),Rh=(-52,96,10-ln*.6),Lh=(50,92,10-ln*.6),Ra=(-34,8,14),La=(34,8,-20),face=dict(mouth='yell' if blow else 'grin',brow=(-1.4,0),open=1.)),-128,-20,66),m); lolly_at(m,g,128+sh_,-20,-62,dict(open=.6,mouth='o' if blow else 'grins',mw=1.9,mh=1.7,brow=(-1.4,.4)) if blow or g>=6 else dict(open=.6,mouth='smirk',brow=(-.8,.6)),0,ln*.6)
    im=show(im,m,cam,LE(ground=0.,lw=5.)); fx=Fx(); a=cam.pr(o['head']+rot(60)@V(0,-9,26))[0]; b=cam.pr(V(118,95,-6))[0]
    if blow:
        t=E_('out',(g-16)/7.); mx=W/2+90*math.sin(g*.23)*min(1,(g-22)/20.); my=H*.46; L1=(mx-a[0])*t; L2=(b[0]-mx)*t
        src=[(a[0]+L1*u,a[1]+(my-a[1])*u,18+62*u) for u in np.linspace(.06,1,9)]; [fx.blob([(x+math.cos(q)*r*1.05,y+math.sin(q)*r*.8) for q in np.linspace(0,6.283,13)[:-1]],'#d8481e') for x,y,r in src]; [fx.blob([(x+math.cos(q)*r*.78,y+math.sin(q)*r*.56) for q in np.linspace(0,6.283,13)[:-1]],'#ff9a2e') for x,y,r in src]; [fx.blob([(x+math.cos(q)*r*.46,y+math.sin(q)*r*.3) for q in np.linspace(0,6.283,13)[:-1]],'#fff0a8') for x,y,r in src]; flames(fx,[(x,y-r*.3,r*.5) for x,y,r in src[1:]],g,rise=(.86,-.5),size=.8,seed=5)
        s2=[(b[0]-L2*u,b[1]+(my-b[1])*u,18+62*u) for u in np.linspace(.06,1,9)]; [fx.blob([(x+math.cos(q)*r*1.05,y+math.sin(q)*r*.8) for q in np.linspace(0,6.283,13)[:-1]],'#4aa0c8') for x,y,r in s2]; [fx.blob([(x+math.cos(q)*r*.80,y+math.sin(q)*r*.58) for q in np.linspace(0,6.283,13)[:-1]],'#a8e6f0') for x,y,r in s2]; [fx.blob([(x+math.cos(q)*r*.46,y+math.sin(q)*r*.3) for q in np.linspace(0,6.283,13)[:-1]],'#ffffff') for x,y,r in s2]; r=random.Random(g)
        for i in range(16): u=r.random(); x=b[0]-L2*u; y=b[1]+(my-b[1])*u+r.uniform(-1,1)*(30+80*u); q=r.uniform(5,13); fx.poly([(x,y-q*1.5),(x+q*.5,y-q*.3),(x+q*1.4,y),(x+q*.5,y+q*.3),(x,y+q*1.5),(x-q*.5,y+q*.3),(x-q*1.4,y),(x-q*.5,y-q*.3)],'#f4ffff')
        gr=E_('in',(g-22)/62.); r=random.Random(9); PP=[]
        for i in range(int(8+34*gr)): an=r.uniform(0,6.28); d=r.uniform(0,1)**.7*(90+1100*gr); PP.append((mx+math.cos(an)*d+10*math.sin(g*.5+i),my+math.sin(an)*d*.62-40*gr+10*math.cos(g*.4+i),(46+210*gr)*r.uniform(.6,1.1)*(1+.06*math.sin(g*.6+i))))
        steam(fx,sorted(PP,key=lambda q:q[2]),('#fff8f4','#d8c8d8'))
        im=glow(im,a[0],a[1],520,'#ff8a3a',.42); im=glow(im,b[0],b[1],520,'#6ad0f0',.34)
    fin=lay(im,fx); 
    if f>=76: fin=cv2.addWeighted(fin,1-(f-76)/8.,np.full_like(fin,236),(f-76)/8.,0)
    return grade(fin,((g//2%2*2-1)*5,(g//4%2*2-1)*4) if blow else (0,0))
FOGC=np.array((232,222,234),np.float32)
def foggy(cam,k=.86,key='fg'):
    b=bgk(key,pair,cam,9.).astype(np.float32); return (b*(1-k)+FOGC*k).astype(np.uint8)
def mist(im,g,seed=1,a=70,n=7): fx=Fx(); r=random.Random(seed); [fx.blob([((r.uniform(-300,W+300)*0+x0+math.cos(q)*w_*(1+.1*math.sin(3*q+i)))%99999 if 0 else x0+math.cos(q)*w_*(1+.1*math.sin(3*q+i)),y0+math.sin(q)*h_*(1+.12*math.sin(2*q+i))) for q in np.linspace(0,6.283,16)[:-1]],'#fffafc',a) for i in range(n) for x0,y0,w_,h_ in [((r.uniform(0,W)+g*r.uniform(-7,7))%(W+600)-300,r.uniform(H*.35,H*1.02),r.uniform(260,560),r.uniform(46,110))]]; return lay(im,fx)
@shot5('d3',118)
def d3_8(f):
    """who's there"""
    g=two(f); cam=Cam((0,70,280),(0,92,-20),48,roll=0); cam=Cam((0,82,320),(0,108,-20),48,roll=0); im=mist(foggy(cam),g,1,90); sc_=g>=78; run=g>=92; k=(g-92)
    def fig(who):
        m=Mod()
        if who=='c':
            x=keys(g,[(0,-190),(50,-34,'lin'),(76,-34),(82,-46,'out'),(92,-46),(108,-420,'in')]); tip=abs(math.sin(g*.36)) if g<50 else 0; yaw=keys(g,[(0,-74),(62,-74),(70,-74),(92,-74)]); hy=keys(g,[(50,0),(53,12,'snap'),(62,12),(74,150,'io')]) if g>=50 else 0; jump=keys(g,[(76,0),(81,58,'out'),(88,0,'in')]) if g>=76 else 0
            s=math.sin(g*.36); p=P(HP,root=(0,90+6*tip+jump,0),pel=(0,2,0),che=(0,10 if not sc_ else -14,0),hea=(hy,4,0),Rh=(-30,140,30) if not sc_ else (-64,176+jump,6),Lh=(30,132,34) if not sc_ else (64,176+jump,6),Rk='claw' if not sc_ else 'open',Lk='claw' if not sc_ else 'open',Ra=(-14,8+24*max(0,s)+jump,-16*math.cos(g*.36)),La=(14,8+24*max(0,-s)+jump,16*math.cos(g*.36))); _,o=chilli(cplace(p,x,-10,yaw if not run else -80),m); return m,o['head'],rot(yaw+hy if not run else -80),16
        x=keys(g,[(0,196),(50,30,'lin'),(76,30),(82,42,'out'),(92,42),(108,420,'in')]); hp=22*abs(math.sin(g*math.pi/10.)) if g<50 else keys(g,[(76,0),(81,62,'out'),(88,0,'in')]) if g>=76 else 0; hp=30*abs(math.sin(k*math.pi/6.)) if run else hp; yaw=74; hy=keys(g,[(50,0),(53,-10,'snap'),(62,-10),(74,-150,'io')]) if g>=50 else 0; _,o=lolly_at(m,g,x,-10,yaw+hy*(1 if not run else 0),dict(mouth='schrei',open=1.),hp,0,(-30,84,34) if not sc_ else (-56,124,6),(30,80,34) if not sc_ else (56,124,6)); return m,o['f'](0,31,0),o['R'],12
    fx=Fx()
    for who,c in(('c','#8a5a78'),('l','#6a78a4')):
        m,h,Rh,r_=fig(who); cel,T,O=draw(m,cam,look(ground=None),lines=False); s_=sil(cel,c); s_=cv2.GaussianBlur(s_,(0,0),2.2); s_[...]=(s_*.90).astype(np.uint8); im=over(im,s_)
        fw=Rh@V(0,0,1)
        if fw[2]>-.35:
            for s in(-1,1) if abs(fw[0])<.8 else ((1,) if (Rh@V(1,0,0))[2]>0 else (-1,)):
                q=cam.pr(h+Rh@V(s*r_*.42,3 if who=='c' else 0,r_*.95))[0]; w_=(1.3 if sc_ else 1.)*(17 if g<50 or sc_ else 15)*(.55+.45*max(0,fw[2])); bl=.16 if (g%46) in(0,2) and not sc_ else 1.; fx.poly([(q[0]+math.cos(a)*w_,q[1]+math.sin(a)*w_*1.25*bl) for a in np.linspace(0,6.283,17)[:-1]],'#ffffff'); 
                if bl==1.: lx=(-6 if who=='c' else 6) if g<50 else 0 if sc_ else (7 if who=='c' else -7)*min(1,max(0,(g-60)/8.)); fx.poly([(q[0]+lx+math.cos(a)*(4.5 if not sc_ else 3.2),q[1]+math.sin(a)*(6. if not sc_ else 4.2)) for a in np.linspace(0,6.283,11)[:-1]],'#2a1c3c')
    im=lay(im,fx); im=mist(im,g*1.4,5,70,5)
    if 50<=g<56: fx=Fx(); ploing(fx,*cam.pr(V(0,104,0))[0],60,8,7,'#ffffff'); im=lay(im,fx)
    return grade(im,shake(f,50,3,4,1) if f<60 else shake(f,108,18,14,3),vig=.12)
@shot5('d4',72)
def d4_8(f):
    """themselves again"""
    g=two(f); cam=Cam((0,60,190),(0,62,-20),44,roll=0); clear=E_('io',g/26.); b=bgk('d4',pair,cam); im=(b*(.2+.8*clear)+FOGC*(.8-.8*clear)).clip(0,255).astype(np.uint8); m=Mod(); hit=44; sit=dict(root=(0,14,0),pel=(0,-6,0),Ra=(-13,9,44),La=(13,9,46),Rkn=(-.5,1,.4),Lkn=(.5,1,.4),Rft=(-14,-20,0),Lft=(14,-20,0),tin=0); w=5*math.sin(g*.34)*(1-clear*.6); up_=g>=hit+3
    boy(place(dict(sit,che=(0,6 if g<20 else 2,0),hea=keys(g,[(0,(w,12,8)),(22,(w,10,4)),(28,(-34,0,0),'io'),(hit,(-34,0,0)),(hit+4,(-20,-34,0),'snap')]),Rh=(-20,34,30),Lh=(18,30,34),Rk='relax',Lk='relax',face=keys(g,[(0,dict(open=.4,mouth='welle',brow=(1.,.4))),(24,dict(open=.8,mouth='flat',brow=(-.4,.8),look=(-1.,0)),'snap'),(hit,dict(open=1.,wide=1.,mouth='o',brow=(1.6,1.6)),'snap')])),-24,-8,-56),m); nina(m,place(dict(sit,che=(0,6 if g<20 else 2,0),hea=keys(g,[(0,(-w,12,-8)),(22,(-w,10,-4)),(28,(34,0,0),'io'),(hit,(34,0,0)),(hit+4,(20,-34,0),'snap')]),Rh=(-20,34,30),Lh=(18,30,34),Rk='relax',Lk='relax',face=keys(g,[(0,dict(open=.4,mouth='welle',brow=(1.,.4))),(24,dict(open=.8,mouth='flat',brow=(-.4,.8),look=(1.,0)),'snap'),(hit,dict(open=1.,wide=1.,mouth='o',brow=(1.6,1.6)),'snap')])),26,-8,56))
    im=show(im,m,cam,LE(ground=0.,lw=5.)); fx=Fx(); q=cam.pr(V(-24,72,-8))[0]; steam(fx,[(x,y,s*.5) for x,y,s in jet(q[0],q[1]-40,.05,-1,200,g,n=5,r0=6,r1=26)],('#8a7f92','#5a5068')) if g<40 else None
    if hit-5<=g<hit: t=(g-hit+5)/5.; meatb(fx,cam.pr(V(6,240-232*t,34))[0],34,g)
    if g>=hit: splat(fx,cam.pr(V(6,1,34))[0],96*E_('out',(g-hit)/4.),'m',2,.34)
    for i in range(3): a=g*.3+i*2.09; [star(fx,cx+math.cos(a)*62,cy+math.sin(a)*16,13,n=5,seed=i,cols=(('#ffd45a',1.),)) for cx,cy in((q[0],q[1]-20),(cam.pr(V(26,72,-8))[0][0],q[1]-20))] if g<24 else None
    return grade(mist(lay(im,fx),g,3,int(80*(1-clear)),5) if clear<.98 else lay(im,fx),shake(f,hit,8,8,1))
# ---------------------------------------------------------------- the grandmothers lose patience
