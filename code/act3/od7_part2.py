def tinted(im,c): return np.clip(im.astype(np.float32)*np.array(c,np.float32),0,255).astype(np.uint8)
_REF9=[None]
def evenl(im,e):
    """the years may change colour but not brightness, or it would flicker"""
    sm_=lambda a:cv2.GaussianBlur(cv2.resize(a,(64,36),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),2.)@np.array([.2126,.7152,.0722],np.float32)
    if _REF9[0] is None: _REF9[0]=sum(sm_(halls(j,CR9,'or9')) for j in range(4))/4.
    g=np.clip(_REF9[0]/np.maximum(sm_(im),4.),.55,1.8); g=1+(g-1)*.92*e; g=cv2.resize(g.astype(np.float32),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_LINEAR); return np.clip(im.astype(np.float32)*g[...,None],0,255).astype(np.uint8)
def halls(j,cam,key): return tinted(bg(key+'%d'%(j%2),lambda c:olib(c,(.74,.80)[j%2],j%2,.4),cam),TINT9[j%5])
@shot('r9',156)
def r9(f):
    """nineteen ninety. nineteen sixty. nineteen forty"""
    g=f; e=sm(g/40.)*(1-sm((g-128)/22.)); ph=keys(g,[(0,0.),(40,3.4,'in'),(120,19.,'lin') if 0 else (120,19.),(156,22.6,'out')]); j=int(ph); fr=sm((ph-j-.35)/.65); im=cv2.addWeighted(halls(j,CR9,'or9'),1-fr,halls(j+1,CR9,'or9'),fr,0); im=evenl(im,min(1.,sm(g/14.),sm((156-g)/14.))); g2=two(f); m=Mod(); yw=MYW; sway=5*math.sin(g*.23)*e; vb=2.*math.sin(g2*2.5)*(.4+.6*e)
    L=tmach(m,V(MP)+V(sway,8+6*math.sin(g*.31)*e+abs(vb)*.6,0),yw+4*math.sin(g*.19)*e,g,-g*(9+22*e),R0=rot(0,-5*e+3*math.sin(g*.27)*e,5*math.sin(g*.21)*e),lev=(-.2,.3)); fn=L['f']; yw+=4*math.sin(g*.19)*e; STU,BRK=66,108
    hp=V(fn(-16,94,30)); fidd=STU-26<=g<STU; pl=sm((g-BRK)/8.); kn=V(L['kn'][0])
    lvp=lp(tuple(hp),tuple(kn+V(0,-8,0)),sm((g-24)/8.)*(1-sm((g-36)/6.))) if g<44 else tuple(hp); toss=sm((g-46)/18.)
    trseat(m,L,yw,g2,dict(look=(-.5,-.2),brow=(1.9,1.),mouth='flat') if g<40 else dict(look=(.5,.5),brow=(2.,2.),mouth='o',pin=1) if g<STU+10 else dict(look=(-.3,-.4),brow=(1.6,1.8),wide=.8,mouth='smile') if g<BRK else dict(eyes='zu',brow=(1.8,1.8),mouth='o'),Rh=lvp if g<60 else fn(-26,86,18),Lh=None if g<BRK else fn(13,88,22),Rk='fist' if g<46 else 'open',shk_=vb*.4,wind=.9,mw=2.2,hea=(0,-4,0)); 
    a9=rot(yw)@rot(0,-10,20)
    if toss<1: q0=V(lvp)+V(-120*toss,150*toss-60*toss*toss,-30*toss); A9=a9@rot(0,0,500*toss); m.cone(q0+A9@V(0,-8,1),q0+A9@V(0,16,1),1.7,1.5,BRSS,'lvb','s',None,0); m.ell(q0+A9@V(0,19,1),A9,(4.4,4.8,4.4),CRY,'lvb','k',None,0)
    sl=sm((g-STU+18)/12.); st0=V(fn(-10,64,34)); up=rot(yw)@rot(0,-6+40*pl,0); knb=st0+up@V(0,15,0); gh=lp(tuple(fn(22,62,4)),tuple(knb+up@V(4,20,0)),sl)
    girlride(m,L,yw-6,g2,dict(mouth='schrei',mw=1.1,wide=1.,pin=1,look=(0,0),brow=(2,2)) if g<34 else dict(mouth='flat',mw=.8,look=(-.5,-.3),brow=(-.8,1.6)) if g<STU+6 else dict(mouth='grit',look=(-.3,-.3),brow=(-1.8,.8)) if g>=BRK-6 else dict(mouth='smirk',look=(-.4,-.3),brow=(-.4,1.6)),hea=(-8,4*sl,0),Rh=gh if sl>.05 else None,Lh=None,Rk='fist' if sl>.5 else 'claw',wnd=1.,lean=22*sl)
    if sl>.4: S9=up; stampv(m,tuple(st0 if sl>.95 else V(gh)-up@V(4,20,0)),S9,.95,'stl')
    cat(m,dict(o=tuple(fn(0,62,9)),yaw=yw,k=.80,g=g2,puff=1.,tail=1,ear=.6,face=dict(open=1.,pup=.2,look=(.4*math.sin(g*.2),.2),mouth='yowl' if g<30 or g>=BRK else 'cat')))
    # what else has come loose
    things=[]
    for q in range(9):
        z=((q*.137+g*(.018+.004*(q%3)))%1.)*e if 0 else ((q*.137+g*(.016+.004*(q%3)))%1.); a=q*2.4+z*2.2; r=250-90*z; o=V(math.cos(a)*r*1.15-20,110+math.sin(a)*r*.62,40-720*z); R=rot(q*50+g*7,g*9+q*30,g*5); k_=1.*(e>.15)
        if k_ and o[2]<20: (tome(m,tuple(o),R,.5*((q%3)==0),1.05,'fb%d'%q,(INKR,GLB,LMPG,COT)[q%4]) if q%3 else bust(m,tuple(o),R,.9,'fbu') if q==3 else cup9(m,o,1.7,R,'fcu') if q==6 else apple9(m,o,R,1.6,'fap'))
    im=show(im,m,CR9,LK(pal=PALN,lw=5.,ground=None)); s=CR9.pr(L['wheel'])[0]; fx=Fx()
    for j9 in range(int(46*e)):
        a=j9*2.39996; r1=(240+((j9*173+g*70)%1100)); q=.16+.10*(j9%3); fx.ink([(s[0]+math.cos(a)*r1,s[1]+math.sin(a)*r1*.72),(s[0]+math.cos(a)*r1*(1+q),s[1]+math.sin(a)*r1*(1+q)*.72)],np.array([1.,2.5+r1/170.]),('#c8f4ff','#ffe6a0','#f4ecff')[j9%3],150)
    im=lay(im,fx); im=glow(im,s[0],s[1],420,'#a8f0ff',.16+.10*e); im=wash(im,1-sm(g/12.),(236,252,255)); im=wash(im,sm((g-144)/12.),(255,246,224)); return gr(im,(vb*3*e,vb*2*e))
# ------------------------------------------------------------------ somebody is still up
CR10=Cam((-6,124,250),(0,88,-140),50); TBX,TBZ,TBH=0,40,58; OLD=(1.12,1.0,.80)
def oldhall(key,cam): return tinted(bg(key,lambda c:olib(c,1.02,1,.8),cam),OLD)
def tablef(m,x,z,w=78,d=30,h=TBH):
    m.box((x,h-2,z),np.eye(3),(w,2.4,d),1.4,LTH,'tbl','t',None,0); m.box((x,h-8,z+d-5),np.eye(3),(w-7,4,1.6),1,LTHD,'tbl','f',None,0); [m.cone((x+s*(w-7),h-4,z+t*(d-6)),(x+s*(w-7),0,z+t*(d-6)),4.2,2.8,LTHD,'tbl',('l',s,t),None,0) for s in(-1,1) for t in(-1,1)]
def scis(m,o,R,k=1.,op=.35,tag='sc'):
    for s in(-1,1): Q=R@rot(s*op*34,0,0); f=lambda x,y,z:V(o)+Q@V(x,y,z)*k; m.box(f(0,s*.5,9),Q,(1.5*k,.6*k,9*k),.5*k,HOF,tag,('b',s),None,0,tz=0); P=[f(s*3.2+math.sin(a)*3.4,s*.5,-7+math.cos(a)*4.4) for a in np.linspace(0,6.283,13)]; m.chain(P,[1.1*k]*13,INKR,tag,('h',s),None,0); m.cone(f(0,s*.5,0),f(s*1.8,s*.5,-4),1.1*k,1.1*k,INKR,tag,('n',s),None,0)
    m.ell(V(o),R,(1.3*k,1.6*k,1.3*k),BRSS,tag,'p',None,0)
