"""OVERDUE 3: the hound, the fog, and the great detective"""
from od2 import *
HND,HNDD,HNDL,HGL,TNG,TTH,NOS,TWD,TWDD,LENS=85,86,87,88,89,90,91,92,93,94
ODP4={HND:('#3a4a66','#1e2744','#6a80a4'),HNDD:('#26324e','#141a34',None),HNDL:('#5a6e8c','#34426a',None),HGL:('#c8ffe2','#7ae0c0',None),TNG:('#e8606c','#a83a5a',None),TTH:('#fbf6ea','#c8bcc8',None),NOS:('#1a1426','#120c1c',None),TWD:('#b08a5a','#7a5a48',None),TWDD:('#8a6644','#5c4038',None),LENS:('#d8f4fa','#a0ccd8',None)}
for d,(a,b) in((PALO,(None,None)),(PALN,((.94,.90,1.0),(.84,.80,1.0))),(PALD,((.88,.94,1.08),(.70,.78,1.04))),(PALG,((1.04,.98,.86),(.92,.80,.86)))): d.update(tint(ODP4,a,b) if a else ODP4)
for d in(PALN,PALD,PALG): d[HGL]=ODP4[HGL]
HQ=dict(o=(0,0,0),yaw=0,k=1.,pit=0,roll=0,bob=0,ph=None,F=None,neck=0,head=0,turn=0,tilt=0,jaw=0.,ears=(1.,1.),tail=0.,wag=0.,g=0,eye=1.,look=(0,0),brow=0.,tongue=0.,glow=1.,sq=1.,happy=0)
def hound(p={},m=None,tag='hd'):
    """ears: (right, left) 1 = up, 0 = turned down. tail -1 between the legs .. 1 up. feet: fore-R, fore-L, hind-R, hind-L (x,y,z,tilt)"""
    q={**HQ,**p}; m=m or Mod(); k=q['k']; Y=rot(q['yaw']); o=V(q['o']); ph=q['ph']; bob=q['bob']; pit=q['pit']; g_=q['g']; sq=q['sq']
    if ph is not None: bob+=8*math.sin((ph+.62)*6.283); pit+=8*math.sin((ph+.02)*6.283)
    B=Y@rot(0,-pit,q['roll']); c0=o+V(0,(128+bob)*k*sq,0); b=lambda x,y,z:c0+B@V(x,y,z)*k; L_=lambda x,y,z:o+Y@V(x,y,z)*k
    if ph is not None: F_=[(x,*(lambda a:(a[1]*.8,z0+a[0],a[2]))(gal(ph-d,58,44))) for x,z0,d in((-19,44,.42),(19,44,.56),(-17,-46,0.),(17,-46,.13))]
    else: F_=q['F'] or [(-21,0,46,0),(21,0,50,0),(-19,0,-48,0),(19,0,-42,0)]
    g=m.grp(); ob=tag+'b'; m.ell(b(0,2,34),B,np.array((33,39,34))*k,HND,ob,'b',g,0); m.ell(b(0,14,-4),B,np.array((23,24,36))*k,HND,ob,'b',g,14*k); m.ell(b(0,8,-42),B,np.array((25,28,25))*k,HND,ob,'b',g,12*k)
    nk=q['neck']; N1=B@rot(q['turn']*.45,-nk,0); n0=b(0,20,50); n1=n0+N1@V(0,24,24)*k; m.cone(n0,n1,25*k,19*k,HND,ob,'n',g,10*k)
    Hd=B@rot(q['turn'],-nk*.25+q['head'],q['tilt']); hc=n1+N1@V(0,10,9)*k; h=lambda x,y,z:hc+Hd@V(x,y,z)*k; gh=m.grp(); oh=tag+'h'
    pr=[m.ell(h(0,2,0),Hd,np.array((25,22,23))*k,HND,oh,'h',gh,0),m.box(h(0,-7,27),Hd,np.array((13,9.,20))*k,6*k,HND,oh,'h',gh,8*k),m.ell(h(0,-6,43),Hd,np.array((12.6,9.,8))*k,HND,oh,'h',gh,4*k)]
    m.ell(h(0,1,50),Hd,np.array((6.6,4.8,4.8))*k,NOS,oh,'no',None,0)
    J=Hd@rot(0,4+34*q['jaw'],0); jb=h(0,-14,8); j=lambda x,y,z:jb+J@V(x,y,z)*k; m.box(j(0,-3,19),J,np.array((11.5,4.6,20))*k,3.6*k,HNDD,oh+'j','j',None,0)
    if q['jaw']>.12: m.box(j(0,2.4,18),J,np.array((9,1.2,17))*k,1.*k,TNG,oh+'j','m',None,0)
    if q['tongue']>0: t=q['tongue']; m.chain([j(0,3,16),j(0,4,34),j(2,-2-6*t,44+4*t),j(3+2*math.sin(g_*.6),-12-18*t,45+5*t)],[7*k,8*k,8.4*k,6.4*k],TNG,oh+'t','t',None,0,1.,.36,J[:,1])
    [m.cone(h(s*10.4,-14,z),h(s*10.8,-22-l,z+1),2.6*k,.4*k,TTH,oh+'z',(s,z),None,0) for s in(-1,1) for z,l in((40,3),(29,0))]; [m.cone(j(s*9.8,1,34),j(s*10.6,10,36),2.4*k,.4*k,TTH,oh+'z',('u',s),None,0) for s in(-1,1)]
    op=q['eye']; lx,ly=q['look']
    for s in(-1,1):
        e=h(s*13.6,11.5,15.5); Re=Hd@rot(s*20,-8,0); m.ell(e,Re,np.array((7.6,7.8*max(op,.12),6.2))*k,HGL if op>.15 else NOS,oh+'e%d'%s,'w',None,0)
        if op>.15: D_=nz(Re@V(lx*.6,ly*.5,1)); m.ell(e+D_*4.4*k,Re,np.array((3.,3.4*op,2.6))*k*(1.5 if q['happy'] else 1.),NOS,oh+'e%d'%s,'p',None,0)
        m.box(h(s*13.,20.4+(1.6 if q['brow']>0 else 0),16.),Hd@rot(s*20,-14,s*(-16*-q['brow'])),np.array((8.4,2.4,3.6))*k,2.*k,HNDL,oh+'b',s,None,0)
        E_=q['ears'][0 if s<0 else 1]; a=h(s*17,14,-6)
        if E_>.55: u=(E_-.55)/.45; tp=h(s*(24+5*(1-u)),14+34*E_,-14-10*(1-u)); m.cone(a,tp,11.5*k,1.4*k,HND,oh+'er%d'%s,'o',None,0,1.,.42,Hd[:,2]); m.cone(a+Hd@V(0,3,4)*k,a+(tp-a)*.8+Hd@V(0,0,3)*k,7*k,.8*k,TNG,oh+'er%d'%s,'i',None,0,1.,.3,Hd[:,2])
        else:                                                      # turned down, with a fold in it
            u=E_/.55; md=h(s*25,29+3*u,-8); tp=h(s*(40-4*u),12+16*u,6); m.cone(a,md,11.5*k,8.6*k,HND,oh+'er%d'%s,'o',None,0,1.,.42,Hd[:,2]); m.cone(md,tp,8.8*k,1.4*k,HNDL,oh+'er%d'%s,'f',None,0,1.,.40,Hd[:,2])
    # the ridge along his back
    w=lambda i,a=1.:math.sin(g_*.5-i*.9)*a; SP=[h(0,20,-10),n1+N1@V(0,16,-10)*k,n0+N1@V(0,20,-14)*k,b(0,40,22),b(0,37,4),b(0,36,-16),b(0,34,-38)]
    for i,p_ in enumerate(SP): r0=(10-.6*i)*k; bk=B@V(0,.55,-1); m.chain([p_-B@V(0,8,0)*k,p_+bk*12*k,p_+bk*(25+w(i,3))*k+V(0,4*k,0)],[r0,r0*.74,.6*k],HNDD,tag+'m',i%3,None,0)
    T0=b(0,22,-62); tl=q['tail']; wg=q['wag']*math.sin(g_*1.3); P=[]
    for t in np.linspace(0,1,7): P.append(T0+B@V(wg*46*t**1.2,(tl*62*t+(-20*t*(1-abs(tl)))-(30*t*t if tl<0 else 0)),-52*t*(1 if tl>=0 else 1-.9*t)+(18*t*t if tl<0 else 0))*k)
    m.chain(P,[(9-.4*i)*k if i<6 else .8*k for i in range(7)],HND,tag+'t','t',None,0); m.chain(P[4:],[8.6*k,10*k,.6*k],HNDD,tag+'t','e',None,0)
    for j_,(x,y,z,a) in enumerate(F_):
        s=-1 if x<0 else 1; A=Y@rot(0,a,0); pw=L_(x,y,z); an=pw+A@V(0,16,-8)*k; o_=tag+'l%d'%j_; g=m.grp()
        if j_<2: S_=b(s*24,-2,38); kn=ik(S_,an,50*k,48*k,Y@V(0,.1,-1)); m.cone(S_,kn,18*k,11*k,HND,o_,'u',g,4*k); m.cone(kn,an,11*k,9*k,HND,o_,'u',g,3*k)
        else: S_=b(s*19,4,-42); hk=an+A@V(0,30,-14)*k; st=ik(S_,hk,40*k,42*k,Y@V(0,0,1)); m.cone(S_,st,21*k,14*k,HND,o_,'u',g,5*k); m.cone(st,hk,13*k,8*k,HND,o_,'u',g,4*k); m.cone(hk,an,8*k,8*k,HND,o_,'u',g,3*k)
        gp=m.grp(); m.box(pw+A@V(0,8,2)*k,A,np.array((13.5,8,14))*k,5*k,HND,o_,'p',gp,3*k); [m.ell(pw+A@V(dx,6.4,16+(2 if dx==0 else 0))*k,A,np.array((5.6,6.4,7.4))*k,HNDL,o_,('t',dx),None,0) for dx in(-8.6,0,8.6)]
    return m,dict(h=h,Hd=Hd,b=b,B=B,brow=h(0,20,14),mouth=j(0,4,34),earL=h(25,30,-8),earR=h(-25,30,-8))
