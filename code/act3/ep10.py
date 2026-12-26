"""Garlic"""
from ep9 import *
from cast8 import *
from sets7 import *
N9=tint(PAL,(.92,.88,1.04),(.58,.50,.86)); NM=tint(PAL,(.66,.74,1.08),(.34,.36,.72)); E7={}
GREEN9=(120,168,96)
def shot7(name,n):
    def d(fn): E7[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
def L9(**k): return look(**{**dict(l=(-.1,.8,.5),g0=0,lw=4.8,rim=((.5,.3,-.75),.62,'#ffc8f0',.8),pal=N9),**k})
def LM(**k): return look(**{**dict(l=(.7,.6,.3),g0=0,lw=4.8,rim=((-.6,.3,-.6),.62,'#b8d8ff',.8),pal=NM),**k})
COLS9=('#ff9ad0','#ffc070','#80e0d8','#c0a0ff')
def club(im,cam,g,d=1.,a=.20,spin=.011,cyc=60):
    """coloured light that changes slowly"""
    i=int(g//cyc); t=E_('io',max(0,(g%cyc-cyc+14)/14.)); c0,c1=hx(COLS9[i%4]),hx(COLS9[(i+1)%4]); c=c0*(1-t)+c1*t; k=(c/255.)[None,None]; im=np.clip(im.astype(np.float32)*((1-a)+a*k*1.5),0,255).astype(np.uint8); return dots(im,cam,g,'#fff0d8',.55*d,spin)
def recolor(m,i0,mp):
    for c in m.P[i0[0]:]: c.mat=mp.get(c.mat,c.mat); c.mat2=mp.get(c.mat2,c.mat2)
    for d in m.decals[i0[1]:]: d['mats']=[mp.get(x,x) for x in d['mats']]
GRN9=217; PAL[GRN9]=('#a8c47a','#5f8a5c',None); N9.update(tint({GRN9:PAL[GRN9]},(.92,.88,1.04),(.58,.50,.86))); NM.update(tint({GRN9:PAL[GRN9]},(.66,.74,1.08),(.34,.36,.72)))
SICK={SKM:GRN9,SKD:GRN9,SKB:GRN9,NSKN:GRN9}
def peg(m,o,k=.95,c0=None,tag='pg'):
    h=V(o['head']); 
    if c0 is not None: h=V(c0)+(h-V(c0))*k
    R=o['Rh']; m.box(h+R@V(0,-6.6,15.5)*k,R,(2.0*k,4.6*k,2.4*k),.5*k,PEG,tag,'p',None,0); m.box(h+R@V(0,-10.4,17.0)*k,R@rot(0,10,0),(2.3*k,1.8*k,2.6*k),.4*k,WOODD,tag,'q',None,0)
def moves(i,g,per=12.):
    """six ways to be thirteen"""
    b=g/per*math.pi; s,c=math.sin(b),math.cos(b); up=abs(s); st=i%6
    if st==0: return dict(root=(5*s,72-5*(1-up),0),che=(0,-4,8*s),hea=(10*s,-4,-8*s),Rh=(-34,122+26*max(0,s),16),Lh=(34,122+26*max(0,-s),16),Rk='fist',Lk='fist',Ra=(-13,9+6*max(0,-s),0),La=(13,9+6*max(0,s),0),face=dict(eyes='froh',mouth='grins'))
    if st==1: q=int(g/per*2)%4; return dict(root=(0,72,0),che=((-20,0,20,0)[q],0,0),hea=((24,24,-24,-24)[q],0,0),Rh=((-44,112,16),(-40,74,30),(-44,112,16),(-34,70,30))[q],Lh=((34,70,30),(44,112,16),(40,74,30),(44,112,16))[q],Rk='open',Lk='open',face=dict(open=.5,mouth='flat',brow=(-.4,.8)))
    if st==2: return dict(root=(9*s,70-4*up,0),pel=(12*s,0,8*s),che=(-12*s,6,-6*s),hea=(0,4,10*s),Rh=(-22+10*s,98,28),Lh=(22+10*s,98,28),Rk='fist',Lk='fist',Rf=(.2,.6,.5),Lf=(-.2,.6,.5),face=dict(eyes='froh',mouth='smirk'))
    if st==3: h=26*abs(math.sin(b*.5)); return dict(root=(0,72+h,0),che=(30*math.sin(b*.5),0,0),hea=(0,-10,0),Rh=(-28,150+h,4),Lh=(28,150+h,4),Rk='open',Lk='open',Rf=(0,1,0),Lf=(0,1,0),Ra=(-10,9+h*1.2,-6),La=(10,9+h*1.2,-6),face=dict(open=1.,mouth='schrei',brow=(.8,1.)))
    if st==4: return dict(root=(0,66-6*up,0),che=(0,14,0),hea=(0,18*c,0),Rh=(-24,70,30),Lh=(24,70,30),Rk='fist',Lk='fist',face=dict(eyes='zu',mouth='grit'))
    return dict(root=(0,72-6*up,0),che=(10*s,0,10*s),hea=(0,-6,0),Rh=(-46-6*s,96+20*s,4),Lh=(46-6*s,96-20*s,4),Rk='open',Lk='open',Ra=(-16,9,0),La=(16,9,0),face=dict(open=1.,mouth='grins',brow=(.4,.8)))
HALL=[(-150,-40,20,0,'k'),(-80,-130,6,1,'k'),(96,-140,-8,2,'k'),(156,-50,-20,3,'k'),(-24,-190,0,4,'k'),(40,-60,-4,5,'b')]
def dancers(m,g,fall=None,who=HALL,peg_=0,green=None):
    for j,(x,z,yw,i,kd) in enumerate(who):
        i0=m.snap(); fa=0 if fall is None else max(0,min(1.,fall-j*.0) if not hasattr(fall,'__len__') else fall[j]); p=moves(i,g if fa<=0 else 0) if fa<=0 else dict(root=(0,72,0),che=(0,-4,0),hea=(0,-14,10),Rh=(-30,84+20*fa,6),Lh=(30,84+20*fa,6),Rk='relax',Lk='relax',face=dict(eyes='zu',mouth='zunge' if fa>.5 else 'welle')); P1=place(p,x,z,yw); tg='h%d'%j
        o=kid(m,i%4,P1,tg,.95) if kd=='k' else bigkid(m,P1,tg,1.25); k=.95 if kd=='k' else 1.25
        if (green is not None and green[j]>0) or fa>0: recolor(m,i0,SICK)
        if peg_: r=P1['root']; peg(m,o,k,(r[0],0,r[2]),'pg%d'%j)
        if fa>0: turn9(m,i0,rot(yw)@rot(0,0,(1 if j%2 else -1)*86*fa)@rot(-yw),(x,4,z)); shift(m,i0,(0,10*fa,0))
def stink(fx,x,y,g,s=1.,n=5,a=210,seed=0):
    for i in range(n):
        ph=((g*.022+i/n)%1); t=np.linspace(0,1,20); x0=x+(i-(n-1)/2)*56*s+20*math.sin(i*3.1+seed); y0=y-ph*190*s; q=np.stack([x0+np.sin(t*7+g*.25+i*2)*16*s*(.4+t),y0-t*120*s],1); w=np.sin(t*math.pi)*9*s+.4; al=int(a*math.sin(ph*math.pi)); fx.ink(q,w+5*s,'#3c5a34',al//2); fx.ink(q,w,'#a8d468',al)
def cloudg(fx,pts,g,a=150): [fx.blob([(x+math.cos(q)*r*(1+.1*math.sin(3*q+i+g*.2)),y+math.sin(q)*r*.6*(1+.12*math.sin(2*q+i-g*.17))) for q in np.linspace(0,6.283,14)[:-1]],'#9cc85c',a) for i,(x,y,r) in enumerate(pts)]
def bench7(m,x,z): m.box((x,30,z),np.eye(3),(60,3,13),1.4,WOOD,'be','s',None,0); [m.box((x+s*46,14,z),np.eye(3),(4,14,11),1,WOODD,'be',s,None,0) for s in(-1,1)]
SIT7=dict(root=(0,38,0),pel=(0,-4,0),Ra=(-9,9,26),La=(9,9,26),Rkn=(-.2,.3,1),Lkn=(.2,.3,1),Rft=(-8,0,0),Lft=(8,0,0))
def nface7(K,f):
    if f.get('nase',1): K.fill(ellk(.1,-7.8,2.5,2.0),'#f0808a',230); [K.fill(ellk(s*7.4,-8.4,2.3,1.3),'#f6a0a0',150) for s in(-1,1)]
    nface(K,f)
NIN7=dict(NIN,facefn=nface7)
def nina7(m,p,tag='n',k=.98): return folk(m,NIN7,p,tag,k)
def sneeze(g,t):
    """0..1 in, then out"""
    return keys(g,[(t-18,0),(t-6,1.,'io'),(t-1,1.05),(t+1,-1.,'snap'),(t+8,-1.),(t+16,0,'io')]) if t-18<=g<t+16 else 0
def spray(fx,x,y,d,t,n=26,seed=3,k=1.):
    r=random.Random(seed)
    for i in range(n): a=r.uniform(-.42,.42); v=r.uniform(260,900)*k; q=(x+d*math.cos(a)*v*t,y+math.sin(a)*v*t+240*t*t); s=r.uniform(3,9)*(1-t*.7); fx.poly(ellk(q[0],q[1],s+2.4,s+2.4,9),INK); fx.poly(ellk(q[0],q[1],s,s,9),'#dff4fa')
@shot7('a1',88)
def a1_7(f):
    """the night of the dance"""
    g=two(f); cam=Cam((-40+20*E_('io',f/88.),60,640-30*E_('io',f/88.)),(20,250,-300),52,roll=-2); im=school_night(cam); b=max(0,1-(f%12)/7.); q=[cam.pr(V(-560+(200+i*330+90)/2.,520-(430)/2.,-299))[0] for i in range(6)]; 
    for i,c in enumerate(q): im=glow(im,c[0],c[1],150,COLS9[(i+int(f//24))%4],.35*b+.1)
    m=Mod(); [kid(m,i,place(dict(walk(g+i*7,24),face=dict(open=.9,mouth='grins',brow=(.2,.8))),x+g*vx,z-g*1.9,yw),'w%d'%i,.95) for i,(x,z,vx,yw) in enumerate(((-150,190,1.4,150),(-190,150,1.4,150),(170,210,-1.3,-150)))]; im=show(im,m,cam,LM(ground=0.,l=(.2,.7,.4))); fx=Fx(); mn=cam.pr(V(0,0,0))[0]
    t=(g-34)/22.; 
    if g>=34: m=Mod(); x=keys(g,[(34,330),(56,96,'out'),(88,96)]); y=keys(g,[(34,430),(56,452,'io')])+5*math.sin(g*.5); sx=keys(g,[(34,2050),(56,1300,'out'),(88,1290)]); sy=keys(g,[(34,330),(56,140,'io')])+12*math.sin(g*.5); bat(m,cam.at(sx,sy,520),g*1.2,1.55,keys(g,[(56,-30),(64,0,'io')])); im=show(im,m,cam,LM(ground=None))
    if 70<=g<78: glint(fx,(1296,124),60*(1-abs(g-73)/5.))
    return grade(lay(im,fx))
@shot7('a2',112)
def a2_7(f):
    """everybody"""
    g=two(f); u=E_('io',f/112.); cam=Cam((-120+200*u,86+30*u,300-20*u),(-10+30*u,112,-120),54,roll=-3+5*u); im=club(gym(cam),cam,f); m=Mod(); mball(m,BALL,24,g); desk(m,-210,-250,g,yaw=20); p=moves(2,g); boy(place(dict(p,Rh=(-26,100,30),Lh=(20,118+14*math.sin(g*.52),12),hea=(10,10*math.sin(g*.52),0),tin=0),-216,-290,20),m,'m',MAN); dancers(m,g); im=show(im,m,cam,L9(ground=0.)); return grade(im)
@shot7('a3',96)
def a3_7(f):
    """she has a cold"""
    g=two(f); cam=Cam((-300,92,60),(-452,74,-40),42,roll=0); im=club(bgk('g3',gym,cam,1.2),cam,f,.8); m=Mod(); bench7(m,-440,-40) if 0 else None; s=sneeze(g,48); B=V(-440,0,-46); R9=rot(56); m.box(B+V(0,30,0),R9,(60,3,13),1.4,WOOD,'be','s',None,0); [m.box(B+R9@V(q*46,14,0),R9,(4,14,11),1,WOODD,'be',q,None,0) for q in(-1,1)]
    hn=V(-4,80,30) if 56<=g<82 else V(-16,58,30); wb=3*math.sin(g*1.2) if 60<=g<78 else 0
    fc=dict(open=.62,mouth='welle',brow=(1.2,-.2),look=(.8,.1)) if g<30 else dict(open=.3,mouth='o',mw=1.6,mh=1.6,brow=(1.6,1.4)) if g<47 else dict(eyes='zu',mouth='schrei') if g<57 else dict(eyes='zu',mouth='flat') if g<82 else dict(open=.6,mouth='welle',brow=(1.2,-.2),look=(.8,.1))
    nina7(m,place(dict(SIT7,che=(0,6-16*max(0,s)+26*max(0,-s),0),hea=(keys(g,[(0,30),(26,30),(32,4,'io'),(82,4),(90,30,'io')]),6-26*max(0,s)+18*max(0,-s)+wb,0),Rh=tuple(hn+V(wb,0,0)),Rf=(.5,.8,.1) if 56<=g<82 else (.2,-.3,.9),Rk='claw' if 56<=g<82 else 'relax',Lh=(16,56,30),Lk='relax',lag=(0,4*s,-6*s) if abs(s)>.2 else (0,0,0),face=fc),B[0]+3,B[2]+4,52)); 
    if 54<=g<84: h9=V(B[0]+3,0,B[2]+4)+rot(52)@((hn+V(wb+2,2,5))*.98); m.box(h9,rot(52,-10,6),(7,8,1.2),.6,FOAM,'hk','h',None,0)
    im=show(im,m,cam,L9(ground=0.,lw=5.2,l=(.75,.6,.35))); fx=Fx()
    if 48<=g<62: c=cam.pr(V(-424,84,-20))[0]; spray(fx,c[0],c[1],1,(g-48)/14.)
    if 47<=g<53: c=cam.pr(V(-424,84,-20))[0]; star(fx,c[0]+60,c[1],160,seed=g//2,cols=(('#ffffff',1.),('#dff4fa',.6)))
    return grade(lay(im,fx),shake(f,48,10,9,1))
@shot7('a4',124)
def a4_7(f):
    """courage"""
    g=two(f); cam=Cam((226,100,122),(262,92,-60),42,roll=1); im=club(bgk('g4',gym,cam,1.4),cam,f,.8); m=Mod(); punch(m,330,-90); ty=keys(g,[(78,2),(82,2),(88,96,'out')]) if g>=78 else 0; bt=keys(g,[(96,0),(104,1,'in')]) if g>=96 else 0; stp=keys(g,[(36,0),(48,-26,'io'),(54,-26),(60,6,'out')]) if g>=36 else 0; tug=g<26
    hd=keys(g,[(0,(-40,0,0)),(10,(-40,0,0)),(14,(0,10,0),'io'),(26,(0,10,0)),(32,(-36,0,0),'io'),(54,(-36,0,0)),(58,(0,14,0),'snap'),(78,(0,18,0)),(96,(0,-2,0),'io'),(104,(0,6,0),'in'),(112,(0,0,0),'io')])
    fc=keys(g,[(0,dict(open=.9,mouth='flat',brow=(.8,.6),look=(-.6,0))),(14,dict(open=.7,mouth='grit',brow=(-.8,.6),look=(0,-1))),(28,dict(open=.8,mouth='grins',brow=(.2,.8),look=(-.8,0)),'snap'),(50,dict(open=1.,mouth='welle',brow=(1.4,.2),look=(-.8,0)),'snap'),(58,dict(open=.8,mouth='welle',brow=(1.4,.2),look=(0,-1.)),'snap'),(88,dict(open=1.,mouth='o',brow=(1.,1.2),look=(0,-1.)),'snap'),(96,dict(open=.7,mouth='schrei',brow=(-.6,.8)),'snap'),(104,dict(eyes='zu',mouth='voll'),'snap'),(113,dict(open=1.,wide=1.,pin=1,mouth='voll',brow=(1.8,1.8)),'snap')])
    wk=walk((g-36)*1.6,20) if 36<=g<60 and stp!=0 else dict(root=(0,73,0)); wg=3*math.sin(g*1.0) if tug else 0
    if g<78: Rh,Lh=(V(-9+wg,100,26),V(9+wg,98,26)) if g<26 else (V(-22,74,18),V(24,72,16)) if g<60 else (V(-10,62,26),V(10,62,26))
    else: Rh,Lh=V(-16,72,34)*(1-bt)+V(-9,102,30)*bt if g>=92 else V(-16,72,34),V(16,70,34)
    boy(place(dict(wk,tin=0 if g>=78 else 1,che=(0,4 if g<60 else 12,0),hea=hd,Rh=tuple(Rh),Lh=tuple(Lh),Rk='claw' if tug or g>=78 else 'relax',Lk='claw' if tug or g>=78 else 'relax',Rf=(.7,.1,.5),Lf=(-.7,.1,.5),face=fc),262+stp,-46,-8 if g<26 or g>=60 else -44),m); 
    if g>=78: P0=V(262+stp,0,-46); lunchtin(m,P0+V(0,58,36),rot(-8),ty,(0,0,0,0),.88); q=P0+rot(-8)@(V(Rh)+V(5,5,4)); (gbulb(m,q,.30) if g>=90 and g<104 else None)
    im=show(im,m,cam,L9(ground=0.,lw=5.2)); fx=Fx(); c=cam.pr(V(262+stp,62,-26))[0]
    if 62<=g<76: [fx.ink(np.stack([c[0]-60+t_*120,c[1]+4+i*16+np.sin(t_*9+g*1.3)*7],1),np.sin(t_*math.pi)*3.6+.3,'#fff6de',230) for i in range(2) for t_ in (np.linspace(0,1,20),)]
    if 84<=g<104: k=E_('out',(g-84)/6.)*(1 if g<96 else (104-g)/8.); im=glow(im,c[0],c[1]-10,460,'#f0ffb0',.5*k); rays(fx,c[0],c[1]-10,g,14,120,1000,'#f4ffd0',(3,12),a=int(120*k))
    if 104<=g<108: c=cam.pr(V(262+stp,104,-14))[0]; star(fx,c[0],c[1],150,seed=2,cols=(('#f4ffd0',1.),))
    return grade(lay(im,fx),shake(f,104,5,5,1) if f<112 else shake(f,113,6,8,2))
def gbulb(m,o,k=1.,tag='gb'): o=V(o); g=m.grp(); m.ell(o,np.eye(3),(20*k,20*k,19*k),GARL,tag,'b',g,0); m.cone(o+V(0,12,0)*k,o+V(0,40,0)*k,10*k,3*k,GARL,tag,'b',g,8*k); [m.world([o+V(x*k*(1-.012*(y+16)),y*k,19.4*k-.02*k*(y)**2) for y in np.linspace(-16,20,9)],.6,2) for x in(-9,0,9)]
@shot7('a5',36)
def a5_7(f):
    g=two(f); c=('#f4ffd8','#8ab84a','#2c4a4a'); im=hot(g,c,spin=2.6); cam=Cam((0,50,250),(0,72,0),44,roll=-3); m=Mod(); y,sq=[(56,.5),(110,1.5),(58,.62),(84,1.2),(66,1.)][min(4,max(0,(g-8)//4))]
    if g<8: boy(dict(CROUCH,tin=0),m)
    else: garlicboy(dict(root=(0,y,0),sq=sq,k=1.05,Rh=(-70,130,0) if sq>1.1 else (-62,60,10),Lh=(70,130,0) if sq>1.1 else (62,60,10),Ra=(-14,9,0),La=(14,9,0)),m)
    cel,T,O=draw(m,cam,look(ground=None),lines=False); fx=Fx(); rays(fx,W/2,H*.52,g,34,380,1700,'#fbffe0',(4,18),a=180); star(fx,W/2,H*.52,640,seed=g,n=15,cols=((c[1],1.),(c[0],.7),('#ffffff',.4))) if 8<=g<12 else None; im=over(lay(im,fx),sil(cel,'#fffdf4',(c[1],6))); im=cv2.addWeighted(im,1-(f-32)/4.*.9,np.full_like(im,255),(f-32)/4.*.9,0) if f>=33 else im; return grade(im,((g//2%2*2-1)*6,(g//4%2*2-1)*4))
def gstand(m,x,z,yaw,face,**k): return garlicboy(tr(dict(root=(0,64,0),face=face,**k),x,z,yaw),m)
@shot7('b1',84)
def b1_7(f):
    """ta-da"""
    g=two(f); cam=Cam((0,64,250),(0,92,-60),50,roll=2); im=club(bgk('g5',gym,cam),cam,f if g<30 else 30); m=Mod(); mball(m,BALL,24,g); fz=min(g,30); ys=keys(g,[(0,220),(7,40,'in'),(12,90,'out'),(18,56,'in'),(23,66,'out'),(27,64,'io')]); sq=keys(g,[(0,1.2),(7,.6,'in'),(12,1.14,'out'),(18,.84,'in'),(24,1.,'io')]); dancers(m,fz); up_=keys(g,[(20,0),(28,1.,'back')]) if g>=20 else 0
    garlicboy(tr(dict(root=(0,ys,0),sq=sq,Rh=tuple(V(-52,ys+20,12)*(1-up_)+V(-60,116,10)*up_),Lh=tuple(V(52,ys+20,12)*(1-up_)+V(60,116,10)*up_),Ra=(-13,9 if g>=7 else ys-50,0),La=(13,9 if g>=7 else ys-50,0),face=dict(open=1.,mouth='schrei') if g<20 else dict(eyes='froh',mouth='grins') if g<58 else dict(open=1.,mouth='flat',brow=(1.,1.2),look=(keys(g,[(58,-.9),(70,-.9),(74,.9,'snap')]),0))),0,60,0),m); im=show(im,m,cam,L9(ground=0.)); fx=Fx(); c=cam.pr(V(0,90,60))[0]
    if g>=30:
        k=E_('out',(g-30)/40.); cloudg(fx,[(c[0]+math.cos(a)*(120+900*k),c[1]+60+math.sin(a)*(60+260*k),(110+120*k)) for a in np.linspace(0,6.283,13)[:-1]],g,int(150*(1-.45*k))); stink(fx,c[0],c[1]-130,g,1.2,6)
    if 7<=g<18: q=cam.pr(V(0,3,60))[0]; k=(g-7)/11.; steam(fx,[(q[0]+s*(110+200*k+j*40),q[1]-10,(28-j*6)*(1-k)) for s in(-1,1) for j in range(3)],('#d9cbe6','#8f7fb0'))
    return grade(lay(im,fx),shake(f,7,14,12,1))
@shot7('b2',100)
def b2_7(f):
    """one after the other"""
    g=two(f); cam=Cam((70-60*E_('io',f/100.),88,236),(20-20*E_('io',f/100.),76,-90),52,roll=-2); im=club(bgk('g6',gym,Cam((40,88,236),(10,76,-90),52,roll=-2)),cam,30,.8); cam=Cam((40,88,236),(10,76,-90),52,roll=-2); m=Mod(); od=[3,2,5,1,4,0]; fa=[0]*6; gr=[0]*6
    for k,j in enumerate(od): t0=20+k*9; gr[j]=1 if g>=t0-10 else 0; fa[j]=keys(g,[(t0,0.),(t0+3,-.06 if 0 else 0.02,'io'),(t0+10,1.,'in'),(t0+13,.93,'out'),(t0+16,1.,'in')]) if g>=t0 else 0
    dancers(m,30,fa,HALL,0,gr); desk(m,-210,-250,30,yaw=20); dj=keys(g,[(78,0),(86,1.,'in')]) if g>=78 else 0; boy(place(dict(root=(0,72,0),che=(0,4+66*dj,0),hea=(0,10+20*dj,0),Rh=(-26,100,30),Lh=(26,100,30),Rk='relax',Lk='relax',tin=0,face=dict(open=1.,mouth='o',brow=(1.4,1.4)) if g<78 else dict(eyes='zu',mouth='zunge')),-216,-290,20),m,'m',MAN); im=show(im,m,cam,L9(ground=0.)); fx=Fx(); r=random.Random(3)
    cloudg(fx,[((r.uniform(-200,W+200)+g*r.uniform(-4,4)),r.uniform(H*.45,H*.95),r.uniform(120,260)) for _ in range(12)],g,58); stink(fx,W*.2,H*.5,g,1.1,4,150,1); stink(fx,W*.78,H*.46,g+20,1.1,4,150,2)
    hit=[20+k*9+10 for k in range(6)]+[86]; return grade(lay(im,fx),shake(f,max([t for t in hit if t<=f]+[-99]),8,7,f//9))
@shot7('b3',72)
def b3_7(f):
    """oh. it's me"""
    g=two(f); cam=Cam((-10,84,176),(0,76,0),38,roll=0); im=club(bgk('g7',gym,Cam((-10,84,250),(0,100,-120),46),1.8),cam,30,.6); m=Mod(); sn=keys(g,[(8,0),(16,1,'io'),(30,1),(34,0,'snap')]) if g>=8 else 0; hor=g>=34; hug=keys(g,[(44,0),(50,1,'snap')]) if g>=44 else 0
    gstand(m,0,0,keys(g,[(0,-14),(12,12,'io'),(34,0,'io')]),dict(open=1.,mouth='flat',brow=(1.,1.),look=(-.9 if g<8 else .6,-.3)) if g<16 else dict(open=.3,mouth='flat',brow=(.6,.2),look=(1.,-.6)) if not hor else dict(open=1.,wide=1.2,pin=1,mouth='schrei' if g<44 else 'welle',brow=(1.8,1.8),schweiss=1),R=(0,0,-10*sn),Rh=tuple(V(-50,52,16)*(1-hug)+V(-12,40,42)*hug),Lh=tuple(V(50,52,16)*(1-sn)+V(44,120,10)*sn) if not hor else tuple(V(50,52,16)*(1-hug)+V(12,42,42)*hug),Rk='open',Lk='open'); im=show(im,m,cam,L9(ground=0.,lw=5.4)); fx=Fx(); c=cam.pr(V(0,120,0))[0]; stink(fx,c[0]-190,c[1]+30,g,1.,3,190); stink(fx,c[0]+190,c[1]+60,g+15,1.,3,190,2)
    if 18<=g<30 and g%6<3: q=cam.pr(V(26,84,22))[0]; [fx.ink(np.array([(q[0]+20+i*16,q[1]-30),(q[0]+6+i*10,q[1]+6)]),4,'#fff6de',220) for i in range(3)]
    return grade(lay(im,fx),shake(f,34,9,9,1))
@shot7('b4',84)
def b4_7(f):
    """she hasn't noticed a thing"""
    g=two(f); 
    if f<40:
        cam=Cam((-300,92,60),(-452,74,-40),42,roll=0); im=club(bgk('g3',gym,cam,1.2),cam,30,.6); m=Mod(); B=V(-440,0,-46); R9=rot(56); m.box(B+V(0,30,0),R9,(60,3,13),1.4,WOOD,'be','s',None,0); [m.box(B+R9@V(q*46,14,0),R9,(4,14,11),1,WOODD,'be',q,None,0) for q in(-1,1)]; w=math.sin(g*.9)*12; nina7(m,place(dict(SIT7,che=(0,2,0),hea=(16,-2,6),Lh=(30+w,122,16),Lf=(.1,1,.1),Lp=(0,0,1),Lk='open',Rh=(-16,56,30),Rk='relax',face=dict(eyes='froh',mouth='grins')),B[0]+3,B[2]+4,52)); im=show(im,m,cam,L9(ground=0.,lw=5.2,l=(.75,.6,.35))); fx=Fx(); stink(fx,W*.8,H*.6,g,1.2,4,130,1); return grade(lay(im,fx))
    k=g-40; cam=Cam((0,80,60),(0,120,-380),50,roll=0); im0=bgk('g8',gym,cam); im=club(im0,cam,30,.6); m=Mod(); x=keys(k,[(0,-150),(8,-150),(9,-156),(18,0,'in')]); z=-300
    if k<20: garlicboy(tr(dict(root=(0,64+48,0),R=(0,0,-14 if k>9 else 0),Rh=(-46,100,20),Lh=(46,100,20),Ra=(-14,57+14*abs(math.sin(k*1.3)),0),La=(14,57+14*abs(math.cos(k*1.3)),0),face=dict(open=1.,wide=1.,mouth='schrei',brow=(1.6,1.6))),x,z,60),m)
    im=show(im,m,cam,L9(ground=None)); fx=Fx(); sw=math.exp(-max(0,k-18)*.12)*math.sin(k*1.1)*26 if k>=18 else 0
    if k>=16:                                                # the curtain closes over it, more or less
        a=cam.pr(V(-52,250,-379))[0]; b=cam.pr(V(52,64,-379))[0]; n=9; w_=(b[0]-a[0])/n
        for i in range(n): x0=a[0]+i*w_; bul=70*math.exp(-((i-4)/1.9)**2); q=[(x0,a[1],1),(x0+w_+1,a[1],1),(x0+w_+1+sw*.5+ (i-3.5)*bul*.10,(a[1]+b[1])/2+90),(x0+w_+1+sw,b[1],1),(x0+sw,b[1],1),(x0+sw*.5+(i-4.5)*bul*.10,(a[1]+b[1])/2+90)]; fx.poly(curve(q,True)[0],('#a83450','#8c2848')[i%2]); fx.ink(np.array(curve([p for p in (q[0],q[5],q[4])],False)[0]),3.4,INK)
        c=((a[0]+b[0])/2+sw*.7,(a[1]+b[1])/2-46); [fx.ink(np.array([(c[0],c[1]+30),(c[0]+s*18,c[1]-20),(c[0]+s*56,c[1]-60+abs(s)*20)]),np.array([15,12,2]),INK) or fx.ink(np.array([(c[0],c[1]+30),(c[0]+s*18,c[1]-20),(c[0]+s*56,c[1]-60+abs(s)*20)]),np.array([9,7,.8]),'#6fae4c') for s in(-1,.1,1)]; stink(fx,c[0],c[1]-40,g,.8,3,170)
    return grade(lay(im,fx),shake(f,58,4,6,1))
MOONB=lambda im,k: np.clip(im.astype(np.float32)*(1-k*np.array((.52,.42,.12),np.float32)),0,255).astype(np.uint8)
def fogf(fx,g,y0,a=130,n=9,seed=5):
    r=random.Random(seed); [fx.blob([(x+math.cos(q)*w_*(1+.1*math.sin(3*q+i)),y+math.sin(q)*h_*(1+.14*math.sin(2*q+i))) for q in np.linspace(0,6.283,16)[:-1]],'#c8d4f0',a) for i in range(n) for x,y,w_,h_ in [((r.uniform(0,W)+g*r.uniform(3,9))%(W+700)-350,y0+r.uniform(-40,110),r.uniform(240,480),r.uniform(26,60))]]
@shot7('c1',88)
def c1_7(f):
    """somebody was not invited"""
    g=two(f); cam=Cam((120,60,150),(500,120,-30),50,roll=4); b0=bgk('h1',gym,cam); dk=E_('io',(g-6)/8.) if g<24 else 1.; im=MOONB(dots(b0,cam,30,'#fff0d8',.5*(1-dk)),dk*.9); op_=E_('in',(g-26)/5.) if g>=26 else 0; m=Mod(); fx=Fx(); a,b,c_,d_=[cam.pr(V(GX-1,y,z))[0] for y,z in((178,-79),(178,79),(0,79),(0,-79))]
    if op_>0: fx.poly([a,b,c_,d_],'#d8ecff'); 
    im=lay(im,fx); 
    if op_>0:
        c=cam.pr(V(GX,90,0))[0]; im=glow(im,c[0],c[1],760,'#a8d0ff',.75*op_); fx=Fx(); g0,g1_=cam.pr(V(GX-2,0,79))[0],cam.pr(V(GX-2,0,-79))[0]; e0,e1=cam.pr(V(120,0,150))[0],cam.pr(V(150,0,-160))[0]; fx.poly([g0,g1_,e1,e0],'#d8ecff',int(110*op_)); im=lay(im,fx)
        for s in(-1,1): Rr=rot(-90 + s*100*op_*-1); hinge=V(GX-3,88,s*79); m.box(hinge+Rr@V(-s*39*-1 if 0 else s*-39*-1*-1,0,0) if 0 else hinge+V(-math.sin(math.radians(100*op_))*39,0,-s*math.cos(math.radians(100*op_))*39),rot(90-s*100*op_),(39,88,2.4),1.4,ODRE,'dr%d'%s,'d',None,0)
    if g>=34: x=keys(g,[(34,GX+60),(46,GX-30,'out'),(60,GX-30),(88,GX-150,'io')]); lf=.35+.3*math.sin(g*.3); vamp(m,place(dict(root=(0,76+2*abs(math.sin(g*.2)),0),che=(0,-4,0),hea=(0,8,0),wings=1,lift=lf,sway=.3*math.sin(g*.24),Rh=(-44,112,8),Lh=(44,112,8),Rk='claw',Lk='claw',face=dict(mouth='smirk',brow=(-1.2,.8))),x,0,-90),'vp')
    im=show(im,m,cam,LM(ground=0.,l=(-.8,.5,.1) if 0 else (.85,.5,.1))); fx=Fx(); fogf(fx,g,H*.86,120) if g>=28 else None
    if g>=46 and g<64: c=cam.pr(V(GX-30,150,0))[0]; [glint(fx,(c[0]+s*13,c[1]-2),34*(1-abs(g-52)/8.)) for s in(-1,1)]
    return grade(lay(im,fx),shake(f,31,16,12,1))
@shot7('c2',112)
def c2_7(f):
    """a buffet"""
    g=two(f); cam=Cam((0,88,232),(0,110,-60),50,roll=0); im=MOONB(bgk('h2',gym,cam),.9); m=Mod(); dancers(m,30,[1]*6,[(-160,30,20,0,'k'),(-120,-110,6,1,'k'),(130,-120,-8,2,'k'),(150,20,-20,3,'k'),(-24,-230,0,4,'k'),(60,-200,-4,5,'b')]); wk=g<30; z=keys(g,[(0,-260),(30,-60,'lin')]); st=math.sin(g*.36); npk=g>=62; kf=g>=78; hd=keys(g,[(0,(0,2,0)),(30,(0,2,0)),(36,(-34,16,0),'io'),(44,(-34,16,0)),(52,(34,16,0),'io'),(58,(34,16,0)),(64,(0,4,0),'io'),(112,(0,4,0))])
    fc=dict(mouth='smirk',brow=(-1.,.8)) if g<36 else dict(open=1.1,mouth='o',brow=(1.2,1.4),look=(0,-.6)) if g<58 else dict(eyes='froh',mouth='grins') if g<78 else dict(mouth='grins',open=1.,brow=(-1.6,.8)); al=E_('back',(g-78)/7.) if kf else 0; tk=E_('io',(g-60)/6.)*(1-E_('io',(g-72)/6.)) if g>=60 else 0
    Rh=V(-28,84,14)*(1-tk)+V(-6,104,22)*tk; Lh=V(28,84,14)*(1-tk)+V(6,104,22)*tk
    if kf: Rh=V(-28,84,14)*(1-al)+V(-44,104,26)*al; Lh=V(28,84,14)*(1-al)+V(44,104,26)*al
    o=vamp(m,place(dict(root=(0,76+(3*abs(st) if wk else 0),0),che=(0,2,0),hea=hd,sway=.35*st if wk else 0,Rh=tuple(Rh),Lh=tuple(Lh),Rk='claw' if not kf else 'fist',Lk='claw' if not kf else 'fist',Rf=(.2,.2,.8) if not kf else (0,1,.1),Lf=(-.2,.2,.8) if not kf else (0,1,.1),face=fc),0,z,0)); 
    if npk: c0=V(0,0,z); q=c0+V(0,104,14)*1.34-V(0,2,0); m.cone(q+V(0,6,-3),q+V(0,-34,5),7,21,FOAM,'np','n',None,0,1,.16,cap=1.); 
    if kf:
        for s,h in((-1,Rh),(1,Lh)): w0=V(0,0,z)+V(h)*1.34; m.cone(w0-V(0,8,0),w0+V(0,16,0),1.5,1.3,CHROME,'kf%d'%s,'h',None,0); (m.box(w0+V(0,32,0),np.eye(3),(3.4,17,.9),.6,CHROME,'kf%d'%s,'b',None,0) if s>0 else [m.cone(w0+V(e,16,0),w0+V(e,36,0),1.1,.6,CHROME,'kf%d'%s,e,None,0) for e in(-4,0,4)])
    im=show(im,m,cam,LM(ground=0.,l=(.6,.7,.4))); fx=Fx(); fogf(fx,g,H*.88,90)
    if 86<=g<96: glint(fx,cam.pr(V(59,186,z+34))[0],80*(1-abs(g-90)/6.))
    return grade(lay(im,fx),shake(f,78,4,5,1))
@shot7('c3',116)
def c3_7(f):
    """the one who is awake"""
    g=two(f); cam=Cam((-232,122,96),(-424,122,-60),48,roll=-2); im=MOONB(bgk('h3',gym,cam,1.2),.85); m=Mod(); B=V(-440,0,-46); R9=rot(56); m.box(B+V(0,30,0),R9,(60,3,13),1.4,WOOD,'be','s',None,0); s=sneeze(g,62); ln=keys(g,[(0,0),(36,1.,'io')]); hit=g>=62; hang_=keys(g,[(92,0),(100,1.,'io')]) if g>=92 else 0
    nina7(m,place(dict(SIT7,che=(0,4-12*max(0,s)+22*max(0,-s),0),hea=(keys(g,[(0,-10),(40,-10),(48,-44 if 0 else 40,'io'),(96,40),(104,10,'io')]),(4-26*max(0,s)+14*max(0,-s)),0),Rh=(-14,56,30),Lh=(16,56,30),Rk='relax',Lk='relax',lag=(0,4*s,-6*s) if abs(s)>.2 else (0,0,0),face=dict(open=.6,mouth='welle',brow=(1.2,-.2),look=(-.4,-.4)) if g<44 else dict(open=.4,mouth='o',mw=1.6,mh=1.6,brow=(1.6,1.4)) if g<61 else dict(eyes='zu',mouth='schrei') if g<72 else dict(open=.7,mouth='welle',brow=(1.4,.2),look=(.6,.3))),B[0]-10,B[2]+10,52))
    fc=dict(open=1.,mouth='schrei',brow=(-1.6,.8)) if not hit else dict(eyes='zu',mouth='flat',brow=(0,.4)) if g<92 else dict(open=.5,mouth='flat',brow=(.4,.4),look=(0,0)); rf=keys(g,[(62,0),(65,-22,'snap'),(78,-6,'io'),(92,0,'io')]) if hit else 0
    vh=place(dict(root=(0,76,0),pel=(0,8*ln,0),che=(0,6+26*ln+rf,0),hea=(0,10-16*ln+rf*.6,0),Rh=(-40,100,18) if g<92 else tuple(V(-40,100,18)*(1-hang_)+V(-8,112+3*math.sin(g*1.1),34)*hang_),Lh=(40,96,18),Rk='claw',Lk='claw',Rf=(.2,-.2,.9),Lf=(-.2,-.2,.9),wings=1 if g<62 else 0,lift=.2,face=fc),B[0]+44,B[2]-26,16) ; o=vamp(m,vh); 
    if g>=94: c0=V(vh['root'][0],0,vh['root'][2]); w0=c0+(V(vh['Rh'])-c0)*1.34; m.box(w0+V(2,3,5),rot(16,0,10*math.sin(g*1.1)),(9,11,1.4),.7,FOAM,'np','n',None,0)
    im=show(im,m,cam,LM(ground=0.,l=(.6,.7,.4),lw=5.2)); fx=Fx(); c=cam.pr(V(B[0]+6,84,B[2]+26))[0]; h9=cam.pr(V(B[0]+40,150,B[2]+10))[0]
    if 62<=g<76: r=random.Random(3); t=(g-62)/14.; [ (fx.poly(ellk(x,y,q+2.4,q+2.4,9),INK),fx.poly(ellk(x,y,q,q,9),'#dff4fa')) for i in range(30) for a,v in [(math.atan2(h9[1]-c[1],h9[0]-c[0])+r.uniform(-.4,.4),r.uniform(200,760))] for x,y,q in [(c[0]+math.cos(a)*v*t,c[1]+math.sin(a)*v*t+160*t*t,r.uniform(3,9)*(1-t*.6))]]
    if 62<=g<66: star(fx,c[0]+30,c[1]-30,170,seed=g//2,cols=(('#ffffff',1.),('#dff4fa',.6)))
    if 66<=g<96: r=random.Random(9); [ (fx.poly(ellk(h9[0]+r.uniform(-60,60),h9[1]+r.uniform(-70,50)+(g-66)*r.uniform(.4,1.6),5.4,7.4,9),INK),) for i in range(0)]; r=random.Random(9); [fx.poly(ellk(h9[0]+r.uniform(-54,54),h9[1]+r.uniform(-70,40)+(g-66)*r.uniform(.4,1.8),4.6,6.4,9),'#dff4fa') for i in range(11)]
    return grade(lay(im,fx),shake(f,62,11,10,1))

@shot7('c4',76)
def c4_7(f):
    """or be ashamed later"""
    g=two(f); cam=Cam((-20,130,-190),(0,122,-380),44,roll=0); im=MOONB(bgk('h4',gym,cam),.8); m=Mod(); pk=keys(g,[(0,0),(8,1.,'back'),(40,1.),(48,1.6,'io')]); z=-372+26*max(0,pk-1)/.6; gulp=E_('io',(g-20)/6.)*(1-E_('io',(g-26)/6.)); dt=g>=44
    garlicboy(tr(dict(root=(0,64+48-3*gulp,0),k=.98,Rh=(-26,112,34) if not dt else (-30,86,30),Lh=(26,112,34) if not dt else (30,86,30),Rk='claw' if not dt else 'fist',Lk='claw' if not dt else 'fist',Rp=(0,0,-1),Lp=(0,0,-1),Ra=(-12,57,0),La=(12,57,0),face=dict(open=1.,mouth='welle',brow=(1.4,.6),look=(-1.,.1)) if g<18 else dict(open=1.,wide=.6,mouth='voll' if g<28 else 'welle',brow=(1.6,1.2),look=(-1.,.1)) if g<36 else dict(open=.7,mouth='flat',brow=(.2,.2),look=(0,-1.)) if not dt else dict(open=.62,mouth='grit',brow=(-1.9,.5),look=(-.8,.1))),0,z,-8),m); im=show(im,m,cam,LM(ground=None,l=(-.2,.7,.6),lw=5.2)); fx=Fx()
    for s in(-1,1):                                          # the edges of the curtain he looks out of
        op_=60+70*pk; a=cam.pr(V(s*op_*.42,262,-352))[0]; b=cam.pr(V(s*(op_*.42+2),58,-352))[0]; w_=s*92
        for i in range(8): q=[(a[0]+i*w_,-20,1),(a[0]+(i+1)*w_+s,-20,1),(b[0]+(i+1)*w_+s+6*math.sin(g*.3+i),b[1],1),(b[0]+i*w_+6*math.sin(g*.3+i),b[1],1)]; fx.poly([p[:2] for p in q],('#5c2454','#4a1c48')[i%2]); fx.ink(np.array([q[0][:2],q[3][:2]]),4,INK)
    c=cam.pr(V(0,176,-372))[0]; stink(fx,c[0],c[1]-20,g,.9,3,150); y0=cam.pr(V(0,58,-350))[0][1]; fx.poly([(-10,y0),(W+10,y0),(W+10,H+10),(-10,H+10)],'#4a3448'); fx.ink(np.array([(-10,y0),(W+10,y0)]),6,INK); [fx.ink(np.array([(x,y0),(x+(x-W/2)*.3,H+10)]),2.4,'#2c1c34') for x in range(-200,W+300,190)]
    return grade(lay(im,fx),shake(f,44,4,5,1))
@shot7('d1',88)
def d1_7(f):
    """what is that"""
    g=two(f); cam=Cam((-250,120,110),(-400,120,-60),46,roll=1); im=MOONB(bgk('h5',gym,cam,1.2),.85); m=Mod(); B=V(-440,0,-46); R9=rot(56); m.box(B+V(0,30,0),R9,(60,3,13),1.4,WOOD,'be','s',None,0); nina7(m,place(dict(SIT7,che=(0,4,0),hea=(20,2,0),Rh=(-14,56,30),Lh=(16,56,30),Rk='relax',Lk='relax',face=dict(open=.6,mouth='welle',brow=(1.2,-.2),look=(.6,.2))),B[0]-10,B[2]+10,52)); tw=(g//3)%2 if 26<=g<50 else 0; trn=keys(g,[(52,0),(74,1.,'io')]) if g>=52 else 0; sn=6*abs(math.sin(g*.5)) if 26<=g<48 else 0
    vh=place(dict(root=(0,76,0),che=(0,24-22*E_('io',(g-24)/8.),0),hea=(74*trn,-6-sn+8*trn,0),Rh=(-40,100,24),Lh=(40,100,24),Rk='claw' if g<24 else 'relax',Lk='claw' if g<24 else 'relax',Rf=(.2,-.2,.9),Lf=(-.2,-.2,.9),wings=1 if g<24 else 0,lift=.2,face=dict(open=1.,mouth='schrei',brow=(-1.6,.8)) if g<22 else dict(open=.9,mouth='flat',brow=(.4+.5*tw,.8),look=(0,-.8)) if g<50 else dict(open=1.1,mouth='welle',brow=(1.4,1.2),look=(.8,0))),B[0]+58,B[2]-20,22); vamp(m,vh); im=show(im,m,cam,LM(ground=0.,l=(.6,.7,.4),lw=5.2)); fx=Fx(); k=E_('io',(g-8)/30.); h9=cam.pr(V(B[0]+58,176,B[2]+10))[0]; t=np.linspace(0,1,30); x1=W+80-(W+80-h9[0]-70)*k; q=np.stack([W+80+(x1-W-80)*t,H*.52+(h9[1]+10-H*.52)*t+np.sin(t*9-g*.35)*34*(1-t*.6)],1); fx.ink(q,np.interp(t,(0,.8,1),(40,20,3)),'#3c5a34',150); fx.ink(q,np.interp(t,(0,.8,1),(32,14,1)),'#a8d468',200)
    return grade(lay(im,fx))
@shot7('d2',76)
def d2_7(f):
    """no. NO"""
    g=two(f); cam=Cam((50,76,236),(-30,102,-60),52,roll=-4); im=MOONB(bgk('h6',gym,cam),.75); m=Mod(); scr=g>=18; pf=g>=58; tr_=math.sin(f*2.3)*3 if scr and not pf else 0; bk=keys(g,[(18,0),(24,-34,'snap'),(58,-60)]) if scr else 0
    if not pf: vh=place(dict(root=(0,76,0),che=(0,2 if not scr else -20,tr_),hea=(0,0 if not scr else -8,tr_*1.5),Rh=(-34,86,14) if not scr else (-30,116+tr_,28),Lh=(34,86,14) if not scr else (30,116-tr_,28),Rk='relax' if not scr else 'open',Lk='relax' if not scr else 'open',Rf=(.2,-.4,.8) if not scr else (0,1,0),Lf=(-.2,-.4,.8) if not scr else (0,1,0),Rp=(0,0,1),Lp=(0,0,1),face=dict(open=1.1,mouth='flat',brow=(1.,1.2)) if not scr else dict(open=1.4,pin=1,mouth='schrei',brow=(2.,2.))),-120+bk,-60,58); o=vamp(m,vh); c0=V(vh['root'][0],0,vh['root'][2]); hh=c0+(V(o['head'])-c0)*1.34
    if not pf and scr: [m.cone(hh+V(math.sin(a)*12,12,math.cos(a)*9-3),hh+V(math.sin(a)*22,40+6*math.cos(a*3),math.cos(a)*12-6),4.6,.4,VHAI,'spk%d'%i,'s',None,0) for i,a in enumerate(np.linspace(0,6.283,10)[:-1])]
    if pf: bat(m,(-180+(g-58)*3,150+(g-58)*4,-60),g*1.3,1.6,40)
    ys=64; gstand(m,86,20,-62,dict(open=.6,mouth='grit' if g<40 else 'grins',brow=(-1.8,.5)),Rh=(-10,36,38),Lh=(10,30,40),Rk='fist',Lk='fist',Rf=(.9,.1,.2),Lf=(-.9,.1,.2)); im=show(im,m,cam,LM(ground=0.,l=(.3,.75,.5))); fx=Fx(); c=cam.pr(V(86,126,20))[0]; stink(fx,c[0],c[1],g,1.3,6,210)
    if 58<=g<70: k=(g-58)/12.; q=cam.pr(V(-180,110,-60))[0]; steam(fx,[(q[0]+math.cos(a)*(60+190*k),q[1]+math.sin(a)*(70+120*k),(78-10*(i%3))*(1-k)) for i,a in enumerate(np.linspace(0,6.283,12)[:-1])],('#a898d0','#5c4c8c'))
    return grade(lay(im,fx),shake(f,18,10,10,1) if f<40 else shake(f,58,7,7,2))
BP=[(0,-160,150,-60),(12,-420,250,-150),(22,-250,310,-330),(34,60,300,-64),(44,160,130,40),(54,470,270,-120),(64,330,320,-320),(78,120,200,-120),(88,-60,310,-200),(104,-380,300,-370)]
def bpath(g): return V(*[keys(g,[(t,p[i],'io') for t,*p in BP]) for i in range(3)])
@shot7('d3',104)
def d3_7(f):
    """there is no way out"""
    g=f; cam=Cam((60*math.sin(f*.045-1.2),96,262),(50*math.sin(f*.045-1.2),150,-120),62,roll=4*math.sin(f*.06)); im=MOONB(gym(cam),.72); hitb=34; sw=0 if g<hitb else 40*math.exp(-(g-hitb)*.04)*math.sin((g-hitb)*.32); im=dots(im,cam,g*(1 if g<hitb else 5),'#d8e4ff',.45); m=Mod(); BL=BALL+V(sw,-(1-math.cos(sw*.02))*40,sw*.3); mball(m,BL,24,g*(1 if g<hitb else 5)); p=bpath(g); p2=bpath(g+1); yw=math.degrees(math.atan2(p2[0]-p[0],p2[2]-p[2])); dz=8*math.sin(g*2.) if hitb<=g<hitb+12 else 0; bat(m,p+V(dz,4*math.sin(g*1.1),0),g*1.4,1.75,yw*.6); wlk=runc(g*.8,14); X=-200+400*(.5-.5*math.cos(g*.045)); dirx=1 if math.sin(g*.045)>0 else -1; garlicboy(tr(dict(root=(0,66+4*abs(math.sin(g*.36)),0),R=(0,8,5*math.sin(g*.36)),Rh=(-46,60+16*math.sin(g*.36),16),Lh=(46,60-16*math.sin(g*.36),16),Rk='fist',Lk='fist',Ra=wlk['Ra'],La=wlk['La'],Rft=wlk['Rft'],Lft=wlk['Lft'],face=dict(open=.7,mouth='grit',brow=(-1.8,.6),look=(0,.8))),X,20,64*dirx),m); im=show(im,m,cam,LM(ground=0.,l=(.2,.8,.4))); fx=Fx()
    for i in range(16):
        u=g-i*2.
        if u<0: break
        x=-200+400*(.5-.5*math.cos(u*.045)); q=cam.pr(V(x,120+i*9,20-i*4))[0]; fx.blob(ell_(q[0]+14*math.sin(g*.2+i),q[1],54+i*7,26+i*3),'#a8d468',max(0,70-i*4))
    c=cam.pr(V(X,126,20))[0]; stink(fx,c[0],c[1],g,1.1,5,200)
    for t0 in(12,34,54,64):
        if t0<=g<t0+7: q=cam.pr(bpath(t0))[0]; star(fx,q[0],q[1],110*(1-(g-t0)/10.),seed=t0,cols=(('#ffffff',1.),('#ffe07a',.6)))
    [cv2.setRNGSeed(1)]; return grade(lay(im,fx),shake(f,34,8,8,1) if f<54 else shake(f,54,8,7,2) if f<64 else shake(f,64,8,7,3))
BATH=[(0,-46),(-14,-20),(-34,-44),(-70,-40),(-120,-66),(-108,-20),(-124,16),(-86,8),(-70,34),(-44,14),(-22,40),(0,62),(22,40),(44,14),(70,34),(86,8),(124,16),(108,-20),(120,-66),(70,-40),(34,-44),(14,-20)]
@shot7('d4',64)
def d4_7(f):
    """a hole of his own"""
    g=two(f); cam=Cam((-330,210,-120),(-400,276,-380),44,roll=2); im=MOONB(bgk('h7',gym,cam),.75); fx=Fx(); c=cam.pr(V(-452+107,292,-379))[0] if 0 else cam.pr(V(-388,300,-379))[0]; hit=16; k=1.3
    if g>=hit: P_=[(c[0]+x*1.5*k,c[1]+y*1.5*k) for x,y in BATH]; fx.poly([(c[0]+(x-c[0])*1.05,c[1]+(y-c[1])*1.06) for x,y in P_],INK); fx.poly(P_,'#9cb4ff'); fx.blob(ellk(c[0]+66,c[1]-14,34,34,16),'#fff6d4'); r=random.Random(3); [fx.ink(np.array([(c[0]+math.cos(a)*170,c[1]+math.sin(a)*86),(c[0]+math.cos(a+.1)*r.uniform(230,330),c[1]+math.sin(a+.1)*r.uniform(120,190))]),np.array([5,.6]),INK) for a in np.linspace(.2,6.1,9)]
    im=lay(im,fx); m=Mod(); fx=Fx()
    if g<hit: t=g/float(hit); p=V(-300,170,-60)*(1-t)+V(-388,300,-372)*t; bat(m,p,g*1.5,2.4-.9*t,190); im=show(im,m,cam,LM(ground=None))
    elif g<56: t=(g-hit)/40.; s_=46*(1-t)+8; x,y=c[0]+40*t+30*math.sin(g*.4),c[1]-70*t; fl=math.sin(g*1.4)*s_*.5; M_=Fx(); M_.poly([(x-s_*1.6,y-fl),(x-s_*.4,y-s_*.2),(x,y+s_*.3),(x+s_*.4,y-s_*.2),(x+s_*1.6,y-fl),(x+s_*.7,y+s_*.25),(x,y+s_*.6),(x-s_*.7,y+s_*.25)],'#0e0a24'); im=lay(im,M_)
    if hit<=g<hit+26:
        r=random.Random(5); t=(g-hit)/24.
        for i in range(34): a=r.uniform(0,6.28); v=r.uniform(120,620); x,y=c[0]+math.cos(a)*v*t,c[1]+math.sin(a)*v*t+700*t*t; s_=r.uniform(8,24); b_=t*8+i; pts=[(x+math.cos(b_+q)*s_*w,y+math.sin(b_+q)*s_*w) for q,w in((0,1),(2.2,.5),(4.1,.9))]; fx.poly([(px+(px-x)*.25,py+(py-y)*.25) for px,py in pts],INK); fx.poly(pts,'#bfe0f4')
    return grade(lay(im,fx),shake(f,hit,14,10,1))
@shot7('e1',150)
def e1_7(f):
    """please don't come closer"""
    g=two(f); cam=Cam((0,84,200),(0,84,-40),46,roll=0); im=club(MOONB(bgk('i1',gym,Cam((0,84,250),(0,100,-120),50),1.2),.5*(1-E_('io',(g-100)/30.))),cam,g,.3+.5*E_('io',(g-100)/30.),.12); m=Mod(); back=[24,44,64]; nx=keys(g,[(0,-190),(20,-96,'lin'),(34,-96),(40,-70,'io'),(54,-70),(60,-44,'io'),(78,-44),(84,-30,'io')]); gx=keys(g,[(0,20),(22,20),(28,44,'snap'),(42,44),(47,66,'snap'),(62,66),(66,72,'snap'),(150,72)]); mv=g<20 or 34<=g<40 or 54<=g<60 or 78<=g<84; no=22<=g<96; sh_=8*math.sin(g*1.2) if 28<=g<70 else 0; s=sneeze(g,100); rel=g>=118
    nf=dict(open=.8,mouth='smirk',brow=(.4,.8),look=(.6,0)) if g<84 else dict(open=.4,mouth='o',mw=1.6,mh=1.6,brow=(1.6,1.4)) if g<99 else dict(eyes='zu',mouth='schrei') if g<108 else dict(open=.7,mouth='smirk',brow=(1.,.6),look=(.6,0)); pt=E_('io',(g-112)/6.)*(1-E_('io',(g-126)/6.)); of=E_('io',(g-134)/6.)
    q=dict(walk(g*1.3,24) if mv else dict(root=(0,73,0)),tin=0); q.update(che=(0,-12*max(0,s)+22*max(0,-s),0),hea=(-14,-22*max(0,s)+14*max(0,-s),0),Rh=(-24,72,12),Lh=tuple(V(24,72,12)*(1-pt-of)+V(4,97,27)*pt+V(30,88,40)*of),Lf=(-.4,.6,.4) if pt>.3 else (0,.1,1),Rk='relax',Lk='relax' if of<.4 else 'open',Lp=(0,1,0),lag=(0,4*s,-6*s) if abs(s)>.2 else (0,0,0),face=nf); nina7(m,place(q,nx,-10,66))
    gstand(m,gx,-14,-62 if g>=18 else -30,dict(open=1.,mouth='flat',brow=(1.,.8),look=(-.8,.1)) if g<22 else dict(open=1.,mouth='welle',brow=(1.6,.6),schweiss=1,look=(-.6,.1)) if g<78 else dict(eyes='zu',mouth='welle') if g<106 else dict(open=1.,wide=.6,mouth='o',brow=(1.2,1.2),look=(-.6,.1)) if g<126 else dict(eyes='froh',mouth='grins',rot=1),R=(sh_*1.4,-4 if no else 0,0),Rh=(-34+sh_,70,34) if no else tuple(V(-50,52,16)*(1-of)+V(-42,66,38)*of),Lh=(34+sh_,70,34) if no else (50,52,16),Rk='open',Lk='open',Rf=(0,1,.2) if no else None,Lf=(0,1,.2) if no else None,Rp=(0,0,1) if no else (0,0,-1),Lp=(0,0,1) if no else (0,0,-1)); im=show(im,m,cam,L9(ground=0.,lw=5.) if g>=100 else LM(ground=0.,l=(.1,.7,.6),lw=5.)); fx=Fx(); c=cam.pr(V(gx,128,-14))[0]; stink(fx,c[0],c[1]-10,g,.9,4,170)
    if 100<=g<114: c=cam.pr(V(nx+20,98,10))[0]; spray(fx,c[0],c[1],1,(g-100)/14.,18,3,.6)
    if 100<=g<104: c=cam.pr(V(nx+20,98,10))[0]; star(fx,c[0]+30,c[1],120,seed=g//2,cols=(('#ffffff',1.),('#dff4fa',.6)))
    return grade(lay(im,fx),shake(f,100,7,8,1))
def duet(g,i): return moves(i,g)
@shot7('e2',120)
def e2_7(f):
    """may I"""
    g=two(f); an=.35*math.sin(f*.026); cam=Cam((300*math.sin(an),66+20*E_('io',f/120.),300*math.cos(an)),(0,104,-20),46,roll=2*math.sin(f*.05)); im=club(gym(cam),cam,g+60,1.,.24,.02); m=Mod(); mball(m,BALL,24,g); dancers(m,30,[1]*6,[(-190,60,20,0,'k'),(-160,-110,6,1,'k'),(150,-120,-8,2,'k'),(200,50,-20,3,'k'),(-54,-230,0,4,'k'),(90,-240,-4,5,'b')]); st=(0,2,3)[min(2,g//40)]; p=moves(st,g); nina7(m,place(dict(p,face=dict(eyes='froh',mouth='grins')),-46,0,18)); b=g/12.*math.pi; s=math.sin(b); hh=26*abs(math.sin(b*.5)) if st==3 else 0
    garlicboy(tr(dict(root=(5*s if st!=3 else 0,64+hh+3*abs(s),0),R=(0,0,(8*s if st==0 else -12*s) if st!=3 else 0),Rh=(-50,96+26*max(0,s)+hh,12) if st==0 else (-36+10*s,76,34) if st==2 else (-50,124+hh,6),Lh=(50,96+26*max(0,-s)+hh,12) if st==0 else (36+10*s,76,34) if st==2 else (50,124+hh,6),Rk='fist' if st!=3 else 'open',Lk='fist' if st!=3 else 'open',Ra=(-12,9+hh,0),La=(12,9+hh,0),face=dict(eyes='froh',mouth='grins',rot=1) if g%80<56 else dict(open=1.,mouth='schrei',brow=(.6,1.))),46,0,-18),m); im=show(im,m,cam,L9(ground=0.)); fx=Fx(); r=random.Random(5)
    for i in range(16): x=(r.uniform(0,W)+g*r.uniform(-2,2))%W; y=(r.uniform(0,H)-g*r.uniform(1,4))%H; k=.5+.5*math.sin(g*.2+i); fx.poly(ellk(x,y,5*k+1,5*k+1,7),'#fff4d0',170)
    return grade(lay(im,fx))
@shot7('e3',104)
def e3_7(f):
    """with a peg on it"""
    g=two(f); 
    if f<64: cam=Cam((0,84+16*E_('io',f/64.),300),(0,104,-90),52,roll=0); im=club(gym(cam),cam,g+180,1.,.22,.02); m=Mod(); mball(m,BALL,24,g); dancers(m,g,None,HALL[:5]+[(80,-190,-4,5,'b')],1); nina7(m,place(dict(moves(3,g),face=dict(eyes='froh',mouth='grins')),-50,60,14)); b=g/12.*math.pi; h=26*abs(math.sin(b*.5)); garlicboy(tr(dict(root=(0,64+h,0),Rh=(-50,124+h,6),Lh=(50,124+h,6),Ra=(-12,9+h,0),La=(12,9+h,0),face=dict(open=1.,mouth='schrei',brow=(.6,1.))),46,60,-14),m); desk(m,-210,-250,g,yaw=20); o=boy(place(dict(moves(2,g),Rh=(-26,100,30),Lh=(26,100,30),tin=0,face=dict(eyes='froh')),-216,-290,20),m,'m',MAN)[1]; peg(m,o,1.,None,'pgm'); im=show(im,m,cam,L9(ground=0.)); return grade(im)
    k=g-64; cam=Cam((-330,210,-120),(-400,276,-380),40,roll=2); im=club(bgk('h7b',gym,cam),cam,g,.6); fx=Fx(); c=cam.pr(V(-388,300,-379))[0]; q=1.95; P_=[(c[0]+x*q*1.1,c[1]+y*q*1.1) for x,y in BATH]; fx.poly([(c[0]+(x-c[0])*1.05,c[1]+(y-c[1])*1.06) for x,y in P_],INK); fx.poly(P_,'#7c94ec'); im=lay(im,fx); im0=im; m=Mod(); b=k/12.*math.pi; up_=keys(k,[(0,-70),(8,0,'back')]); vp_=dict(root=(0,76+up_,0),che=(0,0,7*math.sin(b)),hea=(12*math.sin(b),4+7*abs(math.sin(b)),-10*math.sin(b)),Rh=(-30,70+up_,10),Lh=(30,70+up_,10),Rk='relax',Lk='relax',face=dict(eyes='froh',mouth='smirk',peg=1)); i0=m.snap(); vamp(m,vp_,k=1.25); turn9(m,i0,rot(14),(0,0,0)); shift(m,i0,V(-392,304-122*1.25,-430)); im2=show(im,m,cam,LM(ground=None,lw=5.)); M_=np.zeros((H,W),np.uint8); cv2.fillPoly(M_,[np.round(np.array(P_)*16).astype(np.int32)],255,cv2.LINE_AA,4); M_=M_[...,None]/255.; im=(im0*(1-M_)+im2*M_).astype(np.uint8); fx=Fx(); fx.ink(np.array(P_+[P_[0]]),7,INK); return grade(lay(im,fx))
@shot7('e4',136)
def e4_7(f):
    """she can breathe again"""
    g=two(f); cam=Cam((0,92,150),(0,92,-20),44,roll=0); im=club(bgk('i4',gym,Cam((0,92,220),(0,112,-120),50),1.6),cam,g+60,.8); m=Mod(); stop=g>=34; b=g/12.*math.pi; s=math.sin(b) if not stop else 0; sn=max(0,math.sin((g-40)*.55)) if 40<=g<58 else 0; nz_=1 if g<62 else 0; tn=keys(g,[(66,0),(84,1.,'io')]) if g>=66 else 0; gr=g>=92; fall=keys(g,[(108,0),(118,1.,'in')]) if g>=108 else 0; i0=m.snap()
    nf=dict(eyes='froh',mouth='grins') if not stop else dict(open=.9,mouth='flat',brow=(.6,.8),look=(0,.6)) if g<62 else dict(eyes='froh',mouth='smirk') if g<68 else dict(open=.9,mouth='flat',brow=(.8,.8),look=(.8,0)) if g<86 else dict(open=1.,wide=1.2,pin=1,mouth='flat' if g<92 else 'voll',brow=(1.8,1.8),look=(.6,0)); nf['nase']=nz_
    nina7(m,place(dict(root=(4*s,73-3*abs(s),0),che=(8*s,0,5*s),hea=(-8*s+44*tn,-4-8*sn,0),Rh=(-24+6*s,96,26) if not stop else (-24,72,14),Lh=(24+6*s,96,26) if not stop else (24,72,14),Rk='fist' if not stop else 'relax',Lk='fist' if not stop else 'relax',face=nf),-42,-10,14)); (recolor(m,i0,SICK) if gr else None); (turn9(m,i0,rot(0,0,74*fall),(-42,0,-10)) if fall>0 else None)
    gf=dict(eyes='froh',mouth='grins',rot=1) if g<70 else dict(open=.9,mouth='grins',brow=(.6,.8),look=(-.8,.1)) if g<92 else dict(open=1.,mouth='grins',brow=(1.6,.4),look=(-.8,.1),schweiss=1) if g<116 else dict(open=1.,mouth='grins',brow=(1.6,.4),look=(0,0),schweiss=1); garlicboy(tr(dict(root=(4*s,64+3*abs(s),0),R=(keys(g,[(66,0),(80,-24,'io'),(116,-24),(124,6,'io')]) if g>=66 else 0,0,-7*s),Rh=(-46+8*s,72,26) if not stop else (-48,50,18),Lh=(46+8*s,72,26) if not stop else (48,50,18),Rk='fist' if not stop else 'open',Lk='fist' if not stop else 'open',face=gf),46,-14,-10),m); im=show(im,m,cam,L9(ground=0.,lw=5.2)); fx=Fx(); c=cam.pr(V(46,130,-14))[0]; stink(fx,c[0],c[1],g,.9,4,190)
    if sn>.3: q=cam.pr(V(-36,98,14))[0]; [fx.ink(np.array([(q[0]+70+i*22,q[1]+26+i*10),(q[0]+30+i*8,q[1]+6)]),4,'#d8f0a8',220) for i in range(3)]
    fin=grade(lay(im,fx),shake(f,119,9,8,1))
    if f>=126: fin=(fin*max(0,1-(f-125)/7.)).astype(np.uint8)
    return fin
ORDER7='a1 a2 a3 a4 a5 b1 b2 b3 b4 c1 c2 c3 c4 d1 d2 d3 d4 e1 e2 e3 e4'.split()

if __name__=='__main__':
    t=0
    for n in ORDER7: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