def crayon(m,o,R,c,k=1.,tag='cy'): f=lambda x,y,z:V(o)+R@V(x,y,z)*k; m.cone(f(0,1.6,-7),f(0,1.6,6),1.7*k,1.7*k,c,tag,'b',None,0); m.cone(f(0,1.6,6),f(0,1.6,9.4),1.5*k,.4*k,c,tag,'t',None,0); m.cone(f(0,1.6,-4),f(0,1.6,3),1.9*k,1.9*k,CRD,tag,'w',None,0,cap=.3*k)
def gumst(m,o,R,k=1.,tag='gm',half=0): f=lambda x,y,z:V(o)+R@V(x,y,z)*k; m.box(f(0,1,0),R,(7.6*k,.8*k,2.6*k),.5*k,GUM,tag,'g',None,0); m.box(f(-2.4,1,0),R,(5.4*k,1.2*k,3.*k),.6*k,HOF,tag,'w',None,0)
def jamj(m,o,k=1.,tag='jm'): o=V(o); f=lambda x,y,z:o+V(x,y,z)*k; m.cone(f(0,0,0),f(0,13,0),7.4*k,7.4*k,VLV,tag,'j',None,0,cap=2*k); m.cone(f(0,13,0),f(0,16.4,0),7.9*k,7.9*k,CRD,tag,'l',None,0,cap=1*k); m.box(f(0,7,6.8),np.eye(3),(4.6*k,3.6*k,1.2*k),.8*k,CRD,tag,'e',None,0); m.ell(f(0,7,8),np.eye(3),(1.8*k,1.7*k,.8*k),INKR,tag,'s',None,0)
EVX=dict(scis=(-52,TBH+1,56),cry=(-24,TBH+.6,62),gum=(24,TBH+.6,63),jam=(50,TBH,54),boat=(-60,TBH+2,28))
def evid(m,g=0,skip=()):
    'scis' in skip or scis(m,EVX['scis'],rot(-60),.95); 'cry' in skip or [crayon(m,V(EVX['cry'])+V(dx,0,dz),rot(a),c,.95,'cy%d'%i) for i,(dx,dz,a,c) in enumerate(((0,0,70,INKR),(9,-3,110,GLB),(4,5,96,LMPG)))]; 'gum' in skip or gumst(m,EVX['gum'],rot(20),1.); 'jam' in skip or jamj(m,EVX['jam'],1.); 'boat' in skip or boat(m,EVX['boat'],50,.62)
KX,KZ=0,2
def kidt(m,g,rib=0,hea=(0,0,0),che=(0,6,0),face=None,Rh=(-20,TBH+3,34),Lh=(20,TBH+3,34),Rk='relax',Lk='relax',Rf=(.3,-.2,1),Lf=(-.3,-.2,1),Rp=(0,-1,0),Lp=(0,-1,0),y=61,dy=0,ribL=1,x=0,z=0,yaw=0,**k):
    """at the table, on a chair and two dictionaries. hands are where they are in the hall"""
    dy<20 and (m.box((KX+x,17,KZ+z-4),np.eye(3),(13,2,12),1,LTHD,'chr','s',None,0),[m.box((KX+x+(q_%3-1)*1.4,22+q_*6,KZ+z-4),rot(8*(q_-1)),(13,2.8,10),.6,(INKR,LMPG,COT)[q_],'chr',('b',q_),None,0) for q_ in range(3)],[m.cone((KX+x+a_*11,17,KZ+z-4+b_*10),(KX+x+a_*12,0,KZ+z-4+b_*11),2.2,1.8,LTHD,'chr',('l',a_,b_),None,0) for a_ in(-1,1) for b_ in(-1,1)])
    K_=.76; R_=rot(yaw).T; W=lambda v:tuple(R_@(V(v)-V(KX+x,0,KZ+z))/K_); return KD(m,KX+x,KZ+z,yaw,'kd',K_,root=(0,(y+dy)/K_,0),che=che,hea=hea,Ra=(-8,(y+dy)/K_-46,22),La=(8,(y+dy)/K_-46,22),Rh=W(Rh),Lh=W(Lh),Rk=Rk,Lk=Lk,Rf=Rf,Lf=Lf,Rp=Rp,Lp=Lp,ribR=rib,ribL=ribL,swg=math.sin(g*.3)*.8,face=face or dict(mouth='smirk'),**k)