def stalker(m,hc,Rh,k=1.,tag='dsk'):
    """the hat of a very great detective. hc: the middle of the head it sits on"""
    f=lambda x,y,z:V(hc)+Rh@V(x,y,z)*k; m.ell(f(0,9,-1),Rh,np.array((14.6,9.4,14.4))*k,TWD,tag,'c',None,0)
    for z,a in((14.5,18),(-15,-18)): m.ell(f(0,5.4,z),Rh@rot(0,a,0),np.array((10.4,1.5,8.4))*k,TWDD,tag,('p',z),None,0)
    for s in(-1,1): m.ell(f(s*13.6,11,-1),Rh@rot(0,0,s*-14),np.array((2.2,8,7))*k,TWDD,tag,('e',s),None,0)
    m.ell(f(0,18.6,-1),Rh,np.array((3,2,3))*k,TWDD,tag,'b',None,0); [m.world([f(math.sin(a)*14.7,9.8,-1+math.cos(a)*14.5) for a in np.linspace(a0,a0+.5,8)],.8,2) for a0 in(-.9,.4)]
def lens(m,o,R,k=1.,tag='ln'):
    """a magnifying glass, handle down"""
    f=lambda x,y,z:V(o)+R@V(x,y,z)*k; m.cone(f(0,-15,0),f(0,-40,0),2.6*k,3.4*k,WOODB,tag,'h',None,0); m.cone(f(0,0,-1.2),f(0,0,1.2),15*k,15*k,BLT,tag,'r',None,0,cap=.8*k); m.cone(f(0,0,1.),f(0,0,1.8),12.4*k,12.4*k,LENS,tag,'g',None,0,cap=.3*k)
