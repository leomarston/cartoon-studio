def c4_11(f):
    """it thinks this is a game"""
    g=two(f); cam=Cam((10,240,460),(10,268,-60),54,roll=-1); im=un(street,cam); hop_=abs(math.sin((g-60)*.32))*18 if 60<=g<92 else 0; cl=math.sin((g-60)*.64) if 60<=g<92 else 0; lau=60<=g<92; hun=E_('io',(g-94)/8.) if g>=94 else 0
    fc=dict(open=1.,mh=1,mw=8,smile=keys(g,[(0,-.2),(30,.1),(44,1.6,'io')]),look=keys(g,[(0,(-.6,.2)),(12,(-.2,1.),'io'),(60,(0,1.))]),pup=1.) if g<60 else dict(open=0.,froh=1,mw=15,mh=13+3*math.sin(g*.64),my=-12,lach=1) if lau else dict(open=1.,mh=1,mw=8,smile=-.9*hun+.4*(1-hun),look=(0,1.-1.9*hun))
    w=V(60,0,20)*0; Rh=(-120,70,40) if not lau else (-26-22*cl,120+hop_,96); Lh=(120,70,40) if not lau else (26+22*cl,120+hop_,96)
    if hun: Rh=tuple(V(-120,70,40)*(1-hun)+V(-40,96,100)*hun); Lh=tuple(V(120,70,40)*(1-hun)+V(40,90,100)*hun)
    m=Mod(); o_=hollow(hp(dict(root=(0,112+hop_,0),k=1.75,fat=1.1-.10*hun,sq=1+.03*math.sin(g*.64)*lau,Rh=Rh,Lh=Lh,Ra=(-40,0,6),La=(40,0,6),face=fc),0,-80,0),m)[1]; top=o_['f'](0,111,6); im=show(im,m,cam,LW(ground=0.,lw=5.4))
    # he comes over the head on the end of his scarf
    m=Mod(); 
    if g<14: t=E_('io',g/14.); a=math.radians(-120+130*t); c=top+V(0,30,30); q=c+V(math.sin(a)*150,-math.cos(a)*-0-math.cos(a)*120+60,10); p=dict(root=tuple(q),tin=0,che=(20,10,-20+40*t),hea=(0,-10,0),Rh=tuple(q+V(-14,62,10)),Lh=tuple(q+V(12,60,10)),Rk='fist',Lk='fist',Ra=tuple(q+V(-30,-50,-6)),La=tuple(q+V(-6,-58,14)),face=dict(open=1.,mouth='grins',brow=(-1.,1.)))
    else:
        sq=keys(g,[(14,-20),(20,4,'out'),(24,0,'io')]); q=top+V(0,66+sq,0)+V(0,0,0); by=0 if not hun else 6*math.sin(g*2.2)*0; p=dict(root=tuple(q),tin=0,che=(0,-4 if g<60 else 8*math.sin(g*.32),0),hea=(0,-6 if g<44 else 26,0) if not lau else (0,20,0),Rh=tuple(q+V(-20,2,22)),Lh=tuple(q+V(20,2,22)) if g>=60 or g<26 else tuple(q+V(26,86*E_('out',(g-26)/6.) if g<52 else 40,12)),Rk='fist',Lk='fist',Rf=(.8,-.2,.2),Lf=(.1,1,.1) if 26<=g<60 else (-.8,-.2,.2),Ra=tuple(q+V(-13,-60-sq,6)),La=tuple(q+V(13,-60-sq,6)),face=dict(open=.8,mouth='grins',brow=(-.8,.8)) if g<44 else dict(open=.9,mouth='flat',brow=(.6,1.2),look=(0,-1.)) if g<60 else dict(eyes='froh',mouth='grins') if lau else dict(open=1.,mouth='flat',brow=(1.2,1.2),look=(0,-1.)))
    a0=anchor(p); boy(dict(p,tail=np.array([V(a0)+V(9*i*(1 if g<14 else .5),(6*i if g<14 else -9*i)+4*math.sin(g*.6-i),-8*i) for i in range(7)])),m); im=show(im,m,cam,LW(ground=None,lw=5.)); fx=Fx()
    if g<14: q0=cam.pr(V(p['Rh']))[0]; q1=cam.pr(top+V(0,150,0))[0]; fx.ink(np.array([V2(q0)*(1-t)+V2(q1)*t for t in np.linspace(0,1,12)]),15); fx.ink(np.array([V2(q0)*(1-t)+V2(q1)*t for t in np.linspace(0,1,12)]),9,'#2f8f86')
    if hun: c=cam.pr(o_['belly'])[0]; [fx.ink(np.array([(c[0]+(130+26*i)*math.cos(a),c[1]-20+(100+20*i)*math.sin(a)) for a in np.linspace(-.5+3.14*j,.5+3.14*j,10)]),np.sin(np.linspace(0,math.pi,10))*6*(.5+.5*math.sin(g*1.3+i))+.4) for i in range(3) for j in(0,1)]
    return grade(lay(im,fx),((g//2%2*2-1)*4*(hun>0),0),vig=.2)
def wipeb(p,lv,n=(0,1,0),o=(0,0,0),keep=()): return [(o,n,lv,{k:BL0+k%BLN for k in PAL if k<218 and k not in keep and k>=0},0)]
@shot8('c5',128)
def c5_11(f):
    """but it's still hungry"""
    g=two(f); cam=Cam((20,116,400),(24,140,-40),50,roll=2); im=un(street,cam); PX=-196; op=keys(g,[(0,.3),(10,1.,'io'),(86,1.1),(92,0.,'in')]); shut=g>=92; bu=keys(g,[(92,0),(98,.18,'out'),(108,.10,'io')]) if shut else 0; sit=E_('io',(g-102)/14.) if g>=102 else 0
    fc=dict(mw=19*op,mh=22*op,look=(-1.,-.2),g=g,suck=('#2f8f86','#e8dcc8','#c93a2f','#4b5a4c','#c4845a')) if op>.1 else dict(open=1. if g>=100 else 0.,mh=1,mw=9,smile=-.2,look=(-.2,-.9) if g<116 else (0,-.2))
    m=Mod(); hollow(hp(dict(root=(0,112-36*sit,0),k=1.75,fat=1.12+bu,R=(0,8*op,0),lean=10*op,Rh=tuple(V(-110,60,50)*(1-sit)+V(-34,86,104)*sit),Lh=tuple(V(110,60,50)*(1-sit)+V(40,80,104)*sit),Ra=(-40,0,6+60*sit),La=(40,0,6+60*sit),face=fc),200,-60,-38*(1-sit)),m); mo=V(200,112+59*1.75,-60)+rot(-38)@V(0,0,86); im=show(im,m,cam,LW(ground=None,lw=5.4)); m=Mod(); m.cone((PX,0,0),(PX,420,0),6.5,5,HOL,'post','p',None,0); m.cone((PX,0,0),(PX,26,0),12,10,HOL,'post','f',None,0); m.ell((PX,120,0),np.eye(3),(8,2.6,8),HOL,'post','r',None,0); im=show(im,m,cam,LW(ground=None,lw=5.4)); fx=Fx()
    if g<88:
        gr=V(PX+4,128,8); fly=E_('in',(g-74)/14.) if g>=74 else 0; ln=E_('io',g/8.); dr=keys(g,[(12,-10),(70,150,'io')]); wb=6*math.sin(g*.9); c=gr*(1-fly)+(mo+V(0,-10,0))*fly; kz=1-.62*fly
        i0=(0,0,0); m=Mod(); q=dict(root=(0,-56,0),tin=0,pel=(0,wb*.6,0),che=(0,0,0),hea=(0,-26,0),Rh=(-9,2,6) if g<74 else (-24,26,10),Lh=(9,4,6) if g<62 else (22,-20,20) if g<74 else (26,30,0),Rk='fist' if g<74 else 'open',Lk='fist' if g<62 else 'open',Rf=(.3,.2,.9),Lf=(-.3,.2,.9),Ra=(-10+wb,-124,0),La=(10+wb,-120,6),face=dict(open=1.,wide=1.,mouth='schrei' if g>=60 else 'grit',brow=(1.6,1.6) if g>=60 else (-1.,1.4),schweiss=1),tail=np.array([V(-4,-20,-10)+V(4*math.sin(g*.8-i),-15*i,-4) for i in range(8)])); boy(q,m)
        for d in m.decals: d['mats']=list(d['mats'])+[BL0+x%BLN for x in d['mats'] if x not in(255,-1) and x>=0]
        R=rot(0,0,-86*ln+3*math.sin(g*.7))@rot(20); turn9(m,(0,0,0),R,V(0,0,0)); 
        if kz<1: rescale(m,(0,0,0),kz,V(0,0,0))
        shift(m,(0,0,0),tuple(c)); nb=R@V(0,1,0); lk=LW(ground=None,lw=5.); lk.wipe=wipeb(None,dr-128,tuple(nb),tuple(c),keep=(SCARF,) if g<74 else (SCARF,)); im=show(im,m,cam,lk)
        s0=cam.pr(c+R@V(0,-96,0))[0]; mm=cam.pr(mo)[0]; stream(fx,(s0[0],s0[1],60,46),mm,('#c93a2f','#4b5a4c','#e8dcc8','#c4845a','#2f3557'),g,8,20,3,60) if 10<=g<86 else None
    if 92<=g<100: c=cam.pr(mo)[0]; ploing(fx,c[0],c[1],110+8*(g-92),9,9,INK)
    return grade(lay(im,fx),shake(f,4,4,84,3) if f<88 else shake(f,92,12,10,2),vig=.2)

# ================================================================= inside
def paper(): return np.full((H,W,3),(246,241,230),np.uint8)
def spiral(im,g,a=70):
    fx=Fx(); [fx.ink(np.array([(W/2+math.cos(q+i*2.09+g*.012)*q*95,H/2+math.sin(q+i*2.09+g*.012)*q*62) for q in np.linspace(.8,13,90)]),np.linspace(1,5,90),(120,104,126),a) for i in range(3)]; return lay(im,fx)
KEEPS=(SCARF,TRIM) if 0 else (SCARF,)
def wboy(p,m=None): m=m or Mod(); i0=m.snap(); boy(p,m); whiten(m,i0,KEEPS); return m
@shot8('d1',104)
def d1_11(f):
    """in there is nothing"""
    g=two(f); im=spiral(paper(),f); cam=Cam((0,60,430),(0,80,0),46); a=keys(g,[(0,-150),(60,10,'out'),(104,24,'io')]); y=keys(g,[(0,190),(60,70,'out'),(104,58,'io')]); x=keys(g,[(0,-120),(60,-10,'out'),(104,6)]); sw=math.sin(g*.13)
    q=dict(root=(0,0,0),tin=0,pel=(0,8,0),che=(6*sw,-4,4*sw),hea=(keys(g,[(50,0),(62,40,'io'),(74,40),(84,-40,'io'),(94,-40),(102,0,'io')]),-6,0),Rh=(-46-6*sw,34+8*sw,10),Lh=(48+4*sw,26-8*sw,6),Rk='relax',Lk='relax',Rf=(-.8,.1,.3),Lf=(.8,.1,.3),Ra=(-16+4*sw,-52,-10),La=(12+4*sw,-58,8),face=dict(eyes='zu',mouth='flat') if g<44 else dict(open=1.,mouth='flat',brow=(1.2,1.2),look=(-.6,0) if g<78 else (.6,0)),tail=np.array([V(-4,40,-8)+V(12*i,10*i+6*math.sin(g*.2-i*.8),-3*i) for i in range(8)])); m=wboy(q); turn9(m,(0,0,0),rot(0,0,a),V(0,0,0)); shift(m,(0,0,0),(x,y,0)); lunchtin(m,V(x+84-12*sw,y+30+keys(g,[(0,60),(60,0,'out')]),10),rot(20+g*.8,0,24+g*.7),0,(0,0,0,0),.8) if 0 else None
    i0=m.snap(); lunchtin(m,V(x+88,y+26+keys(g,[(0,70),(60,0,'out')])+4*sw,10),rot(20+g*.5,0,24+g*.5),0,(0,0,0,0),.8); whiten(m,i0); return grade(show(im,m,cam,LW(ground=None,lw=5.)),vig=.16)
def wglove(fx,x,y,k,g,flip=1):
    P_=lambda L:[(x+a*k*flip,y+b*k) for a,b in L]
    for o,cc in((6,INK),(0,PAPER)):
        fx.blob(P_([(-120-o,60),(-90-o,-30-o),(10,-50-o),(110+o,-20-o),(130+o,90),(150+o,520),(-90-o,520)]),cc); [fx.poly(caps(P_([(-96,-10+44*i)])[0],P_([(-196-10*(i==1),-22+46*i)])[0],(26+o)*k),cc) for i in range(4)]
    [fx.ink(np.array(P_([(-100+10,12+44*i),(-60,14+42*i)]),float),4*k) for i in range(3)]
@shot8('d2',136)
def d2_11(f):
    """somebody in the lid has kept his colours"""
    g=two(f); im=spiral(paper(),f,50); tl=-4+1.4*math.sin(f*.05); own=g>=50; fc=dict(open=.62,mouth='welle',brow=(1.6,1.6),look=(0,-.8)) if g<24 else dict(open=1.,mouth='flat',brow=(1.2,1.2),look=(0,-.1)) if g<50 else dict(open=.9,mouth='flat',brow=(-.2,1.4),look=(0,0)) if g<62 else dict(open=.8,mouth='smirk',brow=(-1.2,.9)) if g<76 else dict(open=.8,mouth='grins',brow=(-1.,.9)) if g<106 else dict(eyes='froh',mouth='grins')
    kn=keys(g,[(76,0),(84,1,'io'),(87,1.35,'in'),(90,1,'out'),(94,1.35,'in'),(98,1,'out'),(108,0,'io')]) if g>=76 else 0
    c9=Cam((-4,115,104),(0,114,0),34); m=Mod(); p=dict(root=(0,72,0),tin=0,hea=(keys(g,[(0,8),(50,8),(58,-8,'io'),(80,-4)]),keys(g,[(0,16),(24,14),(34,2,'io'),(50,2),(58,-6,'io')]),keys(g,[(50,0),(58,7,'io')])),che=(0,2,0),Rh=(-24,70,14),Lh=tuple(V(24,70,14)*(1-min(1,kn))+V(17,108,30+8*max(0,kn-1))*min(1,kn)),Lk='fist',Lf=(0,.3,1) if kn else (0,-1,.2),face=fc); boy(p,m); A=show(np.full((H,W,3),col3('#f2c890'),np.uint8) if 0 else hot(g,('#ffe9b8','#f2b85a','#d97a3c'),spin=.3),m,c9,LS(lw=6.4,ground=None))
    w,h=1080,690; cx,cy=W/2+60,455; src=np.float32([(W/2-w/2*1.12,40),(W/2+w/2*1.12,40),(W/2+w/2*1.12,40+h*1.12)]); a=math.radians(tl); rt=lambda x,y:(cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)); dst=np.float32([rt(-w/2,-h/2),rt(w/2,-h/2),rt(w/2,h/2)]); B=cv2.warpAffine(A,cv2.getAffineTransform(src,dst),(W,H),borderMode=cv2.BORDER_REPLICATE); rr=lambda w,h,r:[rt(sx*(w/2-r)+r*math.cos(t),sy*(h/2-r)+r*math.sin(t)) for sx,sy,t0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for t in np.radians(np.linspace(t0,t0+90,9))]
    fx=Fx(); fx.poly(rr(w+118,h+118,110),INK); fx.poly(rr(w+104,h+104,104),PAPER); fx.poly(rr(w+12,h+12,70),INK); im=lay(im,fx); M_=np.zeros((H,W),np.uint8); cv2.fillPoly(M_,[np.round(np.array(rr(w,h,64))*16).astype(np.int32)],255,cv2.LINE_AA,4); im=two_(B,im,M_/255.); fx=Fx(); 
    if kn>1.2: q=rt(230,10); ploing(fx,q[0],q[1],90,8,9)
    [fx.poly([rt(-w/2+60+o,h/2-20),rt(-w/2+130+o,h/2-20),rt(-w/2+430+o,-h/2+20),rt(-w/2+360+o,-h/2+20)],'#ffffff',26) for o in(0,130)]; wglove(fx,cx-w/2+10,cy+h/2+70,1.,g,-1); wglove(fx,cx+w/2-10,cy+h/2-10,1.,g,1); return grade(lay(im,fx),shake(f,86,3,4,1) if f<93 else shake(f,93,3,4,2),vig=.16)
FORMS=[('#6fb844',lambda m,g,s:celery(cplace(dict(root=(0,106+s,0),Rh=(-46,170+s,0),Lh=(40,96+s,12),Rk='open',che=(6*math.sin(g*.26),0,0)),0,0,0),m)),('#f0b83c',lambda m,g,s:egg(dict(root=(0,62+s,0),rot=(0,0,8*math.sin(g*.26)),Rh=(-52,96+s,8),Lh=(52,96+s,8),Ra=(-12,9+s,0),La=(12,9+s,0)),m)),('#e0402c',lambda m,g,s:chilli(cplace(dict(HP,root=(0,84+s,0)),0,0,0),m)),('#ef8a36',lambda m,g,s:soupboy(dict(hd=V(4*math.sin(g*.26),96+s,0),f=g),m)),('#a06ab4',lambda m,g,s:garlicboy(dict(root=(0,64+s,0),R=(0,0,8*math.sin(g*.26)),Rh=(-44,110+s,8),Lh=(44,70+s,14),Ra=(-13,9+s,0),La=(13,9+s,0)),m)),('#a85a34',lambda m,g,s:meatboy(dict(root=(0,70+s,0),Rh=(-60,110+s,8),Lh=(60,110+s,8),Ra=(-18,9+s,0),La=(18,9+s,0)),m))]
_sc={}
def ghost(i,g,cam,s=0):
    """one of them, in one colour, as a loose layer"""
    k=(i,g%24,round(s,1)); 
    if k not in _sc: m=Mod(); FORMS[i][1](m,g%24 if 0 else g,s); _sc[k]=draw(m,cam,LS(ground=None),lines=False)[0]
    return _sc[k]
def put9(im,cel,c,dx,dy,k,at,clip_y=None,edge=None):
    M_=np.float32([[k,0,at[0]*(1-k)+dx],[0,k,at[1]*(1-k)+dy]]); q=cv2.warpAffine(cel,M_,(W,H)); 
    if clip_y is not None: q[int(clip_y):]=0
    return over(im,sil(q,c,edge))
def pool(im,x,y,rx,c,seed=0): m=blobmask(0,0,1,0) if 0 else None; fx=Fx(); fx.blob([(x+math.cos(t)*rx*(1+.12*math.sin(3*t+seed)),y+math.sin(t)*rx*.22*(1+.16*math.sin(2*t-seed))) for t in np.linspace(0,6.283,17)[:-1]],c); return lay(im,fx)
FC0=Cam((0,70,430),(0,80,0),44)
@shot8('d3',150)
def d3_11(f):
    """everything he has ever been"""
    g=two(f); im=paper(); cam=FC0; y0=cam.pr(V(0,0,0))[0][1]; base=(W/2,y0); POS=[(-560,-40,.80,58),(560,-40,.86,66),(-330,-90,.84,74),(330,-90,.84,82),(-790,-90,.74,90),(790,-90,.74,96)]
    tq=(f-14)/14.
    # one drop falls off the end of the scarf
    for i,(dx,dy,k,t0) in sorted(enumerate(POS),key=lambda q:q[1][1]):
        if g>=t0:
            r=130*E_('out',(g-t0)/10.); im=pool(im,W/2+dx,y0+dy,r*1.25*k+20,FORMS[i][0],i); u=E_('out',(g-t0-4)/8.) if g>=t0+4 else 0; jm=abs(math.sin((g-t0)*.26))*10 if g>=t0+14 else 0
            if u>0: cel=ghost(i,g,cam,0); im=put9(im,cel,FORMS[i][0],dx,dy-jm*2+(1-u)*560*k,k,base,y0+dy+6)
    if f>=26: im=pool(im,W/2+36,y0+8,min(1,(f-26)/16.)**.6*190,'#2f8f86',2)
    lk=LW(ground=None,lw=5.); lv=keys(g,[(104,-2),(122,-190,'io')]); rise=E_('io',(g-104)/8.) if g>=104 else 0; hd=(0,28,0) if g<56 else keys(g,[(56,(0,28,0)),(62,(-46,-4,0),'snap'),(68,(-46,-4,0)),(72,(46,-4,0),'snap'),(86,(46,-4,0)),(92,(-30,-6,0),'io'),(102,(0,10,0),'io')])
    A_=dict(root=(0,72,0),tin=0,hea=hd,che=(0,6,0),Rh=(-24,72,12),Lh=(24,72,12),face=dict(open=1.,mouth='flat',brow=(1.2,1.2),look=(0,-1.) if g<56 else (0,0)) if g<74 else dict(open=1.,mouth='grins',brow=(1.2,1.2))); p=A_ if g<112 else anti(g,112,A_,dict(HERO,tin=0)); m=Mod(); 
    a0=anchor(p); boy(dict(p,tail=np.array([V(a0)+V(10*i,-1.5*i*i+3*math.sin(g*.3-i),-3*i) for i in range(8)])),m); lk.wipe=[((0,0,0),(0,-1,0),lv,{k:BL0+k%BLN for k in PAL if k<218 and k not in KEEPS and k>=0},0)]
    for d in m.decals: d['mats']=list(d['mats'])+[BL0+x%BLN for x in d['mats'] if x not in(255,-1) and x>=0]
    if g<112: [d.__setitem__('blank',1) for d in m.decals]
    im=show(im,m,cam,lk); fx=Fx(); e=cam.pr(V(a0)+V(70,-1.5*49,-21))[0]
    if 8<=f<27: t=(f-8)/18.; y=e[1]+(y0+8-e[1])*t*t; r_=10+4*min(1,f-8); fx.poly(ell_(e[0]*(1-t)+(W/2+36)*t,y,r_+3,r_*1.35+3),INK); fx.poly(ell_(e[0]*(1-t)+(W/2+36)*t,y,r_,r_*1.35),'#2f8f86')
    if 26<=f<38: splash(fx,W/2+36,y0+8,(f-26)/12.,90,12,3,'#2f8f86')
    if 114<=g<124: c0=cam.pr(V(0,90,0))[0]; rays(fx,c0[0],c0[1],g,30,420,1700,'#f2b03c',(4,14),a=200)
    return grade(lay(im,fx),shake(f,26,3,5,1) if f<40 else shake(f,115,8,8,3) if f>=115 else (0,0),vig=.16)
RAIN=('#2f8f86','#f0b83c','#e0402c','#ef8a36','#a06ab4','#6fb844','#a85a34')
def runform(i,g,cam):
    m=Mod(); q=runc(g+i*3,12)
    if i in(0,2): (celery if i==0 else chilli)(cplace(big(q,1.2),0,0,0),m)
    elif i==1: egg(dict(root=(0,62+abs(math.sin(g*.52+i))*22,0),rot=(0,14,10*math.sin(g*.52)),Rh=(-50,80,30*math.sin(g*.52)),Lh=(50,80,-30*math.sin(g*.52)),Ra=(-12,12+18*max(0,math.sin(g*.52)),24*math.cos(g*.52)),La=(12,12+18*max(0,-math.sin(g*.52)),-24*math.cos(g*.52))),m)
    elif i==3: soupboy(dict(hd=V(6*math.sin(g*.5),92+10*math.sin(g*1.),20),f=g),m)
    else: (garlicboy if i==4 else meatboy)(dict(root=(0,70+abs(math.sin(g*.52+i))*22,0),R=(0,12,8*math.sin(g*.52)),Rh=(-52,92,34*math.sin(g*.52)),Lh=(52,92,-34*math.sin(g*.52)),Ra=(-14,12+18*max(0,math.sin(g*.52)),24*math.cos(g*.52)),La=(14,12+18*max(0,-math.sin(g*.52)),-24*math.cos(g*.52))),m)
    return draw(m,cam,LS(ground=None),lines=False)[0]
@shot8('d4',72)
def d4_11(f):
    """all of them at once"""
    g=two(f); im=paper(); cam=Cam((0,50,430),(0,84,0),44); cx,cy=W/2,470
    for i in range(12):
        t0=6+i*6; 
        if f>=t0: r=((f-t0)/26.)**1.7*1500; im=two_(np.full_like(im,col3(RAIN[i%7])),im,blobmask(cx,cy,r,i*1.3,0,0,2.,.12))
    base=(W/2,cam.pr(V(0,0,0))[0][1]); u=E_('in',(g-50)/22.) if g>=50 else 0
    for i,(dx,dy,k) in sorted(enumerate([(-420,-70,.78),(430,-60,.80),(-250,-120,.74),(260,-130,.72),(-640,-150,.66),(640,-150,.66)]),key=lambda q:q[1][1]): cel=runform(i,g,cam); k2=k*(1+u*2.2); im=put9(im,cel,FORMS[i][0],dx*(1+u*2.6)+10*math.sin(g*.5+i),dy*(1+u*2.)+u*240,k2,base,None,('#f6f1e6',7) if g>=8 else None)
    m=Mod(); p=place(dict(runc(g,12),tin=0,face=dict(open=.9,mouth='schrei',brow=(-1.4,.8))),0,0+u*330,0); a0=anchor(p); boy(dict(p,tail=np.array([V(a0)+V(8*i,4*i+7*math.sin(g*.8-i),-14*i) for i in range(8)])),m); im=show(im,m,cam,LS(ground=None,lw=5.2,rim=None))
    if f>=66: im=cv2.addWeighted(im,1-(f-66)/6.,np.full_like(im,255),(f-66)/6.,0)
    return grade(im,shake(f,0,5,72,5),vig=.1)

# ================================================================= out again
def creat(p): m=Mod(); o=hollow(p,m)[1]; return m,o
def body_tint(im,cel,field,al=1.):
    """colour the inside of the figure, keep its lines"""
    a=cel[...,3:4]/255.*al; k=im.astype(np.float32); t=k*(field.astype(np.float32)/np.array((246,241,230),np.float32)); return np.clip(k*(1-a)+t*a,0,255).astype(np.uint8)
def spots(c,g,t0,n=14,R=200,seed=5,grow=1.):
    """colour coming through from inside"""
    f_=np.full((H,W,3),(246,241,230),np.uint8); r=random.Random(seed)
    for i in range(n):
        a=r.uniform(0,6.283); d=R*r.random()**.6; t=t0+i*3.4+r.uniform(0,3); x,y=c[0]+math.cos(a)*d,c[1]+math.sin(a)*d*.9
        if g>=t: rr=E_('out',(g-t)/14.)*r.uniform(46,92)*grow*(1+.06*math.sin(g*.8+i)); f_=two_(np.full_like(f_,col3(RAIN[i%7])),f_,blobmask(x,y,rr,i*1.7,g,0,2.,.14))
    return f_
@shot8('e1',116)
def e1_11(f):
    """something it ate"""
    g=two(f); cam=Cam((60,110,380),(30,152,-60),54,roll=-1.5); im=un(street,cam); H_=(34,54,70,82,92); hc=0
    for t in H_:
        if t<=g<t+10: hc=math.sin((g-t)/10.*3.14)**.6 if g-t<10 else 0
    sw=keys(g,[(0,0),(30,0),(92,.5,'io'),(104,.86,'in')]); j=((g//2)%2*2-1)*(3 if g<92 else 9)*(g>=60); lk_=(0,-1.) if g<34 else (0,-.2)
    fc=dict(open=1.,mh=1,mw=8,smile=-.2 if g<34 else -.8,look=(.2,-1.),pup=1.) if g<34 else dict(open=1.,es=1.+.28*hc,mh=1 if hc<.3 else 7*hc,mw=8 if hc<.3 else 7,smile=-.8,look=(0,-.3 if hc<.3 else .3),pup=1.-.4*hc,pull=0) if g<98 else dict(open=1.,es=1.35,pup=.45,mh=1,mw=12,smile=-1.,look=(0,.2))
    p=hp(dict(root=(j,112+26*hc-10*sw,0),k=1.75,fat=1.12+sw,sq=1+.16*hc,Rh=tuple(V(-34,90,104)*(1-min(1,sw*2))+V(-150-30*sw,90+60*sw,50)*min(1,sw*2)),Lh=tuple(V(40,84,104)*(1-min(1,sw*2))+V(150+30*sw,90+60*sw,50)*min(1,sw*2)),Ra=(-46,26*hc,8),La=(46,26*hc,8),face=fc),30,-60,-4); m,o=creat(p); im,cel,T=comp(im,m,cam,LW(ground=0.,lw=5.4)); c=cam.pr(o['belly'])[0]; im=body_tint(im,cel,spots(c,g,8,22,190+190*sw,5,1.15+.9*sw)); fx=Fx()
    for t in H_:
        if t<=g<t+7: ploing(fx,c[0],c[1]-200,300+10*(g-t),12,9,INK)
    if g>=98: [fx.poly(ell_(c[0]+s*(210+20*i),c[1]-330+44*((g*.5+i*2)%5),7,11),'#8fc8e8') for s in(-1,1) for i in range(2)]
    return grade(lay(im,fx),(j,0),vig=.2)
CE=Cam((0,66,640),(0,190,-120),52)
def fount(fx,c,g,t0,n=26,V0=1500,seed=3,sc=1.):
    """a fountain of paint"""
    r=random.Random(seed)
    for i in range(n):
        a=r.uniform(-.95,.95); b=t0+r.uniform(0,30); v=V0*r.uniform(.72,1.12); t=(g-b)/24.; w=r.uniform(34,66)*sc; cc=RAIN[i%7]
        if t<=0 or t>2.3: continue
        q=lambda u:(c[0]+math.sin(a)*v*u*.92,c[1]-math.cos(a)*v*u+1250*u*u)
        P_=np.array([q(u) for u in np.linspace(max(0,t-.42),t,14)]); ww=np.sin(np.linspace(.12,math.pi*.86,14))**.8*w; fx.ink(P_,ww+7,INK); fx.ink(P_,ww,cc)
@shot8('e2',132)
def e2_11(f):
    """all of it comes back"""
    g=two(f); cam=CE; c=cam.pr(V(0,300,-300))[0]; op=E_('out',(g-2)/6.) if g>=2 else 0; j=((g//2)%2*2-1)*6*(g<84); sh_=keys(g,[(0,.9),(20,.9),(92,-.10,'io')])
    def world(cm): m=Mod(); hotcart(m,(-250,0,-90),14); boy(place(mpose(0,face=dict(open=1.,mouth='schrei' if g<96 else 'grins',brow=(1.4,1.4))),-150,-120,16),m,'m',MAN); little(m,232,20,-20,0,dict(mouth='oh',open=1.,look=(-.8,.9)),1); return show(street(cm),m,cm,LS(lw=4.2))
    U=un(world,cam); im=U
    if g>=26:
        Cc=world(cam); M_=np.zeros((H,W),np.float32); r=random.Random(4)
        for i in range(17):
            x,y=r.uniform(-60,W+60),r.uniform(-40,H*1.0); t=26+(y/H)*46+r.uniform(0,16); 
            if g>=t: M_=np.maximum(M_,blobmask(x,y,30+900*((g-t)/46.)**1.5,i*1.3,0,.34,1.6,.14))
        if g>=104: M_[:]=1
        im=two_(Cc,U,M_)
    m,o=creat(hp(dict(root=(j,120*(1-.45*(1-max(0,sh_)/.9)) if g>=20 else 120,0),k=keys(g,[(0,1.75),(20,1.75),(92,.62,'io')]),fat=1.12+max(-.1,sh_),R=(0,-20*op*(g<90),0),Rh=(-170*keys(g,[(20,1),(92,.4,'io')]),150*keys(g,[(20,1),(92,.4,'io')]),50),Lh=(170*keys(g,[(20,1),(92,.4,'io')]),150*keys(g,[(20,1),(92,.4,'io')]),50),Ra=(-46*keys(g,[(20,1),(92,.4,'io')]),0,8),La=(46*keys(g,[(20,1),(92,.4,'io')]),0,8),face=dict(open=.0 if g<84 else 1.,mw=20*op,mh=25*op,look=(0,.4),g=g,suck=RAIN,pull=0) if g<86 else dict(open=1.,mh=1,mw=7,smile=-.3,look=(0,0))),0,-300,0)); im=show(im,m,cam,LW(ground=0. if g>90 else None,lw=5.)); fx=Fx(); mo=cam.pr(o['mouth'])[0]; 
    if g<100: fount(fx,(mo[0],mo[1]),g,2,34,1500)
    if 16<=g<74:
        t=(g-16)/24.; Z=-280+t*250; y=300+520*t-245*t*t; 
        if g<62: m=Mod(); i0=m.snap(); boy(dict(place(dict(root=(0,0,0),pel=(0,10,0),che=(0,30,0),hea=(0,10,0),Rh=(-46,30,20),Lh=(46,40,10),Rk='open',Lk='open',Ra=(-20,-46,-10),La=(16,-30,20),tin=0,face=dict(open=1.,mouth='schrei',brow=(1.,1.4))),0,0,20),tail=None),m); turn9(m,i0,rot(0,-t*300,0),V(0,10,0)); shift(m,i0,(-60*t,max(66,y),Z)); im=show(lay(im,fx),m,cam,LS(ground=None,lw=5.)); fx=Fx()
    im=lay(im,fx); 
    if g>=62: 
        k=E_('out',(g-62)/8.); p=place(dict(CROUCH,tin=0,root=(0,44,0),face=dict(open=.8,mouth='grit',brow=(-.8,.6))),-120,250,10) if g<78 else place(mix(dict(D,**dict(CROUCH,tin=0,face=dict(open=.9,mouth='flat',brow=(.6,1.)))),dict(D,**dict(root=(0,72,0),che=(0,-4,0),hea=(-10,-8,0),tin=0,face=dict(open=.9,mouth='flat',brow=(.6,1.)))),E_('io',(g-78)/10.)),-120,250,10); m=Mod(); boy(p,m); im=show(im,m,cam,LS(ground=0.,lw=5.))
    return grade(im,shake(f,2,10,40,3) if f<46 else shake(f,62,8,8,4) if f<72 else (0,0))
@shot8('e3',88)
def e3_11(f):
    """she finishes waving"""
    g=two(f); cam=Cam((8,280,-88),(-330,285,-100),26,roll=-1.5); h=82+max(0,g-26); A=gwave(h); 
    if g>=58: e=E_('io',(g-58)/10.); A=dict(A,slide=e,face=dict(smile=1.3,brow=1.4*e,over=1 if e>.4 else 0,lens=1,look=(.2,-.6)))
    B=un(wscene,cam,g,gwave(82)); im=B
    if g>=4: x=keys(g,[(4,2300),(26,-300,'io')]); im=two_(B,wscene(cam,g,A),sweep(x,-.12,4,g,44)); fx=Fx(); [fx.blob(ell_(x+40+26*math.sin(i*2.4+g*.3),H*(i+.5)/9,34+16*math.sin(i*1.7),26+12*math.sin(i*2.9)),RAIN[i%7]) for i in range(9)] if g<28 else None; im=lay(im,fx)
    return grade(im)
@shot8('e4',80)
def e4_11(f):
    """it tastes of strawberry"""
    g=two(f); cam=Cam((-16,38,112),(5,40,0),36,roll=-2); lick=40<=g<46 or 52<=g<58 or 64<=g<70; w=g<30; fc=dict(mouth='wave',open=1.,look=(0,.2)) if g<16 else dict(mouth='flat',open=1.,look=(-1.2,-.5)) if g<44 else dict(mouth='smile',open=.0 if lick else 1.,look=(-1.2,-.3) if g<58 else (0,0)); hd=(-6,0,0) if g<44 else (-6,-4,4*math.sin(g*.5)); A=tiny(cam,g,fc,lick,w,hd); fx=Fx()
    if g<20: B=un(tiny,cam,g,fc,lick,w,hd); yl=keys(g,[(0,-60),(18,1180,'io')]); A=two_(A,B,np.clip((yl-YY-24*np.sin(XX*.02+1)-14*np.sin(XX*.05))/1.4+.5,0,1))
    if 28<=g<36: ploing(fx,560,470,90+8*(g-28),9,8)
    return grade(lay(A,fx))
# ================================================================= and one is still hungry
SMALL=.40
CMK=[None]
def showk(im,m,cam,lk):
    """he is in front of it, but his shadow does not lie on it"""
    cel,T,O=draw(m,cam,lk); o=im
    if lk.gs is not None: g=(lk.gs*(1-CMK[0]))[...,None]*(1-np.array((.50,.44,.66),np.float32)); o=(im.astype(np.float32)*(1-g)).astype(np.uint8)
    return over(o,cel)
def crea(im,m,cam,lk,amt=0.,col_='#f2b83c',off=(13,9),g=0,cy=None,seed=2,shadow=True):
    """somebody colours it in for the first time and goes over the edge"""
    b,cel,T=comp(im,m,cam,lk); CMK[0]=cel[...,3].astype(np.float32)/255
    if amt<=0: return b
    a=CMK[0]; h_=np.where(a.max(1)>.3)[0]; w_=np.where(a.max(0)>.3)[0]
    if not len(h_): return b
    y0,y1,x0,x1=h_[0],h_[-1],w_[0],w_[-1]; cx=(x0+x1)/2; cy=y0+(y1-y0)*(.62 if cy is None else cy); k=1.03; M_=np.float32([[k,0,cx*(1-k)+off[0]],[0,k,cy*(1-k)+off[1]]]); s_=cv2.warpAffine(a,M_,(W,H)); s_=np.clip((cv2.GaussianBlur(s_,(0,0),7)-.5)*3+.5+.09*np.sin(XX*.11+YY*.05+seed)+.05*np.sin(YY*.17-XX*.03),0,1); st=.93+.07*np.sin((XX*.5+YY)*.16+1.2*np.sin(XX*.02)); R=max(y1-y0,x1-x0)*.95*amt; s_=s_*(blobmask(cx,cy,R,seed,g,0,3.,.12) if amt<1 else 1)
    c=np.array(col3(col_),np.float32)[None,None]*st[...,None]; s3=s_[...,None]; under=im.astype(np.float32); 
    if lk.gs is not None: under=under*(1-lk.gs[...,None]*(1-np.array((.50,.44,.66),np.float32)))
    out=under*(1-s3)+c*s3; ins=np.array((246,241,230),np.float32)*(1-s3)+c*s3; rgb=cel[...,:3].astype(np.float32); a3=a[...,None]; line=np.clip(rgb/np.maximum(a3,1e-3)/np.array((246,241,230),np.float32),0,1); wh=np.clip((rgb[...,2:3]/np.maximum(a3,1e-3)-236)/6,0,1); body=ins*line*(1-wh)+rgb/np.maximum(a3,1e-3)*wh; o=out*(1-a3)+body*a3; return np.clip(o,0,255).astype(np.uint8)
def sm(p,x,z,yaw,k=SMALL): q=dict(p); q['k']=k; return hp({a:(tuple(V(b)*k) if a in('root','Rh','Lh','Ra','La') else b) for a,b in q.items()},x,z,yaw)
def kneel(x,z,yaw,**k): return place(dict(dict(root=(0,46,0),pel=(0,6,0),che=(0,14,0),hea=(0,16,0),tin=0,Rh=(-15,58,34),Lh=(15,58,34),Rf=(.4,.1,.9),Lf=(-.4,.1,.9),Rp=(.9,0,-.4),Lp=(-.9,0,-.4),Rk='open',Lk='open',Ra=(-13,9,20),La=(12,10,-34),Rkn=(-.2,.4,1),Lkn=(.2,-.2,1),Lft=(6,40,0),face=dict(open=.8,mouth='flat')),**k),x,z,yaw)
CF=Cam((6,58,176),(4,52,-20),42,roll=1.)
@shot8('f1',120)
def f1_11(f):
    """now it's smaller than he is, and just as empty"""
    g=two(f); cam=Cam((6,58,196),(4,54,-20),42,roll=1.); im=bgk('f1',street,cam); hi=keys(g,[(0,0),(14,0),(20,1,'io'),(24,0,'in')]) if g<60 else 0; m,o=creat(sm(dict(root=(0,64,0),R=(0,12 if g<52 else 18,0),Rh=(-30,38,60),Lh=(34,34,60),Ra=(-26,0,8),La=(26,0,8),fat=.86,face=dict(open=1. if not(30<=g<33 or 74<=g<77) else 0.,mh=1,mw=8,smile=-.8,look=(0,-1.) if g<44 else (-.9,.8) if g<74 else (-.9,-.2))),44,10,-30)); im=crea(im,m,cam,LS(ground=0.,lw=5.2,rim=None))
    b=g>=66; lid=keys(g,[(66,0),(76,84,'io')]) if b else 0; p=kneel(-34,0,58,hea=(0,10 if g<84 else 24,0),face=dict(open=.8,mouth='flat',brow=(.8,1.),look=(0,-.4)) if g<84 else dict(open=.8,mouth='welle',brow=(1.4,1.4),look=(0,-1.)),Rh=(-15,58,34) if b else (-20,56,26),Lh=(15,58,34) if b else (20,60,20),Rk='open' if b else 'relax',Lk='open' if b else 'relax'); m=Mod(); boy(p,m)
    if b: lunchtin(m,V(-34,0,0)+rot(58)@V(0,54-14*(1-E_('out',(g-66)/6.)),36),rot(58),lid,(0,0,0,0),.7)
    return grade(showk(im,m,cam,LS(ground=0.,lw=5.2)))
def dump(m,o,k=1.): o=V(o); g=m.grp(); m.ell(o,np.eye(3),(6.4*k,4.8*k,5.4*k),CRM,'dp','b',g,0); [m.cone(o+V((i-3)*2.0*k,3.6*k-abs(i-3)*.7*k,0),o+V((i-3)*2.3*k,7.4*k-abs(i-3)*1.2*k,.6*(-1)**i*k),1.3*k,.8*k,CRM,'dp','b',g,1.2*k) for i in range(7)]
@shot8('f2',150)
def f2_11(f):
    """she always knows"""
    g=two(f); cam=Cam((6,58,196),(4,54,-20),42,roll=1.); im=bgk('f1',street,cam); T=V(-34,0,0)+rot(58)@V(0,54,36); tp=T+V(1,7,0); arr=g>=34; tk=E_('io',(g-66)/12.) if g>=66 else 0; ea=g>=92; chew=100<=g<128; sw=keys(g,[(126,0),(132,1,'io'),(140,0,'io')]) if g>=126 else 0
    hand9=V(18,58,34)*1.0; w=V(44,0,10); R=rot(-30); mo=w+R@V(0,(64+59)*SMALL,20)
    dp=tp+V(34,60,14)*(1-E_('out',(g-14)/14.)) if g<34 else tp if g<66 else tp*(1-tk)+(w+R@V(0,30,26))*tk if g<84 else (w+R@V(0,30,26))*(1-E_('in',(g-84)/8.))+mo*E_('in',(g-84)/8.)
    fc=dict(open=1.,mh=1,mw=8,smile=-.6,look=(-.9,-.2)) if g<20 else dict(open=1.,es=1.15,mh=1 if g<30 else 4,mw=8 if g<30 else 5,smile=0,look=(-.9,-.1),pull=0) if g<66 else dict(open=1.,es=1.1,mh=1,mw=7,smile=.2,look=(-.2,-1.)) if g<82 else dict(open=.0 if g>=88 else 1.,mw=13,mh=15,pull=0) if g<94 else dict(open=1.,es=1.,mh=1,mw=7+2*math.sin(g*.9),smile=.3*math.sin(g*.9),look=(0,.2)) if chew else dict(open=1.,es=1.2,mh=1,mw=8,smile=.2,look=(0,-.3 if g<140 else -1.))
    gh=E_('io',(g-66)/8.) if g>=66 else 0; Rh,Lh=(V(-30,38,60)*(1-gh)+V(-20,(56 if g<84 else 56+40*E_('in',min(1,(g-84)/8.))) if g<96 else 40,(56 if g<96 else 60)),V(34,34,60)*(1-gh)+V(20,(56 if g<84 else 56+40*E_('in',min(1,(g-84)/8.))) if g<96 else 40,(56 if g<96 else 60))); Rh=V(-30,38,60)*(1-gh)+V(-24,(62 if g<84 else 62+44*E_('in',min(1,(g-84)/8.))) if g<98 else 44,62)*gh; Lh=V(34,34,60)*(1-gh)+V(24,(62 if g<84 else 62+44*E_('in',min(1,(g-84)/8.))) if g<98 else 44,62)*gh
    m,o=creat(sm(dict(root=(0,64+(3*abs(math.sin(g*.45)) if chew else 0),0),R=(0,16 if g<82 else -6 if g<98 else 4,0),sq=1+(.03*math.sin(g*.9) if chew else -.08*sw),Rh=tuple(Rh),Lh=tuple(Lh),Ra=(-26,0,8),La=(26,0,8),fat=.86+.06*(g>=132),fing=.7 if 70<=g<98 else 1.,face=fc),44,10,-30)); im=crea(im,m,cam,LS(ground=0.,lw=5.2,rim=None),keys(g,[(138,0),(150,.34,'out')]) if g>=138 else 0.,g=g)
    m=Mod(); p=kneel(-34,0,58,hea=(0,24,0) if g<20 else keys(g,[(20,(0,24,0)),(28,(44,-22,0),'io'),(48,(44,-22,0)),(56,(0,12,0),'io')]),face=dict(open=.8,mouth='welle',brow=(1.4,1.4),look=(0,-1.)) if g<20 else dict(open=1.,mouth='flat',brow=(1.2,1.2),look=(.6,.6)) if g<52 else dict(open=.8,mouth='smirk',brow=(.2,.6)) if g<66 else dict(open=.8,mouth='smirk',brow=(.4,.8),look=(0,-.3)) if g<130 else dict(open=1.,mouth='grins',brow=(1.,1.))); 
    if tk>0 and g<98: a_=T*0; q=dp+V(-9,-4,-2); p['Rh']=tuple(V(p['Rh'])*(1-min(1,tk*3))+q*min(1,tk*3)) if g<82 else tuple(mix(tuple(q),p['Rh'],E_('io',(g-82)/10.))); p['Rk']='open'
    boy(p,m); lunchtin(m,T-V(0,10*(g>=70)*E_('io',min(1,(g-70)/10.)),0),rot(58),84,(0,0,0,0),.7)
    if g<92: dump(m,dp,1.05)
    im=showk(im,m,cam,LS(ground=0.,lw=5.2))
    if g<52: m=Mod(); q=dp if g<38 else tp+V(34,60,14)*E_('in',(g-38)/12.); ghand(m,q+V(0,8.5,0),'pinch',(-.55,-.72,-.35),(.3,-.62,.62)); im=show(im,m,cam,LS(ground=None,lw=5.4))
    return grade(im)
@shot8('f3',150)
def f3_11(f):
    """coloured in"""
    g=two(f); cam=Cam((38,44,136),(40,44,0),42,roll=-1); im=bgk('f3',lambda c:cv2.GaussianBlur(street(c),(0,0),2.4),cam); am=keys(g,[(0,.34),(8,.40),(40,1.02,'io')]); hop_=abs(math.sin((g-84)*.4))*20 if g>=84 else 0; spin=0 if g<84 else 24*math.sin((g-84)*.2)
    fc=dict(open=1.,es=1.25,mh=1,mw=7,smile=0,look=(0,-1.)) if g<30 else dict(open=1.,es=1.3,mh=6,mw=6,pull=0,look=(-.9,-.3) if g<44 else (.9,-.3)) if g<58 else dict(open=1.,es=1.25,mh=1,mw=10,smile=1.,look=(0,.1)) if g<82 else dict(open=0.,froh=1,mw=15,mh=14,my=-12,lach=1)
    Rh=(-30,40,60) if g<30 else (-54,92,60) if g<44 else (-40,60,60) if g<58 else (-64,96,40) if g<82 else (-84-10*math.sin(g*.4),110+30*math.sin(g*.4),20); Lh=(34,40,60) if g<44 else (54,92,60) if g<58 else (64,96,40) if g<82 else (84+10*math.sin(g*.4),110-30*math.sin(g*.4),20)
    m,o=creat(sm(dict(root=(0,64+hop_,0),R=(spin,0,4*math.sin(g*.4)*(g>=84)),sq=1+(.10*math.cos((g-84)*.8) if g>=84 else 0),Rh=Rh,Lh=Lh,Ra=(-26,hop_*.9,8),La=(26,hop_*.9,8),fat=.95,face=fc),40,0,-6,.44)); im=crea(im,m,cam,LS(ground=0.,lw=5.6,rim=None),am,g=g); fx=Fx()
    if 58<=g<66: c=cam.pr(V(40,50,20))[0]; ploing(fx,c[0],c[1],330+8*(g-58),14,10)
    return grade(lay(im,fx))

@shot8('f4',176)
def f4_11(f):
    """manners"""
    g=two(f); u=0.; cam=Cam((16-8*u,126,300-22*u),(14,112,0),37,roll=-1); sk=36<=g<74; fr_=74<=g<100; bl=100<=g<116; sl=keys(g,[(0,0),(66,0),(76,1,'io'),(118,1),(128,0,'io')])
    def world(cm):
        m=Mod(); counter(m,34,0,150,86); gy=keys(g,[(0,(0,10,0)),(30,(-20,8,0),'io'),(64,(-20,8,0)),(74,(30,10,0),'snap'),(126,(30,10,0)),(138,(4,2,0),'io')]); gran(GR(root=(-2,90,-6),hea=gy,che=(4,4,0),Rh=(-26,98,28),Lh=(22,98,28),Rk='relax',Lk='relax',slide=sl,face=dict(smile=.4 if g<66 else -.4 if g<118 else 1.4,brow=2.4*sl,over=sl>.4,look=(1.,-.2),lens=1)),m)
        b_=(g//10)%2 if g<60 else 0; boy(dict(place(dict(root=(0,64,0),tin=0,hea=(0,14 if g<62 else 4,0) if g<74 else (18,-2,0),che=(0,8,0),Rh=(-14,94,30),Lh=(12,96+(12 if b_ else 0),30-4*b_),Rk='relax',Lk='fist',face=dict(open=.5,mouth='bite' if b_ else 'flat',brow=(.2,.4),look=(0,-1.)) if g<62 else dict(open=1.,mouth='flat',brow=(1.2,1.2),look=(1.,0)) if g<118 else dict(eyes='froh',mouth='grins')),-84,-4,14),tail=None),m)
        for x,c in((-78,COATB),(46,TREG)): m.cone((x,87,44),(x,95,44),8,13,c,'bo%d'%x,'b',None,0,cap=1,mat2=SAUC)
        m.cone((-112,87,52),(-112,97,52),4.6,5.4,CARTR,'mug',0,None,0,cap=.8,mat2=DARK); return show(kitchen(cm),m,cm,klook())
    A=world(cam); q=cam.pr(V(46,96,44))[0]; r=keys(g,[(0,0),(36,0),(72,700,'io'),(102,720),(114,0,'in')]); im=A
    if r>1: im=two_(un(world,cam),A,blobmask(q[0],q[1],r,3,g,0,1.6,.13))
    op=1. if sk else .55 if fr_ else 0; fc=dict(open=1. if not(12<=g<15) else 0.,es=1.1,mh=1,mw=7,smile=.8,look=(-.9,-.8)) if g<34 else dict(open=1.,mw=10+math.sin(g),mh=10+math.sin(g),my=-16,look=(-.6,-1.),g=g,suck=('#5ab0a8','#f0b83c','#c9543f','#8c4f86'),pull=0) if sk else dict(open=1.,es=1.3,pup=.7,mw=6,mh=6,my=-16,look=(-1.,.5),pull=0) if fr_ else dict(open=0.,mw=4,mh=4,my=-15,pull=0) if bl else dict(open=1.,es=1.1,mh=1,mw=9,smile=1.2,look=(-.9,.3)) if g<140 else dict(open=0.,froh=1,mw=13,mh=11,my=-13,lach=1)
    k=.36; ln=keys(g,[(0,0),(30,0),(38,1,'io'),(72,1),(78,.5,'snap'),(100,.5),(106,1,'io'),(118,0,'io')]); fat=keys(g,[(0,.95),(36,.95),(72,1.22,'io'),(102,1.22),(114,.95,'in')]); m,o=creat({**sm(dict(root=(0,34,0),R=(0,18*ln,0),fat=fat,sq=1+.02*math.sin(g*.5),Rh=(-54,40,50),Lh=(50,20,40),Ra=(-26,-4,54),La=(26,-4,54),face=fc),92,30,-52,k)}); shift(m,(0,0,0),(0,87,0)); im=crea(im,m,cam,klook(ground=None,lw=4.8,rim=None),1.02,g=g,off=(9,6)); fx=Fx(); mo=cam.pr(V(o['mouth'])+V(0,87,0))[0]
    if 38<=g<72: stream(fx,(q[0],q[1]-6,60,26),mo,('#d8402c','#5ab0a8','#f0b83c','#8c4f86'),g,7,15,4,50,L=.6)
    if bl: [fx.poly(ell_(mo[0]+(q[0]-mo[0])*t+30*math.sin(i*2.3+t*5),mo[1]+(q[1]-mo[1])*t-60*math.sin(t*3.1)+10*math.cos(i*3),12+5*math.sin(i),11),RAIN[i%7]) for i in range(12) for t in ((g-100)/14.*1.3-i*.03,) if 0<t<1.2]
    return grade(lay(im,fx),shake(f,101,3,12,3) if 101<=f<114 else (0,0),vig=.24)
ORDER8='a1 a2 a3 a4 a5 a6 a7 b1 b2 b3 b4 b5 b6 b7 b8 b9 c1 c2 c3 c4 c5 d1 d2 d3 d4 e1 e2 e3 e4 f1 f2 f3 f4'.split()
if __name__=='__main__':
    t=0
    for n in ORDER8: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
