"""OVERDUE 1: ninety-nine years late"""
from odsets import *
from anim import drop,rays
from ep6 import _bg
WO={}
def shot(name,n):
    def d(fn): WO[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
LK=lambda **k: LL(nosh=NRM,norim=NRM,**k)
def sm(u): u=max(0.,min(1.,u)); return u*u*(3-2*u)
def bl(u): return max(0.,min(1.,u))
def G(m,x,z,yaw=0,tag='',**p): return girl(gplace(p,x,z,yaw),m,tag)
def brw(g,back=1.,up=0.,L=44,sp=.6,amp=1.):
    """the braid on the wind: straight out behind, waving"""
    return [(4*amp*math.sin(g*sp-i*1.1)*i/2,(-L*.30*(1-back)+up*8-3*(1-back)*i)*1.0*i/2+5*amp*math.sin(g*sp*1.3-i*1.2)*i/2,-(L*back+8*(1-back))*i/4*1.0) for i in(1,2,3,4)]
def bk9(m,p,R,c,k=1.,tag='b9'): m.box(p,R,(11*k,14*k,3.4*k),1*k,c,tag,'c',None,0); m.box(V(p)+R@V(1.6,0,0)*k,R,(10.4*k,13*k,2.6*k),.6*k,CRD,tag,'p',None,0)
def arc(a,b,t,h): a,b=V(a),V(b); p=a+(b-a)*t; p[1]+=4*h*t*(1-t); return p
def dusty(fx,cam,p,t,k=1.,n=9,seed=0,c=('#d8c8c0','#9a86a0')):
    """a cloud leaving p"""
    if not 0<=t<1: return
    rng=np.random.default_rng(abs(int(seed))); s,_,z=cam.pr(V(p)[None]) if 0 else (cam.pr(V(p))[0],0,0); L=[]
    for i in range(n): a=i/n*6.283+rng.uniform(-.3,.3); d=(60+190*(1-(1-t)**2.4))*rng.uniform(.6,1.1)*k; L.append((s[0]+math.cos(a)*d*1.3,s[1]+math.sin(a)*d*.55-60*t*k,(20+44*rng.random())*k*(1-t)**.7*min(1,t*6+.3)))
    puffs(fx,[l for l in L if l[2]>4],c)
def streaks(fx,g,ang=0.,n=16,c='#ffe8c0',a=70,seed=0,L=(200,700)):
    rng=np.random.default_rng(seed+int(g)//2)
    for _ in range(n): x=rng.uniform(-100,W); y=rng.uniform(0,H); l=rng.uniform(*L); fx.ink([(x,y),(x+l*.5*math.cos(ang),y+l*.5*math.sin(ang)),(x+l*math.cos(ang),y+l*math.sin(ang))],np.array([.5,rng.uniform(2,6),.5]),c,a)
def pushpose(g,sp=20.,lean=20,fast=1.):
    """on wheels: one leg pushes out behind while the other one rolls"""
    u=(g/sp)%1.; s=math.sin(u*6.283); a=max(0,s); b=max(0,-s); dy=-3*abs(s)
    return dict(root=(5*s*.6,79+dy,-6),pel=(0,lean*.7,-3*s),che=(6*s,lean,2*s),hea=(-3*s,-lean*.55,0),Ra=(-8-15*a,15+26*a**1.3,2-44*a),La=(8+15*b,15+26*b**1.3,2-44*b),Rft=(-10-14*a,34*a,0),Lft=(10+14*b,34*b,0),brv=brw(g,.55+.4*fast,.5),sk=(0,2,-6*fast),lag=(0,1.5,-3*fast))
HDL=lambda s:(s*12,94,29)
# ------------------------------------------------------------------ after closing
CAM1=Cam((64,54,420),(-4,126,-140),45)
@shot('v1',112)
def v1(f):
    """down the long hall comes the night shift"""
    g=two(f); im=bg('od1',olib,CAM1); z=-860+10.7*g+1.9*max(0,g-92)**1.7; x=-6+26*math.sin(g*.055); yw=180+7*math.cos(g*.055); m=Mod()
    trolley(m,(x,0,z),yw,1.,0,g,2); cat(m,dict(o=(x+1,82+24*0,z+14),yaw=4,g=g,k=1.0,face=dict(open=.5,look=(0,0)),hea=(8*math.sin(g*.07),0,0),tail=.4+.2*math.sin(g*.2)))
    T=[(16,-1,190,-560,INKR),(34,1,140,-370,LMPG),(52,-1,120,-180,GLB),(68,1,180,-20,BLT)]; q=pushpose(g,22,16); arm=0; sd=1
    for t0,s,y,zs,c in T:
        if t0-7<=g<t0+7: arm=sm((g-t0+7)/6.) if g<t0 else 1-sm((g-t0)/7.); sd=s
        if t0<=g<t0+9: u=(g-t0)/9.; p=arc((x+s*40,140,z-60),(s*278,y,zs+30),u,26); bk9(m,p,rot(s*90*u+200*(1-u),0,360*(1-u)*1.5),c,1.1)
    q.update(Rh=(-12,95,28),Lh=(12,95,28),Rk='fist',Lk='fist',Rf=(0,.2,1),Lf=(0,.2,1),face=dict(mouth='smirk',look=(.8*(-sd)*arm,.1),brow=(0,.3)))
    if arm: S='L' if sd>0 else 'R'; q[S+'h']=(sd*lp((14,96),(52,146),arm)[0] if 0 else sd*(14+40*arm),96+50*arm,28-16*arm); q[S+'k']='open'; q[S+'f']=(sd*.8,.6,.1); q['hea']=(sd*46*arm,-8,0)
    G(m,x-2,z-64,8*math.cos(g*.055),**q); im=show(im,m,CAM1,LK(lw=4.6 if z<200 else 5.0)) if z<330 else im; fx=Fx()
    for t0,s,y,zs,c in T:
        if t0+9<=g<t0+19: p=CAM1.pr(V(s*284,y,zs+30))[0]; dusty(fx,CAM1,(s*280,y,zs+30),(g-t0-9)/10.,.34*(1+(zs+900)/900.),7,t0); glint(fx,p,60*(1-(g-t0-9)/10.))
    if g>94: streaks(fx,g,math.radians(70),14,a=90)
    return gr(lay(im,fx),shake(f,94,10,14))
# ------------------------------------------------------------------ she can do it without looking
def side(zc,y=120,x=-196,fov=48,look=(0,0),roll=0): return Cam((x,y,zc),(290,y+look[1],zc+look[0]),fov,roll=roll)
@shot('v2',150)
def v2(f):
    """along the shelves"""
    g=f; z0=-900+8.6*g; cam=side(z0,118); im=olib(cam); m=Mod(); q=pushpose(g,24,14,.8); spin=g*38; a=0
    q.update(Rh=(-12,95,28),Lh=(12,95,28),Rk='fist',Lk='fist',Rf=(0,.2,1),Lf=(0,.2,1),face=dict(mouth='smirk',look=(0,0),brow=(0,.3)))
    if g<34:                                                      # one behind her back
        a=sm((g-4)/9.)*(1-sm((g-24)/8.)); q['Lh']=lp((12,95,28),(30,118,-22),a); q['Lf']=(.5,.4,-.8); q['Lk']='open'; q['hea']=(-24*a,-6,0); q['face']=dict(mouth='smirk',open=1-.75*a,look=(0,0),brow=(.2,.6)); q['che']=(20*a,12,0)
        if g<16: P=V(24,120,z0+26-46*a); bk9(m,V(4+30*a,124+2*a,z0+30-60*a),rot(90,0,20*a),INKR,.9)
        elif g<27: u=(g-16)/11.; bk9(m,arc((34,126,z0-30),(280,186,z0+20),u,30),rot(90,0,540*u),INKR,.9)
    elif g>=44:                                                   # one on a fingertip
        up=sm((g-44)/10.); out=sm((g-108)/6.); q['Rh']=lp((-12,95,28),(-26,150,16),up); q['Rf']=(0,1,.05); q['Rk']='point'; q['Rp']=(0,0,1); q['hea']=(-20*up*(1-out),-18*up,0); q['face']=dict(mouth='smirk' if g<106 else 'grins',look=(-.4,.8*up*(1-out)),brow=(.6,.9)); q['Rel']=(-1,-.4,.2)
        if out: q['Rh']=lp((-26,150,16),(30,132,34),out)
        tip=V(-26,150,16)*up+V(-12,95,28)*(1-up)+V(0,17,0)
        if 50<=g<108: bk9(m,V(tip[0],tip[1]+13+1.5*math.sin(g*1.1),z0+tip[2]),rot(spin,0,6*math.sin(g*.5)),BLT,1.)
        elif 108<=g<118: u=(g-108)/10.; bk9(m,arc((tip[0],tip[1]+13,z0+tip[2]),(280,150,z0+104),u,26),rot(90+720*(1-u),0,0),BLT,1.)
    zt=z0+64; trolley(m,(0,0,zt),180,1.,0,g,1); by=1.4*abs(math.sin(g*.5)); lk=(-.9,.2) if g<30 else (-1,.7) if 56<=g<110 else (.7,0) if 110<=g<124 else (0,0); cat(m,dict(o=(0,82+by,zt+4),yaw=-70,g=g,face=dict(open=.5 if g<44 or g>126 else .85,look=lk,pup=.45 if g<50 or g>124 else .8),hea=(14 if 50<=g<112 else 0,8 if 50<=g<112 else 0,0),tail=.5+.2*math.sin(g*.2)))
    G(m,-2,z0,0,**q); im=show(im,m,cam,LK(lw=4.8)); fx=Fx()
    for t0,pz,y in((27,20,186),(118,104,150)):
        if t0<=g<t0+12: zz=pz-900+8.6*(t0-(11 if t0==27 else 10)); dusty(fx,cam,(284,y,zz),(g-t0)/12.,.5,7,t0); glint(fx,cam.pr(V(284,y,zz))[0],70*(1-(g-t0)/12.))
    return gr(lay(im,fx))
# ------------------------------------------------------------------ something comes home
CAM3=Cam((-84,168,150),(-88,172,-200),50)
BKP=V(-138,97,-150)
def dtop(im,m,cam,**k): return show(im,m,cam,LK(ground=97.3,**k))
def lampdesk(m): lampg(m,(50,97,-158),rot(-8),1.1)
def cob(fx,cam,o,R,a=1.):
    """what ninety-nine years leave on a book"""
    f=lambda x,y,z:cam.pr(V(o)+R@V(x,y,z))[0]; c='#f2ecf4'
    for A,B in(((0,11.6,-15),(22,11.6,-6)),((0,11.6,-15),(14,11.6,15)),((0,11.6,-15),(22,11.6,8)),((22,11.6,15),(6,11.6,15)),((22,11.6,15),(22,11.6,2)),((22,11.6,15),(10,11.6,4))): fx.ink([tuple(f(*A)),tuple((f(*A)+f(*B))/2+[0,3]),tuple(f(*B))],1.6,c,int(210*a))
    for r in(.35,.6,.85): fx.ink([tuple(f(22*r*q,11.6,-15+30*r*(1-q))) for q in(0,.25,.5,.75,1.)],1.4,c,int(190*a))
@shot('v3',132)
def v3(f):
    """two minutes to twelve"""
    g=two(f); im=bg('od3w%d'%(g>=90),lambda c:odesk(c,2.2 if g<90 else 1.,top=0),CAM3); hit=36; m=Mod(); x=keys(g,[(66,330),(92,-78,'out')]); st=sm((g-86)/8.)*(1-sm((g-96)/10.))
    if g>=64:
        q=dict(root=(0,82-3*st,0),pel=(0,-6*st,0),che=(0,-10*st,8*st),hea=(-40 if g<100 else -26,8 if g>=100 else 0,0),face=dict(look=(-.7,-.3 if g>=100 else 0),mouth='flat' if g<104 else 'o',wide=.5 if g>=104 else 0,brow=(.3,.8)),Rh=(-34-14*st,92+34*st,16),Lh=(34+14*st,92+40*st,10),Rk='open' if g<100 else 'relax',Lk='open' if g<100 else 'relax',brv=[(8*bl(1-(g-70)/40.)*i+16*st*i*-1*0,-13*i,-3) for i in(1,2,3)])
        if g>=100: l=sm((g-100)/8.); q.update(che=(-8*l,20*l,0),Rh=lp((-34,92,16),(-34,99,34),l),Lh=lp((34,92,10),(24,99,34),l),Rk='relax',Lk='relax',Rf=(-.3,-.2,1),Lf=(.3,-.2,1),Rp=(0,-1,0),Lp=(0,-1,0))
        G(m,x,-226,0,**q); im=show(im,m,CAM3,LK())
    im=odtop(im,CAM3); m=Mod(); lampdesk(m); j=0; cy=0
    if g>=hit: u=(g-hit)/16.; cy=4*46*u*(1-u) if u<1 else 0
    aw=g>=hit; cat(m,dict(o=(10,97+max(0,cy),-146),yaw=-16,g=g,sq=1. if not aw else (1.12 if cy>4 else 1-.22*math.exp(-(g-hit-16)/3.) if g>=hit+16 else .9),puff=1. if hit<=g<hit+44 else 0,ear=.8 if hit<=g<hit+30 else 0,face=dict(open=.0) if not aw else dict(open=1.,pup=.22 if g<hit+34 else .6,look=(-.9,-.2),mouth='yowl' if g<hit+16 else 'cat',brow=-1.2 if g<hit+20 else None),hea=(0,-14,0) if not aw else (-30,0,0)))
    if 12<=g:
        s0=V(-170,212,-262)
        if g<24: u=sm((g-12)/12.); p=s0+V(0,-3*u,26*u); k=.42+.36*u; R_=rot(0,10*u,0)
        elif g<hit: u=(g-24)/(hit-24.); p=lp(s0+V(0,-3,26),BKP,u); p=(p[0],p[1]+30*math.sin(u*3.14)*.4-0*u,p[2]); k=.78+.22*u; R_=rot(12*u,10+0*u,360*u*.0+40*math.sin(u*3.14))
        else: b=bl((g-hit)/7.); p=BKP+V(0,16*b*(1-b),0); k=1.; R_=rot(12,0,10*math.sin(b*3.14))
        tome(m,p,R_@rot(90,0,0)@rot(-90,0,0),0,k*1.25)
    im=dtop(im,m,CAM3); fx=Fx(); im=lay(im,fx); fx=Fx()
    if g>=hit: dusty(fx,CAM3,BKP,(g-hit)/26.,1.5,13,3); cob(fx,CAM3,BKP,rot(12)*1.25)
    p=CAM3.pr(V(50,132,-158))[0]; im=glow(lay(im,fx),p[0],p[1],420,'#ffd084',.26); return gr(im,shake(f,hit,16,12))
# ------------------------------------------------------------------ dust
CAM4=Cam((-112,146,28),(-112,134,-200),44)
def handson(q,l=1.,w=34): q.update(Rh=(-w,99,34),Lh=(w,99,34),Rk='relax',Lk='relax',Rf=(-.3,-.2,1),Lf=(.3,-.2,1),Rp=(0,-1,0),Lp=(0,-1,0)); return q
@shot('v4',150)
def v4(f):
    """she blows. it lands on somebody"""
    g=two(f); im=bg('od4w',lambda c:odesk(c,1.,top=0),CAM4); m=Mod(); inh=sm((g-16)/14.)*(1-sm((g-32)/3.)); bw=32<=g<56; back=sm((g-96)/4.)
    q=handson(dict(root=(0,82,0),che=(-14,26-22*inh+10*bw,0),hea=(8 if not bw else 26,6+10*inh,0),brv=[(3*i,-13*i,-3) for i in(1,2,3)],face=dict(mouth='flat',look=(.1,-.8))))
    if inh>.1 : q['face']=dict(mouth='voll' if g>26 else 'o',look=(.2,-.6),brow=(.6,1.))
    if bw: q['face']=dict(mouth='o',mw=.8,open=.35,look=(.5,-.5),brow=(-.4,.6))
    if 56<=g<96: q['hea']=(24,4,0); q['face']=dict(mouth='flat' if g<72 else 'zunge' if 0 else 'grit',mw=.7,look=(.8,-.1),open=1.,brow=(1.2 if g>=72 else .4,.6),wide=.3)
    if g>=96: q['che']=(-4,-12*back*(1-.4*sm((g-104)/10.)),0); q['hea']=(4,-10+12*sm((g-108)/8.),0); q['face']=dict(dust=1 if g<126 else 2,mouth='flat',look=(0,0),brow=(0,.2),open=1.); q.update(Rh=(-34,120+10*back,20),Lh=(34,120+10*back,20),Rk='open',Lk='open',Rf=(-.4,1,.2),Lf=(.4,1,.2)) if g<108 else None
    if g>=114: a=sm((g-114)/6.); w=math.sin(g*1.2)*3 if g<126 else 0; q.update(Rh=lp((-34,99,34),(-15+w,136,30),a),Rk='point',Rf=(.45,.8,.1),Rp=(0,0,-1),Lh=lp((34,99,34),(15+w,136,30),a),Lk='point',Lf=(-.45,.8,.1),Lp=(0,0,-1),Rel=(-1,-.6,.1),Lel=(1,-.6,.1)) if g<130 else None
    G(m,-122,-226,0,**q); im=show(im,m,CAM4,LK(lw=5.)); im=odtop(im,CAM4); m=Mod(); R_=rot(12)*1.25; d_=bl((g-34)/12.); tome(m,BKP,rot(12),0,1.25)
    # the cat, and what comes to him
    gr_=sm((g-44)/6.)*(1-sm((g-95)/2.)); sn=0; 
    if 60<=g<94: sn=sm((g-60)/30.)
    cy=0; Q=dict(o=(-44,97,-138),yaw=-26,g=g,face=dict(open=.5,look=(-.9,-.2)),hea=(-14,0,0))
    if 40<=g<60: Q.update(face=dict(open=.0 if g>=44 else 1.,pup=.3),hea=(-10,-6,0),sq=.94)
    if 60<=g<94: p=math.sin((g-60)*.42); Q.update(face=dict(open=.0 if p>0 else .6,pup=.2,look=(0,.6),mouth='o' if 0 else 'yowl' if g>80 else 'cat'),hea=(-14,-10-26*sn+5*p,0),sq=1+.14*sn+.03*p,puff=.8*sn,ear=.5*sn)
    if 94<=g<106: u=(g-94)/12.; cy=60*u*(1-u); Q.update(hea=(-14,30*(1-u),0),sq=.74+.3*u,puff=1.,ear=1.,face=dict(open=0,mouth='yowl'))
    if g>=106: Q.update(hea=(-30,0,0),face=dict(open=.62 if not 118<=g<121 else 0,look=(-.8,.1),pup=.5))
    Q['o']=(-44,97+cy,-138); cat(m,Q); im=dtop(im,m,CAM4)
    if gr_>.05: s_=CAM4.pr(V(-44,122,-128))[0]; im=glow(im,s_[0],s_[1],260,'#d8c8c0',.14*gr_)
    fx=Fx()
    if g<34 or d_<1: cob(fx,CAM4,BKP+V(26,10,26)*d_*2,R_,1-d_)
    if 32<=g<62:                                                 # the cloud goes from the book to the cat
        L=[]; rng=np.random.default_rng(4); A=CAM4.pr(BKP+V(12,14,0))[0]; B=CAM4.pr(V(-40,126,-126))[0]
        for i in range(16): t0=32+i*.7; u=(g-t0)/16.; 0<=u<1 and L.append((*(A+(B-A)*(1-(1-u)**2)+[rng.uniform(-60,60),rng.uniform(-70,40)-60*math.sin(u*3)]),(22+46*rng.random())*math.sin(math.pi*min(1,u*.9+.1))))
        puffs(fx,[l for l in L if l[2]>5],('#d8c8c0','#9a86a0'))
    if 94<=g<112:
        L=[]; rng=np.random.default_rng(6); A=CAM4.pr(V(-52,128,-118))[0]; B=CAM4.pr(V(-124,152,-190))[0]
        for i in range(18): u=(g-94-i*.25)/14.; 0<=u<1 and L.append((*(A+(B-A)*(1-(1-u)**2.4)*rng.uniform(.8,1.3)+[rng.uniform(-90,90)*u,rng.uniform(-90,90)*u]),(30+50*rng.random())*math.sin(math.pi*min(1,u*.8+.2))))
        puffs(fx,[l for l in L if l[2]>5],('#d8c8c0','#9a86a0')); g<98 and ploing(fx,A[0],A[1],150,11,9)
    return gr(lay(im,fx),shake(f,94,20,10))
# ------------------------------------------------------------------ the picture
INKP={}
def inkpal():
    if not INKP:
        for k,(a,b,c) in PALN.items():
            L=sum(int(a[i:i+2],16)*w for i,w in((1,.3),(3,.59),(5,.11)))/255; A,B=(('#efe0c0','#c8b490') if L>.62 else ('#c8b490','#8f7a62') if L>.36 else ('#75624f','#44363a')); INKP[k]=(A,B,None)
        for k in(GHO,GHOD,EYG): INKP[k]=('#efe0c0','#d8c6a2',None)
        INKP[CRD]=('#fbf6ea','#d8c8b8',None)
    return INKP
def plate(head=0,glowk=0.,g=0,hole=1,pat=None):
    """the open book, from above. head: 0 cut out, 1 there again"""
    key='plate%d%d'%(head,hole)
    if key not in _bg:
        P=Pt(W,H,470); rng=np.random.default_rng(3); P.fill(R(0,0,W,H),'#3f8a6a','#2a5e54',tex=.08); P.fill(R(150,60,1620,980),'#a82c38','#6e1c34',tex=.05,line=7); [P.fill(R(960+s*(20+j*5)-(780 if s<0 else 0),92-j*2,780,916),'#d8c8ac','#a8967e',line=2.5) for s in(-1,1) for j in(4,3,2,1)]
        for s in(-1,1): P.fill(R(960 if s>0 else 176,88,784,916),'#efe2c4','#d8c4a0',tex=.09,line=4); P.air(960+s*30,540,120,520,'#7a5a44',.42)
        for _ in range(26): x=rng.uniform(190,1730); y=rng.uniform(100,990); P.fill(ring_(x,y,rng.uniform(3,15),9),'#b89a70',a=.25)
        # left: the pocket, the card, the one stamp on it
        P.fill(R(330,330,440,330),'#fbf4e2','#dccab0',tex=.05,line=4); [P.line([(350,404+i*40),(750,404+i*40)],2.5,'#8aa4b8') for i in range(6)]; P.line([(560,350),(560,640)],2.5,'#c88a8a')
        P.fill([(384,372),(520,366),(521,398),(385,404)],'#b8505a',a=.55); P.fill([(392,378),(513,373),(514,392),(393,397)],'#fbf4e2'); [P.fill(R(402+i*18,381-i*.7,9,11),'#b8505a',a=.6) for i in range(6)]
        P.fill([(290,560,1),(810,560,1),(810,900,1),(290,900,1)],'#d8b888','#b08a60',tex=.08,line=5); P.fill([(290,560),(550,640),(810,560),(810,572),(550,654),(290,572)],'#b08a60',line=3)
        im=P.out()[:,:,:3].copy()
        # right: the engraving
        x0,y0,x1,y1=1010,140,1700,950; Q=Pt(x1-x0,y1-y0,471); w,h=x1-x0,y1-y0; Q.fill(R(0,0,w,h),'#e6d6b2','#cbb48a',tex=.08); Q.fill(ring_(w*.70,h*.22,92,30),'#f6ecd2',line=3); [Q.line([(rng.uniform(0,w*.8),y),(rng.uniform(w*.2,w),y+rng.uniform(-3,3))],1.6,'#8f7a62') for y in np.linspace(20,h*.52,46)]
        Q.fill([(0,h*.60,1),(w*.3,h*.56),(w*.7,h*.62),(w,h*.55,1),(w,h,1),(0,h,1)],'#b39c78','#8a745c',tex=.06,line=3); Q.fill([(w*.02,h,1),(w*.06,h*.6),(w*.02,h*.2),(w*.10,h*.05),(w*.11,h*.3),(w*.24,h*.16),(w*.13,h*.42),(w*.15,h*.7),(w*.20,h,1)],'#6a5648','#44363a',tex=.05,line=4); Q.fill([(w*.84,h*.62,1),(w*.84,h*.44,1),(w*.90,h*.36,1),(w*.96,h*.44,1),(w*.96,h*.62,1)],'#8a745c','#5a4840',line=3)
        [Q.line([(x,h*(.72+.26*rng.random())),(x+rng.uniform(20,70),h*(.72+.26*rng.random()))],1.6,'#6a5648') for x in rng.uniform(0,w*.9,50)]; im[y0:y1,x0:x1]=Q.out()[:,:,:3]
        cam=Cam((0,150,620),(0,150,0),44,shift=(395,30)); m=Mod(); hp=dict(o=(-18,-10,0),yaw=64,pit=34,F=[(-12,96,112,40),(12,120,96,60),(-13,0,-44,0),(13,0,-62,0)],neck=16,head=-6,g=5,tail=.6)
        _,r_=mounted(m,hp,dict(fire=0 if hole or head else 1,lean=2,Rh=lambda w_:w_(-30,86,30) if not head else w_(-52,86,-18),Rk='open',Rf=(.2,1,.2),rein=0)); nk=r_['neck']; r_['hatp']=_[ 'seat']+rot(64,2,0)@V(-52,86,-18)+V(0,16,0)
        if head: cardhead(m,V(nk)+V(0,2,3),rot(26,0,-6),1.5); tric(m,r_['hatp'],rot(30,10,24),1.4)
        im=show(im,m,cam,LL(pal=inkpal(),lw=4.4,ground=-10.,light=(-.3,.8,.6))); s=cam.pr(V(nk)+V(2,26,0))[0]
        if hole and not head:                                      # somebody was here with scissors
            fx=Fx(); E=[(s[0]+math.cos(a)*(54+5*math.sin(a*5)),s[1]+math.sin(a)*(62+4*math.cos(a*4))) for a in np.linspace(0,6.283,15)[:-1]]; fx.poly(E,'#5a4438'); E2=[(x+5,y+9) for x,y in E]; im=lay(im,fx); M=np.zeros((H,W),np.uint8); cv2.fillPoly(M,[np.int32([[x*16,y*16] for x,y in E])],255,cv2.LINE_AA,4); I=np.zeros((H,W),np.uint8); cv2.fillPoly(I,[np.int32([[x*16,y*16] for x,y in E2])],255,cv2.LINE_AA,4); I=cv2.min(I,M)[...,None]/255.; nx=np.full((H,W,3),(226,208,174),np.float32)
            for y in range(int(s[1])-90,int(s[1])+90,17): nx[y:y+5,:,:]=(120,96,90)
            for x in range(int(s[0])-90,int(s[0])+90,47): nx[:,x:x+9]=(226,208,174)
            im=(im*(1-I)+nx*I).astype(np.uint8); fx=Fx(); fx.ink([*E,E[0]],np.full(15,3.),INK9); im=lay(im,fx)
        fx=Fx(); [fx.ink([(a,b),((a+c)/2,(b+d)/2),(c,d)],np.array([5.,5.,5.]),'#4a3a3c') for a,b,c,d in((x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0))]; _bg[key]=lay(im,fx); _bg[key+'s']=s
    im=_bg[key].copy(); s=_bg[key+'s']
    if glowk>0: im=glow(im,s[0],s[1]+20,430,'#5fe39a',.62*glowk)
    return im,s
@shot('v5',84)
def v5(f):
    """a very old loan. and a hole"""
    g=two(f); u=bl((g-44)/36.); im,s=plate(0,(u**1.5)*(.94+.05*math.sin(g*.5)),g); fx=Fx()
    if g<16: t=bl(g/9.); x=1760-1610*0-(1760+500)*0; 
    if g<12:                                                       # the lid goes over
        t=g/12.; a=math.cos(t*3.14159); k=1+.25*math.sin(t*3.14159); X=960+800*a; c='#a82c38' if a>0 else '#efe2c4'; fx.poly([(960,70),(X,540-480*k),(X,540+480*k),(960,1010)],c); fx.ink([(960,70),(X,540-480*k),(X,540+480*k),(960,1010)],6)
    if u>0:
        rng=np.random.default_rng(9)
        for i in range(26): a=rng.uniform(0,6.28); d=(60+(g*13+rng.uniform(0,500))%520); r_=rng.uniform(3,9)*u*(1-d/600.); r_>1 and fx.blob([(s[0]+math.cos(a)*d+math.cos(b)*r_,s[1]+math.sin(a)*d*.8-u*40+math.sin(b)*r_*1.6) for b in np.linspace(0,6.283,7)[:-1]],'#c8ffd8')
    im=lay(im,fx); k=1.+.05*E_('io',f/84.); o=cv2.warpAffine(im,np.float32([[k,0,960*(1-k)],[0,k,s[1]*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR); return gr(o,shake(f,48,8+10*u,40) if g>=48 else (0,0))
# ------------------------------------------------------------------ twelve
PALD=tint(PALO,(.80,.86,1.06),(.62,.68,1.0))
for k in(GHO,GHOD,EYG): PALD[k]=ODP2[k]
LD=lambda **k: LK(pal=PALD,**k)
def dark9(cam): return olib(cam,.66,0,1.1)
def papers(fx,cam,src,g,n=18,seed=0,k=1.,up=1.,sp=1.):
    """loose leaves. g frames since they left"""
    rng=np.random.default_rng(seed)
    for i in range(n):
        a=rng.uniform(0,6.283); v=rng.uniform(4,15)*sp; b=g-rng.uniform(0,8)
        if b<0 or b>34+rng.uniform(0,20): continue
        p=V(src)+V(math.cos(a)*v,rng.uniform(4,14)*up,math.sin(a)*v*.8)*(9*(1-math.exp(-b/9.)))+V(6*math.sin(b*.3+i),-.06*b*b,0); s,z,_=cam.pr(p[None]) if 0 else (cam.pr(p)[0],0,0); d=(p-cam.p)@cam.f
        if d<30: continue
        q=cam.F/d*k*rng.uniform(7,11); t=b*rng.uniform(.18,.34)+i; c_,s_=math.cos(t),math.sin(t*1.3); P=[(s[0]+q*(x*c_-y*.35*s_),s[1]+q*(y*(.35+.65*abs(s_))+x*s_*.6)) for x,y in((-1,-1.35),(1,-1.35),(1,1.35),(-1,1.35))]; fx.poly(P,'#f4e8cc' if s_>0 else '#cdb99a'); fx.ink([*P,P[0]],3.)
def leapF(u):
    """over something: fore tucked then reaching, hind stretched then gathered"""
    a=sm(u); return [(-12,lp((60,0,0),(18,0,0),a)[0],lp((92,0,0),(112,0,0),a)[0],lp((80,0,0),(-10,0,0),a)[0]),(12,lp((84,0,0),(34,0,0),a)[0],lp((104,0,0),(120,0,0),a)[0],lp((95,0,0),(-10,0,0),a)[0]),(-13,lp((26,0,0),(62,0,0),a)[0],lp((-128,0,0),(-40,0,0),a)[0],60),(13,lp((40,0,0),(78,0,0),a)[0],lp((-120,0,0),(-52,0,0),a)[0],60)]
CAM6=Cam((-66,122,196),(-72,186,-220),57)
@shot('v6',122)
def v6(f):
    """out he comes"""
    g=two(f); T0=34; on=sm((g-4)/22.); im=bg('od6w%d'%(g>=T0),lambda c:odesk(c,0.,1. if g<T0 else .74,top=0),CAM6); pl=PALN if g<T0 else PALD; m=Mod(); u=(g-T0)/26.; fall=bl((g-T0+2)/8.)
    tr=2.2*math.sin(g*2.1)*on
    if fall<1: q=handson(dict(root=(0,82+30*fall*(1-fall)-50*fall,-4*fall),che=(0,8-34*fall,0),hea=(-6,4-20*fall,0),brv=[(3*i,-10*i,-6*on*i) for i in(1,2,3)],face=dict(mouth='o' if fall<=0 else 'schrei',look=(-.1,-.5),brow=(1.6,1.),wide=.6))); q.update(Rh=(-46,120+40*fall,30),Lh=(46,120+40*fall,30),Rk='open',Lk='open',Rf=(-.3,1,.2),Lf=(.3,1,.2)) if g>=18 else None; G(m,-130,-228,0,**q)
    elif g>=84: a=sm((g-84)/6.); q=handson(dict(root=(0,34+44*a,0),che=(0,12,0),hea=(-20,-4,0),brv=[(-10*i,8*i,-3) for i in(1,2,3)],face=dict(mouth='o',look=(-.7,.2),brow=(1.4,1.2),wide=.7,dust=0)),a); q.update(Rh=(-34,60+39*a,34),Lh=(34,60+39*a,34)); G(m,-130,-226,0,**q)
    im=show(im,m,CAM6,LK(pal=pl)) if m.P else im; im=odtop(im,CAM6,dk=1. if g<T0 else .76); m=Mod()
    lampdesk(m) if g<T0 else lampg(m,(50,97,-158),rot(-8),1.1,0); tome(m,BKP+V(tr,0,0),rot(12+tr),1.,1.25); c9=bl((g-T0)/10.); cat(m,dict(o=(4+22*sm((g-14)/10.),97+(40*4*c9*(1-c9) if g>=T0 else 0),-140),yaw=-20,g=g,puff=on,ear=on,sq=1-.18*on+.3*c9*(1-c9)*4,face=dict(open=1.,pup=.8-.55*on,look=(-.9,-.1) if g<T0+12 else (0,.4) if g<84 else (-.8,0),mouth='cat' if g<T0 or g>76 else 'yowl'),hea=(-26,0,0))); im=show(im,m,CAM6,LK(pal=pl,ground=97.3))
    b=CAM6.pr(BKP+V(4,4,0))[0]; a=on*(1-sm((g-T0-26)/16.))
    if a>.02:                                                   # the light stands up out of the page
        z=np.zeros((H,W,3),np.uint8); w=110+260*sm((g-20)/16.); fl=.95+.03*math.sin(g*.5); cv2.fillPoly(z,[np.int32([(b[0]-90,b[1]+6),(b[0]+110,b[1]+6),(b[0]+110+w,-20),(b[0]-90-w,-20)])],(60,200,140)); z=cv2.resize(cv2.GaussianBlur(cv2.resize(z,(W//4,H//4)),(0,0),9),(W,H)); im=cv2.addWeighted(im,1.,z,.62*a*fl,0); im=glow(im,b[0],b[1],620,'#7dffc0',.55*a*fl)
    if u>=0 and u<1.12:
        t=min(1.12,u); kk=.10+.90*E_('out',min(1,t*1.5)); o=arc(BKP+V(10,-10,0),(130,-50,214),t**1.15,40); m=Mod(); mounted(m,dict(o=o,yaw=24,pit=36-50*t,F=leapF(t),neck=6-10*t,head=-8,g=g,tail=.8,jaw=.6,ear=.4),dict(lean=22-20*t,Lk='fist',Rh=lambda w_:w_(-40,92,-4),Rf=(0,1,0),Rk='fist',rein=0),kk); im=show(im,m,CAM6,LK(pal=PALG,lw=5.,ground=None))
    fx=Fx(); papers(fx,CAM6,BKP+V(0,20,0),g-T0,26,2,1.1,1.5,1.5); T0<=g<T0+5 and ploing(fx,b[0],b[1]-40,190,13,12)
    if g>=T0+24: papers(fx,CAM6,V(-60,300,-60),g-T0-20,16,8,1.,.2,1.)
    return gr(lay(im,fx),shake(f,T0,26,24) if g>=T0 else tuple(np.array(shake(f,4,5,60))*on) )
CAM7=Cam((-60,44,-560),(-6,204,-1250),37)
def glowr(im,cam,p,k=1.,c='#5fe39a'):
    s=cam.pr(V(p))[0]; d=max(40,(V(p)-cam.p)@cam.f); return glow(im,s[0],s[1],cam.F/d*150*k,c,.42)
@shot('v7',88)
def v7(f):
    """in front of the moon"""
    g=two(f); im=bg('od7',dark9,CAM7).copy(); up=keys(g,[(0,0.),(16,1.08,'out'),(26,1.),(58,1.),(70,0.,'in')]); pw=math.sin(g*.55); m=Mod(); F=[(-12,150*up+16*pw*up,40+40*up,60*up),(12,170*up-16*pw*up,48+30*up,70*up),(-14,0,-46,0),(14,0,-30,0)]
    H_,R9=mounted(m,dict(o=(6,-6*up,-1130),yaw=58,pit=50*up,F=F,neck=16*up,head=-10+16*up,jaw=.8*up,g=g,tail=.4,ear=.6*up),dict(lean=6+16*up,Rh=lambda w_:w_(-34,60+44*up,20-20*up),Rf=(0,1,.1),Rk='fist',rein=0)); p=V(R9['neck']); wr=H_['seat']; hh=m; 
    Rq=rot(58,6+16*up,0); hp=wr+Rq@V(-34,60+44*up,20-20*up)+V(0,18,0); tric(m,hp+V(0,6,0),rot(58,-20*up,14),1.5); im=glowr(im,CAM7,p+V(0,20,0),2.4); im=show(im,m,CAM7,LD(lw=4.8)); im=glowr(im,CAM7,p+V(0,24,0),.42); fx=Fx()
    if 70<=g<84: [dusty(fx,CAM7,(x,2,-1080),(g-70)/14.,.7,8,int(x),('#8a90c0','#4a4a80')) for x in(-30,60)]
    papers(fx,CAM7,V(0,200,-1000),g+6,16,5,1.2,.4,1.4); return gr(lay(im,fx),shake(f,70,18,12))
def tric(m,o,R,k=1.,tag='tr3',c=COTD):
    """three corners and a feather"""
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; m.ell(f(0,3,0),R,(9.4*k,7.4*k,9.4*k),c,tag,'c',None,0); 
    for i in range(3):
        a=math.radians(90+120*i-90); b=math.radians(90+120*(i+1)-90); A=(math.sin(a)*18,3.4,math.cos(a)*18); B=(math.sin(b)*18,3.4,math.cos(b)*18); M_=(math.sin((a+b)/2)*10,7,math.cos((a+b)/2)*10); m.chain([f(*A),f(*M_),f(*B)],[2.2*k,5.4*k,2.2*k],c,tag+'b',i,None,0); m.chain([f(A[0],5.4,A[2]),f(M_[0],12,M_[2]),f(B[0],5.4,B[2])],[1.1*k]*3,BLT,tag+'g',i,None,0)
    m.chain([f(6,8,-4),f(12,17,-10),f(15,21,-20),f(13,18,-30)],[2.2*k,4.4*k,3.6*k,.5*k],LIN,tag+'f','f',None,0)
STF=[(-12,0,44,0),(12,0,50,0),(-13,0,-50,0),(13,0,-42,0)]
CAM8=Cam((4,216,-580),(6,228,-1000),43)
@shot('v8',168)
def v8(f):
    """good evening. he takes off his hat, and puts it back on"""
    g=two(f); im=bg('od8',dark9,CAM8).copy(); O=(-30,0,-860); yw=74; bow=keys(g,[(14,0.),(26,1.,'io'),(42,1.),(54,0.,'io')]); m=Mod(); HR=lambda t:t
    up1=sm((g-54)/7.); dr=bl((g-64)/7.); hold=g<64; pan=g>=126
    # his right arm, hat in hand: out wide, across the chest, up on top
    A,B,C_=(-84,86,-12),(-6,40,40),(-10,96,8); rh=lp(A,B,bow) if g<54 else lp(A,C_,up1) if g<66 else (-24,64,26); lh=(24,40,34)
    if 66<=g<80: rh=lp(C_,(-24,60,26),sm((g-66)/8.))
    if 84<=g<126:                                                # pat, pat, pat the air
        p=abs(math.sin((g-84)*.42)); h_=96 if g<102 else 82 if g<114 else 70; rh=(-13-9*p,h_,8); lh=(13+9*p,h_,8)
    if pan: a=sm((g-126)/5.); w=math.sin(g*2.)*2; rh=lp((-22,70,8),(-30+w,92,14),a); lh=lp((22,70,8),(30+w,92,14),a)
    fire=.0 if 70<=g<126 else 1. if g<66 else (0 if g<70 else 1.+1.6*math.exp(-(g-126)/9.)); fire=max(.0,fire); look=sm((g-74)/8.)
    mv=lambda v:(lambda w_:w_(*v)); rp=dict(tw=-34,lean=4+30*bow-(12*sm((g-126)/5.) if pan else 0),Rh=mv(rh),Lh=mv(lh),Rk='pinch' if g<64 else 'relax' if g<84 else 'open',Lk='fist' if g<84 else 'open',Rel=(-1,-.2,-.3),rein=0,fire=fire+.001)
    if g>=84: rp.update(Rf=(.35,1,.05) if not pan else (-.1,1,.1),Lf=(-.35,1,.05) if not pan else (.1,1,.1),Rp=(1,0,0),Lp=(-1,0,0))
    H_,R9=mounted(m,dict(o=O,yaw=yw,F=STF,neck=4,head=4*math.sin(g*.08)+10*bow,turn=-70*look if g>=74 else 0,g=g,mane=.7,eye=1. if not 78<=g<82 else .1 if g<126 else 1.,ear=0 if g<126 else .8,tail=.1*math.sin(g*.2)),rp)
    Rq=rot(yw-34,rp['lean'],0); st=H_['seat']; nk=V(R9['neck']); hw=st+Rq@V(*rh)
    if g<64: tp=hw+Rq@V(4 if g<54 else 9,6 if g<54 else -3+0*g,8); tric(m,tp,Rq@rot(10*0,30*bow-14*(1-bow),20*(1-bow)*(1-up1)),1.45)
    elif g<126: y=lp((0,40,0),(0,3,0),dr**1.8)[1]; sq=.12*math.sin(max(0,g-71)*.9)*math.exp(-max(0,g-71)/5.); tric(m,nk+Rq@V(0,y+4,0),Rq@rot(8,0,6*sq*20),1.45)
    else: u=(g-126)/20.; tric(m,nk+V(10*u*20*.3,20+230*u-60*u*u,0),rot(g*40,20*math.sin(g),0),1.45)
    im=glowr(im,CAM8,nk+V(0,20,0),.95 if fire>.1 else .4); im=show(im,m,CAM8,LD(lw=5.2,ground=None)); im=glowr(im,CAM8,nk+V(0,24,0),.36 if fire>.1 else .15); fx=Fx(); s=CAM8.pr(nk+V(0,16,0))[0]
    if 71<=g<76: ploing(fx,s[0],s[1],120,9,8)
    if 84<=g<126 and int((g-84)*.42/math.pi*1.+.5)!=int((g-86)*.42/math.pi*1.+.5): ploing(fx,s[0],s[1]-130,60,8,6)
    if pan: rays_(fx,s[0],s[1]-60,g)
    return gr(lay(im,fx),shake(f,126,14,14))
def rays_(fx,x,y,g,n=11,r=230,c='#fff6de'): [fx.ink(np.array([[x+math.cos(a)*r*(1+.5*t),y+math.sin(a)*r*(1+.5*t)] for t in np.linspace(0,1,8)]),np.sin(np.linspace(0,math.pi,8))*11+.3,c) for a in [-3.14*(i+.5)/n+(.05 if (g//2)%2 else -.05) for i in range(n)]]
# ------------------------------------------------------------------ something will fit
CAM9=Cam((0,176,322),(0,188,0),42)
def hall9(c): return dark9(Cam((c.p[0]+40,c.p[1]-30,c.p[2]-60),(-60,150,-700),50))
def standr(m,g,R=(-34,96,16),L=(34,96,16),che=(0,0,0),dy=0,tag='rd',fire=.001,x=0,**k):
    q=dict(root=(x,102+dy,0),pel=(che[0]*.3,0,che[2]*.4),che=che,Rh=(x+R[0],R[1],R[2]),Lh=(x+L[0],L[1],L[2]),Ra=(x-17,20,4),La=(x+17,20,0),g=g,fire=fire,Rk='fist',Lk='fist',cape=None); q.update(k); return rider(q,m,tag)[1]
PLS=[(-196,-30,bust),(-128,-60,globe),(128,-60,lampg),(196,-30,bowl)]
@shot('v9',216)
def v9(f):
    """four gentlemen"""
    g=two(f); im=bg('od9',hall9,CAM9).copy(); n=0 if g<48 else 1 if g<96 else 2 if g<148 else 3; t=g-(0,48,96,148)[n]; m=Mod(); I=rot(0)
    for i,(x,z,fn) in enumerate(PLS):
        plinth(m,x,z,96,'pl%d'%i)
        if i!=n and not (i<n): (fn(m,(x,96,z),rot(-8 if x>0 else 8),1.25,**(dict(g=g) if fn is bowl else dict(on=0) if fn is lampg else {}),tag='q%d'%i))
    pop=1+.16*math.exp(-t/2.5)*math.cos(t*1.1) if t<14 else 1.; ap=sm(t/6.); che=(0,0,0); k9=1.55; ro=(0,0,0); dy=0; lit=0
    if n==0:                                                     # heavy
        ti=bl((t-22)/16.)**2.2; w=2*math.sin(t*1.6)*bl((t-14)/8.); che=(4*math.sin(t*.1),30*ti,w+4*ti); P=dict(R=(-26,98,14),L=(26,98,14),che=che,dy=-2*ti)
        if ti>.25: P.update(R=(-44-14*ti,120+30*ti,26),L=(44+14*ti,120+30*ti,26),Rk='open',Lk='open')
    elif n==1:                                                   # round and round
        a=t*22+t*t*.5; w=9*math.sin(t*.42)*bl((t-10)/12.); che=(16*math.sin(t*.42+1)*bl((t-10)/12.),3*math.sin(t*.8)*bl(t/14.),w); P=dict(R=(-46+w,112+8*math.sin(t*.5),18),L=(46+w,112-8*math.sin(t*.5),18),che=che,Rk='open',Lk='open')
    elif n==2:                                                   # bright
        lit=1 if (16<=t<26 or 34<=t) else 0; pl=1 if (12<=t<18 or 23<=t<28 or 31<=t<36) else 0; che=(-6,0,-3 if pl else 0); P=dict(R=(-26,98,14),L=(18,150-9*pl,24) if t<40 else (44,138,24),Lk='pinch' if t<40 else 'open',Lf=(-.2,1,.1) if t<40 else (.3,1,.1),che=che)
    else:                                                        # inhabited
        ti=sm((t-6)/6.); che=(10*math.sin(t*.12),0,5*math.sin(t*.35)*bl((t-10)/8.)*(t<44)); P=dict(R=(-26,98,14),L=(26,98,14),che=che) if t<44 else dict(R=(-40,140,34),L=(26,98,14),che=(4,-4,0),Rf=(0,.4,1),Rk='fist')
    rd=standr(m,g,**P); Rc=rd['Rc']; o=rd['c'](0,24,1)+Rc@V(0,26*(1-ap)**2,0); Rh_=Rc@I
    if n==0: bust(m,o+Rc@V(0,0,9*ti),Rh_@rot(0,14*ti,0),k9*pop)
    elif n==1: globe(m,o+Rc@V(0,-4,0),Rh_,k9*pop,spin=a,stand=0)
    elif n==2: lampg(m,o,Rh_,k9*pop,on=lit); a_=rd['c'](22,58,8); b_=V(18,154-9*pl,28) if t<40 else rd['c'](20,46,10); m.chain([a_,(a_+b_)/2,b_],[.8]*3,BLT,'pull','c',None,0) if t<40 else None
    else: bowl(m,o,Rh_,k9*pop,g=0 if t<18 else (g if t<44 else 0),face=1 if t>=48 else 0)
    im=show(im,m,CAM9,LD(lw=5.)); fx=Fx(); s=CAM9.pr(o+Rc@V(0,34,0))[0]
    if lit: im=glow(im,s[0],s[1]-10,620,'#ffe090',.55)
    if t<5: puffs(fx,[(s[0]+math.cos(a)*(120+t*34),s[1]+math.sin(a)*(110+t*30),44*(1-t/6.)) for a in np.linspace(0,6.283,11)[:-1]])
    if n==1 and t>14: 
        for i in range(4): a=t*.34+i*1.57; q=(s[0]+math.cos(a)*230,s[1]-20+math.sin(a)*60); math.sin(a)>-.4 and star(fx,q[0],q[1],30,n=5,cols=(('#241a38',1.25),('#ffe05a',1.)),seed=.2)
    if n==2 and t in(16,17,34,35): rays_(fx,s[0],s[1],g,11,200)
    if n==3 and t>=44: gx=CAM9.pr(P['R'] if 0 else V(-40,150,40))[0]; glint(fx,gx,60*max(0,1-abs(t-50)/6.))
    return gr(lay(im,fx),shake(f,(0,48,96,148)[n]+2,7,6))
CAM10=Cam((0,150,170),(4,146,0),40)
@shot('v10',74)
def v10(f):
    """a statue of a cat"""
    g=two(f); im=bg('od10',hall9,Cam((0,150,196),(0,146,0),40)).copy(); m=Mod(); plinth(m,0,0,96,'p'); gr_=sm((g-44)/5.); up=bl((g-52)/8.)**2; y=96+230*up; lk=(0,0) if g<14 else (-.9,-.1) if g<24 else (.9,-.1) if g<34 else (0,.2)
    sh=1.2*math.sin(g*2.4)*(34<=g<52); cat(m,dict(o=(sh,y,0),yaw=0,k=1.2,g=0,tail=.2,sq=1-.10*gr_*(1-up)+.22*up,face=dict(open=1. if g>=34 else .8,look=lk,pup=.5 if g<34 else .25,mouth='cat' if g<48 else 'yowl',brow=None if g<48 else -1.),ear=0 if g<34 else .5*gr_+.2,hea=(0,0,0)))
    if g>=34:
        for s,S in((-1,'R'),(1,'L')): x=lp((150,0,0),(27,0,0),gr_)[0]; w=V(s*(x+8),y+34-6*gr_,14); hand(m,w,V(-s*.55,.2,.9 if 0 else .35),V(-s,0,.1),1 if s<0 else -1,'claw' if gr_>.6 else 'open','hd'+S,g_mat=GLVH,skin=GLVH,sc=2.3); m.cone(w+V(s*12,-6,-4),w+V(s*90,-40,-30),13,17,COT,'sl'+S,'s',None,0,cap=2,mat2=LIN); m.cone(w+V(s*9,-4,-3),w+V(s*22,-10,-7),15,16,COTD,'sl'+S,'c',None,0,cap=2,mat2=LIN)
    im=show(im,m,CAM10,LD(lw=5.4)); fx=Fx()
    if 49<=g<54: s_=CAM10.pr(V(0,150,0))[0]; ploing(fx,s_[0],s_[1],300,13,12)
    return gr(lay(im,fx),shake(f,49,8,8))
def cathead(m,R9,g,face=None,hea=(0,0,0),k=1.5,dy=0,paw=1,tag='ct'):
    """he is not amused"""
    Rc=R9['Rc']; c=R9['c']; o=c(0,46+dy,3)-Rc@V(0,42,3)*k; w=math.sin(g*.9)
    Y=dict(o=(0,0,0),k=k,body=0,face=face or dict(open=1.,pup=.28,brow=-1.7,mouth='yowl',look=(0,.1)),ear=.9,hea=hea); m_=m; q={**CT,**Y}; Rn=Rc; tmp=dict(Y,o=o); tmp['yaw']=0
    catR(m,tmp,Rc,tag); m.ell(c(0,28,1),Rc,(12.6*k,9*k,10.6*k),CATB,tag+'n','n',None,0)
    if paw: [(m.cone(c(s*9,27,9),c(s*17,24+2.4*w*s,20),4.4*k,3.8*k,CATB,tag+'w%d'%s,'a',None,0),m.ell(c(s*17.6,23+2.4*w*s,23),Rc,(4.6*k,3.8*k,4.8*k),CATW,tag+'w%d'%s,'p',None,0)) for s in(-1,1)]
def catR(m,p,R,tag):
    """the cat with any orientation"""
    import odcast2 as Q; r0=Q.rot; first=[1]
    def r1(*a,**k):
        if first[0]: first[0]=0; return R
        return r0(*a,**k)
    Q.rot=r1
    try: return Q.cat(m,p,tag)
    finally: Q.rot=r0
@shot('v11',84)
def v11(f):
    """perfect fit"""
    g=two(f); im=bg('od9',hall9,CAM9).copy(); m=Mod(); [(plinth(m,x,z,96,'pl%d'%i),) for i,(x,z,fn) in enumerate(PLS)]; bowl(m,(196,96,-30),rot(-8),1.25,g=g,tag='q3',face=1); ap=bl(g/6.); hop=abs(math.sin((g-34)*.36))*7 if g>=34 else 0
    P=dict(R=(-26,98,14),L=(26,98,14),che=(10*math.sin(g*.1),-4,0)) if g<20 else dict(R=(-40,130,40),L=(40,130,40),Rf=(0,.3,1),Lf=(0,.3,1),che=(6*math.sin(g*.3),-6,4*math.sin(g*.36)),dy=hop)
    rd=standr(m,g,**P); cathead(m,rd,g,dict(open=1.,pup=.28 if g<44 else .4,brow=-1.7 if g<44 else -2.,mouth='yowl' if (g//6)%2 or g<10 else 'sad',look=(0,.1) if g<44 else (.0,-.9) if g<62 else (0,0)),(14*math.sin(g*1.1) if g<44 else 0,-6,0),1.55,dy=26*(1-ap)**2)
    im=show(im,m,CAM9,LD(lw=5.)); fx=Fx(); s=CAM9.pr(rd['c'](0,44,0))[0]
    if g<5: puffs(fx,[(s[0]+math.cos(a)*(130+g*34),s[1]+math.sin(a)*(120+g*30),44*(1-g/6.)) for a in np.linspace(0,6.283,11)[:-1]])
    if 22<=g<34: [glint(fx,CAM9.pr(V(x,142,48))[0],64*max(0,1-abs(g-28)/6.)) for x in(-40,40)]
    return gr(lay(im,fx),shake(f,2,8,6))
# ------------------------------------------------------------------ that was the library's cat
CAM12=Cam((8,132,128),(0,132,0),44)
def cordto(m,a,b,sag=0.,r=.9,tag='cord'): a,b=V(a),V(b); m.chain([a+(b-a)*t+V(0,-sag*4*t*(1-t),0) for t in np.linspace(0,1,9)],[r]*9,BLS,tag,'c',None,0)
@shot('v12',104)
def v12(f):
    """right"""
    g=two(f); im=bg('od12',lambda c:dark9(Cam((-90,120,330),(60,160,-600),50)),CAM12).copy(); m=Mod(); a=sm((g-44)/6.); q=dict(root=(0,83,0),brv=[(-4*i,-13*i,-4) for i in(1,2,3)])
    if g<30: j=math.exp(-g/4.)*math.cos(g*1.1); q.update(root=(0,83+5*j,0),che=(-4,-10,0),hea=(10,-4,0),face=dict(mouth='schrei',wide=1.,pin=1,look=(.3,.2),brow=(2.0,1.6)),Rh=(-30,140,24),Lh=(30,140,24),Rk='open',Lk='open',Rf=(-.2,1,.1),Lf=(.2,1,.1))
    elif g<44: q.update(che=(0,6*sm((g-30)/5.),0),hea=(8,8,0),face=dict(mouth='grit',look=(.3,.1),brow=(-1.6,.8),open=.8),Rh=(-26,112,24),Lh=(26,112,24),Rk='fist',Lk='fist',Rf=(.3,.8,.2),Lf=(-.3,.8,.2))
    else:
        w=(g-60)*1.05; q.update(che=(16*a,6,0),hea=(-4,2,0),face=dict(mouth='grins' if g>=66 else 'smirk',look=(.3,.1),brow=(-1.3,.9),open=.85),Lh=(22,104,24),Lk='fist',Lf=(-.4,.5,.6)); q['Rh']=lp((26,84,16),(-34,146,14),sm((g-50)/7.)) if g>=50 else lp((-26,112,24),(26,84,16),a); q['Rk']='fist'; q['Rf']=(0,1,.1) if g>=54 else (.6,-.5,.3); q['Rel']=(-1,-.3,.1)
    G(m,0,-2,8,**q)
    if g>=50:
        H9=rot(8)@V(q['Rh'])+V(0,6,-2); t=sm((g-57)/8.)
        if t<=0: stampv(m,H9+V(0,-4,6),rot(0,0,0),.9); 
        else: R=(16+20*t); p=H9+V(math.cos(w)*R*1.25,14+5*math.sin(w*2)*0,math.sin(w)*R*.9); cordto(m,H9,p,-3); stampv(m,p,frame(nz(H9-p),(0,1,0)),1.); cordto(m,H9,rot(8)@V(20,86,10),14,.9,'c2')
    im=show(im,m,CAM12,LD(lw=5.6)); fx=Fx()
    if g>=66: c=CAM12.pr(H9+V(0,14,0))[0]; [fx.ink([(c[0]+math.cos(w-b)*330,c[1]+math.sin(w-b)*95) for b in np.linspace(.2+j*.0,2.2,16)],np.linspace(9,.5,16),'#fff4d8',150) for j in(0,)]
    if g<8: rays_(fx,W/2-10,360,g,13,330)
    if 30<=g<38: ploing(fx,W/2,560,430,15,10)
    return gr(lay(im,fx),shake(f,0,12,10))
# ------------------------------------------------------------------ after him
def sideD(zc,y=150,x=-284,fov=50,roll=0,dz=0): return Cam((x,y,zc),(290,y+6,zc+dz),fov,roll=roll)
def fallbooks(m,g,z0,z1,seed=3,n=16,sx=1):
    rng=np.random.default_rng(seed); cs=(INKR,GLB,BLT,LMPG,COT,TG2,CDGD,SKT)
    for i in range(n):
        t0=i*(84./n)+rng.uniform(0,6); b=g-t0
        if not 0<=b<60: continue
        z=z0+(z1-z0)*(t0/100.); y0=rng.choice([188,146,104,300,340]); y=y0+3*b-.46*b*b; x=278-min(b,22)*rng.uniform(3,7); 
        if y<4: y=4; R_=rot(rng.uniform(0,360),90,0)
        else: R_=rot(b*9*rng.uniform(.5,1.4),b*13,b*7)
        bk9(m,(sx*x,y,z),R_,cs[i%8],1.1,'fb%d'%i)
@shot('v13',150)
def v13(f):
    """the long hall, the other way round"""
    g=f; v=17.; z=-1150+v*g; lag=keys(g,[(0,0.),(60,-20.),(100,46.),(150,60.)]); roll=1.6*math.sin(g*.3); cam=sideD(z-20,150,-284,52,roll); im=dark9(cam); m=Mod(); fallbooks(m,g,-1070,1290)
    H_,R9=mounted(m,dict(o=(70,0,z+104),yaw=0,ph=g/12.,g=g,neck=-4,head=-6,jaw=.4,tail=.75,ear=.4),dict(lean=16,g=g)); cathead(m,R9,g,dict(open=1.,pup=.25,mouth='yowl',brow=-1.4,look=(-.6 if (g//20)%2 else .6,0)),(-60+20*math.sin(g*.7),-4,8*math.sin(g*.9)),1.5)
    zg=z-196+lag; hop=g>=70; j=bl((g-62)/12.)
    trolley(m,(4,2.4*abs(math.sin(g*.9)),zg+62),180,1.,3*math.sin(g*.8),g,1,roll=2*math.sin(g*.6))
    if not hop: q=pushpose(g,14,30,1.6); q.update(Rh=(-12,95,28),Lh=(12,95,28),Rk='fist',Lk='fist',Rf=(0,.2,1),Lf=(0,.2,1),hea=(0,-22,0),face=dict(mouth='grit',brow=(-1.3,.8),look=(0,0))); dy=0; dz=0
    else:
        u=bl((g-70)/9.); wb=math.sin(g*.42); q=dict(root=(3*wb,72+8*(u<1)*math.sin(u*3.14),0),pel=(-60,0,4*wb),che=(-30,14,6*wb),hea=(26,-6,-5*wb),Ra=(-4,15,-20),La=(4,15,18),Rft=(-60,0,0),Lft=(-60,0,0),Rkn=(-1,0,.3),Lkn=(-.6,0,1),Lh=(6,92+6*wb,46),Lk='open',Lf=(0,.3,1),Rh=(-26,146,-18),Rk='fist',Rf=(0,1,0),face=dict(mouth='grins' if g<120 else 'grit',brow=(-1.2,.9),look=(0,.1)),brv=brw(g,1.1,.6),sk=(0,3,-9),lag=(0,1.5,-3)); dy=82*u+40*u*(1-u); dz=60*u
    i0=m.snap(); G(m,4,zg+dz,0,**q)
    if hop and dy: shiftm(m,i0,V(0,dy,0)); 
    if g>=84:
        H9=V(4,dy,zg+dz)+V(-26,153,-18); w=g*1.0; p=H9+V(-math.sin(w)*30*.8,16,math.cos(w)*36); cordto(m,H9,p,-3); stampv(m,p,frame(nz(H9-p),(0,1,0)),1.)
    im=show(im,m,cam,LD(lw=4.6)); fx=Fx(); streaks(fx,g,0,9,'#c8d0ff',52,3,(300,1100)); im=lay(im,fx); im=glowr(im,cam,V(R9['neck'])+V(0,0,-20),.5); fx=Fx()
    for d,o in((0.,0),(.13,1),(.42,2),(.56,3)):
        a=(g/12.-d)%1.
        if a<.4: s=cam.pr(V(70,3,z+104+(-60 if o<2 else 40)-v*a*12))[0]; r_=30*math.sin(math.pi*a/.4)+6; puffs(fx,[(s[0]+k_*r_*1.3,s[1]-abs(k_)*4,r_*(1-.3*abs(k_))) for k_ in(-1,0,1)],('#8a90c0','#4a4a80'))
    return gr(lay(im,fx),shake(f,0,5,150))
def shiftm(m,i0,d):
    """everything drawn since i0, moved"""
    for c in m.P[i0[0]:]:
        for k in range(3): c.a[k]+=d[k]; c.bc[k]+=d[k]
    for q in m.decals[i0[1]:]: q['o']=V(q['o'])+d
    m.marks[i0[2]:]=[(P_+d,w) for P_,w in m.marks[i0[2]:]]
