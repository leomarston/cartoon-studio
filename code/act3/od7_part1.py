"""OVERDUE 7, "Bookmark": it is always page forty"""
from od6 import *
from odtime import *
from od6 import _bg
import odtime,os
SH7={}
def shot(name,n):
    def d(fn): SH7[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
def TR(m,x,z,yaw=0,tag='tv',y=0,**p): return trav(tpl(p,x,z,yaw,y),m,tag)[1]
def KD(m,x,z,yaw=0,tag='kd',k=.76,**p): return kid(gplace({**dict(root=(0,79,0)),**p},x/k,z/k,yaw),m,tag,k)
def again(im,a,c):
    """what it looks like when it hasn't happened: a ring running back to where it came from. a 1..0"""
    if a<=0: return im
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot(xx-c[0],yy-c[1]); ring=np.exp(-((d-(1-a)*2300)/130.)**2); off=ring*46*a**.3; ux=(xx-c[0])/(d+1); uy=(yy-c[1])/(d+1); im=cv2.remap(im,(xx+ux*off).astype(np.float32),(yy+uy*off).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return np.clip(im.astype(np.float32)+ring[...,None]*np.array((66,56,24),np.float32),0,255).astype(np.uint8)
def wash(im,a,c=(255,244,214)): return im if a<=0 else cv2.addWeighted(im,1-a,np.full_like(im,c),a,0)
def rib9(m,k0,R,w=0.,k=1.,tag='rib',bw=1): m.chain([k0+R@V(-4,0,-6)*k,k0+R@V(0,.4,3)*k,k0+R@V(3+w,-6,8)*k,k0+R@V(7+w,-12,12+w)*k],[1.7*k]*4,INKR,tag,'r',None,0,1,.35,(0,0,1)); bw and ([m.ell(k0+R@V(-1+sx*6,1.6,4)*k,R@rot(0,0,sx*24),(5.4*k,2.8*k,2.2*k),INKR,tag,('b',sx),None,0) for sx in(-1,1)],m.ell(k0+R@V(-1,1.8,5)*k,R,(2.2*k,)*3,INKR,tag,'k',None,0))
def pot9(m,o,R,k=1.,tag='pp',pens=1):
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; m.cone(f(0,0,0),f(0,15,0),5.6*k,6.4*k,SCF1,tag,'c',None,0,cap=1*k,mat2=BTSD)
    if pens: [m.cone(f(x*.5,6,z*.5),f(x,24+dy,z),1.1*k,1.1*k,c,tag,('n',i),None,0) for i,(x,z,dy,c) in enumerate(((-3,1,2,INKR),(2,2,0,BLT),(3.4,-2,4,GLB)))]
def apple9(m,o,R,k=1.,tag='ap'): o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; g=m.grp(); [m.ell(f(s*2,6,0),R,(6*k,6.4*k,6.6*k),VLV,tag,'a',g,2*k) for s in(-1,1)]; m.cone(f(0,11,0),f(1,15.4,0),.8*k,.7*k,BTSD,tag,'s',None,0); m.ell(f(3.4,15,0),R@rot(0,0,-30),(3.2*k,1.3*k,2*k),LMPG,tag,'l',None,0)
def shards(m,p,t,n=7,k=1.,seed=1,c=MAR,tag='sh'):
    """t: pictures since"""
    rng=np.random.default_rng(seed); p=V(p)
    for i in range(n):
        a=i/n*6.283+rng.uniform(-.3,.3); v=rng.uniform(2.2,4.4); vy=rng.uniform(4,8); u=min(t,rng.uniform(10,15)); q=p+V(math.sin(a)*v*u,max(1.5,vy*u-.75*u*u),math.cos(a)*v*u*.6); r=rng.uniform(2.2,4.2)*k; m.box(q,rot(rng.uniform(0,360)+u*30*(q[1]>2),rng.uniform(-30,30)+u*40*(q[1]>2),0),(r,.7*k,r*.8),.4*k,c,tag,i,None,0,tx=.5)
def boom_(fx,cam,p,t,r=1.,c='#fff6de'):
    if 0<=t<8: s=cam.pr(V(p))[0]; q=t/8.; [fx.ink([(s[0]+math.cos(a)*(40+130*q)*r,s[1]+math.sin(a)*(30+100*q)*r),(s[0]+math.cos(a)*(80+190*q)*r,s[1]+math.sin(a)*(60+150*q)*r)],np.array([8.,2.])*(1-q)+1,c) for a in np.linspace(3.4,6.1,8)]
# ------------------------------------------------------------------ the best evening of his life
CR1=Cam((-56,150,166),(-62,100,-160),49); LP1=66; S1=34
CATX,CUPX,CUPZ=-26,-62,-124
def fallp(p0,t,vz=2.6,vx=0.,floor=6.):
    """off the front of the desk. t: pictures since it left"""
    y=p0[1]-.62*t*t; return V(p0[0]+vx*t,max(floor,y),p0[2]+vz*t),y<=floor
@shot('r1',292)
def r1(f):
    """gravity, four times"""
    g=two(f); t=g-S1; r=-1 if t<0 else min(3,t//LP1); u=0 if t<0 else t-r*LP1; X=-140; mins=5+(u/LP1*4 if r>=0 else 0); im=onwall(odesk(CR1,mins,1.,top=0),CR1,0); m=Mod(); back=max(0,1-u/8.) if r>=1 else 0
    PU=(26,24,8,14)[max(0,r)]; FL=PU+8; HIT=FL+12; dive=sm((u-(FL-2))/7.) if r==3 else 0
    # her
    st=max(0,math.sin((g-2)*.42)) if r<0 else 0; crash=r>=0 and r<2 and u>=HIT
    h_=dict(Rh=(-20,104+20*st,38),Rk='fist',Rf=(.3,.1,1),Rp=(0,-1,.1),Lh=(26,99,32),Lk='relax',Lf=(-.4,-.2,1),Lp=(0,-1,0)); jp=max(0,1-abs(u-HIT-2)/4.) if crash else 0
    if crash: h_.update(Rh=(-34,118,28),Lh=(36,120,28),Rk='open',Lk='open',Rf=(-.4,1,.3),Lf=(.4,1,.3),Rp=(0,0,1),Lp=(0,0,1)) if u<HIT+14 else h_.update(Rh=(-26,99,34),Lh=(26,99,34),Rk='fist',Lk='fist')
    if r==2 and u<30: h_.update(Rh=(-26,99,34),Lh=(12,122,26),Lk='fist',Lf=(-.4,1,.2),Lp=(-.3,-.2,-1))
    if r==2 and u>=30: q=sm((u-30)/9.); h_.update(Rh=lp((-26,99,34),(-46,104,46),q),Lh=(26,99,34),Rk='relax',Rf=(-.4,-.2,1),Rp=(0,-1,0))
    face=dict(mouth='smirk',look=(-.1,-.8),brow=(.4,1.)) if r<0 else (dict(mouth='smirk',look=(-.1,-.8),brow=(.4,1.)) if u<HIT else dict(mouth='o',wide=.9,pin=1,look=(.6,-.7),brow=(1.8,1.6)) if u<HIT+12 else dict(mouth='grit',look=(.95,-.1),brow=(-1.8,.8))) if r==0 else (dict(mouth='o',wide=.6,look=(.7,-.5),brow=(1.6,1.6)) if u<16 else dict(mouth='flat',mw=.7,look=(.8,-.4),brow=(-.6,1.6)) if u<HIT else dict(mouth='o',wide=.9,pin=1,look=(.6,-.7),brow=(1.8,1.6)) if u<HIT+12 else dict(mouth='flat',look=(.3,.95),brow=(1.6,1.8))) if r==1 else (dict(mouth='flat',mw=.8,look=(.3,.95) if u<20 else (.1,.2),brow=(-1.2,1.4),open=.7) if u<34 else dict(mouth='o' if u<50 else 'smirk',look=(-.95,-.5),brow=(1.6,1.2))) if r==2 else dict(mouth='smirk',look=(-.95,-.4) if u<30 else (-.5,.3),brow=(-.4,1.6))
    if r==3 and u>=FL-3:
        a=dive; TGT=V(CUPX+4,66,-86); L0=V(26,99,34); hh=lp(tuple(L0),tuple(TGT-V(X,0,-224)),a); h_.update(Lh=hh,Lk='claw' if a>.6 else 'open',Lf=lp((-.4,-.2,1),(.2,-.7,.7),a),Lp=lp((0,-1,0),(0,-.6,-.8),a),Lel=(1,.6,-.2),Rh=lp((-46,104,46),(-50,107,70),a),Rk='relax',Rf=(-.4,-.2,1),Rp=(0,-1,0))
        G(m,X,-224,0,root=lp((0,83,0),(26,112,60),a),pel=(20*a,62*a,0),che=(24*a,12+62*a,0),hea=(8*a,-34*a,8*a),Ra=lp((-7,16,0),(-16,112,-20),a),La=lp((7,16,0),(10,124,-30),a),Rft=(-10,80*a,0),Lft=(10,80*a,0),face=face,brv=[(3*i,-13*i+20*a*i*.4,-3+6*a) for i in(1,2,3)],**h_)
    else: G(m,X,-224,0,root=(0,83+4*jp,0),che=(0 if r!=2 or u<34 else -16,10,0),hea=(22 if crash and u>=HIT+12 and r==0 else 0 if not(r==2 and u>=34) else -30,14 if r<0 or (r==0 and u<HIT) else 8 if u<HIT+12 else -6 if r==1 else 2,0),face=face,brv=[(3*i,-13*i+3*jp,-3) for i in(1,2,3)],**h_)
    CB=1.65; dv=r==3 and u>=FL-3
    if not dv: im=show(im,m,CR1,LK(pal=PALN,lw=5.2)); im=odtop(im,CR1); m=Mod()
    else: im=odtop(im,CR1); im=show(im,m,CR1,LK(pal=PALN,ground=97.3,lw=5.2)); m=Mod()
    mf=Mod(); lampdesk(m); (r<0 or r==0) and m.box((X-4,97.6,-176),rot(4),(14,.6,10),.3,CRD,'cd','c',None,0); r<0 and stampv(m,V(X,0,-224)+V(h_['Rh'])+V(4,-9,6),rot(0),.72)
    tb=V(-214,97,-150); R9=rot(16); tw=1.4*math.sin(g*.9)*(r==3 or (r==2 and u>34)); tome(m,tuple(tb),R9,0,1.2,c=GLB,t=1.5); rib9(m,tb+R9@V(18,9.5,17)*1.2,R9,math.sin(g*.2)+tw)
    # his
    def thing(kind,x0,pu,fl,hit):
        """on the edge, over it, gone"""
        z=CUPZ+16*sm((u-pu)/float(fl-pu)) if r>=0 else CUPZ
        if r<0 or u<fl: 
            nonlocal m; p=V(x0,97,z); R=rot(20,12*sm((u-fl+4)/4.) if r>=0 else 0,0); (cup9(m,p+V(0,5*CB*.9,0),CB,R) if kind=='c' else pot9(m,p,R,1.1) if kind=='p' else apple9(m,p,R@rot(0,6*(u-pu)*(u>pu),0),1.15)); return
        tt=u-fl; p,dn=fallp((x0,97,z),tt); m0_=m; m=mf
        try: thing9(kind,x0,z,tt,p,dn,hit)
        finally: m=m0_
    def thing9(kind,x0,z,tt,p,dn,hit):
        if kind=='c' and r==3 and tt>=6: p=V(CUPX+5,57,-82); cup9(m,p,CB,rot(20)); return
        if kind=='a': y=max(0,97-.62*tt*tt) if tt<12 else abs(math.sin((tt-12)*.35))*22*math.exp(-(tt-12)/9.); apple9(m,V(x0+max(0,tt-11)*2.2,y,z+2.6*tt),rot(20,30*tt,0),1.15); return
        if not dn: R=rot(20,22*tt,8*tt); cup9(m,p,CB,R) if kind=='c' else pot9(m,p,R,1.1)
        else: shards(m,(p[0],4,p[2]),u-hit+1,8,1.3,3,MAR if kind=='c' else SCF1,'s'+kind); (kind=='c' and m.ell((p[0],1,p[2]),np.eye(3),(min(20,4+3*(u-hit)),.8,min(12,3+2*(u-hit))),BTS,'tea','t',None,0)); kind=='p' and [m.cone((p[0]-14+12*j,2,p[2]+6*j),(p[0]+2+12*j,2,p[2]+14+3*j),1.1,1.1,c,'pn',j,None,0) for j,c in enumerate((INKR,BLT,GLB))]
    thing('c',CUPX,PU,FL,HIT)
    if r==2: thing('p',CATX+8,24,30,42); thing('a',CATX+44,36,42,54)
    else: pot9(m,(CATX+8,97,CUPZ),rot(20),1.1); apple9(m,(CATX+44,97,CUPZ),rot(10),1.15)
    paw=lambda pu,fl:sm((u-pu+6)/6.)*(1-sm((u-fl-2)/6.)); a1=paw(PU,FL) if r>=0 else 0; a2=paw(24,30) if r==2 else 0; a3=paw(36,42) if r==2 else 0; o=V(CATX,97,-152); zz=lambda pu,fl:CUPZ-12+16*sm((u-pu)/float(fl-pu))
    P=[lp((CATX-6,100,-138),(CUPX+3,107,zz(PU,FL)),a1),lp(lp((CATX+6,100,-138),(CATX+9,108,zz(24,30)),a2),(CATX+42,106,zz(36,42)),a3)]
    joy=r==2; lk=(-.6,-.7) if (u<PU or r<0) and (g//18)%3 else (-.5,-.8)
    ff=dict(open=.62,look=(-.6,-.6) if t>-14 else (0,0),pup=.5) if r<0 else (dict(open=.66,look=(-.6,-.6),pup=.55) if u<12 else dict(open=.5,look=(-.9,.2),pup=.4) if u<PU else dict(open=.55,look=(-.5,-.9),pup=.5) if u<HIT+8 else dict(open=.42,look=(0,0),pup=.4)) if r==0 else (dict(open=1.,look=(-.6,-.7),pup=.9) if u<18 else dict(open=.6,look=(-.5,-.8),pup=.6) if u<HIT+6 else dict(open=1.,look=(.0,.1),pup=.9)) if r==1 else dict(open=1.,look=(-.5,-.8) if u<18 else (.1,-.8) if u<34 else (.7,-.8) if u<50 else (0,0),pup=.95) if r==2 else (dict(open=.7,look=(-.6,-.7),pup=.6) if u<FL+6 else dict(open=.9,look=(-.7,-.5),pup=.3,mouth='sad') if u<44 else dict(open=.3,look=(0,0),pup=.4,mouth='sad'))
    cat(m,dict(o=tuple(o),yaw=-6 if not joy else (-20 if u<18 else 6 if u<34 else 26 if u<50 else 0),k=1.04,g=g*(2 if joy else 1),tail=.9 if joy else .5,paws=P,face=ff,hea=(-12*(a1>.2)+10*(a3>.2),6+6*(a1>.2),0),sq=1+.05*math.sin(g*.9)*joy))
    im=show(im,m,CR1,LK(pal=PALN,ground=97.3,lw=5.0)); im=show(im,mf,CR1,LK(pal=PALN,ground=0.,lw=5.0)) if mf.P else im; fx=Fx()
    if r in(0,1,2): boom_(fx,CR1,(CUPX,6,-76),u-HIT)
    if r==2: boom_(fx,CR1,(CATX+8,6,-76),u-42)
    im=lay(im,fx); p9=CR1.pr(V(50,132,-158))[0]; im=glow(im,p9[0],p9[1],420,'#ffd084',.22); k0=tb+R9@V(18,9.5,17)*1.2; im=again(im,back,CR1.pr(k0)[0]); s=shake(f,S1+LP1*max(0,r)+HIT,8,6) if r in(0,1,2) and u>=HIT else (0,0); return gr(im,s)
# ------------------------------------------------------------------ page forty
CR2=Cam((-146,152,-14),(-184,108,-165),43)
@shot('r2',96)
def r2(f):
    """it doesn't like being looked at"""
    g=two(f); OP,BG=34,72; dk=sm((g-OP)/8.); im=warm(bg('or2',lambda c:odesk(c,1.,1.),CR2),bg('or2d',lambda c:odesk(c,0.,.42),CR2),dk).copy(); X=-140; tr=(1.6*math.sin(g*2.7) if g<OP+10 else 0)*sm((g-6)/16.); op=sm((g-OP)/12.); m=Mod()
    G(m,X,-224,0,root=(4,104,46),pel=(-10,46,0),che=(-24,70,0),hea=(-26,-44,-6),Ra=(-14,112,-34),La=(8,120,-40),Rft=(-10,80,0),Lft=(10,80,0),Lh=(24,107,82),Lk='relax',Lf=(-.4,-.2,1),Lp=(0,-1,0),Rh=(-26,112,72) if g<OP else (-14,132,70),Rk='relax' if g<OP else 'open',Rf=(-.6,-.2,.6) if g<OP else (-.4,1,.3),Rp=(0,-1,0) if g<OP else (0,0,1),face=dict(mouth='flat',mw=.8,look=(-.7,-.6),brow=(-.4,1.5)) if g<OP else dict(mouth='o',wide=.9,look=(-.6,-.5),brow=(1.8,1.6)),brv=[(6*i,-6*i,-8*i) for i in(1,2,3)])
    cat(m,dict(o=(-92,97,-128),yaw=-52,k=1.,g=g,tail=.6,puff=dk,face=dict(open=.62 if g<OP else 1.,look=(-.7,-.5),pup=.5 if g<OP else .3),hea=(-16,8,0)))
    tb=V(-206+tr,97+abs(tr)*.4,-150); R9=rot(16+tr*.6); tome(m,tuple(tb),R9,op,1.2,c=GLB,t=1.5)
    if op>.1:                                                   # leaves going over
        for j in range(4): q=((g*.11+j*.25)%1.)*op; a=math.radians(180*q); m.box(tb+R9@V(math.cos(a)*12,11+math.sin(a)*12,0)*1.2,R9@rot(0,0,180*q),(12*1.2,.4,14.4*1.2),.2,CRD,'pg%d'%j,'p',None,0)
    wv=6*sm((g-10)/20.); rib9(m,tb+R9@V(18,9.5+3*op,17-6*op)*1.2,R9@rot(20*math.sin(g*.5)*sm((g-10)/20.),-40*op,0),wv*math.sin(g*.8),1.1)
    im=show(im,m,CR2,LK(pal=PALN if dk<.5 else PALD,ground=97.3,lw=5.6)); c=CR2.pr(tb+R9@V(4,16,0))[0]
    if op>0:
        fx=Fx(); [fx.poly([(c[0],c[1]),(c[0]+math.cos(a+.05)*1900,c[1]+math.sin(a+.05)*1900),(c[0]+math.cos(a+.05+.10)*1900,c[1]+math.sin(a+.15)*1900)],'#ffe6a0',int(70*op)) for a in np.linspace(0,6.283,15)[:-1]+g*.03]; im=lay(im,fx); im=glow(im,c[0],c[1],760,'#ffdc8a',.62*op)
    return gr(wash(im,sm((g-BG)/20.)),shake(f,OP,8,14))
# ------------------------------------------------------------------ he arrives. he arrives. he arrives
CR3=Cam((6,122,340),(-6,84,-120),52); PLX,PLZ=-126,-44; MP=(-22,0,-74); MYW=-22; TRX,TRZ=132,-6
LR=132; BMP,SITT,BOW,HATU,STEP,SLIP,THUD,PIL,RW=30,34,48,66,76,88,102,108,126
def mach3(m,u,vib=0.):
    e=keys(u,[(4,0.),(BMP,1.,'out')]); z=-1100+(MP[2]+1100)*e; bump=math.exp(-(u-BMP)/3.)*math.cos((u-BMP)*1.6)*(u>=BMP); R0=rot(0,-6*(1-e)+5*bump,7*bump); return tmach(m,(MP[0]*e+vib,0+5*max(0,bump),z),MYW*e*1.0+20*(1-e)*0,u,1400*e-300*(1-e)*0+max(0,u-BMP)*2.,lev=(0,.3),R0=R0)
def bust3(m,u,caught=None):
    """the gentleman from the plinth, who has had this 99 years too"""
    plinth(m,PLX,PLZ,86); w=6*math.sin((u-BMP)*.9)*bl((u-BMP)/3.)*(u<BMP+12); T0=BMP+10
    if caught is not None and u>=T0: bust(m,caught[0],caught[1],1.); return
    if u<T0: bust(m,(PLX+w*.5,86,PLZ),rot(16,0,-w),1.); return
    t=u-T0; q=bl(t/12.); p=V(PLX+66*q,86+18*q-94*q*q+4,PLZ+62*q)
    if t<12: bust(m,tuple(p),rot(16+40*q,60*q,-110*q),1.); return
    r=sm((t-12)/16.); x,z=PLX+66+44*r,PLZ+62+18*r; r2=bl((u-SLIP)/16.); x+=BD3[0]*r2; z+=BD3[1]*r2; R=rot(20,90,0)@rot(0,0,-400*r-900*r2); c=V(x,14+20*abs(math.sin(r2*7))*(1-r2),z); bust(m,tuple(c-R@V(0,20,0)),R,1.)
FT3=(-26,0,44); BD3=[60,250]
def trav3(m,L,u,ok=0,after=0,g=None,face=None,hat=None):
    """always the same man, always the same second. ok: somebody has moved the bust"""
    g=u if g is None else g; Y=MYW; Rm=rot(Y); f=L['f']; w=lambda q:V(*q)
    if u<BOW:
        hit=math.exp(-(u-BMP)/3.)*(u>=BMP); st=f(0,64,-10); kn=L['kn']; q=dict(root=tuple(st),pel=(Y,-4+14*hit,0),che=(Y,-2+26*hit,0),hea=(Y,2+20*hit,0),Ra=tuple(f(-8,46,14)),La=tuple(f(8,46,14)),Rft=(Y-10,-10,0),Lft=(Y+10,-10,0),Rkn=(-.4,.7,.6),Lkn=(.4,.7,.6),Rh=tuple(kn[0]+V(0,2,0)),Lh=tuple(kn[1]+V(0,2,0)),Rk='fist',Lk='fist',Rf=tuple(Rm@V(.1,-.3,1)),Lf=tuple(Rm@V(-.1,-.3,1)),Rp=(0,-1,0),Lp=(0,-1,0),wind=1. if u<BMP else max(0,1-(u-BMP)/6.),hatr=(0,-14*hit,0),face=face or (dict(look=(0,0),brow=(-1,1.),mouth='none') if u<BMP else dict(eyes='zu') if u<SITT+4 else dict(look=(0,0),brow=(1.6,1.6),wide=.5)),mw=1.+2*(u<BMP),g=g)
        trav(q,m); return q
    up=sm((u-BOW)/8.); bw=sm((u-BOW-10)/7.)*(1-sm((u-STEP+2)/7.)); stp=sm((u-STEP)/10.) ; P0=f(0,83,8); P1=V(FT3[0]+4,56,FT3[2]-12); rt=V(lp(tuple(f(0,64,-10)),tuple(P0),up)); rt=V(lp(tuple(rt),tuple(P1),stp))+V(0,10*math.sin(math.pi*stp),0)
    fr,fl=f(-9,46,14),f(9,46,8); FR=V(FT3[0]-8,40 if not ok else 11,FT3[2]+6); fr=V(lp(tuple(fr),tuple(FR),stp)); fl=V(lp(tuple(fl),(FT3[0]+16,11,FT3[2]-26),sm((u-STEP-5)/9.)))
    hx=dict(Rh=tuple(rt+Rm@V(-36,14,16)),Lh=tuple(rt+Rm@V(34,10,12)),Rk='relax',Lk='relax',Rf=tuple(Rm@V(-.2,-1,.3)),Lf=tuple(Rm@V(.2,-1,.3)))
    if bw>.02: hx.update(Rh=lp(hx['Rh'],tuple(rt+Rm@V(-20,10,46)),bw),Rk='pinch',Rf=lp(tuple(Rm@V(-.2,-1,.3)),tuple(Rm@V(.6,-.4,1)),bw),Rp=tuple(Rm@V(.2,-1,0)),Lh=lp(hx['Lh'],tuple(rt+Rm@V(46,34,-14)),bw),Lk='open',Lf=tuple(Rm@V(1,.6,-.2)))
    if stp>.1 and u<SLIP+30 and not ok: hx.update(Lh=tuple(rt+Rm@V(40,40,6)),Lk='open',Lf=tuple(Rm@V(1,.5,.2)))
    q=dict(root=tuple(rt),pel=(Y,10*bw,0),che=(Y+8*stp,46*bw+2,0),hea=(Y+10*stp,20*bw-4*stp,0),Ra=tuple(fr),La=tuple(fl),Rft=(Y-14,0 if ok or stp<.8 else -6,0),Lft=(Y+16,0,0),g=g,mw=.8,hat=0 if u>=BOW+12 else 1,up=.5*bw,face=face or (dict(look=(0,.1),brow=(1.4,1.2),wide=.3) if u<BOW+10 else dict(eyes='froh') if u<STEP else dict(look=(.3,0),brow=(1.2,1.4),mouth='smile')),**hx)
    if u>=SLIP and not ok:                                      # there it is again
        a=bl((u-SLIP)/14.); fly=math.sin(math.pi*min(1.,a*1.0)); dn=u>=THUD; h9=V(FT3[0]+4,54+44*fly-28*a if not dn else 24,FT3[2]-10-14*a); pit=-92*sm(a*1.35); bn=5*abs(math.sin((u-THUD)*.7))*math.exp(-(u-THUD)/4.) if dn else 0; h9=h9+V(0,bn,0); Y=Y+84*sm(a*1.2); Rq=rot(Y)@rot(0,pit,0); at=lambda x,y,z:tuple(h9+Rq@V(x,y,z)); k9=math.sin(u*1.5)*(not dn)
        q.update(root=tuple(h9),pel=(Y,pit,0),che=(Y,pit+(10 if not dn else 6),0),hea=(Y,pit+26 if not dn else pit+20,0),Ra=at(-13,-30+4*k9,18 if not dn else 26),La=at(13,-32-4*k9,12 if not dn else 22),Rft=(Y-10,pit,0),Lft=(Y+10,pit,0),Rkn=tuple(Rq@V(-.3,.2,1)),Lkn=tuple(Rq@V(.3,.2,1)),Rh=at(-46,40+8*k9,10) if not dn else at(-48,20,-14),Lh=at(46,40-8*k9,10) if not dn else at(48,22,-14),Rk='open',Lk='open',Rf=tuple(Rq@V(-1,.4,.2)),Lf=tuple(Rq@V(1,.4,.2)),face=dict(look=(0,.4),pin=1,brow=(1.9,1.9),mouth='o') if not dn else dict(eyes='zu') if u<THUD+8 else dict(look=(0,.6),open=.55,brow=(1.8,.2)),mw=2.5 if not dn else .4,wind=.6*(not dn),up=.6*(not dn),hat=0)
    if hat is not None: q['hat']=hat
    q.update(after or {}) if isinstance(after,dict) else None
    trav(q,m); return q
def hat3(m,u,end,tag='h3'):
    """it leaves when he takes it off, and comes down where the cat is"""
    if u<BOW+12: return
    f=lambda x,y,z:V(MP)+rot(MYW)@V(x,y,z); P0=f(-20,93,54)
    if u<HATU: bowlr(m,tuple(P0+V(0,-2,0)),rot(MYW-20,30,0),1.1,tag); return
    q=bl((u-HATU)/16.); p=V(lp(tuple(P0),tuple(end),q))+V(0,58*4*q*(1-q),0); bowlr(m,tuple(p),rot(MYW+700*q,20*math.sin(q*9)*(1-q),14*(1-q)),1.1,tag) if q<1 else bowlr(m,tuple(end),rot(-10,-4,6),1.1,tag)
CTO=(-152,0,92); HEND=V(-152,58,96)
def cat3(m,u,g,face=None,hea=(0,0,0),sq=1.,yaw=24): cat(m,dict(o=CTO,yaw=yaw,k=1.12,g=g,tail=.5,face=face or dict(open=.6,look=(.5,.1),pup=.5),hea=hea,sq=sq))
BK9=[(0,(TRX-4,92,TRZ+4))]
def load3(m,u,seed=4,gone=0,to=(96,56),n=13):
    """what was on top of the trolley"""
    trolley(m,(TRX,0,TRZ),14,1.,0,0,1,'tr'); rng=np.random.default_rng(seed); cs=(INKR,GLB,BLT,LMPG,COT,TG2,CDGD,SKT); sw=5*math.sin((u-THUD)*.8)*bl((u-THUD)/3.) if u>=THUD else 0
    for i in range(n):
        y=84+i*8.2; a=rng.uniform(-24,24); e=(rng.uniform(13,16),3.6,rng.uniform(10,12)); d=rng.uniform(-2.5,2.5); u0=PIL+(n-1-i)*.9; tx,tz=to[0]+rng.uniform(-36,36),to[1]+rng.uniform(4,40)
        if u<u0: p=V(TRX-3+d+sw*(i/n)**1.5*4*-1,y,TRZ+3+sw*.4*(i/n)*3); R=rot(a+14,0,sw*i*.35)
        else:
            q=bl((u-u0)/11.); p0=V(TRX-3+d-14,y,TRZ+8); py=4+7.4*(i%5); p=V(lp(tuple(p0),(tx,py,tz),q))+V(0,30*4*q*(1-q)*.5-(p0[1]-py)*(q*q-q)*.6,0); R=rot(a+200*q,(rng.uniform(-20,20))*q+260*q*(1-q),rng.uniform(-24,24)*q)
        m.box(tuple(p),R,e,.7,cs[(i*3)%8],'ld%d'%i,'c',None,0); m.box(tuple(p+R@V(1.2,0,0)),R,(e[0],e[1]*.70,e[2]-.9),.4,CRD,'ld%d'%i,'p',None,0)
def stage3(f,u,g,cam,her,key='or3',light=None,face=None,catf=None,ok=0,**k):
    """one arrival, from outside"""
    fl=max(0,1-abs(u-5)/5.); im=hallw(key,cam,.66).copy(); m=Mod(); m2=Mod(); L=mach3(m,u) if u>=4 else None; bust3(m,u,k.get('caught')); T_=trav3(m,L,u,ok,k.get('after',0),face=face) if L else None; 
    k.get('nohat') or hat3(m,u,k.get('hend',HEND)); load3(m,u,to=k.get('to',(96,56)),n=k.get('nb',13)) if not k.get('noload') else trolley(m,k['noload'][0],k['noload'][1],1.,0,0,1,'tr'); her(m,u,g); cat3(m,u,g,catf(u) if catf else None,**k.get('ck',{}))
    im=show(im,m,cam,LK(pal=PALN,lw=4.8)); fx=Fx()
    if 6<=u<BMP+2:                                             # brass on boards
        for j in range(16): a=random.Random(j*7+u*131).uniform(-.5,.5); s=cam.pr(V(L['f'](26*(1 if j%2 else -1),3,-40)))[0]; r0=random.Random(j+u*17).uniform(20,170); fx.ink([(s[0]+math.sin(a)*r0,s[1]-r0*.34),(s[0]+math.sin(a)*(r0+46),s[1]-(r0+46)*.36)],np.array([5.,1.]),'#ffd66a')
    for t0,p,r in((BMP,(PLX+10,40,PLZ+10),.8),): boom_(fx,cam,p,u-t0,r)
    if u>=THUD and not ok: dusty(fx,cam,(FT3[0],6,FT3[2]-10),(u-THUD)/16.,1.1,10,3) if u<THUD+16 else None; boom_(fx,cam,(FT3[0],20,FT3[2]),u-THUD,1.1)
    im=lay(im,fx); 
    if L is not None: s=cam.pr(L['wheel'])[0]; d9=float((L['wheel']-cam.p)@cam.f); im=glow(im,s[0],s[1],max(60,90000./max(60,d9)),'#a8f0ff',.30*(1-sm((u-BMP)/20.)*.75))
    s=cam.pr(V(0,60,-1000))[0]; im=glow(im,s[0],s[1],1500*fl+1,'#d8fbff',.9*fl) if fl>0 else im; im=wash(im,.75*max(0,1-abs(u-5)/3.),(226,250,255)); sh=[shake(f,t0,a_,n) for t0,a_,n in k.get('sh',())]; return im,(sum(s[0] for s in sh),sum(s[1] for s in sh))
def gl3(x,**p): return p
HRX,HRZ=88,60
def her3a(m,u,g):
    """the first time"""
    if u<PIL+7:
        j=sm((u-5)/5.)*(1-sm((u-20)/8.)); see=u>=SLIP; up=sm((u-SLIP)/6.); face=dict(mouth='o',wide=.9,pin=1,look=(-.5,.1),brow=(1.8,1.6)) if u<SITT+4 else dict(mouth='flat',mw=.8,look=(-.7,0),brow=(-.4,1.6)) if u<BOW+8 else dict(mouth='smirk',look=(-.7,.1),brow=(.6,1.4)) if u<SLIP else dict(mouth='o',wide=.8,look=(-.7,-.3),brow=(1.8,1.6)) if u<PIL-2 else dict(mouth='o',wide=.9,pin=1,look=(.4,1.),brow=(1.9,1.8))
        wv=math.sin(u*.7)*(BOW+12<=u<STEP); h=dict(Rh=lp((-26,84,14),(-44,120,24),j),Lh=lp((26,84,14),(44,120,20),j),Rk='relax' if j<.4 else 'open',Lk='relax' if j<.4 else 'open',Rf=lp((0,-1,.2),(-.4,1,.3),j),Lf=lp((0,-1,.2),(.4,1,.3),j),Rp=(.6,0,1),Lp=(-.6,0,1))
        if BOW+12<=u<STEP: h.update(Rh=(-34,118+4*wv,24),Rk='open',Rf=(-.3+.3*wv,1,.1),Rp=(0,0,1))
        if see: h.update(Rh=lp((-26,84,14),(-60,96,20),up),Rk='open',Rf=(-1,.2,.2),Rp=(0,-1,.2))
        G(m,HRX,HRZ,-30,root=(0,83-6*j,-6*j),che=(-6*up*0,-10*j+10*up,0),hea=(-8 if u<PIL-2 else 24,-4*j+(-26 if u>=PIL-2 else 0),0),Ra=(-9,16,8*j),La=(9,16,-10*j),face=face,brv=[(-3*i,-13*i,-3) for i in(1,2,3)],**h)
    else:                                                       # under it
        e=sm((u-PIL-7)/6.); G(m,HRX+4,HRZ-8,-14,root=(0,60-44*e,0),pel=(0,-10,0),che=(0,-8,0),hea=(0,-6,8*e),Ra=(-12,10,44*e),La=(12,10,44*e),Rft=(-14,-30*e,0),Lft=(14,-30*e,0),Rh=(-26,96-10*e,20),Rk='open',Rf=(-.3,1,.1),Rp=(0,0,1),Lh=(22,30,34),Lk='relax',face=dict(mouth='wob' if 0 else 'flat',mw=.7,look=(0,.2),brow=(1.6,-.4),open=.6),brv=[(-3*i,-8*i,-3) for i in(1,2,3)])
@shot('r3',138)
def r3(f):
    g=two(f); u=min(g,131); catf=lambda u:dict(open=1.,look=(.4,.2),pup=.3) if u<SITT else dict(open=.6,look=(.5,.1),pup=.5) if u<HATU else dict(open=.8,look=(.4,.9),pup=.6) if u<HATU+16 else dict(open=.4,look=(.4,0),pup=.45)
    im,s=stage3(f,u,g,CR3,her3a,catf=catf,sh=((BMP,7,8),(THUD,16,10),(PIL+8,7,8)),ck=dict(sq=1-.10*max(0,1-abs(u-HATU-17)/4.),hea=(0,-14*(HATU<=u<HATU+16),0)))
    back=max(0,(g-126)/12.); im=again(im,1-back if back>0 else 0,CR3.pr(V(HRX-10,84,HRZ))[0]); return gr(im,s)
def bpath(u): r2=bl((u-SLIP)/16.); return V(-16+BD3[0]*r2,0,36+BD3[1]*r2)
def her3b(m,u,g):
    """the second time she knows where not to stand"""
    HX,HZ=43,68
    if u<92:
        q=sm((u-74)/8.); x,z=HRX+(HX-HRX)*q,HRZ+(HZ-HRZ)*q; G(m,x,z,-34+20*q,root=(0,83-3*math.sin(math.pi*q),0),che=(0,-4,-8*math.sin(math.pi*q)),hea=(40,0,0),Ra=(-8,16,4),La=(9,16,-8),Rh=(-15,98,16),Lh=(13,95,18),Rk='relax',Lk='relax',Rf=(1,.1,.2),Lf=(-1,.1,.2),Rp=(0,.2,-1),Lp=(0,.2,-1),face=dict(mouth='smirk',look=(.6,.6),brow=(-.6,1.5),open=.7),brv=[(-3*i,-13*i,-3) for i in(1,2,3)])
    else:
        p=bpath(u); t=u-92; w=math.sin(u*1.7); k=math.sin(u*2.3)
        if p[0]>236: return
        G(m,p[0],p[2],20+10*w,root=(0,108+3*k,0),pel=(0,4,14*w),che=(0,-8,-18*w),hea=(0,-6,10*w),Ra=(-8+8*k,29,10*k),La=(8+8*k,29,-10*k),Rft=(-10,14*k,0),Lft=(10,-14*k,0),Rh=(-46,120+26*w,8),Lh=(46,120-26*w,8),Rk='open',Lk='open',Rf=(-1,.5*w,.2),Lf=(1,-.5*w,.2),Rp=(0,-.2,1),Lp=(0,-.2,1),face=dict(mouth='schrei' if 0 else 'o',wide=1.,pin=1,look=(.3,-.6),brow=(2.,1.8)),brv=[(-6*i,4*i,-6*i) for i in(1,2,3)])
@shot('r4',72)
def r4(f):
    """again"""
    g=two(f); u=64+g; BD3[:]=[270,140]; back=max(0,1-g/8.); cf=lambda u:dict(open=.8,look=(.4,.9),pup=.6) if u<HATU+10 else dict(open=.35,look=(.5,.1),pup=.45)
    im,s=stage3(f,min(u,131),g,CR3,her3b,catf=cf,sh=((102-64,14,9),(118-64,12,10)),ck=dict(hea=(0,-14*(HATU-2<=u<HATU+16),0))); BD3[:]=[60,250]
    fx=Fx(); 118<=u<128 and rays_(fx,1960,820,u,9,200); im=lay(im,fx); return gr(again(im,back,CR3.pr(V(78,84,60))[0]) if back>0 else again(im,1-(u-126)/10.,CR3.pr(V(78,84,60))[0]) if u>=126 else im,s)
def bored(**k): return dict(mouth='flat',mw=.8,open=.5,brow=(.2,.2),**k)
def her3c(m,u,g):
    """they know it by heart now"""
    up=sm((u-BOW)/8.); bw=sm((u-BOW-10)/7.)*(1-sm((u-STEP+2)/7.)); h=dict(Rh=lp((-26,84,14),(-14,86,42),bw),Lh=lp((26,84,14),(48,112,-14),bw),Rk='pinch' if bw>.3 else 'relax',Lk='open' if bw>.3 else 'relax',Rf=lp((0,-1,.2),(.6,-.4,1),bw),Lf=lp((0,-1,.2),(1,.6,-.2),bw),Rp=(.2,-.6,-.3),Lp=(-.4,-1,.2))
    G(m,HRX-8,HRZ,-10,root=(0,83-4*bw,-5*bw),che=(0,44*bw,0),hea=(0,18*bw,0),Ra=(-7,16,0),La=(9,16,-6*bw),face=bored(look=(0,-.1)),brv=[(-3*i,-13*i,-3) for i in(1,2,3)],**h); bw>.02 and bowlr(m,V(HRX-8,0,HRZ)+rot(-10)@V(-20,93,54),rot(-20,30,0),.01,'nohat') if 0 else None
def her3d(m,u,g):
    """and by now it's tea"""
    sip=sm((u-86)/6.)*(1-sm((u-100)/6.)); y=0; X9,Z9=TRX,TRZ; G(m,X9,Z9,-24,root=(0,98,0),pel=(0,-4,0),che=(0,4,0),hea=(0,-8*sip,0),Ra=(-9,46+2*math.sin(g*.3),27),La=(9,46-2*math.sin(g*.3),27),Rft=(-8,14,0),Lft=(8,14,0),Rkn=(0,.5,1),Lkn=(0,.5,1),Rh=lp((-14,116,26),(-6,134,20),sip),Rk='pinch',Rf=(.8,.1,.4),Rp=(0,-1,0),Lh=(22,104,20),Lk='relax',Lf=(-.6,-.3,.6),face=bored(look=(0,.1)) if sip<.4 else dict(mouth='none',open=.12,brow=(1.2,1.2)),brv=[(-3*i,-12*i,-3) for i in(1,2,3)])
    p=V(X9,0,Z9)+rot(-24)@(V(lp((-14,116,26),(-6,134,20),sip))+V(9,3,4)); cup9(m,p,1.25,rot(-24,-24*sip,0)); m.cone(p-V(0,6,0),p-V(0,7.4,0),8,8,MAR,'sau','s',None,0,cap=.6) if sip<.05 else None
@shot('r5',44)
def r5(f):
    """the nineteenth time, or so"""
    g=two(f); u=BOW-2+g; bw=sm((u-BOW-10)/7.)*(1-sm((u-STEP+2)/7.)); im,s=stage3(f,u,g,CR3,her3c,catf=lambda u:dict(open=.45,look=(0,-.2),pup=.45),ck=dict(yaw=4,hea=(0,24*bw,0),sq=1-.14*bw)); return gr(again(im,max(0,1-g/7.),CR3.pr(V(78,84,60))[0]),s)
@shot('r5b',40)
def r5b(f):
    """the four hundredth"""
    g=two(f); u=80+g; im,s=stage3(f,u,g,CR3,her3d,noload=((TRX,0,TRZ),14),catf=lambda u:dict(open=.12,look=(0,0),pup=.4),ck=dict(yaw=10,hea=(0,10,0)),sh=((THUD-80,14,9),)); return gr(again(im,max(0,1-g/7.),CR3.pr(V(TRX,104,TRZ))[0]),s)
# ------------------------------------------------------------------ and then she does it right
CR6=Cam((-8,120,318),(-4,86,-90),50); U6=24; CATCH=46; SKB=58; HCT=80; WAIT=88; EYE=112; HTP=124; SHK=136; GO6=172
def girl6(u):
    """where she is, and what's in her hands"""
    p=keys(u,[(0,(150,40),'io'),(CATCH-2,(-66,8),'out'),(SKB,(-66,8),'io'),(HCT-4,(52,34),'out'),(400,(52,34))]); yaw=keys(u,[(0,-60.),(CATCH-6,-40.),(SKB,-30.),(SKB+10,40.),(HCT-6,-38.),(400,-38.)]); return p,yaw
def her6(m,u,g):
    (x,z),yaw=girl6(u); mv=abs(girl6(u+1)[0][0]-girl6(u-1)[0][0]); R=rot(yaw); W_=lambda v:R.T@(V(v)-V(x,0,z)); ln=sm(mv/9.); dr=1 if girl6(u+1)[0][0]>=girl6(u-1)[0][0] else -1; st=math.sin(u*.5)*ln
    r9=sm((u-CATCH+8)/7.)*(1-sm((u-CATCH-3)/8.)); l9=sm((u-HCT+9)/8.); give=sm((u-HTP+8)/7.)*(1-sm((u-HTP-3)/6.)); hold=u>=CATCH
    h=dict(Rh=(-30,86,22-10*st),Rk='open',Rf=(-.4,-.8,.4),Rp=(.4,0,-1),Lh=(30,88,16+10*st),Lk='open',Lf=(.4,-.8,.4),Lp=(-.4,0,-1))
    if r9>0 or hold: tg=W_((-94,94,14)); h.update(Rh=lp((-22,80,12) if hold else (-30,86,22),tuple(tg),r9),Rk='claw' if u>=CATCH-4 else 'open',Rf=lp((.4,-.6,.8),(-.8,.2,.4),r9),Rp=lp((.8,0,.2),(.2,-1,.2),r9))
    if l9>0: h.update(Lh=lp(h['Lh'],(34,132,10),l9),Lk='point',Lf=(.1,1,.1),Lp=(-.4,0,1))
    if u>=HTP-8: tg=W_((-18,134,34)); h.update(Lh=lp((34,132,10),tuple(tg),give) if u<HTP+3 else lp((22,88,24),tuple(tg),give),Lk='pinch' if u<HTP+6 else 'relax',Lf=(-.3,-.2,1) if u<HTP+6 else (0,-.8,.4),Lp=(0,-1,0))
    fc=dict(mouth='zunge',look=(-.5,.3),brow=(-.6,1.)) if u<SKB else dict(mouth='smirk',look=(-.3,.7) if u<HCT else (-.6,0),brow=(-.2,1.5)) if u<EYE else dict(mouth='smirk',look=(-.6,0),brow=(.4,1.6))
    if u>=SHK: q=9*math.sin((u-SHK)*1.05)*(u<GO6-8); fc=dict(mouth='grins',look=(-.5,-.2),brow=(1.4,1.2)) if u<GO6-14 else dict(mouth='o',wide=.7,look=(-.5,0),brow=(1.7,1.6)); h.update(Lh=tuple(W_((8,82+q,40))),Lk='relax',Lf=tuple(R.T@V(-1,-.1,.1)),Lp=tuple(R.T@V(0,0,-1)))
    G(m,x,z,yaw,root=(0,80-7*r9+(4*abs(math.sin((u-SHK)*1.05)) if u>=SHK and u<GO6-8 else 0),0),pel=(0,14*ln*1,0),che=(0,12*ln+8*r9,-dr*8*ln),hea=(0,-12*ln,0),Ra=(-7,16+10*max(0,st),-22*st-8*ln),La=(7,16+10*max(0,-st),22*st-8*ln),Rft=(-10,-16*max(0,st),0),Lft=(10,-16*max(0,-st),0),face=fc,brv=[(-dr*7*i*ln-3*i*(1-ln),-13*i*(1-.5*ln),-5*i*ln-3) for i in(1,2,3)],**h)
    hw=lambda v:V(x,0,z)+R@V(v); return hw(h['Rh']),hw(h['Lh']),R
@shot('r6',168)
def r6(f):
    """thirty-one things have to happen at the right moment"""
    g=two(f); u=U6+g; im=hallw('or6',CR6,.66).copy(); m=Mod(); L=mach3(m,u); RH,LH,R=her6(m,u,g)
    cr=rot(0,20,0)@rot(0,0,-70) if u<CATCH+8 else R@rot(30,0,-60); bust3(m,u,caught=(tuple(RH+(V(-2,4,2) if u<CATCH+8 else R@V(-4,-2,8))),cr) if u>=CATCH else None)
    # him: he waits for it
    ex={}; stp=u>=STEP+10
    if stp:
        wb=math.sin((u-WAIT)*.55)*max(0,1-(u-WAIT)/22.); Rm=rot(MYW); rt=V(FT3[0]+4,56,FT3[2]-12)+V(4*wb,0,0); e9=sm((u-EYE-6)/8.); tn=sm((u-HTP+10)/8.); Yw=MYW+66*tn; Rm=rot(Yw)
        ex=dict(root=tuple(rt),pel=(Yw,0,6*wb),che=(Yw,-6*(1-e9)+4*tn,8*wb),hea=(Yw,(18 if u>=EYE and u<HTP-6 else 0)-6*tn,-6*wb),Ra=tuple(rt+Rm@V(-10,-45+(16+4*wb)*(1-e9),14*(1-e9))),La=tuple(rt+Rm@V(10,-45,-4)),Rft=(Yw-14,-20*(1-e9),0),Lft=(Yw+16,0,0),Rh=tuple(rt+Rm@V(-42,24+8*wb,12)) if e9<.6 else tuple(rt+Rm@V(-30,0,14)),Lh=tuple(rt+Rm@V(42,24-8*wb,12)) if e9<.6 else tuple(rt+Rm@V(30,0,14)),Rk='open' if e9<.6 else 'relax',Lk='open' if e9<.6 else 'relax',Rf=tuple(Rm@V(-1,.4,.1)) if e9<.6 else tuple(Rm@V(0,-1,.2)),Lf=tuple(Rm@V(1,.4,.1)) if e9<.6 else tuple(Rm@V(0,-1,.2)),hat=1 if u>=HTP+3 else 0,mw=.6+1.6*(u>=SHK-6),
            face=dict(eyes='zu',brow=(1.8,1.8)) if u<EYE else dict(look=(.2,-1.),brow=(1.8,1.2),wide=.4) if u<HTP-8 else dict(look=(.5,.3),brow=(1.9,1.6),wide=.8,mouth='o' if u<HTP+4 else 'none') if u<SHK-4 else dict(fog=1,brow=(1.9,1.),mouth='smile') if u<GO6-12 else dict(look=(-.6,.2),pin=1,brow=(2.,2.),mouth='o'))
        if u>=SHK-3: q=9*math.sin((u-SHK)*1.05)*(u<GO6-8); a=sm((u-SHK+3)/4.); ex.update(Lh=lp(ex['Lh'],(4,82+q,34),a),Rh=lp(ex['Rh'],(2,76+q,44),a),Rk='claw',Lk='claw',Rf=(1,.2,-.1),Lf=(1,0,.1),Rp=(0,.6,-.6),Lp=(0,-.4,-.8))
    trav3(m,L,u,1,ex if stp else 0)
    if u<HTP+3: hat3(m,u,LH+V(0,14 if u<HTP-8 else 4,0) if u>=HCT-2 else V(girl6(HCT)[0][0],0,girl6(HCT)[0][1])+rot(-38)@V(34,146,10))
    load3(m,min(u,THUD-1)); cat3(m,u,g,dict(open=.8,look=(.3,.5),pup=.55) if u<EYE else dict(open=.55,look=(.5,.2),pup=.5),hea=(10,-6,0)); im=show(im,m,CR6,LK(pal=PALN,lw=4.9)); fx=Fx()
    if u<BMP+2:
        for j in range(16): a=random.Random(j*7+u*131).uniform(-.5,.5); s=CR6.pr(V(L['f'](26*(1 if j%2 else -1),3,-40)))[0]; r0=random.Random(j+u*17).uniform(20,170); fx.ink([(s[0]+math.sin(a)*r0,s[1]-r0*.34),(s[0]+math.sin(a)*(r0+46),s[1]-(r0+46)*.36)],np.array([5.,1.]),'#ffd66a')
    boom_(fx,CR6,(PLX+10,40,PLZ+10),u-BMP,.8); boom_(fx,CR6,(-94,104,14),u-CATCH,.6); im=lay(im,fx); s=CR6.pr(L['wheel'])[0]; im=glow(im,s[0],s[1],300,'#a8f0ff',.12); tw=0
    if u>=GO6-14: a=sm((u-GO6+14)/12.); im=glow(im,s[0],s[1],900,'#ffe6a0',.35*a*(.7+.3*math.sin(u*1.3)))
    im=again(im,1-(u-GO6)/16. if u>=GO6 else 0,CR6.pr(V(20,82,38))[0]); sh=shake(f,BMP-U6,7,8); return gr(im,sh)
# ------------------------------------------------------------------ what's the matter
def watch9(m,p,R,a,k=1.,tag='wt'):
    p=V(p); f=lambda x,y,z:p+R@V(x,y,z)*k; m.cone(f(0,0,-1.2),f(0,0,1.2),8.4*k,8.4*k,BRSS,tag,'c',None,0,cap=.8*k); m.cone(f(0,0,.4),f(0,0,1.8),6.8*k,6.8*k,MST,tag,'f',None,0,cap=.3*k); m.ell(f(0,9.6,0),R,(1.8*k,2*k,1.8*k),BRSS,tag,'n',None,0); m.world([f(0,0,2.4),f(math.sin(a)*5.2,math.cos(a)*5.2,2.4)],1.5,3); m.world([f(0,0,2.4),f(math.sin(.5)*3.2,math.cos(.5)*3.2,2.4)],1.9,3); [m.world([f(math.sin(b)*5.8,math.cos(b)*5.8,2.3),f(math.sin(b)*6.5,math.cos(b)*6.5,2.3)],.8,3) for b in np.linspace(0,6.283,13)[:-1]]
def openb(m,o,R,k=1.,g=0,tag='ob',rib=1,tw=0.,ln=0.,c=GLB,left=.5):
    """open, page forty. o: middle of the spine"""
    f=lambda x,y,z:V(o)+R@V(x,y,z)*k
    for s in(-1,1): Q=R@rot(0,0,s*7); m.box(f(s*11.6,-1.2,0),Q,(11.8*k,.9*k,16.6*k),.7*k,c,tag,('c',s),None,0); m.box(f(s*11.2,1.6,0),Q,(10.6*k,1.9*k,15.2*k),.7*k,CRD,tag,('p',s),None,0); [m.world([f(s*(4+.0*z),4.0-s*0+abs(0),z),f(s*(17+(z%5)*.4),4.6,z)],.6,2.5) for z in np.linspace(-11,11,7 if s>0 or left<.6 else 3)]
    if rib: m.chain([f(0,3.6,-14),f(.4,4.4,0),f(.2+tw,4.0,15),f(1+tw*2,-2+tw,21),f(2+tw*3,-9,23+tw)],[1.7*k]*5,INKR,tag+'r','r',None,0,1,.35,R[:,1])
CR7=Cam((8,122,204),(8,103,0),39)
@shot('r7',124)
def r7(f):
    """a tick, and the same tick"""
    g=two(f); BKU,TWG,AHA,GRP=34,56,82,100; tk=(g//6)%2; A=.9+(.42 if tk else 0); im=hallw('or7',CR7,.66).copy(); m=Mod(); tmach(m,MP,MYW,g,2.); 
    nod=math.sin(g*1.0)*(AHA+4<=g<AHA+22); sad=g<BKU+6; wh=(-8,113,34)
    TR(m,-38,10,28,'tv',g=g,mw=.8,hea=(0 if g<24 else 10,(6 if sad else 0)+16*max(0,nod),0),che=(6,4,0),Lh=(38,106,44) if g<AHA else (32,70,24),Lk='claw' if g<AHA else 'relax',Lf=(-.2,1,.2) if g<AHA else (-.4,-.6,.6),Lp=(0,0,1) if g<AHA else (0,-1,0),Rh=(-34,60,24) if not(12<=g<30) else (-10,72,40),Rk='relax' if not(12<=g<30) else 'point',Rf=(.2,-.8,.4) if not(12<=g<30) else (.9,.5,.2),face=dict(look=(.2,-.1) if g<12 else (.6,.1),brow=(1.8,.2),mouth='flat') if g<AHA else dict(look=(.6,0),brow=(1.8,1.6),wide=.6,mouth='smile'))
    T_=rot(28)@V(38,106,44)+V(-38,0,10); wp=V(T_)+V(3,10,4); g<AHA and watch9(m,wp,rot(6,-4,0),A,1.15)
    bu=sm((g-BKU)/12.); R9=rot(-24)@rot(0,46,0); bp=V(lp((52,62,30),(36,93,34),bu)); bu>0 and openb(m,bp,R9,.92,g,tw=(1.8 if tk else -1.4)*(g>=TWG))
    see=lambda a,b:a<=g<b; W=lambda v:rot(-24).T@(V(v)-V(58,0,-2)); pt=sm((g-AHA)/6.)*(1-sm((g-GRP+6)/6.)); gr9=sm((g-GRP+4)/8.); rk=bp+R9@V(2,-8,22)*.92
    G(m,58,-2,-24,root=(0,83,0),che=(-4,8,0),hea=((-22 if see(0,BKU) or see(66,72) or see(78,AHA) else 6),(14 if see(BKU,66) or see(72,78) else 4 if g<AHA else 10 if g<GRP else 0),4*(g<BKU)),Lh=lp((24,80,16),tuple(W(bp+R9@V(17,-2.6,4))),bu),Lk='claw' if bu>.3 else 'relax',Lf=(-.5,.3,.9),Lp=(-.2,1,-.2),Rh=lp(lp((-22,74,14),tuple(W(bp+R9@V(-18,-2.6,4))),bu),tuple(W(bp+V(-14,16,8))),pt) if g<GRP-4 else lp(tuple(W(bp+R9@V(-18,-2.6,4))),tuple(W(rk+V(-1,5,3))),gr9),Rk='point' if pt>.4 else 'pinch' if g>=GRP else 'claw' if bu>.3 else 'relax',Rf=(.6,-.8,.1) if pt>.4 else (.2,-.8,.3) if g>=GRP else (.5,.3,.9),Rp=(0,-.4,-1) if pt>.4 else (0,-.2,-1) if g>=GRP else (.2,1,-.2),
      face=dict(mouth='flat',mw=.7,look=(-.6,.1),brow=(1.2,1.4)) if g<BKU else dict(mouth='flat',mw=.7,look=(-.3,-.8),brow=(-.2,1.4)) if g<66 else dict(mouth='flat',mw=.8,look=(-.8,.2) if not see(72,78) else (-.4,-.8),brow=(-.6,1.6)) if g<AHA else dict(mouth='o',wide=.7,look=(-.4,-.8),brow=(1.9,1.8)) if g<AHA+12 else dict(mouth='grins' if g>=GRP else 'smirk',look=(-.6,.1) if g<GRP+12 else (0,0),brow=(-.2,1.6)),brv=[(3*i,-13*i,-3) for i in(1,2,3)])
    im=show(im,m,CR7,LK(pal=PALN,lw=5.4)); fx=Fx()
    if g<BKU+30 and (g%6)<2: s=CR7.pr(wp+V(0,14,0))[0]; [fx.ink([(s[0]+math.cos(a)*40,s[1]+math.sin(a)*40-30),(s[0]+math.cos(a)*66,s[1]+math.sin(a)*66-30)],np.array([5.,1.5]),'#fff0c0') for a in(-2.2,-1.57,-.9)]
    im=lay(im,fx); return gr(again(im,max(0,1-g/8.),(960,500)))
# ------------------------------------------------------------------ one, two
CR8A=Cam((14,118,300),(4,86,-60),50); CR8B=Cam((-46,112,120),(-18,96,-74),49)
def trseat(m,L,yaw,g,face,Rh=None,Lh=None,shk_=0.,hat=1,wind=0.,mw=1.,hea=(0,0,0),tag='tv',Rk='fist',Lk='fist'):
    f,R_=L['f'],L['R']; Rm=rot(yaw); kn=L['kn']; q=dict(root=tuple(f(0,64,-10)),pel=(yaw,-4,0),che=(yaw,2+4*shk_,3*shk_),hea=(yaw+hea[0],2+hea[1],hea[2]),Ra=tuple(f(-8,46,14)),La=tuple(f(8,46,14)),Rft=(yaw-10,-10,0),Lft=(yaw+10,-10,0),Rkn=(-.4,.7,.6),Lkn=(.4,.7,.6),Rh=tuple(Rh if Rh is not None else kn[0]+V(0,2,0)),Lh=tuple(Lh if Lh is not None else kn[1]+V(0,2,0)),Rk=Rk,Lk=Lk,Rf=tuple(Rm@V(.1,-.3,1)),Lf=tuple(Rm@V(-.1,-.3,1)),Rp=(0,-1,0),Lp=(0,-1,0),wind=wind,face=face,mw=mw,g=g,hat=hat); return trav(q,m,tag)[1]
def girlride(m,L,yaw,g,face,hea=(0,0,0),Rh=None,Lh=None,Rk='claw',Lk='claw',wnd=1.,lean=0.,**k):
    """on the runner, holding on to the chair"""
    f=L['f']; b=f(31,8,-16); Rm=rot(yaw); W=lambda v:tuple(Rm.T@(V(v)-V(b[0],0,b[2]))); w=lambda i,a=1.:math.sin(g*.9-i)*a
    G(m,b[0],b[2],yaw,root=(0,88+w(0,1.),0),pel=(0,6,0),che=(0,10+lean,6),hea=hea,Ra=(-6,24+b[1]*0,-4),La=(6,24,8),Rh=W(f(9,96,-26)) if Rh is None else W(Rh),Lh=W(f(22,62,4)) if Lh is None else W(Lh),Rk=Rk,Lk=Lk,Rf=(-.8,.1,.5),Lf=(-.6,-.5,.7),Rp=(0,-1,0),Lp=(0,-1,0),face=face,brv=[((3+3*wnd)*i+w(i,2),-(13-13*wnd)*i+4*wnd*i,-(3+9*wnd)*i+w(i+1,2)) for i in(1,2,3)],**k)
@shot('r8',142)
def r8(f):
    """it had been in there for quite some time"""
    g=two(f); POP,SUC,SIT,LEV,SNP,GO8=46,54,76,86,96,126; CR8=CR8A if g<SIT+2 else CR8B; im=hallw('or8' if g<SIT+2 else 'or8b',CR8,.66).copy(); m=Mod(); yw=MYW; act=sm((g-POP)/20.); vb=1.6*math.sin(g*2.4)*act*(g<GO8); spn=max(0,g-POP)**1.7*1.1
    st=sm((g-GO8)/5.) if g>=GO8 else 0; R0=rot(0,-4*math.sin(g*.9)*act*.6,2*math.sin(g*1.7)*act); L=tmach(m,V(MP)+V(vb,abs(vb)*.6,0),yw,g,spn,R0=R0,lev=(-.55*sm((g-LEV)/6.) if g<SNP else -.2,.3)); fn=L['f']
    if g>=SNP: pass
    # tug
    if g<SUC+2:
        pl=sm((g-6)/20.); jk=2.4*math.sin(g*1.7)*(14<=g<POP); T0=V(-34,0,40); G0=V(62+16*pl,0,46); q9=sm((g-POP)/5.); bk=V(-6,84,58); TR(m,T0[0]-6*q9,T0[2],34,'tv',g=g,mw=1.6,che=(10,-8*pl-10*q9,-6*pl),Lh=(34,82,28),Rh=(4,80,40),Lk='claw',Rk='claw',Lf=(-.6,.1,.6),Rf=(.6,.1,.6),Lp=(-.6,0,-.6),Rp=(.6,0,-.6),Ra=(-14,11,10),La=(12,11,-12),face=dict(eyes='zu',brow=(-1,1.6),mouth='flat') if g<POP else dict(look=(.4,.2),pin=1,brow=(2,2),mouth='o'))
        Rb=rot(20)@rot(0,40,0); openb(m,bk,Rb,.95,g,rib=0); gp=V(G0[0]-26,96+jk,58); 
        ps=lambda t:V(lp(tuple(bk+Rb@V(1,4,6)),tuple(gp),t))+V(0,-9*math.sin(math.pi*t)*(1-pl)+ (0 if g<POP else 26*math.sin(t*9+g)*q9),0)
        m.chain([ps(t) for t in np.linspace(0 if g<POP else .35*q9,1,9)],[1.8]*9,INKR,'rb','r',None,0,1,.35,(0,.2,1)); W=lambda v:tuple(rot(-50).T@(V(v)-G0))
        G(m,G0[0]+12*q9,G0[2],-50,root=(0,78-6*pl-10*q9,-10*pl-10*q9),pel=(0,-10*pl,0),che=(0,-22*pl+8-20*q9,0),hea=(0,16*pl,0),Ra=(-10,16,14),La=(12,16,2),Rft=(-10,-16*pl,0),Lft=(10,-16*pl,0),Rh=W(gp),Lh=W(gp+V(7,1,-2)),Rk='fist',Lk='fist',Rf=(0,-.2,1),Lf=(0,-.2,1),Rp=(1,0,0),Lp=(-1,0,0),face=dict(mouth='grit',mw=1.1,look=(0,-.2),brow=(-2,.6)) if g<POP else dict(mouth='o',wide=.9,pin=1,look=(-.2,0),brow=(1.9,1.8)),brv=[(-3*i,-12*i,-6*i) for i in(1,2,3)]); cat3(m,g,g,dict(open=.6 if g<POP else 1.,look=(.6,.2),pup=.5 if g<POP else .3),puff_=0) if 0 else cat(m,dict(o=(-128,0,84),yaw=30,k=1.08,g=g,tail=.6,puff=act,face=dict(open=.6 if g<POP else 1.,look=(.6,.2),pup=.5 if g<POP else .3)))
    else:                                                       # and all aboard
        e=[sm((g-SUC-a)/16.) for a in(0,3,6)]; done=g>=SIT
        if not done:
            c9=[V(lp(p,tuple(q),e_))+V(0,46*math.sin(math.pi*e_),0) for p,q,e_ in(((-40,60,40),fn(0,66,-8),e[0]),((74,84,46),fn(31,92,-16),e[1]),((-128,20,84),fn(0,68,10),e[2]))]; tw=1-e[0]
            Rm=rot(yw+300*tw*e[0]*2); o9=lambda x,y,z:tuple(c9[0]+Rm@V(x,y,z)); trav(dict(root=tuple(c9[0]),pel=(yw+300*tw,-30*tw,0),che=(yw+300*tw,-20*tw,0),hea=(yw+300*tw,0,0),Ra=o9(-14,-24,26),La=o9(14,-28,22),Rh=o9(-44,44,0),Lh=o9(44,40,0),Rk='open',Lk='open',Rf=tuple(Rm@V(-1,.6,0)),Lf=tuple(Rm@V(1,.6,0)),g=g,mw=2.4,wind=.6,face=dict(look=(0,.2),pin=1,brow=(2,2),mouth='o')),m)
            tw=1-e[1]; G(m,c9[1][0],c9[1][2],yw-240*tw,root=(0,c9[1][1],0),pel=(0,-16*tw,0),che=(0,-20*tw,10),Ra=(-10,c9[1][1]-66,20*tw),La=(10,c9[1][1]-70,-10*tw),Rh=(-42,c9[1][1]+44,8),Lh=(42,c9[1][1]+40,8),Rk='open',Lk='open',Rf=(-1,.6,0),Lf=(1,.6,0),face=dict(mouth='o',wide=1.,pin=1,look=(0,0),brow=(2.,2.)),brv=[(8*i,2*i,-8*i) for i in(1,2,3)]); cat(m,dict(o=tuple(c9[2]),yaw=yw+500*(1-e[2]),k=.95,g=g,puff=1,tail=1,face=dict(open=1.,pup=.2,look=(0,0),mouth='yowl')))
        else:
            q=sm((g-SIT)/5.); wn=min(1,(g-SIT)/14.); kn=L['kn'][0]; sn=g>=SNP; hp=V(lp(tuple(kn),tuple(fn(-16,94,30)),sm((g-SNP)/5.))) if sn else kn+V(0,2,0)
            trseat(m,L,yw,g,dict(look=(0,-.5),brow=(-1.2,1.),mouth='flat') if g<SNP else dict(look=(-.4,-.1),pin=1,brow=(1.9,1.9),mouth='o') if g<SNP+12 else dict(look=(0,.05),pin=1,brow=(2.2,2.),mouth='flat'),Rh=hp if g>=LEV-4 else None,shk_=vb*.5,wind=wn*.8,mw=2.,hea=(0,8 if g<SNP else 0,0))
            if sn: a=rot(yw)@rot(0,-10,20); m.cone(hp+a@V(0,-8,1),hp+a@V(0,16,1),1.7,1.5,BRSS,'lvb','s',None,0); m.ell(hp+a@V(0,19,1),a,(4.4,4.8,4.4),CRY,'lvb','k',None,0)
            girlride(m,L,yw-6,g,dict(mouth='flat',mw=.8,look=(-.4,-.3),brow=(.6,1.6)) if g<SNP else dict(mouth='o',wide=.9,pin=1,look=(-.7,-.2),brow=(2.,1.8)) if g<SNP+14 else dict(mouth='schrei',mw=1.1,wide=1.,pin=1,look=(0,0),brow=(2.,2.)),hea=(-14 if g<SNP+14 else 0,0,0),wnd=wn)
            cat(m,dict(o=tuple(fn(0,62,9)),yaw=yw,k=.80,g=g,puff=1.,tail=1,ear=.5,face=dict(open=1.,pup=.22,look=(-.3,.3) if g<SNP+14 else (0,0),mouth='yowl' if g>=SNP+14 else 'cat')))
    if st>0:
        mm=show(np.zeros((H,W,3),np.uint8)+np.array(PALN[TWD][0] if 0 else (0,0,0),np.uint8),m,CR8,LK(pal=PALN,ground=None,lw=4.8)) if 0 else None
    im=show(im,m,CR8,LK(pal=PALN,lw=4.9)); fx=Fx(); s=CR8.pr(L['wheel'])[0]
    if g>=POP: 
        n=int(20*act); [fx.ink([(s[0]+math.cos(a)*r1,s[1]+math.sin(a)*r1*.8),(s[0]+math.cos(a+.25)*(r1-90),s[1]+math.sin(a+.25)*(r1-90)*.8),(s[0]+math.cos(a+.5)*(r1-170),s[1]+math.sin(a+.5)*(r1-170)*.8)],np.array([1.,5.,1.]),'#c8f4ff') for j in range(n) for a,r1 in((j*2.4,300+((j*137-g*46)%900)),)]
        [ (lambda b,c,an:fx.poly([(b+math.cos(an+q)*r_*c,(200+((j*173+g*9)%760))+math.sin(an+q)*r_*c) for q,r_ in((.6,30),(2.5,30),(3.7,30),(5.7,30))],'#fbf4e2'))(200+((j*311+g*(23+j%5*4))%1700),1.+.3*(j%3),g*.3+j) for j in range(int(9*act)) if abs(200+((j*311+g*(23+j%5*4))%1700)-960)>330 or CR8 is CR8A]
    boom_(fx,CR8,(28,100,58),g-POP,1.); boom_(fx,CR8,tuple(L['kn'][0]),g-SNP,.6); im=lay(im,fx); im=glow(im,s[0],s[1],260+(300 if CR8 is CR8A else 120)*act,'#a8f0ff',.14+(.34 if CR8 is CR8A else .12)*act)
    if g>=GO8-4: im=wash(im,sm((g-GO8+4)/12.),(236,252,255))
    sh=shake(f,POP,10,8); return gr(im,(sh[0]+vb*2*(g>SIT),sh[1]))
# ------------------------------------------------------------------ backwards
from odwater import boat
CR9=Cam((-40,112,150),(-18,96,-74),50)
TINT9=((1.,1.,1.),(1.16,1.02,.80),(.86,.98,1.22),(1.12,.94,1.02),(.94,1.10,.92))