def fog(im,cam,g,dens=.62,h=150,seed=0,c=(150,176,190),lay_=5):
    """it lies on the floor and moves. drawn back to front in sheets"""
    d=im.astype(np.float32); 
    for i in range(lay_):
        z=-1100+i*(cam.p[2]-120+1100)/max(1,lay_-1.) if cam.f[2]<0 else 1100-i*(1100-cam.p[2]-120)/max(1,lay_-1.); D=(V(0,0,z)-cam.p)@cam.f
        if D<60: continue
        N=cached('odfogb%d'%(i%3),lambda i=i:fogtex(i%3)); k=cam.F/D; w=700.; y0=cam.pr(V(0,h,z))[0][1]; y1=cam.pr(V(0,-60,z))[0][1]; x0=cam.pr(V(-w,0,z))[0][0]; x1=cam.pr(V(w,0,z))[0][0]; sx=(x1-x0)/N.shape[1]; sy=(y1-y0)/N.shape[0]; sh=((g*(.9+.35*i)*(1 if i%2 else -1)+seed*77+i*211)%(N.shape[1]))
        M=np.float32([[sx*1.6,0,x0-sh*sx*1.6*.5],[0,sy,y0]]); a=cv2.warpAffine(N,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)[...,3:4].astype(np.float32)/255.*dens; d=d*(1-a)+np.array(c,np.float32)*a
    return np.clip(d,0,255).astype(np.uint8)