def bookt(m,g,x=0,z=48,c=GLB,k=.72,R=None,rib=0,**kk): openb(m,(x,TBH+2.6,z),rot(0,10,0) if R is None else R,k,g,'kb',rib,c=c,**kk)
def read9(g,S9=(0,1,2,3)):
    """how one reads aloud, with everything one has"""
    q=S9[(g//22)%4]; u=(g%22)/22.; w=math.sin(u*math.pi)**.6
    if q==0: return dict(Rh=lp((-20,TBH+3,34),(-46,TBH+54,20),w),Lh=lp((20,TBH+3,34),(46,TBH+54,20),w),Rk='open',Lk='open',Rf=lp((.3,-.2,1),(-.5,1,.2),w),Lf=lp((-.3,-.2,1),(.5,1,.2),w),Rp=(.2,-.3,1),Lp=(-.2,-.3,1),che=(0,-8*w,0),hea=(0,-6*w,0),face=dict(mouth='schrei',mw=.9,mh=.8,wide=.6,look=(.5,.2),brow=(1.8,1.8)))
    if q==1: return dict(Rh=lp((-20,TBH+3,34),(-16,TBH+30,52),w),Lh=(20,TBH+3,34),Rk='claw',Rf=lp((.3,-.2,1),(.2,.7,.8),w),Rp=(0,-.8,.6),che=(-10*w,10*w,0),hea=(14,4,0),face=dict(mouth='grit',mw=1.,look=(.7,0),brow=(-2,1.)))
    if q==2: return dict(Rh=(-20,TBH+3,34),Lh=lp((20,TBH+3,34),(8,TBH+42,34),w),Lk='point',Lf=lp((-.3,-.2,1),(-.1,1,.2),w),Lp=(-.6,0,.8),che=(4,8,0),hea=(8,2,6*w),face=dict(mouth='o',mw=.7,look=(.6,.1),brow=(1.4,.8),open=.8))
    return dict(Rh=(-20,TBH+3,34),Lh=(20,TBH+3,34),che=(0,14,0),hea=(0,14,0),face=dict(mouth='smirk',look=(.4*math.cos(g*.4),-.8),brow=(1.,1.2)))
def catB(m,g,face=None,x=62,yaw=-52,hea=(0,0,0),k=.84,**kw): cat(m,dict(o=(x,TBH,34),yaw=yaw,k=k,g=g+30,tail=.5,face=face or dict(open=.6,look=(-.5,.1),pup=.5),hea=hea,**kw),'cB')
def peek(m,g,x,z,e,yaw,face,he=(0,0,0),lean=0,**k): G(m,x,z-0,yaw,root=(0,83-26*(1-e),0),che=(0,14+lean,0),hea=he,Ra=(-9,16,10),La=(9,16,-10),face=face,brv=[(3*i,-13*i,-3) for i in(1,2,3)],**{**dict(Rh=(-20,84+10*e,20),Lh=(20,84+10*e,20)),**k})
@shot('r10',168)
def r10(f):
    """ninety-nine years ago, at a quarter past nine"""
    g=two(f); FL=26; im=oldhall('or10',CR10).copy(); m=Mod(); L=tmach(m,(-24,0,-330),-10,g,20.*max(0,30-g),R0=rot(0,2*math.sin(g*2.)*(g<40),0)) if g>=FL else None; JP=78; SEE=94; NOSE=112; TW=138
    if L is not None and g<44: trseat(m,L,-10,g,dict(look=(0,0),brow=(1.8,1.8),wide=.6),mw=1.); girlride(m,L,-12,g,dict(mouth='o',mw=.8,look=(0,0),brow=(1.6,1.6)),wnd=.2); cat(m,dict(o=tuple(L['f'](0,62,9)),yaw=-10,k=.8,g=g,puff=.6))
    elif L is not None:
        w=sm((g-44)/34.); st=math.sin(g*.8)*(w<1); TR(m,-56+10*math.sin(g*.2)*(w<1)-6*w,-250+206*w,14,'tv',g=g,mw=.5,root=(0,46+2*abs(st)-6*w,0),che=(6,14,0),hea=(0,-6,0),Ra=(-10,11+8*max(0,st),12*st),La=(10,11+8*max(0,-st),-12*st),Rh=(-20,82,24),Lh=(20,82,24),Rk='relax',Lk='relax',Rf=(.2,.4,1),Lf=(-.2,.4,1),face=dict(look=(.5,.1),brow=(1.6,1.4),wide=.4,mouth='smile'))
        peek(m,g,58-2*w,-262+206*w,1.,-12,dict(mouth='flat' if g<100 else 'smirk',mw=.8,look=(-.5,-.3),brow=(1.4,1.5)),(0,6,0),lean=6*math.sin(g*.4)*(w<1),Rk='relax',Lk='relax')
    kw=read9(g); kidt(m,g,0,**kw); im=show(im,m,CR10,LK(pal=PALO,lw=4.9)); m=Mod(); tablef(m,TBX,TBZ); evid(m); bookt(m,g)
    # who's that
    B=dict(open=.6,look=(-.5,.1),pup=.5) if g<SEE else dict(open=1.,look=(-.9,.0),pup=.3) if g<TW else dict(open=.55,look=(0,0),pup=.5); nz9=sm((g-NOSE)/10.)*(1-sm((g-NOSE-14)/8.)); same=g>=TW
    catB(m,g,B,x=60-20*nz9,yaw=-52-20*(SEE<=g<TW)+52*sm((g-TW)/6.),hea=(0,10*nz9,0) if not same else (8*math.sin((g-TW)*.4),0,0),puff=.6*(SEE<=g<NOSE),ear=.2*(SEE<=g<NOSE))
    if g>=JP:
        u=bl((g-JP)/12.); P=V(lp((-96,0,46),(-60,TBH,34),u))+V(0,40*math.sin(math.pi*u),0); cat(m,dict(o=(P[0]+20*nz9,P[1],P[2]),yaw=52*(g<TW)+20*(SEE<=g<TW)-0*u if g<TW else 52*(1-sm((g-TW)/6.)),k=.84,g=g+30,tail=.5,sq=1.12 if 0<u<1 else 1.,puff=.6*(SEE<=g<NOSE),ear=.2*(SEE<=g<NOSE),face=dict(open=.7,look=(.2,.1),pup=.5) if g<SEE else dict(open=1.,look=(.9,0),pup=.3) if g<TW else dict(open=.55,look=(0,0),pup=.5),hea=(0,10*nz9,0) if not same else (8*math.sin((g-TW)*.4),0,0)),'cA')
    lampg(m,(34,TBH,22),rot(0),.8); im=show(im,m,CR10,LK(pal=PALO,ground=TBH,lw=4.9)); fx=Fx(); s=CR10.pr(V(-24,60,-330))[0]; im=glow(im,s[0],s[1],1000,'#d8fbff',.8*max(0,1-abs(g-FL)/7.)); p9=CR10.pr(V(34,96,22))[0]; im=glow(im,p9[0],p9[1],480,'#ffd084',.24)
    if SEE<=g<SEE+10: [fx.ink([(q[0]+math.cos(a)*62,q[1]+math.sin(a)*62-30),(q[0]+math.cos(a)*100,q[1]+math.sin(a)*100-30)],np.array([6.,2.]),'#fff6de') for q in(CR10.pr(V(-60,TBH+44,34))[0],CR10.pr(V(60,TBH+44,34))[0]) for a in(-2.2,-1.57,-.9)]
    im=wash(lay(im,fx),1-sm(g/12.),(255,246,224)); return gr(im)
CR11=Cam((14,160,192),(2,85,-4),46)
def past(im,m,fr,cam,key=None):
    """people behind the table, the table, what's on it"""
    im=show(im,m,cam,LK(pal=PALO,lw=5.2)); return show(im,fr,cam,LK(pal=PALO,ground=TBH,lw=5.2))
def lampo(im,cam,a=.22): p9=cam.pr(V(-66,96,10))[0]; return glow(im,p9[0],p9[1],560,'#ffd084',a)
@shot('r11',196)
def r11(f):
    """scissors. crayons. chewing gum. jam"""
    g=two(f); T=(22,42,62,82); OUTR=104; TURN=122; OFF=140; MELT=160; im=oldhall('or11',CR11).copy(); m=Mod(); n=sum(g>=t for t in T); on=T[0]<=g<OUTR; it=(None,'scis','cry','gum','jam')[n] if on else None
    GX,GZ=54,-34; Rg=rot(-20); W=lambda v:tuple(Rg.T@(V(v)-V(GX,0,GZ))); tg=V(EVX[it]) if it else V(0,60,40); a0=V(EVX[(None,'scis','cry','gum','jam')[max(1,n-1)]]) if n else tg; k=sm((g-(T[n-1] if n else 0))/6.); tg=V(lp(tuple(a0),tuple(tg),k)) if on else tg
    out=sm((g-OUTR)/6.)*(1-sm((g-MELT)/10.)); mel=sm((g-MELT)/10.); pnt=sm((g-T[0]+6)/6.)*(1-sm((g-OUTR+2)/5.)); lk=((tg[0]-GX)/110.,-.75) if on else (0,0)
    h=dict(Rh=lp((-24,86,18),W(V(tg)*.55+V(GX-6,104,GZ+30)*.45),pnt),Rk='point' if pnt>.5 else 'relax',Rf=tuple(Rg.T@nz(V(tg)-V(GX-6,108,GZ+30))) if pnt>.3 else (0,-.7,.5),Rp=(0,-1,-.3),Lh=(24,88,18),Lk='relax',Lf=(0,-.6,.7))
    if out>0: sk=3*math.sin(g*2.2)*out*(g<TURN+10); h.update(Rh=lp((-24,86,18),(-34+sk,146,14),out),Lh=lp((24,88,18),(34+sk,146,14),out),Rk='claw',Lk='claw',Rf=(.2,1,.2),Lf=(-.2,1,.2),Rp=(.5,0,.8),Lp=(-.5,0,.8))
    if mel>0: tk=sm((g-MELT-12)/8.); h.update(Rh=lp(lp((-34,146,14),(-24,90,24),mel),W((27,106,42)),tk),Rk='pinch' if tk>.5 else 'relax',Rf=(-.3,-.1,1),Rp=(0,-1,0),Lh=(24,88,18),Lk='relax')
    fc=dict(mouth='smirk',look=(-.5,-.5),brow=(.6,1.4)) if g<T[0] else dict(mouth='flat',mw=.8,look=lk,brow=(1.4,1.4)) if n==1 else dict(mouth='o',mw=.8,look=lk,brow=(1.8,1.6)) if n==2 else dict(mouth='o',wide=.7,look=lk,brow=(2.,1.8)) if n==3 and g<OUTR else dict(mouth='o',wide=1.,pin=1,look=lk,brow=(2.,2.)) if g<OUTR else dict(mouth='schrei',mw=1.2,look=(-.4,-.6),brow=(-2.2,1.)) if g<TURN+8 else dict(mouth='grit',look=(-.5,-.5),brow=(-2.,.9)) if g<OFF+8 else dict(mouth='flat',mw=.7,look=(-.5,-.6),brow=(.4,1.2)) if g<MELT else dict(mouth='smirk',look=(-.5,-.5),brow=(1.6,1.4))
    G(m,GX,GZ,-20,root=(0,86,0),che=(6,20+(4 if on else 0)-16*out,0),hea=(-6+(-22*(lk[0]+.5)) if on else -14,10 if on else 4,0),Ra=(-9,16,10),La=(9,16,-10),face=fc,brv=[(3*i,-13*i,-3) for i in(1,2,3)],**h)
    TR(m,-66,-44,16,'tv',g=g,mw=.4,che=(8,8,0),face=dict(look=(.6,-.3 if g<OUTR else .2),brow=(1.6,1.4),wide=.3,mouth='smile' if g<OUTR or g>=MELT else 'none') if not OUTR<=g<MELT else dict(look=(.8,.1),brow=(2.,1.8),pin=1,mouth='o'))
    tn=sm((g-TURN)/8.); of=sm((g-OFF)/8.)*(1-sm((g-MELT-20)/6.)); kw=read9(g,(1,3,2,3)) if g<TURN-14 else dict(che=(0,8,0),hea=(0,8,0),face=dict(mouth='flat',mw=.7,look=(0,-.8),brow=(1.,1.2)))
    if tn>0: kw=dict(che=(26*tn,2,0),hea=(20*tn,-22*tn,-6*tn),face=dict(mouth='flat',mw=.6,look=(.5,.5),brow=(1.6,1.6),wide=.4) if g<TURN+9 else dict(mouth='grins',mw=1.15,look=(.5,.6),brow=(1.6,1.6),gap=1),Lh=lp((20,TBH+3,34),(22,101,42),of),Lk='pinch' if of>.3 else 'relax',Lf=lp((-.3,-.2,1),(.3,1,.2),of),Lp=(-.3,0,1))
    kidt(m,g,0,**kw); fr=Mod(); tablef(fr,TBX,TBZ); evid(fr,skip=('gum',) if g>=OFF-2 else ()); bookt(fr,g); g>=OFF-2 and gumst(fr,(24,107,44),rot(20,0,70),1.1) if g<MELT+24 else None; lampg(fr,(-74,TBH,14),rot(0),.8,1,'lq'); catB(fr,g,dict(open=.55,look=(-.4,.2),pup=.5),x=70,yaw=-40,k=.8)
    im=past(im,m,fr,CR11); fx=Fx()
    for t0,k_ in zip(T,('scis','cry','gum','jam')): t0+4<=g<t0+13 and rays_(fx,*CR11.pr(V(EVX[k_])+V(0,6,0))[0],g,9,70)
    if OUTR<=g<OUTR+12: p=CR11.pr(V(GX,146,GZ))[0]; [fx.ink([(p[0]+math.cos(a)*190,p[1]+math.sin(a)*170),(p[0]+math.cos(a)*270,p[1]+math.sin(a)*240)],np.array([9.,2.]),'#ff8a70') for a in np.linspace(3.5,5.9,7)]
    im=lampo(lay(im,fx),CR11); return gr(im,shake(f,OUTR,9,12))
# ------------------------------------------------------------------ this is yours, I think
CR12=Cam((20,150,176),(5,90,-6),43)
def corner(m,k,z=48,x=0): Q=rot(0,10,0); p=V(x,TBH+2.6,z)+Q@V(21,3.6,14)*.72; m.box(tuple(p+V(-2.6*k,3*k,-2.*k)),Q@rot(45,-60*k,0),(3.4,.5,3.4),.3,CRD,'dog','c',None,0)
@shot('r12',236)
def r12(f):
    """not the corner"""
    g=two(f); SHO,OH,TIE,BOWT,YAW,FLD,NO,SLP,SHUT=14,32,48,86,108,130,146,170,204; im=oldhall('or12',CR12).copy(); m=Mod(); fr=Mod(); GX,GZ=52,-22; Rg=rot(-28); W=lambda v:tuple(Rg.T@(V(v)-V(GX,0,GZ)))
    a=sm((g-4)/10.); ti=sm((g-TIE)/10.)*(1-sm((g-BOWT-4)/8.)); nn_=sm((g-NO+4)/4.)*(1-sm((g-NO-16)/8.)); sl=sm((g-SLP)/10.)*(1-sm((g-SLP-22)/8.)); wig=math.sin(g*.9)*(TIE+10<g<BOWT); pg=V(-29,82,6); rp=V(38,124,26)
    rh,lh=(-24,90,20),(24,90,20); rh=lp(rh,W(rp),a*(1-ti)*(g<BOWT)); rh=lp(rh,W(pg+V(6+3*wig,2,10)),ti); lh=lp(lh,W(pg+V(14-3*wig,-2,-6)),ti*.0); 
    crn=V(14,TBH+10,58); rh=lp(rh,W(crn+V(4,8,4)),nn_) if g>=NO-4 else rh; rh=lp(rh,W((10,TBH+12,56)),sl) if g>=SLP else rh
    TT_=ti>.3; G(m,GX-22*ti,GZ+2*ti,-28,root=(0,84-8*ti-6*nn_,0),che=(-8*ti,18+6*nn_+8*sl,0),hea=(-8,8+4*nn_,6*ti),Ra=(-9,16,10),La=(9,16,-10),Rh=rh,Lh=lh,Rk='pinch' if (a>.4 and g<BOWT) or sl>.3 else 'open' if nn_>.3 else 'relax',Lk='relax',Rf=(-.4,.1,1) if g<TIE else (-.8,.1,.6) if g<BOWT+6 else (-.2,-.7,.7) if nn_>.3 or sl>.3 else (0,-.6,.6),Rp=(0,-1,0) if nn_<.3 else (0,-.7,-.7),face=dict(mouth='smirk',look=(-.5,-.4),brow=(1.4,1.4)) if g<TIE else dict(mouth='zunge',look=(-.7,-.5),brow=(-.2,1.)) if g<BOWT else dict(mouth='smirk',look=(-.6,-.4),brow=(1.2,1.4)) if g<NO-4 else dict(mouth='schrei',mw=1.,wide=.9,pin=1,look=(-.4,-.8),brow=(2.,2.)) if g<NO+14 else dict(mouth='smirk',look=(-.4,-.8),brow=(.8,1.5)),brv=[(3*i,-13*i,-3) for i in(1,2,3)])
    if TIE+8<=g<BOWT-8: bow(m,V(-24,83,2)+V(math.sin(g*1.3)*1.5,0,0),rot(-20+8*math.sin(g*.9)),.55+.2*sm((g-TIE-8)/20.),'rbt')
    if g<TIE+8: q=lp((GX-10,100,GZ+20),tuple(rp),a); m.chain([V(q)+V(0,0,3),V(q)+V(3+math.sin(g*.3),-9,4),V(q)+V(1,-19,4),V(q)+V(4,-28,5)],[2.]*4,INKR,'rbh','r',None,0,1,.35); bow(m,V(q)+V(0,1,4),rot(-10),.8,'rbb',0)
    TR(m,-70,-40,18,'tv',g=g,mw=.4,che=(8,8,0),hea=(0,14*abs(math.sin(g*.25))*(g>=NO+16) if 0 else 0,0),face=dict(look=(.6,-.2),brow=(1.6,1.4),wide=.3,mouth='smile') if not NO-2<=g<NO+18 else dict(look=(.5,-.4),pin=1,brow=(2.,2.),mouth='o'))
    # her
    base=dict(che=(24,2,0),hea=(20,-20,-4)); rb=1 if g>=BOWT-8 else 0; t_=sm((g-OH)/6.)
    if g<OH: kw=dict(base,face=dict(mouth='smirk',look=(.5,.5),brow=(1.4,1.4)))
    elif g<TIE: kw=dict(base,Rh=lp((-20,TBH+3,34),(-24,100,8),t_),Rk='open',Rf=(.2,1,0),Rp=(1,0,0),face=dict(mouth='o',mw=1.,wide=.8,look=(.5,.3) if g<OH+8 else (-.8,.2),brow=(2.,1.8)))
    elif g<BOWT: kw=dict(che=(8,2,0),hea=(6,-2,4),face=dict(mouth='grins',mw=.9,look=(-.8,.2),brow=(1.6,1.4)))
    elif g<YAW: j=sm((g-BOWT)/5.); kw=dict(che=(0,-4,0),hea=(20*math.sin((g-BOWT)*.7)*(1-sm((g-BOWT-16)/6.)),-4,0),face=dict(mouth='grins',mw=1.15,look=(0,.1),brow=(1.8,1.8),gap=1),dy=3*abs(math.sin((g-BOWT)*.5)))
    elif g<FLD: y9=sm((g-YAW)/7.)*(1-sm((g-YAW-15)/6.)); kw=dict(che=(0,-14*y9,0),hea=(0,-16*y9,8*y9),Rh=lp((-20,TBH+3,34),(-40,122,4),y9),Lh=lp((20,TBH+3,34),(38,126,2),y9),Rk='fist',Lk='fist',Rf=(0,1,0),Lf=(0,1,0),face=dict(mouth='schrei',mw=.8,mh=1.1,open=.08,brow=(1.8,1.6)) if y9>.4 else dict(mouth='flat',mw=.6,open=.55,look=(0,-.5),brow=(1.2,.4)))
    elif g<SLP: fo=sm((g-FLD)/10.)*(1-sm((g-NO)/4.)); kw=dict(che=(0,14,0) if g<NO else (10,-6,0),hea=(6,10,0) if g<NO else (18,-16,0),Lh=lp((20,TBH+3,34),(15,TBH+10,56),fo),Lk='pinch',Lf=(-.2,-.5,.9),face=dict(mouth='zunge' if 0 else 'flat',mw=.7,look=(.4,-.9),brow=(1.,1.2),open=.8) if g<NO else dict(mouth='o',mw=.9,wide=.7,look=(.6,.4),brow=(2.,1.8)))
    elif g<SHUT: kw=dict(che=(0,10,0),hea=(4,8,0),face=dict(mouth='o',mw=.7,look=(.3,-.8),brow=(1.6,1.6)) if g<SLP+20 else dict(mouth='grins',look=(.2,-.7),brow=(1.6,1.6)))
    else: h9=sm((g-SHUT)/8.); kw=dict(che=(6,-4,0),hea=(10,-6*h9,8*h9),Rh=lp((-20,TBH+3,34),(9,TBH+24,22),h9),Lh=lp((20,TBH+3,34),(-9,TBH+20,22),h9),Rk='open',Lk='open',Rf=(1,.2,0),Lf=(-1,.2,0),Rp=(0,0,-1),Lp=(0,0,-1),face=dict(mouth='grins',look=(.4,.3),brow=(1.8,1.6)) if g<SHUT+16 else dict(eyes='froh',mouth='smirk',brow=(1.8,1.6)))
    kidt(m,g,rb,**kw)
    if g>=SHUT: h9=sm((g-SHUT)/8.); tome(m,tuple(V(lp((-9,TBH+2,46),(-9,TBH+8,18),h9))+rot(0)@V(0,0,0)),rot(0,80*h9,0)@np.eye(3),0,.72,'hug',GLB) if h9<1 else m.box((0,TBH+20,17),rot(0,-6,0),(11.5,14,3.4),1.2,GLB,'hug','b',None,0); h9>=1 and m.box((0,TBH+20,17),rot(0,-6,0),(10.8,13.4,2.6) if 0 else (10.6,14.2,2.4),.8,CRD,'hug','p',None,0)
    tablef(fr,TBX,TBZ); evid(fr,skip=('gum',)); g<SHUT and bookt(fr,g); FLD<=g<NO+8 and corner(fr,sm((g-FLD-6)/8.)*(1-sm((g-NO)/5.)))
    if g>=SLP: sq=V(lp(tuple(V(GX,0,GZ)+Rg@V(rh)+V(-3,-3,5)),(2,TBH+7,46),sm((g-SLP-14)/6.))) if g<SHUT else None; sq is not None and m.box(tuple(sq),rot(6,10 if g>=SLP+20 else 40,0),(4.,.5,10.),.3,CRD,'slp','s',None,0)
    lampg(fr,(-74,TBH,14),rot(0),.8,1,'lq'); im=past(im,m,fr,CR12); fx=Fx()
    if BOWT-8<=g<BOWT+4: p=CR12.pr(V(-20,84,0))[0]; rays_(fx,p[0],p[1],g,10,80)
    if NO<=g<NO+10: p=CR12.pr(crn)[0]; [fx.ink([(p[0]+math.cos(a)*110,p[1]+math.sin(a)*100),(p[0]+math.cos(a)*180,p[1]+math.sin(a)*160)],np.array([9.,2.]),'#ff8a70') for a in np.linspace(3.4,6.,7)]
    im=lampo(lay(im,fx),CR12); return gr(im,shake(f,NO,9,8))
# ------------------------------------------------------------------ it would be so easy
CR13=Cam((20,148,176),(6,90,-8),43)
def hugb(m,x=0,y=TBH+20,z=17,R=None,tag='hug'): R=rot(0,-6,0) if R is None else R; m.box((x,y,z),R,(11.5,14,3.4),1.2,GLB,tag,'b',None,0); m.box((x,y,z),R,(10.6,14.2,2.4),.8,CRD,tag,'p',None,0); m.box((x-3,y+15,z),R@rot(0,0,-6),(2.6,5,.5),.3,CRD,tag,'s',None,0)
@shot('r13',236)
def r13(f):
    """all twenty of them. with one pair of scissors"""
    g=two(f); SEE,TAK,HOLD,SAD,DOWN,GIV,HUG,ARM=16,30,48,64,112,132,160,182; im=oldhall('or13',CR13).copy(); m=Mod(); fr=Mod(); GX,GZ=50,-14; Rg=rot(-28); S13=V(-34,TBH+1,18); a=sm((g-TAK+4)/9.); up=sm((g-HOLD+6)/10.); W=lambda v:tuple(Rg.T@(V(v)-V(GX-(40*a*(1-up)),0,GZ-8*a*(1-up)))); dn=sm((g-DOWN)/14.); gv=sm((g-GIV)/10.); hg=sm((g-HUG)/9.); ar=sm((g-ARM)/10.)
    s1=V(24,122,30); s2=V(22,104,36); s3=V(8,96,38); sp=V(lp(lp(lp(tuple(S13+V(0,3*a,0)),tuple(s1),up),tuple(s2),dn),tuple(s3),gv)); hand9=lp((-24,90,20),W(V(lp(tuple(S13+V(6,5,-6)),tuple(sp+V(3,-9,-1)),up))),a if g<GIV+18 else 1-sm((g-GIV-18)/8.))
    G(m,GX-(40*a*(1-up)),GZ-8*a*(1-up),-28,root=(0,84-8*a*(1-up)-14*hg,0),che=(-16*a*(1-up)-10*hg,14+22*a*(1-up)-10*up*(1-dn)+10*dn,0),hea=(-6,(6 if g<HOLD else -4 if g<SAD else 12*dn+4)+6*hg,-6*dn+10*hg),Ra=(-9,16,10),La=(9,16,-10),Rh=hand9 if hg<.1 else lp(hand9,W((-14,92,-14)),ar),Rk='pinch' if TAK<=g<GIV+18 else 'open' if hg>.3 else 'relax',Rf=(-.4,.1,1) if g<HUG else (-1,.1,-.2),Rp=(0,-1,0) if g<HUG else (0,0,1),Lh=lp((24,90,20),W((12,84,14)),ar),Lk='open' if ar>.3 else 'relax',Lf=(-.2,-.6,.7) if ar<.3 else (-1,.2,.1),Lp=(0,0,-1),
      face=dict(mouth='flat',mw=.8,look=(-.8,-.7),brow=(-.4,1.4)) if g<TAK else dict(mouth='flat',mw=.8,look=(-.8,-.8),brow=(-1.6,.8)) if g<HOLD else dict(mouth='flat',mw=.9,look=(-.3,.1),brow=(-1.8,.6),open=.8) if g<SAD else dict(mouth='flat',mw=.8,look=(-.6,-.4) if (g//24)%2 else (-.1,.0),brow=(1.2,-.6),open=.85) if g<DOWN else dict(mouth='flat',mw=.6,look=(-.5,-.6),brow=(1.8,-.2),open=.75) if g<GIV else dict(mouth='smirk',look=(-.6,-.4),brow=(1.6,.8)) if g<HUG else dict(mouth='o',mw=.7,wide=.8,look=(-.3,-.8),brow=(2.,1.8)) if g<ARM else dict(eyes='froh',mouth='smirk',brow=(1.8,1.)),brv=[(3*i,-13*i,-3) for i in(1,2,3)])
    TR(m,-72,-40,18,'tv',g=g,mw=.4,che=(8,8,0),hea=(0,8*dn,0),hat=0 if g>=HUG+20 else 1,Lh=(20,74,24) if g>=HUG+20 else (34,48,8),Lk='pinch' if g>=HUG+20 else 'relax',Lf=(0,.2,1) if g>=HUG+20 else (0,-1,.2),face=dict(look=(.5,-.2),brow=(1.4,1.2),mouth='smile') if g<TAK else dict(look=(.6,.1),brow=(2.,1.),mouth='none',wide=.4) if g<GIV+8 else dict(eyes='froh',brow=(1.8,1.8),mouth='smile') if g<HUG+30 else dict(fog=1,brow=(1.9,.8),mouth='smile'))
    if g>=HUG+20: bowlr(m,V(-72,0,-40)+rot(18)@V(20,80,28),rot(18,30,0),1.05,'ht9')
    lx=.5 if g>=HOLD else -.7
    if g<HUG: tk9=sm((g-GIV-4)/8.); kidt(m,g,1,che=(6 if g<HOLD else 18,-4 if g<SAD else 4,0),hea=(6 if g<HOLD else 18,(-6 if g<HOLD else -14 if g<SAD else 2 if g<GIV else -14),8 if g<HOLD else 0),Rh=(9,TBH+24,22),Lh=(-9,TBH+20,22) if tk9<.05 else lp((-9,TBH+20,22),(8,94,34),tk9),Rk='open',Lk='open' if tk9<.5 else 'pinch',Rf=(1,.2,0),Lf=(-1,.2,0) if tk9<.3 else (.3,.8,.4),Rp=(0,0,-1),Lp=(0,0,-1) if tk9<.3 else (0,0,1),face=dict(eyes='froh',mouth='smirk',brow=(1.8,1.6)) if g<HOLD-4 else dict(mouth='flat',mw=.6,look=(.6,.7),brow=(1.8,1.2)) if g<SAD else dict(mouth='sad' if 0 else 'flat',mw=.6,look=(.4,-.7) if g<SAD+22 else (.5,.6),brow=(2.,-.8),open=.8) if g<GIV else dict(mouth='o',mw=.7,wide=.5,look=(.5,.2),brow=(1.9,1.6)) if g<GIV+14 else dict(mouth='grins',look=(.6,.7),brow=(1.8,1.8),gap=1)); hugb(m)
    else:                                                       # and then she's round her neck
        px=lp((0,0,0),(20,0,-6),hg); kidt(m,g,1,x=px[0],z=px[2],yaw=70*hg,dy=2+8*hg+1.6*math.sin(g*.5)*hg,che=(0,6*hg,0),hea=(0,-6*hg,-8*hg),Rh=lp((0,96,24),(58,112,-2),hg),Lh=lp((-9,TBH+20,22),(52,112,-34),hg),Rk='open',Lk='open',Rf=(.6,.4,-.6) if 0 else (0,.3,1),Lf=(0,.3,1),Rp=(1,0,0),Lp=(-1,0,0),face=dict(eyes='froh',mouth='grins',mw=.9,brow=(1.8,1.8)))
    tablef(fr,TBX,TBZ); evid(fr,skip=('gum','scis')); g>=HUG and (openb(fr,(-22,TBH+2.6,44),rot(12,10,0),.72,g,'kb',0),scis(fr,(4,TBH+1.6,52),rot(40),.95)); lampg(fr,(-74,TBH,14),rot(0),.8,1,'lq')
    g<HUG and scis(m if g>=TAK+4 else fr,tuple(sp),(rot(-60)@rot(0,20*(1-up),0) if g<HOLD else rot(10)@rot(0,-70+30*gv,0)),.95,.2+.5*max(0,math.sin((g-HOLD)*.5))*(HOLD<=g<SAD)); im=past(im,m,fr,CR13); im=lampo(im,CR13); return gr(im)
# ------------------------------------------------------------------ hold still, please
CR15=Cam((-4,132,206),(-4,92,-10),44)
def group15(g,flash=0):
    im=oldhall('or15',CR15).copy(); m=Mod(); fr=Mod(); u=g-18; GX,GZ=40,-6
    kidt(m,g,1,che=(0,0,0),hea=(0,-6,6),Rh=(9,TBH+24,22),Lh=(-9,TBH+20,22),Rk='open',Lk='open',Rf=(1,.2,0),Lf=(-1,.2,0),Rp=(0,0,-1),Lp=(0,0,-1),face=dict(mouth='grins',mw=1.2,look=(0,.1) if u<14 else (-.7,.1),brow=(1.8,1.8),gap=1)); hugb(m)
    G(m,GX,GZ,-14,root=(0,72,0),che=(-6,16,-8),hea=(4,-4,10),Ra=(-9,16,10),La=(9,16,-10),Rh=(-26,96,-4),Lh=(26,112,30),Rk='open',Lk=([(4,8,6),(4,8,6),(86,98,60),(88,98,60)],[(3.4,2.0,1.2),(4.9,5.2,3.4),(2.6,7.2,5.4),(-.4,7.6,6.0)],9),Rf=(-1,.1,.2),Rp=(0,0,1),Lf=(.1,1,.1),Lp=(0,0,1),face=dict(mouth='grins',mw=1.1,look=(-.2,.1) if u<14 else (-.8,.1),brow=(1.4,1.6)) if u<16 else dict(mouth='o',look=(-.8,.1),wide=.8,brow=(1.8,1.8)),brv=[(3*i,-13*i,-3) for i in(1,2,3)])
    if u>=0:                                                    # the gentleman with the camera would like to be on it too
        SL=14
        if u<SL: q=u/float(SL); st=math.sin(u*1.5); x,z=lp((-150,150,0),(-64,34,0),q)[:2]; TR(m,x,z,150-30*q,'tv',g=g,mw=1.6,root=(0,47+3*abs(st),0),che=(0,16,0),Ra=(-10,11+16*max(0,st),20*st),La=(10,11+16*max(0,-st),-20*st),Rh=(-34,64,20*st),Lh=(34,64,-20*st),Rk='fist',Lk='fist',Rf=(0,-.3,1),Lf=(0,-.3,1),wind=.5,face=dict(look=(0,0),brow=(1,1)))
        else:
            q=min(1.,(u-SL)/8.); Y=80; pit=-84*sm(q*1.3); h9=V(-58,70+34*math.sin(math.pi*.55*q),30); Rq=rot(Y)@rot(0,pit,0); at=lambda x,y,z:tuple(h9+Rq@V(x,y,z)); trav(dict(root=tuple(h9),pel=(Y,pit,0),che=(Y,pit+8,0),hea=(Y-60*q,pit*.4+10,0),Ra=at(-15,-30,20),La=at(14,-34,8),Rft=(Y,pit,0),Lft=(Y,pit+20,0),Rh=at(-44,44,8),Lh=at(46,38,12),Rk='open',Lk='open',Rf=tuple(Rq@V(-1,.5,.1)),Lf=tuple(Rq@V(1,.5,.1)),face=dict(look=(.1,.1),pin=1,brow=(2.,2.),mouth='o'),mw=2.6,up=.7,g=g,hat=0,wind=.5),m); bowlr(m,h9+V(30,64+20*q,-6),rot(20,-20,30+60*q),1.05,'h15'); crayon(fr,(-40+70*q,TBH-40,96),rot(70),INKR,1.,'cyr') if 0 else None
    tablef(fr,TBX,TBZ); evid(fr,skip=('gum','boat')); catB(fr,g,dict(open=.55,look=(0,0),pup=.5),x=62,yaw=-6,k=.8); cat(fr,dict(o=(-60,TBH,34),yaw=6,k=.8,g=g+30,tail=.5,face=dict(open=.55,look=(0,0) if u<16 else (0,.8),pup=.5)),'cA')
    return past(im,m,fr,CR15)
def sep_(im): a=im.astype(np.float32)@np.array((.34,.50,.16),np.float32); a=np.clip((a-20)*1.12,0,255)[...,None]/255.; return np.clip(a*np.array((250,226,184),np.float32)+(1-a)*np.array((58,36,38),np.float32),0,255).astype(np.uint8)
def photo7(kind=1):
    k='ph7%d'%kind
    if k in _bg: return _bg[k]
    fn=os.path.join(os.path.dirname(os.path.abspath(__file__)),'cache7_%d.png'%kind)
    if os.path.exists(fn): _bg[k]=cv2.cvtColor(cv2.imread(fn),cv2.COLOR_BGR2RGB); return _bg[k]
    if kind: a=group15(18+20)
    else:
        a=oldhall('or15',CR15).copy(); m=Mod(); fr=Mod(); kidt(m,4,0,che=(0,0,0),hea=(0,-4,4),Rh=(9,TBH+24,22),Lh=(-9,TBH+20,22),Rk='open',Lk='open',Rf=(1,.2,0),Lf=(-1,.2,0),Rp=(0,0,-1),Lp=(0,0,-1),face=dict(mouth='smirk',look=(0,.1),brow=(1.8,1.6))); hugb(m); tablef(fr,TBX,TBZ); evid(fr,skip=('gum','boat')); catB(fr,4,dict(open=.55,look=(0,0),pup=.5),x=62,yaw=-6,k=.8); a=past(a,m,fr,CR15)
    a=sep_(a); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-.34*np.clip(np.hypot((xx-960)/1100,(yy-540)/640)-.55,0,1); a=np.clip(a*v[...,None],0,255).astype(np.uint8); o=np.full((H,W,3),(244,232,206),np.uint8); q=cv2.resize(a,(1700,900),interpolation=cv2.INTER_AREA); o[70:970,110:1810]=q; cv2.rectangle(o,(110,70),(1809,969),(96,66,56),5,cv2.LINE_AA); cv2.imwrite(fn+'_%d.png'%os.getpid(),cv2.cvtColor(o,cv2.COLOR_RGB2BGR)); os.replace(fn+'_%d.png'%os.getpid(),fn); _bg[k]=o; return o
@shot('r14',92)
def r14(f):
    """he'd have liked to be on it too"""
    g=two(f); FLS=38
    if g<FLS: im=lampo(group15(g),CR15); fx=Fx(); 18+14<=g<18+24 and boom_(fx,CR15,(-56,60,52),g-32,.7); im=lay(im,fx); return gr(wash(im,sm((g-FLS+4)/4.),(255,252,240)))
    im=photo7(1).copy(); k=1+.05*sm((g-FLS)/54.); im=cv2.warpAffine(im,np.float32([[k,0,960*(1-k)],[0,k,500*(1-k)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return wash(im,1-sm((g-FLS-2)/12.),(255,252,240))
# ------------------------------------------------------------------ and home
CR17=Cam((26,118,292),(14,84,-90),49)
def folded(key,m0,cam,T):
    if key not in _bg:
        st=sticker(m0,cam,LK(pal=PALN,lw=5.)); a8=st[...,3].astype(np.uint8); cs_,_h=cv2.findContours((a8>60).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); fl_=np.zeros((H,W),np.uint8); cv2.drawContours(fl_,cs_,-1,255,-1); ho=(fl_>0)&(a8<200); st[ho]=(250,242,224,255); ys,xs=np.where(st[...,3]>40); _bg[key]=st; _bg[key+'b']=(max(0,xs.min()-4),max(0,ys.min()-4),min(W,xs.max()+4),min(H,ys.max()+4))
    return foldpaint(_bg[key],_bg[key+'b'],T)
@shot('r15',232)
def r15(f):
    """page forty-one"""
    g=two(f); TAP=26; DN=64; HB=80; HI_=104; UPP=114; FO=132; T=[bl((g-FO-6)/8.),bl((g-FO-15)/8.),bl((g-FO-24)/7.)]; DG=FO+32; CL=DG+30; LMP=CL+8; lm=sm((g-LMP)/5.); im=warm(hallw('or17',CR17,.66),bg('or17l',lambda c:olib(c),CR17),lm).copy(); m=Mod(); m0=Mod(); gg=min(g,FO)
    L=tmach(m0,MP,MYW,gg,2.); Rm=rot(MYW); rt=V(FT3[0]+4,56,FT3[2]-12); dn=sm((gg-DN)/7.); bw=sm((gg-HB)/9.)*(1-sm((gg-UPP)/8.)); tp=8*max(0,math.sin((gg-TAP)*.55))*(TAP<=gg<DN-4); hv=(1-dn)*sm((gg-14)/8.); wb=1.5*math.sin(gg*.5)*hv; kk=7*math.exp(-(gg-HI_)/3.) if gg>=HI_ else 0; Yw=MYW+44*sm((gg-DN-6)/10.); Rm=rot(Yw)
    hp_=tuple(rt+Rm@V(-20,18,44)); T_=trav(dict(root=tuple(rt+V(wb,-3*bw,0)),pel=(Yw,8*bw,3*wb),che=(Yw,-4*hv+50*bw+kk,3*wb),hea=(Yw,20*hv+22*bw+kk*.6,0),Ra=tuple(rt+Rm@V(-10,-45+(4+tp)*hv+16*hv*(1-dn)*0,26*hv)),La=tuple(rt+Rm@V(10,-45,-4)),Rft=(Yw-14,-24*hv,0),Lft=(Yw+16,0,0),Rh=tuple(rt+Rm@V(-40,18,12)) if gg<HB-8 else lp(tuple(rt+Rm@V(-40,18,12)),hp_,sm((gg-HB+8)/9.)) if gg<UPP+6 else lp(hp_,tuple(rt+Rm@V(-18,64,16)),sm((gg-UPP-6)/7.)),Lh=tuple(rt+Rm@V(40,18,12)) if gg<HB-8 else tuple(rt+Rm@V(34,2,10)),Rk='open' if gg<HB-8 else 'pinch' if gg<UPP+6 else 'open',Lk='open' if gg<HB-8 else 'relax',Rf=tuple(Rm@V(-1,.3,.2)) if gg<HB-8 else tuple(Rm@V(.5,-.3,1)) if gg<UPP+6 else tuple(Rm@V(.6,1,0)),Lf=tuple(Rm@V(1,.3,.2)) if gg<HB-8 else tuple(Rm@V(.1,-1,.2)),hat=0 if gg>=HB-1 else 1,mw=.7,up=.8*dn*(1-bw),g=gg,
        face=dict(look=(-.1,-.9),brow=(1.8,1.4),wide=.3) if gg<DN else dict(look=(0,.1),brow=(1.2,1.4),mouth='smile') if gg<HB-6 else dict(eyes='froh',brow=(1.8,1.8)) if gg<HI_ else dict(eyes='zu',brow=(1.8,1.8),mouth='o') if gg<HI_+8 else dict(eyes='froh' if gg>=UPP+8 else None,look=(.3,.4),brow=(1.9,1.8),mouth='smile')),m0)[1]
    if gg>=HB-1: bowlr(m0,V(hp_)+Rm@V(0,-2,8),rot(Yw-20,30,0),1.08,'h17')
    b=V(T_['h'](.4,9.6,8.6)); Q=T_['Rh']@rot(0,-48,0)
    if gg>=HI_: m0.box(b,Q,(10.4,5.,1.3),.6,INKR,'mk','m',None,0); m0.box(b+Q@V(0,0,.5),Q,(8.6,3.4,1.2),.5,TSK,'mk','n',None,0); [m0.box(b+Q@V(x9,0,1.),Q,(1.0,1.9,1.),.3,INKR,'mk',('d',x9),None,0) for x9 in(-5.4,-1.8,1.8,5.4)]
    if g<FO: im=show(im,m0,CR17,LK(pal=PALN,lw=5.))
    else: q_,cx,cy=folded('st7',m0,CR17,T)
    X,Z,Yg=64,38,-46; Rg=rot(Yg); W=lambda v:tuple(Rg.T@(V(v)-V(X,0,Z))); rs=(-26,94,18); up_=(-30,146,4); hit=HI_-4<=g<HI_+6; r1=W(b+V(8,13,3)); hb=lp(rs,up_,sm((g-HI_+20)/10.)) if g<HI_-4 else lp(up_,r1,bl((g-HI_+4)/4.)) if g<HI_+6 else lp(r1,rs,sm((g-HI_-6)/9.))
    G(m,X,Z,Yg+10*sm((g-DG)/8.),root=(0,83,0),che=(0,6+12*hit,0),hea=(0,6 if g<DG else 16,0),Rh=hb,Rk='fist',Rf=(.2,-.2,1) if hit else (0,.4,.8),Lh=(22,88,18),Lk='relax',face=dict(mouth='flat',mw=.7,look=(-.3,-.4),brow=(1.2,1.6)) if g<DN else dict(mouth='smirk',look=(-.3,0),brow=(1.2,1.4)) if g<HI_-14 else dict(mouth='zunge',look=(-.3,-.3),brow=(-.2,1.2)) if g<HI_+4 else dict(mouth='smirk',look=(-.3,.1),brow=(1.4,1.4)) if g<FO else dict(mouth='grins',look=(-.4,-.3) if g<DG else (-.2,-.9),brow=(1.4,1.6)),brv=[(3*i,-13*i,-3) for i in(1,2,3)]); fd=nz(V(0,-.92,-.2) if hit else V(.2,-.8,.5)); stampv(m,V(X,0,Z)+Rg@V(hb)+fd*(8 if hit else 3),frame(-fd,(0,0,1)),1.05)
    o9=1-bl((g-CL)/4.); bo=V(20,0,62); tome(m,tuple(bo),rot(4),o9,1.25,c=GLB); g>=CL and m.box(tuple(bo+V(20,10,22)),rot(4),(3.2,.5,9),.3,CRD,'bm','b',None,0)
    cat(m,dict(o=(-92,0,96),yaw=30,k=1.02,g=g,tail=.5,face=dict(open=.6,look=(.4,.2) if g<DG else (.6,-.2),pup=.5),hea=(10,-6 if g<DG else 8,0))); im=show(im,m,CR17,LK(pal=PALN,lw=5.)); fx=Fx()
    if g>=FO:
        if g<DG: im=paste(im,q_,cx,cy,0,1.)
        elif g<CL-2: u=(g-DG)/float(CL-2-DG); e=sm(u); tb=CR17.pr(V(20,22,62))[0]; im=paste(im,q_,cx+(tb[0]-cx)*e+60*math.sin(u*6)*(1-u),cy+(tb[1]-cy)*e**1.4-150*math.sin(u*math.pi),-300*e,1-.70*e)
    if HI_<=g<HI_+9: t=(g-HI_)/9.; s=CR17.pr(b)[0]; [fx.ink([(s[0]+math.cos(a)*(70+90*t),s[1]+math.sin(a)*(70+90*t)),(s[0]+math.cos(a)*(120+150*t),s[1]+math.sin(a)*(120+150*t))],np.array([9.,2.])*(1-t)+1,'#ff8a80') for a in np.linspace(.2,6.4,11)]
    CL+3<=g<CL+14 and dusty(fx,CR17,(44,6,80),(g-CL-3)/11.,.6,8,3); im=lay(im,fx)
    if g<FO: s=CR17.pr(L['wheel'])[0]; im=glow(im,s[0],s[1],320,'#a8f0ff',.14)
    im=wash(im,1-sm((g-2)/12.),(236,252,255)); s1,s3=shake(f,HI_,8,7),shake(f,CL+3,7,6); return gr(im,(s1[0]+s3[0],s1[1]+s3[1]))
# ------------------------------------------------------------------ so that's who that is
def frame7(kind):
    def f():
        o=np.zeros((560,860,4),np.uint8); P=Pt(860,560,781); P.fill(R(0,0,860,560),'#e8b84a','#a8703a',tex=.06,line=7); P.fill(R(34,34,792,492),'#8a5240',line=5); a=P.out(); a=np.dstack([a[...,:3],np.full(a.shape[:2],255,np.uint8)]) if a.shape[2]==3 else a.copy(); ph=cv2.resize(photo7(kind)[70:970,110:1810],(768,468),interpolation=cv2.INTER_AREA); a[46:514,46:814,:3]=ph; a[...,3]=255; return a
    return cached('od7fr%d'%kind,f)
FR9=((40,232,-257),(62,0,0),(0,-40.4,0))
def onwall(im,cam,kind,dk=1.): d=im.astype(np.float32); hang(d,cam,'od7fr%d'%kind,frame7(kind),*FR9,dark=dk); return np.clip(d,0,255).astype(np.uint8)
CR18=Cam((20,166,-14),(36,170,-259),44)
@shot('r16',150)
def r16(f):
    """ninety-nine years old. still pink"""
    g=two(f); LK9,OPN,CHW,CRK=20,40,66,84; im=onwall(odesk(CR18,-70.,1.,top=0),CR18,1); m=Mod(); X,Z=-4,-190; ch=max(0,math.sin((g-CHW)*.9))*(CHW<=g<CRK); ouch=CRK<=g<CRK+26; hu=sm((g-OPN+12)/10.)*(1-sm((g-CHW)/6.))
    G(m,X,Z,200 if 0 else 20,root=(0,83,0),che=(6,-4,0),hea=(16 if g<LK9 or g>=CRK+26 else -6,-14 if g<LK9 or g>=CRK+26 else 4,(10 if ouch else 0)),Rh=lp((-24,84,16),(2,122,26),hu) if not ouch else (-15,134,14),Lh=lp((24,84,16),(12,120,26),hu),Rk='pinch' if hu>.3 else 'open' if ouch else 'relax',Lk='pinch' if hu>.3 else 'relax',Rf=(.6,.6,.4) if not ouch else (.3,1,.1),Lf=(-.6,.6,.4),Rp=(0,-.2,-1) if not ouch else (1,0,0),Lp=(0,-.2,-1),face=dict(mouth='smirk',look=(.6,.7),brow=(1.6,1.6)) if g<LK9 else dict(mouth='flat',mw=.7,look=(.2,-.8),brow=(1.2,1.4)) if g<CHW-6 else dict(mouth='o' if ch<.5 else 'flat',mw=.8,look=(.3,.2),brow=(1.,1.2)) if g<CRK else dict(eyes='zu',mouth='grit',mw=1.,brow=(-1,1.8)) if ouch else dict(mouth='grins',mw=.8,look=(.7,.7),brow=(1.6,1.6)),brv=[(-3*i,-13*i,-3) for i in(1,2,3)])
    hu>.3 and g<CHW and gumst(m,V(X,0,Z)+rot(20)@V(8,127,31),rot(20,0,24),1.15); im=show(im,m,CR18,LK(pal=PALN,lw=5.4,ground=None)); fx=Fx()
    if CRK<=g<CRK+9: s=CR18.pr(V(X+4,128,Z+14))[0]; [fx.ink([(s[0]+math.cos(a)*70,s[1]+math.sin(a)*70),(s[0]+math.cos(a)*130,s[1]+math.sin(a)*130)],np.array([8.,2.]),'#fff6de') for a in np.linspace(0,6.283,10)[:-1]]
    im=lay(im,fx); return gr(im,shake(f,CRK,6,6))
def jamb(m,o,R,k=1.,tag='jb',g=0):
    tome(m,tuple(o),R,0,1.15*k,tag,VLV,t=1.3); [m.ell(V(o)+R@V(x,17.6,z)*k,R,(a*k,1.3*k,b*k),INKR,tag+'j',('s',i),None,0) for i,(x,z,a,b) in enumerate(((8,-6,7,5),(17,4,6,7),(10,11,5,4)))]; [m.chain([V(o)+R@V(x,17,z)*k,V(o)+R@V(x+dx,11-l*.2,z+dz)*k,V(o)+R@V(x+dx,14-l,z+dz)*k],[1.9*k,1.7*k,2.5*k],INKR,tag+'j',('d',i),None,0) for i,(x,z,dx,dz,l) in enumerate(((20,4,8,1,9),(10,14,1,7,11),(16,12,2,8,6)))]
@shot('r17',262)
def r17(f):
    """he waits"""
    g=two(f); PU,FL=26,34; HIT=FL+12; CLK,LKH,PAN,ANT,DROP=72,112,136,166,196; mins=-75.-(g/24.*1.); im=onwall(odesk(CR1,mins,1.,top=0),CR1,1); m=Mod(); X=-140; CB=1.65; mf=Mod(); pn=sm((g-PAN)/12.); u=g; dr=bl((g-DROP)/7.)
    G(m,X,-224,0,root=(0,83,0),che=(16*pn,8+10*pn,0),hea=((24 if HIT<=g<ANT else -30 if g>=DROP-2 else 0),2 if g>=HIT else 12,0),Rh=(-24,99,34) if g<HIT+6 or pn>0 else (14,100,26),Lh=lp((26,99,34) if g<HIT+6 else (-10,104,28),(66,104,66),pn),Rk='relax',Lk='relax' if pn<.3 else 'fist',Rf=(.4,-.2,1) if g<HIT+6 or pn>0 else (1,.1,.3),Rp=(0,-1,0),Lf=(-.4,-.2,1) if g<HIT+6 else (-1,.1,.3) if pn<.3 else (.5,-.1,1),Lp=(0,-1,0),face=dict(mouth='smirk',look=(-.1,-.8),brow=(.4,1.)) if g<HIT else dict(mouth='o',wide=.7,look=(.6,-.6),brow=(1.6,1.6)) if g<HIT+10 else dict(mouth='flat',look=(.9,0),brow=(-1.6,.6),open=.75) if g<ANT else dict(mouth='flat',mw=.8,look=(.4,-.8),brow=(.4,1.6)) if g<DROP else dict(mouth='o',wide=.8,look=(-.8,-.5),brow=(1.9,1.7)),brv=[(3*i,-13*i,-3) for i in(1,2,3)]); im=show(im,m,CR1,LK(pal=PALN,lw=5.2)); im=odtop(im,CR1); m=Mod(); lampdesk(m)
    z=CUPZ+16*sm((u-PU)/float(FL-PU)); p=V(CUPX,97,z)
    if u<FL: cup9(m,p+V(0,5*CB*.9,0),CB,rot(20,12*sm((u-FL+4)/4.),0))
    else:
        tt=u-FL; p,dn=fallp((CUPX,97,z),tt)
        if not dn: cup9(mf,p,CB,rot(20,22*tt,8*tt))
        else: shards(mf,(p[0],4,p[2]),u-HIT+1,8,1.3,3); mf.ell((p[0],1,p[2]),np.eye(3),(min(20,4+3*(u-HIT)),.8,min(12,3+2*(u-HIT))),BTS,'tea','t',None,0)
    if pn>0:                                                    # a dustpan. for him
        q=V(lp((X+66,98,-158),(CATX-20,98,-124),pn)); Q=rot(60); m.box(q,Q,(12,1.2,10),.8,GLB,'pan','b',None,0); [m.box(q+Q@V(s*11,3,0),Q,(1.2,3.4,10),.6,GLB,'pan',('s',s),None,0) for s in(-1,1)]; m.box(q+Q@V(0,3,-9.4),Q,(12,3.4,1.2),.6,GLB,'pan','k',None,0); m.cone(q+Q@V(0,3,-10),q+Q@V(0,5,-25),1.9,1.7,GLB,'pan','h',None,0); m.box(q+Q@V(2,4.,0),Q@rot(20),(8,1.6,2.6),.8,BTS,'brm','b',None,0); m.box(q+Q@V(2,2.2,1),Q@rot(20),(7.6,2,1.4),.6,TG1,'brm','h',None,0)
    a1=sm((u-PU+6)/6.)*(1-sm((u-FL-2)/6.)); o=V(CATX,97,-152); P=[lp((CATX-6,100,-138),(CUPX+3,107,CUPZ-12+16*sm((u-PU)/8.)),a1),(CATX+6,100,-138)]
    ff=dict(open=.55,look=(-.6,-.6),pup=.5) if g<PU else dict(open=.5,look=(-.5,-.9),pup=.5) if g<HIT+4 else dict(open=.45,look=(0,0),pup=.4) if g<CLK-14 else dict(open=.6,look=(-.5,-.8),pup=.5) if g<CLK else dict(open=.9,look=(.3,.95),pup=.6) if g<CLK+22 else dict(open=1.,look=(-.5,-.8),pup=.8) if g<LKH else dict(open=1.,look=(-.9,.3),pup=.85,mouth='sad') if g<PAN+12 else dict(open=.5,look=(-.6,-.7),pup=.5,mouth='sad') if g<ANT else dict(open=.8,look=(.2,-.8),pup=.6) if g<DROP else dict(open=1.,look=(-.9,-.3),pup=.3)
    cat(m,dict(o=tuple(o),yaw=-6 if g<LKH else -24,k=1.04,g=g,tail=.5 if g<LKH else .1,paws=P,ear=.8*sm((g-LKH-8)/8.)*(g<DROP),face=ff,hea=(-10*(a1>.2)+(8 if CLK<=g<CLK+22 else 0)-(14 if g>=DROP else 0),6+6*(a1>.2)-(20 if CLK<=g<CLK+22 else 0)+(8 if PAN+12<=g<ANT else 0),0)))
    if g>=ANT:                                                  # excuse us
        for j in range(13):
            x=74-3.6*(g-ANT)+j*11.5; 
            if x>70 or x<-212: continue
            z9=-116-6*math.sin(x*.05); w=1.2*math.sin(g*1.4+j); q=V(x,98.6,z9); [m.ell(q+V(dx,0,0),np.eye(3),(r_,r_*.9,r_),CATB,'an%d'%j,('b',dx),None,0) for dx,r_ in((-2.4,1.5),(0,1.1),(2.8,1.9))]; [m.cone(q+V(dx,0,0),q+V(dx+w*s*.6,-1.4,s*2.6),.35,.3,CATB,'an%d'%j,('l',dx,s),None,0) for dx in(-1.2,.4,1.6) for s in(-1,1)]; j%3==0 and m.box(q+V(0,3.2,0),rot(20*j,0,8),(2.8,1.7,2.2),.6,(INKR,CRD,INKR)[(j//3)%3],'an%d'%j,'c',None,0)
    if g>=DROP: o_=V(lp((-186,186,-236),(-216,97,-156),dr))+V(0,30*4*dr*(1-dr),0); sq=1.; jamb(m,o_,rot(16,60*(1-dr),0),1.,'jb',g)
    im=show(im,m,CR1,LK(pal=PALN,ground=97.3,lw=5.)); im=show(im,mf,CR1,LK(pal=PALN,ground=0.,lw=5.)) if mf.P else im; fx=Fx(); boom_(fx,CR1,(CUPX,6,-76),u-HIT); boom_(fx,CR1,(-196,98,-140),g-DROP-7,.7); im=lay(im,fx); p9=CR1.pr(V(50,132,-158))[0]; im=glow(im,p9[0],p9[1],420,'#ffd084',.22)
    if g>=226: r_=keys(g,[(226,1800.),(242,170.,'out'),(252,170.),(259,0.,'in')]); c=CR1.pr(V(-196,104,-150))[0]; M=np.zeros((H,W),np.uint8); r_>1 and cv2.circle(M,(int(c[0]*16),int(c[1]*16)),int(r_*16),255,-1,cv2.LINE_AA,4); im=(im*(M[...,None]/255.)).astype(np.uint8)
    s1,s2=shake(f,HIT,8,6),shake(f,DROP+7,6,6); return gr(im,(s1[0]+s2[0],s1[1]+s2[1]))
ORDO7='r1 r2 r3 r4 r5 r5b r6 r7 r8 r9 r10 r11 r12 r13 r14 r15 r16 r17'
if __name__=='__main__':
    t=0
    for n in ORDO7.split(): print(n,t,SH7[n][0],end=' | '); t+=SH7[n][0]
    print(t,t/24)
