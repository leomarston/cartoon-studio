"""Leftovers"""
from ep3 import *
from cast3 import *
import t4
DUSK.update(tint(PAL)); KP.update(tint(PAL,(1.04,.96,.86),(.92,.74,.86)))
E2={}
def shot2(name,n):
    def d(fn): E2[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
RIM=((-.2,.45,-.85),.62,'#ffa86a',.8); LK=lambda **k:look(**{**dict(g0=7,lw=4.6,rim=RIM),**k})
def show(im,m,cam,lk): return comp(im,m,cam,lk)[0]
# ---------------------------------------------------------------- what is left
def pile(m,o,k=1.,f=0,tag='pi'):
    o=V(o); [m.chain([o+V(math.cos(t+j)*(7.5-j*.7),2+j*1.35+.6*math.sin(t*3+j),math.sin(t+j)*(6-j*.6))*k for t in np.linspace(0,5.6,12)],[1.35*k]*12,NOOD,tag,j,None,0) for j in range(6)]; [m.ell(o+V(x,9+z*.1,z)*k,np.eye(3),(3.4*k,3.2*k,3.4*k),MEAT,tag,('b',i),None,0) for i,(x,z) in enumerate(((-3,1),(3.4,-2),(1,4)))]
def claw_s(m,o,F,k=.42,tag='cs'): lob=m.snap(); lobster_arm(m,V(o)-F[:,1]*12-V(0,2,0),V(o),F,.5,tag,k)
def tin2(m,o,R,lid,k=1.): lunchtin(m,o,R,lid,(0,0,0,0),k); 
@shot2('l1',84)
def l1(f):
    """everything from yesterday"""
    g=two(f); cam=tincam(); im=kitchen(cam); m=Mod(); counter(m,34,0,150,86); O=V(0,86.5,40); g_=m.grp(); lunchtin(m,O,np.eye(3),112,(0,0,0,0)); m.P=[p for p in m.P if p.part not in(m.names.get(('tin','d1')),m.names.get(('tin','d2')))]
    seq=(('p',2,12,18,V(-9,92,41)),('c',24,34,40,V(6,95,40)),('j',48,58,64,V(10,91.5,45)),('s',70,76,79,V(-3,102,42)))
    for it,a,b_,c_,o0 in seq:
        if g<a: continue
        p=khand(g,a,b_,c_,o0+V(0,6 if it!='s' else 2,0),(34,30,46)) if g<c_ else o0; sq=1.+(.22*math.sin((g-c_)*1.3)*max(0,1-(g-c_)/14.) if g>=c_ and it=='j' else 0)
        if it=='p': pile(m,p,1.05)
        if it=='c': claw_s(m,p,rot(0,-70,20)@rot(0,0,-28),.40)
        if it=='j': jelly(m,p,sq,(math.sin(g*1.1)*3*max(0,1-(g-c_)/16.),0) if g>=c_ else (0,0),'jl',k=.36)
        if it=='s': m.cone(p,p+V(2,5,0),.6,.5,PARS,'sp',0,None,0); [m.ell(p+V(2+math.cos(q)*2.4,6+math.sin(q)*2,1),np.eye(3),(2.4,2.0,2.0),PARS,'sp',i,None,0) for i,q in enumerate((0,1.6,3.1))]
        if g<c_+8: tp=khand(g,a,b_,c_,o0+V(0,6 if it!='s' else 2,0),(34,30,46)); ghand(m,tp+dict(p=V(1,11,2),c=V(2,4,2),j=V(1,17,1),s=V(3,8,1))[it],'pinch')
    return grade(show(im,m,cam,klook((-.5,.8,.35),lw=5.2)),shake(f,18,3,4,1) if f<22 else shake(f,40,3,4,2) if f<44 else shake(f,64,3,4,3),vig=.24)
@shot2('l2',66)
def l2(f):
    """it will close"""
    g=two(f); cam=Cam((26,132,270),(12,124,10),41,roll=-1.5); im=kitchen(cam); m=Mod(); counter(m,34,0,150,86); J=keys(g,[(0,0),(4,-4,'io'),(10,26,'out'),(16,-6,'in'),(20,3,'out'),(24,-4,'io'),(31,25,'out'),(38,-9,'in'),(42,0,'out'),(66,0)]); lid=keys(g,[(0,26),(14,26),(16,9,'snap'),(22,20,'out'),(36,20),(38,0,'snap'),(66,0)]); bul=1.; lunchtin(m,(-20,86.5,34),rot(0),lid,(0,0,0,0),1.35)
    if g<38: jelly(m,(-6,96,36),.7+.1*math.sin(g*.8),(math.sin(g*.5)*3,0),'jl',k=.42); pile(m,(-28,94,40),1.1)
    else: m.chain([V(-40,98,50),V(-45,95,56),V(-46,90,58),V(-44+math.sin(g*.5),86,58)],[1.7]*4,NOOD,'no1',0,None,0)
    y=116+J if g<16 or 24<=g<38 else 110+J; p=GR(root=(0,y+18,0),che=(4,6-J*.3,0),hea=(4,10,0),Rh=(-24,y+22+max(0,J)*.6,10),Lh=(24,y+22+max(0,J)*.6,10),Rf=(-.8,.3,.4),Lf=(.8,.3,.4),Rk='open',Lk='open',face=dict(smile=.4 if g<40 else 1.2,lens=1)); gran({**p,'root':(-20,y+27,16),'Rh':(-46,y+26+max(0,J)*.5,24),'Lh':(6,y+26+max(0,J)*.5,24)},m)
    boy(place(dict(root=(0,66,0),che=(0,10,0),hea=(-20,-6 if J>5 else 4,6),Rh=(-24,86,20),Lh=(24,86,20),tin=0,face=dict(open=.9 if J>5 else .7,mouth='flat',brow=(.6,.8),look=(-.8,.5 if J>5 else 0))),74,-6,-16),m); s=shake(f,16,6,6,1) if f<24 else shake(f,38,10,8,2); fx=Fx(); 
    for b_,n_,v_ in((16,7,70),(38,14,120)):                  # what doesn't fit comes out at the sides
        r=random.Random(b_); t=(g-b_)/24.
        if 0<=t<.75:
            for i in range(n_): sx=(-1,1)[i%2]; vx=sx*r.uniform(.4,1.)*v_; vy=r.uniform(.5,1.3)*v_; q=cam.pr(V(-20+sx*26+vx*t,98+vy*t-330*t*t,46+r.uniform(-6,10)))[0]; s_=r.uniform(6,13); a=math.atan2(-(vy-660*t),vx); [fx.blob([(q[0]+math.cos(k*1.05)*(s_+o_)*1.5*math.cos(a)-math.sin(k*1.05)*(s_+o_)*math.sin(a),q[1]+math.cos(k*1.05)*(s_+o_)*1.5*math.sin(a)+math.sin(k*1.05)*(s_+o_)*math.cos(a)) for k in range(6)],c_) for o_,c_ in((3,INK),(0,('#a3d94c','#a3d94c','#f0cf72')[i%3]))]
    return grade(lay(show(im,m,cam,klook(g0=6)),fx),s,vig=.24)
def pl3(f): return dict(root=(0,72,0),pel=(4,0,0),che=(6,keys(f,[(0,8),(12,16,'io'),(18,-14,'snap'),(60,-10)]),0),hea=keys(f,[(0,(-4,20,0)),(10,(-4,30,0),'io'),(16,(-4,32,0)),(19,(14,-18,10),'snap'),(34,(14,-16,10)),(40,(-10,-4,4),'io'),(60,(-10,-2,4))]),tin=0,Rh=keys(f,[(0,(-14,96,30)),(16,(-14,100,28),'io'),(20,(-18,88,48),'snap'),(60,(-18,90,46))]),Lh=keys(f,[(0,(14,96,30)),(16,(14,100,28),'io'),(20,(14,88,48),'snap'),(60,(14,90,46))]),Rf=(.5,.2,.8),Lf=(-.5,.2,.8),Rp=(.8,.1,-.5),Lp=(-.8,.1,-.5),Rk='open',Lk='open',face=keys(f,[(0,dict(open=.7,mouth='flat',brow=(.2,.4),look=(0,-1.))),(14,dict(open=.3,mouth='flat',brow=(.4,.2),look=(0,-1.))),(19,dict(open=1.,wide=.6,mouth='grit',brow=(1.4,1.),look=(0,-.8)),'snap'),(36,dict(open=.9,mouth='grit',brow=(1.4,.2),look=(-1.2,0)),'io'),(60,dict(open=.6,mouth='flat',mw=.7,brow=(1.2,-.4),look=(-1.2,0)),'io')]))
@shot2('l3',60)
def l3(f):
    """it breathes"""
    g=two(f); cam=Cam((-34,122,150),(2,112,8),36,roll=2); im=cv2.GaussianBlur(kitchen(Cam((-20,140,240),(40,150,-60),46,roll=2)),(0,0),4.5); m=Mod(); p=pl3(g); boy(p,m); o=(V(p['Rh'])+V(p['Lh']))/2+V(0,2,6); br=1+.05*math.sin(g*.5); lunchtin(m,o-V(0,8,0),rot(-6,10,0),6+5*max(0,math.sin(g*.5)),(0,0,0,0),.92*br); im=show(im,m,cam,klook(lw=5.4,ground=None)); fx=Fx(); q,_,_=cam.pr(o+V(0,8,8))
    for i in range(3): t=np.linspace(0,1,18); x=q[0]-70+i*66+np.sin(t*8-g*.5+i)*16*t; y=q[1]-10-t*(190+30*i); fx.ink(np.stack([x,y],1),np.sin(t*math.pi)*5+.2,'#b9d25a',200)
    return grade(lay(im,fx),vig=.26)
# ---------------------------------------------------------------- market day
def crowd(m,g,run=0,eaten=0,who='wog',look_=None):
    stall(m,(-262,0,-170),22,('or','ap','le'),(AWN1,AWN2),'s1',eaten); stall(m,(252,0,-200),-20,('to','au','ap'),(COATB,AWN2),'s2',eaten); b=math.sin(g*.2)
    H=lambda y,p=0:(y,p-(14 if look_ else 0),0)
    if not run:
        if 'w' in who: folk(m,WOMAN,place(dict(hea=H(12*b),Rh=(-26,92,26),Rf=(.2,.4,1),Rk='open',che=(4*b,2,0)),-170,-96,24),'wo',1.12)
        if 'o' in who: folk(m,OLDM,place(dict(hea=H(-16),Rh=(-14,98,28),Rf=(.4,.8,.2),face=dict(open=1.,brow=(.6,.8)) if look_ else dict(open=.8)),168,-104,-40),'ol',1.05)
        if 'g' in who: folk(m,GIRL,place(dict(hea=H(6*b),face=dict(mouth='smirk') if not look_ else dict(mouth='bite',mw=.7,open=1.,wide=.6,brow=(1.,1.4))),70,-210,-14),'gi',.8)
    else:
        for sp,tg,k,x0,z0,dx,yw in((WOMAN,'wo',1.12,-150,-40,-9,-64),(OLDM,'ol',1.05,150,-70,9,70),(GIRL,'gi',.8,40,-140,7,50)): r=place(dict(runc(g+k*7,12),face=dict(mouth='yell',open=1.,wide=.8,brow=(1.6,1.4))),x0+dx*run,z0+run*3.4,yw); r['Rh']=tuple(V(r['root'])+rot(yw)@V(-20,60,14)); r['Lh']=tuple(V(r['root'])+rot(yw)@V(20,60,14)); r['Rf']=r['Lf']=(0,1,.1); r['Rk']=r['Lk']='open'; folk(m,sp,r,tg,k)
def pm1(f): return place(dict(walk(f,24),tin=0,Rh=(-10,98,44),Lh=(10,98,44),Rf=(.4,.1,.9),Lf=(-.4,.1,.9),Rp=(.9,0,-.4),Lp=(-.9,0,-.4),Rk='open',Lk='open',hea=(-34,-8,8),face=dict(open=.35,mouth='grit',mw=.6,brow=(1.2,-.4))),-330+f*6.4,40,88)
@shot2('m1',96)
def m1(f):
    g=two(f); cam=Cam((6,104,470),(0,92,-60),44,roll=0); im=bgof('m1',cam); m=Mod(); crowd(m,g,who='og'); hotcart(m,(-20,0,-330),-6,'cart'); boy(place(mpose(g),70,-370,-6),m,'m',MAN)
    x=-330+f*6.4; off=max(0,1-abs(x+170)/70.); folk(m,WOMAN,place(dict(hea=(12-50*(x>-190),-4,8*off),Rh=(-26,92,26) if x<-230 else (-6,124,20),Rf=(.2,.4,1) if x<-230 else (.7,.6,-.1),Rk='open' if x<-230 else 'pinch',che=(0,2-14*off,0),face=dict(open=.9) if x<-230 else dict(open=.2,mouth='flat',brow=(1.2,-.4))),-170,-96,24),'wo',1.12)
    p=loose('m1',pm1,98,wind=(-60,10,20),d=(-1,-.3,0))(pm1(g),g); _,o=boy(p,m); tc=(V(p['Rh'])+V(p['Lh']))/2; lunchtin(m,tc+V(4,-6,0),rot(88),5+5*max(0,math.sin(g*.7)),(0,0,0,0),.8); im=show(im,m,cam,LK(lw=4.0)); fx=Fx(); q,_,_=cam.pr(tc+V(0,14,0))
    for i in range(2): t=np.linspace(0,1,16); fx.ink(np.stack([q[0]-14+i*26-t*60+np.sin(t*8-g*.6+i)*9*t,q[1]-t*90],1),np.sin(t*math.pi)*3.4+.2,'#b9d25a',200)
    if g>64: SW.draw(im,np.array([[q[0]-40-10*i,q[1]-50+14*math.sin(g*.5+i*2)] for i in range(3)]*400)[:3],g,4.) if 0 else None
    return grade(lay(im,fx))
SW=Swarm(1000)
def spts(f,K,n=None):
    """K: [(frame, mask, ease)] -> where every fly is"""
    if f<=K[0][0]: return SW.pts(K[0][1])
    for a,b in zip(K[:-1],K[1:]):
        if f<b[0]:
            if a[1] is b[1]: return SW.pts(a[1])
            P0,P1=SW.pts(a[1]),SW.pts(b[1]); t=(f-a[0])/(b[0]-a[0]); d=(SW.u*.35)[:,None]; tt=np.clip((t-d)/.65,0,1); tt=1-(1-tt)**2.6 if b[2]=='out' else tt*tt*(3-2*tt); mid=np.sin(tt*math.pi)*np.stack([np.sin(SW.ph*2),np.cos(SW.ph*3)],1)*90; return P0+(P1-P0)*tt+mid
    return SW.pts(K[-1][1])
def cloud(x,y,w,h): r=random.Random(5); return shape(*[[(x+math.cos(q)*w*r.uniform(.5,1)*.7+dx*w,y+math.sin(q)*h*r.uniform(.6,1)*.8+dy*h) for q in np.linspace(0,6,12)] for dx,dy in((-.45,.1),(0,-.15),(.45,.12))])
def fillat(f,K):
    """how solid the shape is: they agree towards the end of a move, and stop agreeing at the start of the next"""
    if f<=K[0][0]: return K[0][1],.8
    for a,b in zip(K[:-1],K[1:]):
        if f<b[0]:
            t=(f-a[0])/(b[0]-a[0])
            if a[1] is b[1]: return b[1],.8
            return (a[1],.8*max(0,1-t*4)) if t<.25 else (b[1],.8*max(0,(t-.55)/.45))
    return K[-1][1],.8
def sdraw(im,f,K,size=7.,spread=7.,add=None):
    P_=spts(f,K); m_,a=fillat(f,K); SW.draw(im,P_ if add is None else P_+add,f,size,spread,fill=m_,fa=a); return P_
OFFR=lambda:cloud(2300,60,200,140)
@shot2('m2',76)
def m2(f):
    """one. two. all"""
    g=two(f); cam=Cam((-262+22,86,-70),(-262,50,-168),36,roll=-4); im=cv2.GaussianBlur(bgof('m2',cam),(0,0),3); m=Mod(); R=rot(22); c0=V(-262,0,-170); e=g>=58; m.box(c0+R@V(0,44,0),R,(66,3,26),1.5,WOOD,'t','t',None,0)
    for i,kk in enumerate(('or','ap','le')):
        o=c0+R@V(-42+i*42,50,2)
        if not e: fruit(m,o,R@rot(0,14,0),kk,0,'f%d'%i)
        else:
            m.box(o,R@rot(0,14,0),(17,6,12),1.2,WOOD,'f%d'%i,'c',(g_:=m.grp()),0); m.box(o+R@V(0,3,0),R@rot(0,14,0),(15.4,6,10.4),.8,WOODD,'f%d'%i,'c',g_,0,op=1)
            for j in range(5): q=o+R@V(-9+j*4.6,5.5,(-1)**j*3); m.cone(q-V(1,3,0),q+V(1,3.4,0),1.7,1.7,BREAD,'co',(i,j),None,0); m.cone(q+V(1,3.4,0),q+V(1.6,6,0),.5,.4,WOODD,'co',(i,j,1),None,0); [m.cone(q+V(s*.9,s*3,0),q+V(s*1.1,s*3.9,0),2.7,3.0,(ORAN,APP,LEM)[i],'co',(i,j,s),None,0,cap=.5) for s in(-1,1)]
    top=c0+R@V(0,65,2)
    def one(t0,tgt,tg,frm):
        if g>=t0 and g<50: p=keys(g,[(t0,tgt+V(*frm)),(t0+8,tgt,'out')]); rub=math.sin(g*1.6)*.12 if g>t0+10 else 0; fly(m,p+V(0,3.6,0),rot(20+(g//10%2)*24,10+rub*60,0),.42,wing=(g%4/4. if g<t0+8 else 0),tag=tg)
    one(4,top,'a',(60,50,60)); one(22,top+R@V(-40,0,0),'b',(-70,60,40)); one(27,top+R@V(41,0,2),'c',(80,50,30)); im=show(im,m,cam,LK(lw=5.0,ground=None)); 
    if g>=36: 
        full=shape([(-100,-60),(W+100,-60),(W+100,H+60),(-100,H+60)]); P_=spts(g,[(36,cloud(W/2,-420,700,300),''),(48,full,'out'),(58,full,''),(70,cloud(W+700,200,300,300),'io')]); big=np.concatenate([P_,P_+[37,51],P_-[43,29]]) if 44<=g<64 else P_; S2=Swarm(len(big),4); S2.draw(im,big,g,15. if 44<=g<64 else 11.,14.)
    return grade(im,((g//2%2*2-1)*4,(g//4%2*2-1)*4) if 44<=f<60 else (0,0))
def grin(x,y,k,op=1.):
    a=np.linspace(0,2*math.pi,40); head=[(x+math.cos(t)*330*k,y+math.sin(t)*250*k) for t in a]; ey=lambda s:[(x+s*130*k+math.cos(t)*62*k,y-70*k+math.sin(t)*70*k*op) for t in a]; mo=[(x-210*k,y+40*k),(x-100*k,y+96*k),(x+100*k,y+96*k),(x+210*k,y+40*k),(x+130*k,y+178*k),(x-130*k,y+178*k)]; return shape(head,*[],holes=(ey(-1),ey(1),mo))
def pup(im,x,y,k,f,dx=0,dy=0):
    fx=Fx(); [fx.blob([(x+s*130*k+dx*k+math.cos(t)*20*k,y-70*k+dy*k+math.sin(t)*24*k) for t in np.linspace(0,6,9)],'#ff5a3a') for s in(-1,1)]; return lay(im,fx)
@shot2('m3',84)
def m3(f):
    """it has a face"""
    g=two(f); cam=Cam((0,46,470),(0,150,-60),50,roll=-3); im=bgof('m3',cam); m=Mod(); crowd(m,g,max(0,g-52),1 if 0 else 0,look_=1 if g>14 else None); im=show(im,m,cam,LK(lw=4.2)); A_=cloud(300,-300,300,160); B_=cloud(W/2,300,440,170); C_=grin(W/2,330,1.05); sdraw(im,g,[(0,A_,''),(16,B_,'out'),(22,B_,''),(32,C_,'io'),(84,C_,'')]); 
    if g>=32: im=pup(im,W/2,330,1.05,g,keys(g,[(32,0),(40,-24,'snap'),(46,-24),(49,24,'snap'),(56,0,'io')]),20)
    return grade(im,shake(f,48,8,12,3))
@shot2('m4',72)
def m4(f):
    """a moustache is also food"""
    g=two(f); cam=Cam((-10,104,250),(0,106,-60),40,roll=1); im=bgof('m4',cam); m=Mod(); after=g>=34
    if not after: hotcart(m,(-66,0,-60),10,'cart',2*math.sin(g*2.) if g>16 else 0)
    else:
        o=V(-66,0,-60); [tyre(m,o+V(x,22,32),(0,0,1),22,6,'cw',x,CHROME) for x in(-36,36)]; t=o+V(-30,94,-8); m.cone(t-V(0,60,0),t+V(0,92,0),1.7,1.7,CHROME,'cp','p',None,0); q=t+V(0,100,0); [m.cone(q,q+V(math.sin(a)*60,-26,math.cos(a)*60),1.2,1.0,CHROME,'cp',i,None,0) for i,a in enumerate(np.linspace(0,6.283,9)[:-1])]; m.box(o+V(0,40,0),np.eye(3),(60,2,24),1,CHROME,'cp','ax',None,0)
    def nibbled(K,f_): mface(K,f_); (K.fill([(-.4,-7.4,1),(-10.4,-6.8,1),(-10.4,-13.2,1),(-.4,-13.0,1)],'#e2b08e') if after else None)
    sp=dict(MAN,facefn=nibbled); 
    if after: sp['hair']=lambda m_,h,Rh,lag,ob:(m_.ell(h(0,1.0,-2.0),Rh,(12.1,11.6,12.4),MOUS,ob('hair'),'cap',(g_:=m_.grp()),0),m_.box(h(0,-9.4,8.6),Rh,(13,12.6,12.5),5,-1,ob('hair'),'cap',g_,2,op=1),[m_.cone(h(x,11,0),h(x*1.4,20,2),1.2,.4,MOUS,ob('hair'),x,None,0) for x in(-4,0,5)])
    boy(place(mpose(g,face=keys(g,[(0,dict(open=1.,brow=(.6,.8),look=(-1.,.6))),(34,dict(open=.1,brow=(1.,.2))),(44,dict(open=1.,brow=(1.2,1.4),look=(0,0)),'snap'),(56,dict(open=1.,brow=(1.2,1.4),look=(-.4,-1.6)),'io')])),30,-40,0),m,'m',sp); im=show(im,m,cam,LK()); n0=cloud(W+500,-100,200,160); r=random.Random(3); a_=shape(*[[(cx+math.cos(q)*rr*r.uniform(.9,1.08),cy+math.sin(q)*rr*r.uniform(.86,1.05)) for q in np.linspace(0,6,14)] for cx,cy,rr in ((620,380,280),(900,330,280),(1180,430,250),(560,700,280),(860,720,320),(1200,740,270))]); P_=spts(g,[(2,n0,''),(14,a_,'out'),(32,a_,''),(42,cloud(-600,100,200,150),'io')]); d=np.concatenate([P_,P_+[23,31],P_-[29,17]]) if 12<=g<36 else P_; Swarm(len(d),6).draw(im,d,g,9.,16.,fill=a_ if 12<=g<36 else None,fa=.8*min(1,max(0,(g-8)/6.))*min(1,max(0,(36-g)/4.))); fx=Fx()
    if 14<=g<34: [fx.poly([(x,y),(x+r_,y-6),(x+r_*.4,y+r_*.6)],c_) for x,y,r_,c_ in [(random.Random(g*9+i).uniform(430,1320),random.Random(g*7+i).uniform(140,960),random.Random(i).uniform(14,30),('#cf4238','#efe6d8','#c1503a')[i%3]) for i in range(9)]]
    return grade(lay(im,fx),((g//2%2*2-1)*4,(g//4%2*2-1)*4) if 14<=f<34 else (0,0))
def pm5(f): return dict(root=(0,72,0),pel=(4,0,0),che=(0,2,0),hea=keys(f,[(0,(0,-6,0)),(8,(-46,-2,0),'snap'),(18,(-46,-2,0)),(22,(44,-2,0),'snap'),(32,(44,-2,0)),(38,(0,-4,0),'io'),(48,(0,-4,0)),(54,(0,6,0),'io'),(62,(0,6,0)),(66,(0,-12,8),'snap'),(90,(0,-10,8))]),tin=0,Rh=(-13,86,30),Lh=(13,86,30),Rf=(.5,.2,.8),Lf=(-.5,.2,.8),Rp=(.8,.1,-.5),Lp=(-.8,.1,-.5),Rk='open',Lk='open',face=keys(f,[(0,dict(open=.8,mouth='flat',brow=(.4,.6))),(8,dict(open=1.,mouth='flat',brow=(.8,1.2)),'snap'),(38,dict(open=1.,mouth='flat',mw=.6,brow=(1.2,1.),look=(0,.4)),'io'),(54,dict(open=.6,mouth='flat',mw=.7,brow=(1.2,-.2),look=(0,-1.)),'io'),(66,dict(open=.2,mouth='grit',mw=1.,brow=(1.6,-.4)),'snap')]))
@shot2('m5',84)
def m5(f):
    """everybody is going the other way"""
    g=two(f); cam=Cam((-16,78,250),(0,88,0),40,roll=2); im=bgof('m5',cam); m=Mod()
    for sp,tg,k,x0,t0 in((WOMAN,'wo',1.12,-78,0),(OLDM,'ol',1.05,80,12),(GIRL,'gi',.8,-50,20),(MAN,'mn',1.05,66,26)):
        z=-150+(g-t0)*15.
        if g<t0 or z>205: continue
        r=dict(runc(g+t0,12),face=dict(mouth='yell',open=1.,wide=.8,brow=(1.6,1.4))); r=place(r,x0,z,4); r['Rh']=tuple(V(r['root'])+V(-22,58,14)); r['Lh']=tuple(V(r['root'])+V(22,58,14)); r['Rf']=r['Lf']=(0,1,.1); r['Rk']=r['Lk']='open'; folk(m,sp,r,tg,k)
    p=pm5(g); boy(loose('m5',pm5,86,wind=(keys(1,[(0,0)])*0+30,10,60),d=(.5,-.3,.6))(p,g),m); lunchtin(m,(0,80,34),rot(0,0,0),keys(g,[(0,6),(48,6),(56,98,'out'),(90,98)]),(0,0,0,0),.8); im=show(im,m,cam,LK(lw=4.8)); fx=Fx(); q=cam.pr(V(0,92,34))[0]
    if g>=52:
        for i in range(5): t=np.linspace(0,1,18); n=min(1,(g-52)/10.); x=q[0]-80+i*40+np.sin(t*7-g*.5+i)*20*t; y=q[1]-6-t*(200+40*(i%2))*n; fx.ink(np.stack([x,y],1),np.sin(t*math.pi)*6*n+.2,'#b9d25a',210)
    return grade(lay(im,fx),shake(f,66,3,4,2))
# ---------------------------------------------------------------- lunch
@shot2('b1',56)
def b1(f):
    """nobody else is going to"""
    g=two(f); cam=Cam((-60,114,120),(-6,116,8),36,roll=4); im=cv2.GaussianBlur(bgof('s4',Cam((-60,120,300),(60,190,-300),46,roll=5)),(0,0),5.5); 
    p=dict(B4,tin=0,Rk='pinch',Lk='pinch',hea=keys(g,[(0,(4,10,4)),(10,(4,10,4)),(22,(4,-6,8),'io'),(30,(2,8,2),'in'),(34,(4,2,0),'out'),(44,(4,2,0)),(48,(2,-8,0),'snap')]),face=keys(g,[(0,dict(open=.7,mouth='flat',brow=(1.,.2),look=(0,-1.))),(18,dict(open=.12,mouth='grit',brow=(1.2,-.6))),(26,dict(open=0.,mouth='bite',mh=1.3,brow=(1.2,-.6))),(31,dict(open=0.,mouth='flat',mw=.8,brow=(1.2,-.4)),'snap'),(46,dict(open=1.,wide=1.,pin=1,mouth='flat',mw=.5,brow=(1.,1.6)),'snap')])); _,o=boy(dict(p,Rh=(-20,90,30),Lh=(20,90,30))); mo=o['head']+o['Rh']@V(0,-11.5,13.5); ns=o['head']+o['Rh']@V(-1.5,-6.6,15)
    fk=keys(g,[(0,mo+V(16,-34,20)),(12,mo+V(16,-30,20)),(24,mo+V(5,-2,12),'io'),(30,mo+V(0,0,-1),'in'),(33,mo+V(0,0,-1)),(40,mo+V(9,-38,12),'out'),(60,mo+V(9,-40,12))]); d=nz(V(-.5,.35,-.8)); st=fk-d*15; Fd=nz(V(-.95,.16,-.28)); Pn=nz(V(-.20,-.12,-1)); w=wrist_for(st,Fd,Pn,-1); nk=keys(g,[(6,ns+V(-20,-40,14)),(16,ns,'io'),(40,ns),(48,ns+V(-24,-44,10),'io')]); Fr=nz(V(.95,.26,-.28)); Pr=nz(V(.2,-.12,-1)); wr=wrist_for(nk,Fr,Pr,1); m,_=boy(dict(p,Lh=tuple(w),Lf=tuple(Fd),Lp=tuple(Pn),Lel=(.9,-.9,.1),Rh=tuple(wr),Rf=tuple(Fr),Rp=tuple(Pr),Rel=(-1,-.7,.2))); m.cone(st-d*4,st+d*11,.8,.7,CHROME,'fk','s',None,0); [m.cone(st+d*10+V(s,0,0)*1.4,fk+V(s,0,0)*1.6,.5,.4,CHROME,'fk',s,None,0) for s in(-1,0,1)]
    if g<32: i0=m.snap(); pile(m,fk-V(0,3,0),.62); m.ell(fk+V(2,3.4,1),np.eye(3),(3.4,3.2,3.4),JEL,'jb',0,None,0); [m.chain([fk+V(s*3,-1,1),fk+V(s*3.6,-6,1.4),fk+V(s*3+math.sin(g*.6+s),-11,1)],[.8,.8,.7],NOOD,'dr',s,None,0) for s in(-1,0,1)]
    return grade(show(im,m,cam,look((-.55,.68,.5),lw=5.4,rim=((.8,.3,-.45),.66,'#ffa86a',.8),ground=None)),shake(f,31,6,5,2))
def hot3(f):
    """three dinners, one background"""
    a=hot(f,('#ffd9a0','#ef6a3a','#8c2338'),spin=2.); b=hot(f+40,('#f4ffc8','#a3d94c','#3f7a42'),spin=-2.); c=hot(f+80,('#fff6cc','#f0cf72','#a0713a'),spin=2.4); yy,xx=HOT['yy'],HOT['xx']; an=np.degrees(np.arctan2(yy-H*.55,xx-W/2))+f*4+8*np.sin(np.hypot(xx-W/2,yy-H/2)*.012-f*.5); k=((an+360)%360)//120; o=np.where((k==0)[...,None],a,np.where((k==1)[...,None],b,c)); return o.astype(np.uint8)
def pch(k):
    h=lambda y,p,r=0:(y,p,r); wb=math.sin(k*.9)*max(0,1-k/26.); return P(LFD,jsq=1+.22*wb,jl=(5*math.sin(k*.7)*max(.25,1-k/30.),0),hea=keys(k,[(0,h(0,-20)),(8,h(0,4),'io'),(14,h(0,2)),(20,h(-44,10,6),'snap'),(34,h(-44,12,6)),(39,h(44,12,-6),'snap'),(52,h(44,14,-6)),(57,h(0,34),'snap'),(70,h(0,34)),(74,h(0,-4),'snap'),(90,h(0,-4))]),claw=keys(k,[(0,(-50,100,10)),(8,(-46,66,24),'io'),(18,(-46,66,24)),(22,(-52,84,30),'io'),(90,(-50,80,30))]),clop=.5 if not 22<=k<34 else (.15 if (k//3)%2 else .8),noo=keys(k,[(0,(52,100,10)),(8,(48,50,24),'io'),(36,(48,50,24)),(42,(54,72,28),'io'),(48,(52,38,26),'in'),(90,(52,40,26))]),nf=k,face=keys(k,[(0,dict(mouth='yell',open=1.,brow=(1.,1.))),(10,dict(mouth='smirk',open=.8,brow=(-1.2,.8)),'io'),(18,dict(mouth='smirk',open=.8,brow=(-1.2,.8))),(21,dict(mouth='flat',open=1.,brow=(.8,1.2),look=(-1.,0)),'snap'),(38,dict(mouth='flat',open=1.,brow=(.8,1.2),look=(1.,0)),'snap'),(50,dict(mouth='flat',open=.5,brow=(1.2,.2),look=(1.,-.6)),'io'),(58,dict(mouth='flat',open=1.,wide=.6,brow=(1.2,1.6),look=(0,-1.2)),'snap'),(74,dict(mouth='grit',open=.8,mw=1.2,brow=(1.6,.2),look=(0,0)),'snap')]))
@shot2('b2',104)
def b2(f):
    g=two(f); cam=Cam((-30,52,240),(0,62,0),44,roll=-5) if f<14 else Cam((-22,60,196),(2,64,0),44,roll=-4)
    if g<14:
        im=hot3(g); fx=Fx(); c0=cam.pr(V(0,50,0))[0]; mm=boy(dict(CROUCH,tin=0))[0] if g<4 else leftover(P(LFD,jsq=1.5 if g<7 else .6 if g<10 else 1.3,claw=(-50,120,10) if g<9 else (-60,40,10),noo=(60,30,10) if g<9 else (40,130,10)))[0]; cel,T,O=draw(mm,cam,look(ground=None),lines=False); rays(fx,c0[0],c0[1],g,34,360,1700,'#fffbe0',(4,18),a=190); im=lay(im,fx); return grade(over(im,sil(cel,'#fffdf0',('#ef8a3a',5))),((g//2%2*2-1)*7,(g//4%2*2-1)*5))
    k=g-14; im=bgof('b2',cam); m,_=leftover(loose('b2',pch,92,wind=(60,20,-40),d=(.6,.2,-.4))(pch(k),k)); im=show(im,m,cam,LK(lw=4.8)); fx=Fx(); c0=cam.pr(V(0,60,0))[0]
    if k<4: star(fx,c0[0],c0[1],(720,560)[k//2],seed=k,n=15,cols=(('#a3d94c',1.),('#f0cf72',.74),('#fffdf0',.44)))
    if k<12: rays(fx,c0[0],c0[1],g,26,420,1700,'#fffbe0',(3,12),a=170)
    fin=lay(im,fx,.12)
    if k==0: w=np.full_like(fin,255); fin=cv2.addWeighted(fin,.35,w,.65,0)
    return grade(fin,shake(f,14,16,12,4))
def pb3(k): wb=math.sin(k*.8); return P(LFD,jsq=1+.10*wb,jl=(6*math.sin(k*.35)+keys(k,[(40,0),(52,-34,'io'),(70,-46)]),0),root=(keys(k,[(40,0),(56,40,'io'),(70,46)])*0,42,0),hea=keys(k,[(0,(0,0,0)),(8,(-14,-6,0),'snap'),(24,(-10,-4,6)),(30,(20,4,-8),'snap'),(70,(0,10,-10))]),claw=keys(k,[(0,(-50,80,30)),(7,(-10,97,34),'in'),(24,(-9,96,34)),(30,(-46,92,34),'snap'),(40,(-30,70,40),'io'),(44,(20,66,44),'in'),(56,(24,64,44)),(70,(24,64,44))]),clawf=(.75,.5,-.2) if 4<k<28 else (.8,-.1,.5) if k>40 else (-.2,.9,.4),clop=.12 if 7<=k<28 or 44<=k else .7,noo=keys(k,[(0,(52,40,26)),(12,(52,44,26)),(17,(60,110,20),'io'),(22,(-14,104,36),'in'),(27,(30,70,34),'out'),(44,(34,64,44),'io'),(70,(36,60,44))]),nf=k*1.4,face=keys(k,[(0,dict(open=.8,mouth='smirk',brow=(-1.2,.8))),(8,dict(open=1.,wide=.8,mouth='grit',brow=(1.6,1.)),'snap'),(24,dict(open=0.,mouth='grit',brow=(1.6,-.4)),'snap'),(34,dict(open=.8,mouth='grit',brow=(-1.6,.8),look=(-.8,-.6)),'io'),(48,dict(open=1.,mouth='yell',mw=.9,brow=(1.6,1.),look=(0,-1.)),'snap')]))
@shot2('b3',70)
def b3(f):
    """nobody here is listening to anybody"""
    g=two(f); cam=Cam((14,64,186),(6,64,0),44,roll=3); im=bgof('b3',cam); m,_=leftover(loose('b3',pb3,72,wind=(20,10,-20),d=(.4,-.2,-.4))(pb3(g),g)); im=show(im,m,cam,LK(lw=4.8)); fx=Fx(); q=lambda *v:cam.pr(V(*v))[0]
    for t0,v in((7,(-6,99,30)),(22,(-20,104,36)),(44,(28,66,46))):
        if t0<=g<t0+4: star(fx,*q(*v),(80,54)[(g-t0)//2],seed=t0,cols=(('#ffd9a0',1.),('#fff6de',.6)))
    return grade(lay(im,fx),shake(f,22,5,5,1) if f<30 else shake(f,44,5,5,2))
# ---------------------------------------------------------------- they notice
def nose(x,y,k,fl=0.): a=np.linspace(0,1,20); L_=[(x-60*k,y-330*k),(x+50*k,y-330*k),(x+120*k,y-60*k),(x+230*k+fl*30*k,y+60*k),(x+210*k+fl*30*k,y+170*k),(x+70*k,y+200*k),(x-120*k,y+200*k),(x-250*k-fl*30*k,y+170*k),(x-260*k-fl*30*k,y+60*k),(x-120*k,y-60*k)]; h=lambda s:[(x+s*120*k+math.cos(t)*(64+fl*20)*k,y+122*k+math.sin(t)*(38+fl*16)*k) for t in np.linspace(0,6.28,20)]; return shape(L_,holes=(h(-1),h(1)))
def hand_pt(x,y,k):
    f=lambda x0,x1,y0,h,n=10:[(x+x0*k,y+(y0-h)*k),(x+x1*k,y+(y0-h)*k)]+[(x+(x1+h*math.cos(t))*k,y+(y0+h*math.sin(t))*k) for t in np.linspace(-1.4,1.4,n)]+[(x+x1*k,y+(y0+h)*k),(x+x0*k,y+(y0+h)*k)]
    return shape([(x-420*k,y-70*k),(x-190*k,y-80*k),(x-190*k,y+90*k),(x-420*k,y+90*k)],f(-190,40,-10,150),f(0,360,-86,40),f(-120,30,-170,36),holes=[[(x+20*k,y+(d-8)*k),(x+200*k,y+(d-8)*k),(x+200*k,y+(d+8)*k),(x+20*k,y+(d+8)*k)] for d in(-34,30,92)])
def pf1(f): return place(P(LFD,jsq=1+.06*math.sin(f*.5),hea=keys(f,[(0,(20,-8,0)),(40,(20,-12,0)),(74,(6,-6,0))]),claw=(-46,78,26),noo=(48,54,22),nf=f,face=dict(open=1.,mouth='flat',brow=(.8,1.))),40,170,168,base=LFD)
def lplace(p,x,z,yaw):
    q=dict(p); R=rot(yaw); T=V(x,0,z)
    for k in('root','claw','noo'): q[k]=tuple(R@V(q[k])+T)
    q['clawf']=tuple(R@V(q['clawf'])); l=R@V(q['jl'][0],0,q['jl'][1]); q['jl']=(l[0],l[2])
    for k in('pel','che','hea'): a=q[k]; q[k]=(a[0]+yaw,a[1],a[2])
    return q
@shot2('f1',88)
def f1(f):
    """what is that lovely smell"""
    g=two(f); cam=Cam((-60,60,400),(10,120,-60),48,roll=2); im=bgof('f1',cam); m=Mod(); stall(m,(-262,0,-170),22,eaten=1,obj='s1'); stall(m,(252,0,-200),-20,c=(COATB,AWN2),obj='s2',eaten=1); leftover(lplace(P(LFD,jsq=1+.06*math.sin(g*.5),hea=(0,-12,0),claw=(-46,keys(g,[(60,78),(68,62,'io')]),26),noo=(48,54,22),nf=g),96,150,196),m); im=show(im,m,cam,LK(lw=4.4)); x,y=760,330; N0=nose(x,y,.95); N1=nose(x+20,y-14,1.0,1.); sn=(g//5%2) if 26<=g<56 else 0; A_=cloud(x,y-20,460,190); HP=hand_pt(x+10,y+20,1.15); K_=[(0,A_,''),(8,A_,''),(20,N0,'io'),(26,N0,''),(56,N0,''),(66,HP,'out'),(90,HP,'')]; sdraw(im,g,K_) if not sn else SW.draw(im,SW.pts(N1),g,7.,7.,fill=N1,fa=.8); fx=Fx()
    if sn: [fx.ink(np.stack([x+s*120+np.linspace(0,1,16)*(120+40*i)*(1 if s>0 else -1)*.2+np.sin(np.linspace(0,6,16)+g)*8,y+210+np.linspace(0,1,16)*(150)],1),np.sin(np.linspace(0,math.pi,16))*4+.2,'#fff0dc',190) for s in(-1,1) for i in(0,1)]
    return grade(lay(im,fx),shake(f,64,7,7,2))
@shot2('f2',30)
def f2(f):
    g=two(f); cam=Cam((-10,78,96),(0,84,0),34,roll=-2+f*.05); im=cv2.GaussianBlur(bgof('f2',Cam((-20,100,330),(40,180,-300),46,roll=-2)),(0,0),4.5); m,_=leftover(P(LFD,hea=(-4,-4,0),claw=(-36,70,30),noo=(40,60,20),nf=g,face=keys(g,[(0,dict(open=1.,mouth='flat',mw=.6,brow=(.8,1.),look=(-.4,.4))),(10,dict(open=1.,wide=1.1,pin=1,mouth='flat',mw=.4,brow=(1.6,1.7),look=(-.4,.4)),'snap'),(20,dict(open=1.,wide=1.1,pin=1,mouth='grit',mw=1.1,brow=(1.8,1.5),look=(0,0)),'snap')]))); return grade(show(im,m,cam,LK(lw=5.4,ground=None)))
def maw(x,y,k,op=1.):
    up_=[(x-420*k,y-60*k),(x-380*k,y-250*k),(x-200*k,y-360*k),(x+60*k,y-370*k),(x+290*k,y-280*k),(x+430*k,y-60*k)]; T_=[]; n=8
    for i in range(n): a=x+430*k-(i)*850*k/n; T_+= [(a,y-60*k),(a-53*k,y+70*k)]
    T_.append((x-420*k,y-60*k)); lo=[(x-400*k,y+(60+190*op)*k)]
    for i in range(n): a=x-400*k+i*800*k/n; lo+=[(a+50*k,y+(-60+190*op)*k),(a+100*k,y+(60+190*op)*k)]
    lo+=[(x+330*k,y+(210+190*op)*k),(x,y+(290+190*op)*k),(x-330*k,y+(210+190*op)*k)]; e=lambda s:[(x+s*170*k+math.cos(t)*62*k,y-210*k+math.sin(t)*34*k+s*math.cos(t)*18*k) for t in np.linspace(0,6.28,18)]; return shape(up_+T_,lo,holes=(e(-1),e(1)))
def hop(f,per=12): u=(f%per)/per; y=max(0,math.sin(u*math.pi*1.25))*34 if u<.8 else 0; sq=1.28 if .1<u<.6 else .62 if u>=.8 or u<.05 else 1.; return y,sq
@shot2('f3',72)
def f3(f):
    """run, whoever is in charge of running"""
    zc=60+16*f; g=two(f); z=60+16*g; cam=Cam((-20,50,zc+250),(0,112,zc),52,roll=-4+2*math.sin(f*.5)); im=street(cam); m=Mod(); y,sq=hop(g); s=math.sin(g*.52); p=P(LFD,jy=y,jsq=sq,jl=(8*s,4),pel=(0,8,0),che=(10*s,16,0),hea=(0 if g<30 or g>=44 else 150,-4,0) if 0 else (keys(g,[(0,0),(28,0),(32,64,'snap'),(42,64),(46,0,'snap')]),-4,0),claw=(-50+10*s,78+20*s+y*.7,20),clop=.3+.4*(g//4%2),noo=(56+12*s,76-26*s+y,-10),nf=g*2,face=dict(open=1.,wide=.6,mouth='yell',mw=1.1,mh=1.2,brow=(1.6,1.2),look=(0,0))); q=lplace(p,0,z,0); leftover(loose('f3',lambda f_:lplace(p,0,60+16*f_,0),74,wind=(0,30,-300),d=(0,.1,-1))(q,g),m)
    im=np.asarray(im); k=.75+.0030*f; ch=(math.cos(g*.55)+1)/2; mk=maw(W/2+50*math.sin(g*.2),300,k*1.10,ch); im=im.copy(); P_=SW.pts(mk) if g>8 else spts(g,[(0,cloud(W/2,-300,500,200),''),(9,mk,'out')]); P2=np.concatenate([P_,P_+[17,21]]); Swarm(len(P2),8).draw(im,P2,g,7.5,8.,fill=mk,fa=.86*min(1,max(0,(g-4)/5.))); im=pup(im,W/2+50*math.sin(g*.2),300-140*k,k*1.3,g,0,0) if g>8 else im; im=show(im,m,cam,LK(lw=5.0)); fx=Fx(); rays(fx,W/2,H*.40,f,24,700,1700,'#ffe9cf',(2,9),a=130)
    [Puff(sx*20,3,60+16*(b_),3,9,60,.25,8,seed=250+b_+sx,born=b_).draw(fx,cam,g) for b_ in range(10,72,12) for sx in(-1,1) if b_<=g<b_+8 and 0]
    return grade(lay(im,fx),((f%4-1.5)*2,0))
def fist(x,y,k):
    kn=[[(x+(170+90*math.cos(t))*k,y+(dy+58*math.sin(t))*k) for t in np.linspace(0,6,14)] for dy in(-165,-55,55,165)]; th=[(x+(-60+150*math.cos(t))*k,y+(120+62*math.sin(t))*k) for t in np.linspace(0,6,16)]
    return shape([(x-560*k,y-115*k),(x-190*k,y-125*k),(x-190*k,y+125*k),(x-560*k,y+115*k)],[(x-200*k,y-190*k),(x+170*k,y-220*k),(x+190*k,y+215*k),(x-200*k,y+190*k)],*kn,holes=[[(x+20*k,y+(dy-9)*k),(x+280*k,y+(dy-13)*k),(x+280*k,y+(dy+13)*k),(x+20*k,y+(dy+9)*k)] for dy in(-110,0,110)]+[[(x+20*k,y-224*k),(x+44*k,y-224*k),(x+44*k,y+70*k),(x+20*k,y+70*k)]])
@shot2('f4',62)
def f4(f):
    """jelly gives it back"""
    g=two(f); cam=Cam((-20,74,310),(-20,80,0),44,roll=-2); im=bgof('f4',cam); m=Mod(); hit_=g>=18; ln=keys(g,[(0,0),(18,0),(22,34,'out'),(30,40),(34,-34,'in'),(40,20,'out'),(46,-10,'io'),(52,0,'io')]); p=P(LFD,jl=(ln,0),jsq=keys(g,[(0,1.),(18,1.),(22,.7,'out'),(30,.66),(34,1.3,'in'),(42,.9,'io'),(50,1.,'io')]),hea=(keys(g,[(0,-50),(16,-50),(20,-20,'snap'),(36,-40,'io')]),0,ln*.3),che=(-20,0,-ln*.3),claw=(-44+ln,64 if g<8 else 84,26),noo=(48+ln*1.2,56,20),nf=g,face=keys(g,[(0,dict(open=1.,mouth='grit',brow=(1.4,1.),look=(-1.,0))),(18,dict(open=0.,mouth='grit',mw=1.2,brow=(1.6,-.6)),'snap'),(34,dict(open=1.,mouth='bite',mw=1.,brow=(-.6,1.),look=(-1.,0)),'snap'),(48,dict(open=.7,mouth='smirk',brow=(-1.2,.9),look=(-1.,0)),'io')])); leftover(P(p,root=(30+ln,42,0),claw=tuple(V(p['claw'])+V(30,0,0)),noo=tuple(V(p['noo'])+V(30,0,0))),m); im=show(im,m,cam,LK(lw=4.8)); q=cam.pr(V(30+ln,86,0))[0]; X=keys(g,[(0,-500),(8,300,'out'),(13,120,'io'),(18,q[0]-480,'in'),(22,q[0]-440),(30,q[0]-430),(34,q[0]-500)]); 
    if g<34: fs=fist(X,q[1]+10,1.0); SW.draw(im,SW.pts(fs),g,7.,fill=fs,fa=.8)
    else: r=random.Random(3); P0=SW.pts(fist(q[0]-500,q[1],1.)); t=(g-34)/24.; v=np.stack([-900-900*SW.u,-1100*(SW.v-.35)],1); SW.draw(im,P0+v*(1-np.exp(-2.6*t))*1.0+np.array([0,500*t*t]),g,7.,8+t*40)
    fx=Fx(); 
    if 18<=g<22 or 34<=g<38: star(fx,q[0]-120,q[1],(240,150)[(g-(18 if g<30 else 34))//2],seed=g//8,cols=(('#a3d94c',1.),('#fffdf0',.6)))
    return grade(lay(im,fx),shake(f,18,12,8,1) if f<28 else shake(f,34,14,9,2))
@shot2('f5',72)
def f5(f):
    """round and round"""
    g=two(f); cam=Cam((-215,96,215),(-318,178,-150),48,roll=-3); im=bgof('f5',cam); m=Mod(); L0=V(-345,0,-150); hk=V(-345,330,-150); a=keys(g,[(0,-1.2),(14,-1.2),(60,-1.2+6.283*2.6,'lin'),(72,-1.2+6.283*2.75,'out')]); r=keys(g,[(0,96),(14,96),(20,108,'io'),(60,84)]); y=keys(g,[(0,20),(8,20),(14,90,'out'),(20,150,'io'),(72,130)]); c=L0+V(math.sin(a)*r,y,math.cos(a)*r); yw=math.degrees(a)+90; R=rot(yw); p=P(LFD,jsq=1.2,jl=(0,-20),claw=(-54,60,30),noo=(0,0,0),nf=g*1.5,hea=(0,-6,10),face=dict(open=1.,mouth='bite' if g>16 else 'grit',mw=1.1,brow=(-.6 if g>16 else 1.2,1.),look=(0,0))); q=lplace(p,c[0],c[2],yw); q['jy']=c[1]; q['claw']=tuple(V(q['claw'])+V(0,c[1],0)); q['noo']=tuple(hk if g>=10 else mix(c+V(20,60,0),hk,E_('out',(g-4)/6.))); front=math.cos(a)>-.2; leftover(q,m); im0=im
    ang=np.linspace(0,1,1)
    ta=a-.62-SW.u*2.9*min(1,max(.12,(g-12)/22.)); th_=1-.75*SW.u; rr=r*(1+.5*(SW.v-.5)*th_); W3=L0+np.stack([np.sin(ta)*rr,y+38+np.sin(SW.ph)*26*th_,np.cos(ta)*rr],1); s,_,z=cam.pr(W3); bk=np.cos(ta)<0
    if g>=10: im=im.copy(); S_=Swarm(int(bk.sum()),9); S_.draw(im,s[bk],g,6.,9.)
    im=show(im,m,cam,LK(lw=4.6)); 
    if g>=10: S_=Swarm(int((~bk).sum()),10); S_.draw(im,s[~bk],g,7.5,9.)
    fx=Fx(); 
    if g>=22: t=np.linspace(0,1,26); aa=a-.4-t*1.8; w3=L0+np.stack([np.sin(aa)*r,np.full(26,y+30),np.cos(aa)*r],1); s2,_,_=cam.pr(w3); fx.ink(s2,(1-t)*9+.3,'#fff0dc',170)
    return grade(lay(im,fx),shake(f,10,5,5,1))
def ball_(j): r=random.Random(j); return shape(*[[(960+math.cos(b)*rr+math.cos(a)*250,600+math.sin(b)*rr*.9+math.sin(a)*170) for b in np.linspace(0,6,14)] for a,rr in [(k/8*6.283,r.uniform(150,215)) for k in range(8)]+[(0,260)]])
@shot2('f6',60)
def f6(f):
    """dinner is served"""
    g=two(f); cam=Cam((-40,64,300),(0,92,0),48,roll=4); im=bgof('f6',cam); m=Mod(); y=keys(g,[(0,220),(8,0,'in')]); sq=keys(g,[(0,1.3),(8,.45,'in'),(13,1.25,'out'),(18,.85,'io'),(24,1.,'io')]); leftover(P(LFD,jy=y,jsq=sq,hea=(0,-14 if g>14 else 0,0),claw=(-46,66+y*.7,26),noo=(48,50+y*.7,22),nf=g,face=keys(g,[(0,dict(open=1.,mouth='yell',brow=(1.6,1.2))),(8,dict(open=0.,mouth='grit',brow=(1.6,-.4)),'snap'),(18,dict(open=1.,mouth='flat',brow=(1.2,1.4),look=(0,1.)),'io'),(34,dict(open=1.,wide=1.,pin=1,mouth='grit',mw=1.1,brow=(1.8,1.6),look=(0,.8)),'snap')])),m)
    F1=shape([(350,30),(396,30),(396,250),(446,250),(446,30),(492,30),(492,250),(542,250),(542,30),(588,30),(588,270),(560,330),(498,360),(498,720),(440,720),(440,360),(378,330),(350,270)]); F2=shape([(1360,40),(1410,60),(1450,130),(1470,240),(1470,400),(1360,400)],[(1364,426),(1424,426),(1424,720),(1364,720)]); both=np.maximum(F1,F2); dv=ball_(0); c1_=cloud(W/2,170,600,140); K_=[(0,cloud(W/2,-300,600,200),''),(12,c1_,'out'),(18,c1_,''),(30,both,'io'),(50,both,''),(58,dv,'io')]; P_=spts(g,K_); ck=(18 if g//4%2 else 0) if 36<=g<48 else 0; P_=P_+np.where((SW.pts(both)[:,0]<W/2)[:,None],[ck,0],[-ck,0]) if 30<=g<50 else P_
    im=show(im,m,cam,LK(lw=4.8)); fm,fa_=fillat(g,K_); fm=np.roll(fm,ck//4,1)*(np.arange(fm.shape[1])<SPAD+W//8)+np.roll(fm,-ck//4,1)*(np.arange(fm.shape[1])>=SPAD+W//8) if ck else fm; SW.draw(im,P_,g,7.,fill=fm.astype(np.uint8),fa=fa_); fx=Fx(); Puff(0,3,0,9,24,190,.3,13,seed=260,born=8).draw(fx,cam,g); 
    if 36<=g<48 and g//4%2: star(fx,W/2,110,60,seed=2,cols=(('#fff6de',1.),))
    return grade(lay(im,fx),shake(f,8,12,9,1))
@shot2('f7',54)
def f7(f):
    """manners"""
    g=two(f); cam=Cam((-40,64,300),(0,80,0),48,roll=-3); im=bgof('f7',cam); r=random.Random(g//4); j=(g//2%2*2-1); m=Mod(); q_=r.random; who=g//6%4
    leftover(P(LFD,jy=26+20*q_(),jsq=.8+.6*q_(),jl=(60*(q_()-.5),0),claw=((-104,70+70*q_(),20) if who in(0,2) else (-40,150,10)),clawf=(-1,.3,.2) if who in(0,2) else (-.2,1,.1),clop=.2+.7*(g//2%2),noo=((108,60+80*q_(),20) if who in(1,2) else (50,166,10)),nf=g*3,hea=(60*(q_()-.5),0,50*(q_()-.5)),face=dict(open=1.,mouth='yell',mw=1.2,brow=(1.6,1.4))),m); im=show(im,m,cam,LK(lw=5.)); fx=Fx(); b_=ball_(g//4); c=(W/2,600); P_=SW.pts(b_); d=np.concatenate([P_,P_+[23,31]]); Swarm(len(d),6).draw(im,d,g,8.,16.,fill=b_,fa=.93)
    for i in range(6):                                       # white swipes inside
        a=r.uniform(0,6.283); x,y=c[0]+math.cos(a)*r.uniform(60,230),c[1]+math.sin(a)*r.uniform(40,160); t=np.linspace(-1,1,12); b=r.uniform(0,3.14); L=r.uniform(50,110); fx.ink(np.stack([x+math.cos(b)*t*L-math.sin(b)*(1-t*t)*26,y+math.sin(b)*t*L+math.cos(b)*(1-t*t)*26],1),(1-t*t)*9+.3,'#fff0dc',230)
    for i in range(9):                                       # what comes flying out
        q=random.Random(i*5+(g+i*3)//14*31); t=((g+i*3)%14)/14.; a=q.uniform(-2.9,-.2); x=c[0]+math.cos(a)*(200+t*760); y=c[1]-40+math.sin(a)*(140+t*560)+460*t*t; c_=('#e2532f','#f0cf72','#a3d94c','#8f5238','#4f9a3c')[i%5]; s_=q.uniform(24,44)
        if i%5==1: tt=np.linspace(0,1,14); fx.ink(np.stack([x+tt*120-60,y+np.sin(tt*7+g*.8)*20],1),np.full(14,9.),INK); fx.ink(np.stack([x+tt*120-60,y+np.sin(tt*7+g*.8)*20],1),np.full(14,5.),c_); continue
        P0=[(x+math.cos(k*1.05+t*8)*s_*q.uniform(.7,1.1),y+math.sin(k*1.05+t*8)*s_*.8) for k in range(6)]; fx.blob([(u+(u-x)*.16,v+(v-y)*.16) for u,v in P0],INK); fx.blob(P0,c_)
    if g%10<4: star(fx,c[0]+r.uniform(-240,240),c[1]+r.uniform(-150,150),130,seed=g//10,cols=(('#ffd9a0',1.),('#fff6de',.6)))
    return grade(lay(im,fx),(j*9,(g//4%2*2-1)*7))
# ---------------------------------------------------------------- whoever eats her food
@shot2('p1',92)
def p1(f):
    """full"""
    g=two(f); cam=Cam((-10,60,100),(0,56,0),34,roll=0); im=cv2.GaussianBlur(bgof('p1',Cam((-20,130,330),(40,240,-300),46)),(0,0),4.5); m=Mod(); hv=math.sin(g*.5)*2.4; k=E_('io',(g-46)/18.); bl=keys(g,[(0,.5),(6,.9,'io'),(20,.9),(46,.9),(66,1.3,'io')]); 
    if g<66:
        pal=dict(DUSK); mixc=lambda a,b:'#%02x%02x%02x'%tuple(int(u+(v-u)*k) for u,v in zip(col3(a),col3(b))); lk=LK(lw=5.2,ground=None); lk.pal=pal; pal[FLYC]=(mixc(DUSK[FLYC][0],DUSK[PEA][0]),mixc(DUSK[FLYC][1],DUSK[PEA][1]),None); pal[FEYE]=(mixc(DUSK[FEYE][0],'#ffffff'),mixc(DUSK[FEYE][1],'#c8d8c0'),None); fly(m,(0,56+hv,0),rot(-16+keys(g,[(20,0),(26,30,'snap'),(34,-10,'snap'),(42,16,'io')]),6,(g//2%2*2-1)*(3 if g>46 else 0)),1.55,wing=g%4/4.,belly=bl)
    else:
        t=(g-66)/24.; y=56+hv-(0 if g<76 else 380*((g-76)/24.)**2); lk=LK(lw=5.2,ground=None); pea(m,(0,y,0),15+3*math.sin(min(1,(g-66)/5.)*3.14),rot(-10,4 if g<76 else -20,0),1,blink=1. if 70<=g<72 else 0,wings=1 if g<76 else 0)
    m0=Mod()
    for sx,t0 in((-1,20),(1,32)):
        o=V(sx*37,72+math.sin(g*.6+sx)*2,-24)
        if g<t0: fly(m0,o,rot(-14*sx,4,0),.66,wing=((g+sx)%4)/4.,belly=.9,tag='n%d'%sx)
        else: t=(g-t0)/24.; pea(m0,o-V(0,max(0,t-.12)**2*420,0),8.4,rot(-14*sx,0,0),1,'n%d'%sx,wings=1 if t<.12 else 0)
    im=show(im,m0,cam,LK(lw=4.4,ground=None)); im=show(im,m,cam,lk); fx=Fx(); c=cam.pr(V(0,56,0))[0]
    for sx,t0 in((-1,20),(1,32)):
        q=cam.pr(V(sx*37,72,-24))[0]
        if t0<=g<t0+4: star(fx,q[0],q[1],(150,90)[(g-t0)//2],seed=t0,cols=(('#8fc846',1.),('#fffdf0',.6)))
    if g in(66,68): star(fx,c[0],c[1],(340,220)[(g-66)//2],seed=4,cols=(('#8fc846',1.),('#fffdf0',.6)))
    return grade(lay(im,fx),shake(f,66,7,6,2))
@shot2('p2',76)
def p2(f):
    """rain, green"""
    g=two(f); cam=Cam((0,60,440),(0,130,-60),50,roll=2); im=bgof('p2',cam); m=Mod(); stall(m,(-262,0,-170),22,eaten=1,obj='s1'); stall(m,(252,0,-200),-20,c=(COATB,AWN2),obj='s2',eaten=1)
    folk(m,WOMAN,place(dict(hea=(20,-22,0),face=dict(open=1.,mouth='flat',brow=(1.,1.2),look=(0,1.))),-250,-206,24),'wo',1.12); folk(m,OLDM,place(dict(hea=(-20,-22,0),face=dict(open=1.,brow=(1.,1.2),look=(0,1.4))),240,-236,-24),'ol',1.05); im=show(im,m,cam,LK(lw=4.2)); cl_=cloud(W/2,240,760,190); B_=SW.pts(cl_); dl=20+SW.ph/6.283*26; fx=Fx(); fl_=g<dl; S_=SW
    if fl_.any(): tmp=Swarm(int(fl_.sum()),11); tmp.draw(im,B_[fl_],g,6.5,8.,fill=cl_,fa=.75*max(0,1-max(0,g-20)/14.))
    for i in np.where(~fl_)[0][:760]:                        # each falls from where it was, bounces twice
        t=(g-dl[i])/24.; x=B_[i][0]+math.sin(SW.ph[i])*30*t; gy=640+380*SW.v[i]**1.2; y=B_[i][1]+1500*t*t; r=5+7*(gy-600)/420.
        if y>gy: t1=t-math.sqrt(max(0,(gy-B_[i][1])/1500.)); T1=.26; y=gy-(150*SW.sz[i]*(t1/T1)*(1-t1/T1)*4*.5 if t1<T1 else 40*max(0,((t1-T1)/.14)*(1-(t1-T1)/.14))*2 if t1<T1+.14 else 0); x+=60*math.sin(SW.ph[i]*2)*min(1,t1*2.4)
        fx.blob([(x+math.cos(a)*(r+1.6),y+math.sin(a)*(r+1.6)) for a in np.linspace(0,5.5,7)],INK); fx.blob([(x+math.cos(a)*r,y+math.sin(a)*r) for a in np.linspace(0,5.5,7)],'#8fc846')
    return grade(lay(im,fx))
def heap(m,o,n=230,R0=70,h=26,seed=2,faces=0,tag='hp'):
    r=random.Random(seed); o=V(o); m.ell(o-V(0,2,0),np.eye(3),(R0*.88,h*.80,R0*.66),PEA,tag,'core',None,0)
    for i in range(n):
        y=(i+.5)/n; a=i*2.39996+r.uniform(-.2,.2); q=math.sqrt(1-y*y); z=math.sin(a)*q
        if z<-.35: continue
        m.ell(o+V(math.cos(a)*q*R0,y*h+r.uniform(-1,1),z*R0*.78),np.eye(3),(5.7,5.5,5.7),PEA,tag,i,None,0)
def pp3(f): return dict(root=(0,44,0),pel=(0,-6,0),che=(0,keys(f,[(0,10),(20,4,'io')]),0),hea=keys(f,[(0,(0,26,0)),(12,(0,26,0)),(18,(-24,0,4),'snap'),(28,(24,0,-4),'snap'),(36,(-30,8,6),'io'),(80,(-30,8,6))]),Rkn=(-.6,.5,1),Lkn=(.6,.5,1),Ra=(-22,14,42),La=(22,14,42),Rft=(-16,-24,0),Lft=(16,-24,0),Rh=(-26,46,20),Lh=(26,46,20),Rk='relax',Lk='relax',tin=0,face=keys(f,[(0,dict(open=0.,mouth='grit',brow=(.8,-.2))),(14,dict(open=1.,mouth='flat',brow=(.6,.8)),'snap'),(36,dict(open=.8,mouth='smirk',brow=(-.2,1.),look=(-.8,-.6)),'io')]))
@shot2('p3',80)
def p3(f):
    """somebody brought a bucket"""
    g=two(f); cam=Cam((-40,66,230),(-24,52,0),42,roll=1); im=bgof('p3',cam); m=Mod(); heap(m,(0,2,6),230,64,28); p=pp3(g); boy(loose('p3',pp3,82,wind=(-20,5,10),d=(-.4,-.6,.2))(p,g),m); o=V(p['root'])+V(0,60,0); x=keys(g,[(28,-240),(52,-104,'io'),(80,-104)]); st=1 if 28<=g<52 else 0; q=dict(TD,root=(x,17+abs(math.sin(g*.5))*2*st,40),che=(70,0,4*math.sin(g*.5)*st),hea=(60 if g<56 else 20,-6,0),ice=None,Rh=(-10,22,16),Lh=(10,22,16),Rf=(.4,0,.9),Lf=(-.4,0,.9),face=dict(mouth='smile',open=1.),Rft=(60,0,0),Lft=(76,0,0)); tot(q,m); bk=V(x,14,40)+rot(70)@V(0,4,22); m.cone(bk,bk+V(0,20,0),9,13,COATB,'bk',0,None,0,cap=1.,mat2=DARK)
    im=show(im,m,cam,LK(lw=4.8)); fx=Fx(); r=random.Random(7)
    for i in range(16): x_=r.uniform(0,W); y_=r.uniform(820,1050); s_=r.uniform(9,17); fx.blob([(x_+math.cos(a)*(s_+2),y_+math.sin(a)*(s_+2)) for a in np.linspace(0,5.6,9)],INK); fx.blob([(x_+math.cos(a)*s_,y_+math.sin(a)*s_) for a in np.linspace(0,5.6,9)],'#8fc846')
    return grade(lay(im,fx))
# ---------------------------------------------------------------- waste not
def pot(m,o,k=1.): o=V(o); m.cone(o,o+V(0,26,0)*k,21*k,22*k,COATB,'pot','b',None,0,cap=2*k,mat2=PEA); [m.chain([o+V(s*21,18,-4)*k,o+V(s*27,19,0)*k,o+V(s*21,18,4)*k],[1.8*k]*3,MOUS,'pot',s,None,0) for s in(-1,1)]
@shot2('h4',70)
def h4(f):
    g=two(f); cam=Cam((10,134,225),(-2,114,0),34,roll=-1); im=kitchen(cam); m=Mod(); counter(m,34,0,150,86); pot(m,(0,86,36)); tl=keys(g,[(0,0),(10,0),(18,112,'io'),(39,118),(53,-360,'lin')]); bp=keys(g,[(0,V(34,118,40)),(10,V(26,130,40),'io'),(39,V(26,132,40)),(45,V(52,140,40),'out'),(53,V(74,96.5,40),'in'),(70,V(70,96.5,40))]); Rb=rot(0,0,-tl); m.cone(bp-Rb@V(0,10,0),bp+Rb@V(0,10,0),9,13,COATB,'bk',0,None,0,cap=1.,mat2=DARK); p=GR(root=(-2,96,-14),che=(6,8,0),hea=(6,14 if g>16 else 4,0),face=dict(smile=1.1,lens=1)); 
    if g<42: p.update(Rh=tuple(bp+V(-14,-2,6)),Lh=tuple(bp+V(4,8,-8)),Rf=(.8,.3,.3),Lf=(.6,-.4,.6),Rk='claw',Lk='claw')
    elif g<48: p.update(Rh=(-10,120,34),Lh=tuple(V(22,122,34)),Rf=(.3,.6,.4),Lf=(.7,.4,.4),Rk='open',Lk='open')
    else: a=g*.42; sp=V(math.cos(a)*8,112,36+math.sin(a)*7); p.update(Rh=tuple(sp+V(-4,14,2)),Rf=(.3,-.9,.2),Rk='fist',Lh=(24,92,16)); m.cone(sp-V(math.cos(a)*3,14,0),sp+V(-4,22,2),1.5,1.3,WOODD,'sp',0,None,0)
    gran(p,m); im=show(im,m,cam,klook(g0=6)); fx=Fx(); r=random.Random(3)
    if 14<=g<44:
        for i in range(70): t=((g-14)/24.-i*.017); 
        for i in range(70):
            t=(g-14)/24.-i*.016
            if t<0: continue
            v=bp+V(-10,2,0)+V(-22*t-3*math.sin(i),-10*t-420*t*t,2*math.sin(i*2.)); 
            if v[1]<112: continue
            q,_,_=cam.pr(v); s_=11; fx.blob([(q[0]+math.cos(a)*(s_+2),q[1]+math.sin(a)*(s_+2)) for a in np.linspace(0,5.6,9)],INK); fx.blob([(q[0]+math.cos(a)*s_,q[1]+math.sin(a)*s_) for a in np.linspace(0,5.6,9)],'#8fc846')
    return grade(lay(im,fx),vig=.24)
def ph5(f): return dict(root=(0,66,0),che=(0,8,0),pel=(0,4,0),hea=keys(f,[(0,(0,10,0)),(20,(0,8,0)),(28,(0,-2,0),'io'),(46,(0,6,0),'io'),(70,(0,8,0)),(76,(34,-4,0),'snap'),(100,(34,-4,0)),(106,(0,4,0),'io')]),Lh=(24,90,28),Lf=(-.8,.1,.5),Lp=(0,-1,0),Lk='relax',Rk='pinch',tin=0,face=keys(f,[(0,dict(open=.7,mouth='flat',brow=(.2,.6),look=(0,-1.))),(24,dict(open=.5,mouth='bite',mw=.8,mh=.7,brow=(.4,.8),look=(-.4,-1.))),(44,dict(open=.5,mouth='bite',mw=.8,mh=.7,brow=(.4,.8),look=(-.4,-1.))),(50,dict(open=1.,wide=.9,pin=1,mouth='bite',mw=.7,mh=.7,brow=(1.2,1.6),look=(-.4,-1.)),'snap'),(76,dict(open=1.,wide=.6,mouth='flat',mw=.6,brow=(1.2,1.2),look=(1.,.2)),'snap'),(108,dict(open=.9,mouth='grit',mw=.8,brow=(1.4,.4),look=(0,-1.)),'io')]))
@shot2('h5',132)
def h5(f):
    """seconds?"""
    g=two(f); cam=Cam((14,130,170),(-2,111,10),36,roll=1); im=cv2.GaussianBlur(kitchen(Cam((-20,140,230),(20,150,-60),40,roll=1)),(0,0),3.); m=Mod(); counter(m,44,0,150,86); p=ph5(g); _,o=boy(dict(ph5(min(g,66)),Rh=(-22,92,30))); mo=o['head']+o['Rh']@V(0,-11.,14.); bw=V(4,86.5,56); sb=keys(g,[(0,bw+V(-8,20,2)),(8,bw+V(-8,17,2)),(24,mo+V(-3,-4,9),'io'),(112,mo+V(-3,-4,9)),(122,bw+V(-10,22,2),'io')]); d=nz(V(.90,.06,-.30)); gp=sb-d*14; Fd=nz(V(.93,.20,-.30)); Pn=nz(V(.2,-.12,-1)); wr=wrist_for(gp,Fd,Pn,1); p.update(Rh=tuple(wr),Rf=tuple(Fd),Rp=tuple(Pn),Rel=(-.9,-.9,.1)); _,o=boy(p,m); m.cone(bw,bw+V(0,13,0),12,22,CARTR,'bowl',0,None,0,cap=1.2,mat2=PEA); r=random.Random(4); op=1 if g>=40 else 0; bl=1. if g in(56,58,92,94) else 0.
    for i in range(9): a=r.uniform(0,6.283); q=17*math.sqrt(r.random()); y=bw+V(math.cos(a)*q,13.5,math.sin(a)*q); t0=40+i*2; pea(m,y,4.2,rot(math.degrees(math.atan2(-20-y[0],190-y[2]))*.4,-34,0),1,'b%d'%i,blink=(0. if g>=t0 else 1.) if not bl else 1.)
    tp=gp; sp=sb-d*3.4; m.cone(tp-d*5,sp,.8,.8,CHROME,'sp','s',None,0); m.ell(sp+d*4,frame(d,(0,1,0)),(4.2,5.6,1.8),CHROME,'sp','b',None,0); pea(m,sp+d*2.6+V(0,3.6,0),3.7,rot(keys(g,[(0,0),(56,0),(60,-10,'snap'),(76,-10),(80,24,'snap')]),keys(g,[(0,0),(44,0),(50,-6,'io')]),0),1,'s1',blink=1. if g<38 or bl else 0.); pea(m,sp+d*7.4+V(0,3.0,1),3.2,rot(keys(g,[(0,10),(76,10),(82,30,'snap')]),0,0),1,'s2',blink=1. if g<43 or bl else 0.)
    im=show(im,m,cam,klook(lw=5.0,ground=None)); fx=Fx(); q,_,_=cam.pr(bw+V(0,16,0)); steam(fx,[(x,y,s*.6) for x,y,s in jet(q[0]+150,q[1]-10,.16,-1,190,g,n=5,r0=6,r1=26)]) if g<40 else None; return grade(lay(im,fx),vig=.26)
@shot2('h6',84)
def h6(f):
    """she waits"""
    g=two(f); cam=Cam((30,132,120),(0,132,0),33,roll=-1); im=cv2.GaussianBlur(kitchen(Cam((60,150,230),(20,170,-60),46,roll=-1)),(0,0),4.5); s_=keys(g,[(0,0),(10,0),(17,1,'io'),(60,1),(68,0,'io')]); sp=keys(g,[(40,0),(50,1,'io'),(58,1),(62,2,'io')]); fc=dict(smile=keys(g,[(0,.3),(28,.3),(34,1.1,'io')]),brow=2.2*s_,over=s_>.4,look=(-1.,-.2),lens=1); hd=(-20+8*s_,4+12*s_-(14 if 1<=sp<2 else 0),0); UP=V(-29,117,25); wr=mix(V(-20,96,34),UP,min(1,sp)) if sp<=1 else mix(UP,V(-20,96,34),sp-1); m,o=gran(GR(root=(0,90,0),che=(-8,4,0),hea=hd,Rh=tuple(wr),Rf=(.6,.6,-.1),Rp=(.3,-.5,-.7),Rk='pinch',Lh=(16,94,26),face=fc,slide=s_)); tp=V(o['arm']['R'][2])+frame((.6,.6,-.1),(.3,-.5,-.7))@(V(*PINCH)*1.12); d=nz(V(.6,.1,-.15)); m.cone(tp-d*4,tp+d*10,.7,.7,CHROME,'sp',0,None,0); m.ell(tp+d*13,frame(d,(0,1,0)),(3.6,4.8,1.6),CHROME,'sp',1,None,0)
    if sp<1.02: [pea(m,tp+d*(12+3*i)+V(0,3,1-i),3.2,rot(20,-10,0),1,'q%d'%i,blink=0) for i in(0,1)]
    im=show(im,m,cam,klook(lw=5.4,ground=None)); fx=Fx()
    if 64<=g<80: [fx.blob([(x+math.cos(a)*r,y+math.sin(a)*r) for a in np.linspace(0,5.6,9)],'#8fc846') for x,y,r in ()]
    fin=grade(lay(im,fx),vig=.3)
    if f>=76: fin=(fin*max(0,1-(f-75)/8.)).astype(np.uint8)
    return fin
ORDER2='l1 l2 l3 m1 m2 m3 m4 m5 b1 b2 b3 f1 f2 f3 f4 f5 f6 f7 p1 p2 p3 h4 h5 h6'.split()
if __name__=='__main__':
    t=0
    for n in ORDER2: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