def fogtex(v):
    w,h=1800,420; rng=np.random.default_rng(300+v); P=np.zeros((h,w),np.float32); y=np.linspace(0,1,h)[:,None]
    fx=skia.Surface(w,h); cv=fx.getCanvas(); cv.clear(0)
    for _ in range(46): x=rng.uniform(100,w-100); yy=h*(.30+.75*rng.random()); r=rng.uniform(50,150); cv.drawOval(skia.Rect.MakeXYWH(x-r*1.7,yy-r*.62,r*3.4,r*1.24),skia.Paint(Color=skia.Color(255,255,255,80),AntiAlias=True))
    a=fx.toarray()[...,3].astype(np.float32); a=cv2.GaussianBlur(a,(0,0),9)*np.clip(y*2.2,0,1)*np.clip((1-y)*3.2,0,1); a*=np.clip(np.minimum(np.arange(w),w-np.arange(w))/200.,0,1)[None]; o=np.zeros((h,w,4),np.uint8); o[...,:3]=255; o[...,3]=np.clip(a,0,255); return o
def pawtex(): w=h=300; P=Pt(w,h,310); P.fill(ring_(150,190,84,18),'#8fe8d0',a=.35,soft=14); P.fill(ring_(150,190,70,18),'#c8ffe8',a=.85,soft=2); [P.fill(ring_(150+dx,dy,r,14),'#c8ffe8',a=.85,soft=2) for dx,dy,r in((-88,104,33),(-32,62,36),(32,62,36),(88,104,33))]; return P.out()
def paw9(d,cam,x,z,yaw=0,k=70.,dark=1.):
    """what has been here"""
    c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); u=V(c,0,-s)*k; v=V(s,0,c)*k; hang(d,cam,'odpawg',cached('odpawg',pawtex),V(x,.8,z)-u/2+v/2 if 0 else V(x,.8,z)-u/2-v/2,u,v)
if __name__=='__main__':
    cam=Cam((30,130,470),(0,130,-200),50); im=olib(cam,.62,0,1.3); im=fog(im,cam,0); m=Mod(); hound(dict(o=(-110,0,-60),yaw=38,k=1.15,ears=(0.,1.),jaw=.5,tail=.2,brow=-1.),m); hound(dict(o=(170,0,-160),yaw=-60,ph=.3,k=1.,ears=(1.,1.),tongue=1.,jaw=.4,tail=.9,wag=1,happy=1),m,'h2')
    import odcast as OC; q=gplace(dict(face=dict(mouth='smirk',brow=(-.4,.9),look=(-.4,0)),Rh=(-26,120,30),Rk='fist',Rf=(0,1,.1)),60,130,-14); girl(q,m); hc=V(q['root'])+V(0,60,2); stalker(m,hc+V(0,3,0),rot(-14),1.24); lens(m,V(q['Rh'])+V(0,38,4),rot(-14),1.)
    im=show(im,m,cam,LK(pal=PALD,lw=4.8)); im=fog(im,cam,0,.35,70,3,lay_=2); cv2.imwrite('/tmp/a.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
