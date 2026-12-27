"""OVERDUE 5, "Stuck Together": two people who share everything except a look"""
from od4 import *
from odgum import *
from od1 import *
from odsets import *
from od1 import _bg
SH5={}
def shot(name,n):
    def d(fn): SH5[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
def nose(fx,cam,d,g=0,s=1.):
    """there is some on her nose. there will be some on her nose for the rest of the night"""
    p=cam.pr(V(d['o'])+V(d['R'])@V(.4,-8.6,15.4)*1.24)[0]; f3=V(d['R'])[:,2]@nz(cam.p-V(d['o'])); k=cam.F/((V(d['o'])-cam.p)@cam.f)*1.24*s
    if f3>.1: E=[(p[0]+math.cos(a)*2.5*k,p[1]+math.sin(a)*2.2*k) for a in np.linspace(0,6.283,17)[:-1]]; fx.blob(E,'#ff8cba'); fx.ink(E+[E[0]],max(2.,.5*k),'#5a1a4a'); fx.blob([(p[0]-.9*k+math.cos(a)*.6*k,p[1]-.8*k+math.sin(a)*.5*k) for a in np.linspace(0,6.283,9)[:-1]],'#ffffff')
CZ1=Cam((-92,164,14),(-84,132,-200),44)
def stuckbook(m,O,a,k=1.,g=0,snapd=0,tag='sb',lean=0.,c=BTS):
    """standing up, with its back to the wall. a 0..1: how far they got. what is in the middle is not a bookmark"""
    O=V(O); th=math.radians(3+80*a); P=[]
    for s in(-1,1):
        d=V(math.sin(th)*s,0,math.cos(th)); n_=V(math.cos(th)*s,0,-math.sin(th)); R=np.stack([n_,V(0,1,0),d],1)*1.
        if np.linalg.det(R)<0: R[:,0]*=-1
        c0=O+V(0,25*k,0)+d*17*k; m.box(c0+n_*6.4*k,R,(1.3*k,25.5*k,18.4*k),.8*k,c,tag,('c',s),None,0); m.box(c0+n_*2.9*k,R,(2.6*k,23.6*k,16.8*k),.6*k,CRD,tag,('p',s),None,0); P.append((c0,d,n_)); [m.cone(O+V(0,(25+z)*k,0)+n_*4*k*1.,O+V(0,(25+z+2)*k,0)+n_*4*k,5.6*k,5.6*k,BLT,tag,('r',s,z),None,0,cap=.4*k) for z in(-15,13)]
    if a>.03 and not snapd:
        for i,(u,y) in enumerate(((12,14),(6,3),(13,-6),(4,-16),(10,-19))): A,B=[c0+d*(u-6+3*math.sin(i*2.+s))*k+V(0,y+2*math.sin(i+s),0)*k-n_*.4*k for s,(c0,d,n_) in zip((-1,1),P)]; gstr(m,A,B,(4.4-.5*(i%3))*k*(1.2-.35*a),(3+i)*k*a*.5,.62-.42*a,g+i,'gm%d'%i,7,.9)
    return P
@shot('z1',226)
def z1(f):
    """it does not want to be opened"""
    g=two(f); PO=164; LO=PO+8; im0=bg('oz1',lambda c:odesk(c,-226.,1.,top=0),CZ1); im1=bg('oz1d',lambda c:odesk(c,-226.,.42,top=0),CZ1); dk=sm((g-LO)/5.); fl=.5*((g//2)%2) if LO-2<=g<LO+4 else 0; im=warm(im0,im1,max(dk*1.,fl)).copy(); pal=PALN if dk<.5 else PALD
    # try. try harder. ask the cat
    a=keys(g,[(0,0.),(14,0.),(26,.07),(34,.05),(44,.44,'out'),(62,.50),(65,0.,'in'),(120,0.),(130,.40,'out'),(146,.62),(PO-4,.80),(PO,1.10,'out')]); tr=(1.6*math.sin(g*2.7) if 26<=g<62 or 130<=g<PO else 0); a+=tr*.006; KB=.70; B0=V(-102,97,-172); Z=-224
    m=Mod(); P=[]; mb=Mod(); P=stuckbook(mb,B0,a,KB,g,snapd=g>=PO,c=GRN if 0 else BTS)
    h=[c0+d*17*KB+n_*7+V(0,2,0) for c0,d,n_ in P]; ex=(12<g<62) or 126<g<PO; X=-104; r9=V(X,0,Z)
    rl=sm((g-76)/8.); hd=dict(mouth='flat',brow=(.1,1.),look=(0,-.7)) if g<14 else dict(mouth='zunge' if g<40 else 'grit',mw=1.1,brow=(-1.4,.9),look=(0,-.6),open=.8) if g<62 else dict(eyes='zu',mouth='flat',mw=.6) if g<76 else dict(mouth='flat',mw=.8,look=(.9,-.1),brow=(.4,1.4)) if g<120 else dict(mouth='grit',mw=1.2,brow=(-1.6,.8),look=(0,-.6)) if g<PO else dict(mouth='schrei' if g<PO+14 else 'o',mw=.9,wide=.9,pin=1,brow=(1.9,1.6),look=(0,.4) if g<PO+30 else (.8*math.cos((g-PO)*.18),.5))
    back=sm((g-PO)/6.); q=dict(root=(0,83,0),che=(tr*.6,12*ex*(1-back)-16*back,0),hea=(28 if 78<=g<120 else tr*.8+(22*math.sin((g-PO-28)*.09) if g>PO+28 else 0),12*ex*(1-back)-8*back,0),face=hd,brv=[(3*i,-13*i,-3) for i in(1,2,3)])
    rh=tuple(h[0]-r9+V(-3,-6,0)); lh=tuple(h[1]-r9+V(3,-6,0)); dn=(-34,99,30),(34,99,30)
    if 72<=g<118: q.update(Rh=lp(rh,dn[0],rl),Lh=lp(lh,dn[1],rl),Rk='relax',Lk='relax',Rf=(-.3,-.2,1),Lf=(.3,-.2,1),Rp=(0,-1,0),Lp=(0,-1,0))
    elif g>=PO: q.update(Rh=lp(rh,(-46,128,30),back),Lh=lp(lh,(46,128,30),back),Rk='open',Lk='open',Rf=(-.4,1,.2),Lf=(.4,1,.2),Rp=(0,0,1),Lp=(0,0,1))
    else: b_=bl((g-118)/8.) if g>=118 else 1; q.update(Rh=lp(dn[0],rh,b_),Lh=lp(dn[1],lh,b_),Rk='claw',Lk='claw',Rf=(.5,.3,.8),Lf=(-.5,.3,.8),Rp=(1,0,-.2),Lp=(-1,0,-.2))
    G(m,X,Z,0,**q); im=show(im,m,CZ1,LK(pal=pal,lw=5.2)); d=m.decals[0]; fx=Fx(); g>=65 and nose(fx,CZ1,d,g); im=lay(im,fx); im=odtop(im,CZ1,1-.58*dk)
    # the cat has seen people open books before
    m=mb; lampdesk(m); hp=sm((g-104)/8.)*(1-sm((g-PO)/4.)); pw=V(h[1])+V(4,-2,4); co=V(-24,97,-150); cq=dict(o=tuple(co-V(10*hp,0,0)),yaw=-30,k=1.,g=g,tail=.5,face=dict(open=.55 if g<PO else 1. if g<PO+30 else .6,look=(-.8,.2) if g<PO else (-.5,.7),pup=.5 if g<PO else .4,mouth='cat'),hea=(-12,0 if g<PO else -16,0)); hp>.02 and cq.update(paws=[tuple(lp(tuple(co-V(10*hp,0,0)+rot(-30)@V(-5.4,3,14)),tuple(pw),hp)),tuple(co-V(10*hp,0,0)+rot(-30)@V(5.4,3,14))]); cat(m,cq)
    im=show(im,m,CZ1,LK(pal=pal,ground=97.3,lw=5.2)); fx=Fx()
    if 65<=g<74: t=(g-65)/9.; s=CZ1.pr(B0+V(0,20,18))[0]; [fx.ink([(s[0]+math.cos(b)*(120+90*t),s[1]+math.sin(b)*(120+90*t)),(s[0]+math.cos(b)*(190+150*t),s[1]+math.sin(b)*(190+150*t))],np.array([9.,2.])*(1-t)+1,'#fff0c8') for b in np.linspace(.3,6.5,9)]
    im=lay(im,fx)
    if PO<=g<PO+18:                                            # out: one to the left, one to the right, and it goes with both
        t=(g-PO)/16.; m=Mod(); e=t**1.5; pa,pb=B0+V(-14,30,20)+(V(-186,196,-70)-(B0+V(-14,30,20)))*e,B0+V(14,30,20)+(V(26,214,-60)-(B0+V(14,30,20)))*e; kk=.10+.62*e
        for hy,p_,s in((0,pa,-1),(1.,pb,1)):
            i0=m.snap(); gent(gp9(dict(hy=hy,g=g,fl=1.,face=dict(mouth='schrei',wide=1. if not hy else 0,pin=1-hy,brow=(1.8,1.4) if not hy else (-1.6,1.)),**(dict(Rh=(-40,170,10),Lh=(40,170,10),Rk='open',Lk='open') if not hy else dict(Rh=(-80,150,20),Lh=(80,150,20)))),0,0,s*20),m,'j%d'%s); rotm(m,i0,V(0,90,0),rot(0,-30,s*(-50-240*t))); shiftm(m,i0,V(p_)-V(0,90,0)); from_=i0; rescale(m,i0,kk,V(p_))
        gstr(m,pa,pb,9*kk+3,-30*e,.5,g,'gmx',11,.5); im=show(im,m,CZ1,LK(pal=pal,ground=None,lw=5.)); fx=Fx(); s=CZ1.pr(B0+V(0,22,16))[0]; t<.5 and star(fx,s[0],s[1],330*(1-t),n=12,cols=(('#5a1a4a',1.2),('#ff8cba',1.),('#ffe0ee',.6)),seed=g*.3); im=lay(im,fx)
    p=CZ1.pr(V(50,132,-158))[0]; im=glow(im,p[0],p[1],420,'#ffd084',.24*(1-dk)) if dk<1 else im; return gr(im,shake(f,PO,12,10))
# ------------------------------------------------------------------ good evening
CZ2=Cam((30,112,330),(20,116,0),50)
def hallz(key,cam,dk=.62): return bg(key,lambda c:olib(c,dk,0,1.3),cam)
@shot('z2',196)
def z2(f):
    """the doctor has very good manners. something has him by the back"""
    g=two(f); im=hallz('oz2',CZ2).copy(); TI=112; YK=146; m=Mod(); X0=-96; bo=sm((g-42)/10.)*(1-sm((g-92)/10.)); du=(g<34); tg=sm((g-TI)/8.); lean=tg*(1-sm((g-YK)/2.)); slide=26*sm((g-TI-6)/26.)*tg; fy=bl((g-YK)/12.); x=X0+slide+760*fy**1.6; y=40*fy
    if g<34: b=math.sin(g*1.3); q=dict(Rh=(10+3*b,122+6*b,24),Lh=(26,92,10),Rk='open',Rf=(.7,-.5,.2),Rp=(0,0,-1),face=dict(mouth='flat',look=(-.2,-.8),brow=(.8,1.)),hea=(10,16,0))
    elif g<TI: hl=sm((g-34)/8.)*(1-sm((g-96)/8.)); q=dict(Rh=lp((-26,92,10),(-54,150-52*bo,40+10*bo),hl),Rk='pinch',Rf=(-.2,1,.3),Rp=(0,0,1),che=(0,46*bo,0),pel=(0,12*bo,0),hea=(0,20*bo,0),Lh=(20-16*bo,96+4*bo,14-26*bo if 0 else 14),face=dict(mouth='smirk',brow=(.7,1.2),eyes='froh' if bo>.4 else None,look=(.1,0)))
    elif g<YK: q=dict(root=(10,102,0),che=(0,-6,-14),pel=(0,0,-10),hea=(24,0,10),Rh=(-30,142,26),Lh=(48,120+4*math.sin(g*2),10),Rk='open',Lk='open',Rf=(-.4,1,.2),Lf=(.6,.8,.2),face=dict(mouth='flat' if g<TI+10 else 'o',look=(.9,0),brow=(1.6,1.4),wide=.5),Ra=(-20,12,8),La=(18,14,2),Rft=(-14,-18,0),Lft=(20,-16,0))
    else: q=dict(root=(0,104,0),pel=(0,0,-70*fy),che=(0,0,-78*fy),hea=(10,0,-40*fy),Rh=(-86,150,14),Lh=(-60,96,20),Rk='open',Lk='open',Rf=(-1,.1,.2),Lf=(-1,0,.2),Ra=(-84,60+20*fy,6),La=(-80,40+20*fy,0),Rkn=(0,.4,1),Lkn=(0,.4,1),face=dict(mouth='schrei',wide=1.,pin=1,brow=(2.,1.6)),fl=1.)
    ho=g<34 or 0; hatin=34+8<=g<96; q['hat']=0 if hatin or g>=YK else 1; q['g']=g
    if x<560: _,J=gent(gp9(q,x,0,14 if g<YK else 0,y),m); 
    if hatin: hh=V(q['Rh']); tophat(m,V(x,0,0)+rot(14)@(hh+V(2,2,6)),rot(14,30+50*bo,-10),1.26,'ht2')
    if g>=YK: hv=(g-YK); hx=X0+slide+4 if hv<14 else X0+slide+4+(hv-14)**1.7*3.2; hx<600 and tophat(m,(hx,206-3*hv+ (0 if hv<14 else (hv-14)*3),0),rot(0,0,(0 if hv<14 else -30)),1.26,'ht2')
    if x<560: A=V(J['back']); sag=lerp1((g-TI)/8.,70,0) if g>=TI else 70; B=V(430,120,-20) if g<YK else V(max(430,x+200),130,-20); gstr(m,A,B,8.5,sag,.5,g*(g>=TI),'gm',15,.8)
    im=show(im,m,CZ2,LK(pal=PALD,lw=5.)); fx=Fx()
    if TI+6<=g<YK and g%6<4: dusty(fx,CZ2,(x+16,4,8),(g%6)/6.,.4,5,g)
    if YK<=g<YK+10: streaks(fx,g,0,10,'#ffd8ea',90,g)
    im=lay(im,fx); 
    return gr(im,shake(f,176,20,12))
def lerp1(u,a,b): u=max(0,min(1,u)); return a+(b-a)*u
CZ3=Cam((-34,62,322),(6,134,0),49)
@shot('z3',214)
def z3(f):
    """so has the other one, in his way"""
    g=two(f); im=hallz('oz3',CZ3).copy(); SP=62; T1=104; T2=136; UPP=190; m=Mod(); pull=g<SP; b=math.sin(g*.42); yw=0
    # hand over hand. then somebody arrives. who? he looks. he looks the other way
    ang=0 if g<T1 else 206*sm((g-T1)/12.) if g<T2 else 206-412*sm((g-T2)/16.) if g<T2+30 else -206+206*sm((g-T2-30)/10.); roar=(18<=g<44); cr=sm((g-UPP+10)/8.); ju=bl((g-UPP)/8.); Y=520*ju**1.4
    if pull: a1,a2=(b+1)/2,(1-b)/2; q=dict(hy=1.,che=(-10,30,0),hea=(6 if not roar else 0,-8 if not roar else -22,0),Rh=(-58,120+34*a1,26+34*a2),Lh=(40,96+30*a2,44+20*a1),Rk='fist',Lk='fist',Rf=(.3,.2,1),Lf=(-.3,.2,1),root=(0,62+3*b,0),face=dict(mouth='grit' if not roar else 'schrei',mh=1.2,brow=(-1.6,.8),look=(-.3,0)))
    else: sh_=1-sm((g-SP)/8.); q=dict(hy=1.,che=(0,26+30*sh_*(g<SP+8),0),hea=(-34*sm((g-SP-14)/8.)*(g<T1)+(40 if T1<=g<T2 else -40 if T2<=g<T2+26 else 0),-8+20*sh_,0),face=dict(mouth='o' if g<SP+14 else 'flat' if g<T2+34 else 'schrei',brow=(1.6,1.4) if g<SP+14 else (-1.,1.2) if g<T2+34 else (-1.8,.8),look=(0,0) if g<SP+14 else (-.8,.3) if g<T1 else (.8,.2),wide=.6 if g<SP+14 else 0,mh=1.2),root=(0,64-22*cr*(1-ju)-8*sh_,0),Rh=(-62,58,40),Lh=(62,58,40))
    if g>=UPP-10: q.update(che=(0,34*(1-ju)-20*ju,0),hea=(0,-20-20*ju,0),Rh=(-60,30+190*ju,34),Lh=(60,30+190*ju,34),face=dict(mouth='schrei',brow=(-1.8,.8)),Ra=(-22,13-20*ju*0,0),La=(22,13,0))
    i0=m.snap(); _,H9=gent({**gp9({**q,'g':g},0,0,ang,0)},m,'yd'); bk=V(H9['back'])
    ap=bl((g-SP+9)/9.); D=rot(ang)
    if g<SP: A=bk; S0=V(-520,150,-40); jp=S0+(bk-S0)*ap**1.8 if g>=SP-9 else None; 
    else: jp=bk
    if jp is not None:
        J0=dict(root=(0,104,0),g=g,Rk='open',Lk='open')
        if g<SP: J0.update(pel=(0,0,60),che=(0,0,64),hea=(0,0,30),Rh=(60,140,10),Lh=(70,100,10),Ra=(70,60,0),La=(66,80,0),face=dict(mouth='schrei',wide=1,pin=1,brow=(2,1.6)),hat=1); i1=m.snap(); gent(gp9(J0,0,0,0),m); shiftm(m,i1,jp-V(0,140,0))
        else:
            sq=1-sm((g-SP)/6.); wv=sm((g-T1-2)/6.)*(1-sm((g-T2+4)/6.))+sm((g-T2-6)/6.)*(1-sm((g-T2-26)/6.)); J0.update(che=(180,-4,0),pel=(180,0,0),hea=(180-60*(1-wv)*sm((g-SP-10)/6.),0,0),Rh=(30-0*wv,122+66*wv,-26-14*wv),Lh=(-30,98,-20),Rk='pinch' if wv>.3 else 'open',Rf=(0,1,-.2),Ra=(9,30,-10),La=(-9,26,-6),Rft=(170,30,0),Lft=(190,30,0),Rkn=(.3,0,-1),Lkn=(-.3,0,-1),Rel=(1,-.4,.7),Lel=(-1,-.4,.7),face=dict(mouth='o' if g<SP+12 else 'smirk',brow=(1.6,1.4) if g<SP+12 else (.6,1.2),look=(.3,.2)),hat=wv<.35)
            i1=m.snap(); _,JJ=gent({**GQ,**J0},m); rotm(m,i1,V(0,0,0),rot(ang)); shiftm(m,i1,jp-rot(ang)@V(0,128,9)+V(0,14,0)+(V(0,0,0))); wv>=.35 and tophat(m,V(0,0,0),rot(ang+180,20,10),1.26,'ht2'); 
            if wv>=.35: i2=(len(m.P)-3,len(m.decals),len(m.marks)); shiftm(m,i2,jp-rot(ang)@V(0,128,9)+V(0,14,0)+rot(ang)@(V(J0['Rh'])+V(0,6,-3)))
        gob(m,bk+D@V(0,0,-6),15,3,g,'gm') if g>=SP else None
    if g<SP: (lambda E9,r1,l1:(gstr(m,r1,E9,11,6*(1-ap),.6,g,'gm',13,.8),gstr(m,l1,r1,8,-5,.8,g,'gm',7,.8),gstr(m,bk+V(30,16,16),l1,9,16,.6,g,'gm',9,.8)))(jp if jp is not None else V(-560,150+6*b,-40),rot(ang)@V(q['Rh'])+V(-2,8,6),rot(ang)@V(q['Lh'])+V(0,8,6))
    if ju>0: shiftm(m,i0,V(0,Y,0))
    if ju<1: im=show(im,m,CZ3,LK(pal=PALD,lw=5.2)) if Y<330 else im
    fx=Fx()
    if SP<=g<SP+10: t=(g-SP)/10.; s=CZ3.pr(bk+V(0,20,20))[0]; [fx.ink([(s[0]+math.cos(a)*(170+90*t),s[1]+math.sin(a)*(150+90*t)),(s[0]+math.cos(a)*(250+170*t),s[1]+math.sin(a)*(230+150*t))],np.array([10.,2.])*(1-t)+1,'#ff8cba') for a in np.linspace(.2,6.4,12)]
    if g>=UPP: dusty(fx,CZ3,(0,6,30),(g-UPP)/12.,1.2,11,5)
    if roar: s=CZ3.pr(V(H9['brow'])+V(0,-20,10))[0]; [fx.ink([(s[0]+math.cos(a)*(230+20*((g//2)%2)),s[1]+math.sin(a)*(190+20*((g//2)%2))),(s[0]+math.cos(a)*330,s[1]+math.sin(a)*280)],np.array([3.,7.]),'#fff0c8',170) for a in np.linspace(.15,6.43,13)]
    sh1,sh2=shake(f,18,10,24),shake(f,SP,14,10); return gr(lay(im,fx),(sh1[0]+sh2[0],sh1[1]+sh2[1]))
# ------------------------------------------------------------------ elastic
CZ4=Cam((0,136,330),(0,128,-200),54)
@shot('z4',226)
def z4(f):
    """a line across the hall, at the height of a librarian"""
    g=two(f); im=hallz('oz4',CZ4).copy(); HT=34; ST=66; RE=110; BO=RE+18; DR=BO+8; m=Mod(); ZS=-60; m2=Mod()
    pu=(1-(1-bl((g-HT)/float(ST-HT)))**2.2) if g<RE else 1-bl((g-RE)/3.); wob=2.2*math.sin(g*2.6)*(ST-8<=g<RE)
    # her
    if g<RE: z=lp((-1000,0,0),(ZS,0,0),bl(g/float(HT)))[0] if g<HT else ZS+(186-ZS)*pu+wob*.5; x=0
    else: t=(g-RE)/9.; z=186-1500*t**1.3; x=0
    cn=V(-0,104,ZS); wst=V(x,96,z+10) if g>=HT and g<RE else None
    if g<RE+9:
        if g<HT: q=pushpose(g,13,22,1.3); q.update(Rh=(-30,128,20),Rk='fist',Rf=(0,1,.1),Lh=(30,96,-14),face=dict(mouth='grit',brow=(-1.6,.8)))
        elif g<RE: e=pu; q=dict(root=(0,82,-4),pel=(0,16*e*(1-e*.6),0),che=(wob,24*(1-pu)+8,0),hea=(0,-16-4*e,wob*.6),Rh=(-40,126-10*e,30),Lh=(40,120-8*e,34),Rk='claw',Lk='claw',Rf=(-.2,.8,.6),Lf=(.2,.8,.6),Rp=(0,-.5,1),Lp=(0,-.5,1),Ra=(-9,16,-30*e),La=(9,16,14*(1-e)-8),face=dict(mouth='grit',mw=1.1,brow=(-1.4,1.),look=(0,0)) if g<ST+8 else dict(mouth='flat',mw=.7,brow=(1.2,1.3),look=(0,-.9)) if g<ST+24 else dict(mouth='o',mw=.7,brow=(2.,1.5),wide=.9,pin=1,look=(0,0)),brv=[(-14*i,2*i,6*i) for i in(1,2,3)])
        else: q=dict(root=(0,90,-10),pel=(0,-10,0),che=(0,30,0),hea=(0,-20,0),Rh=(-20,120,72),Lh=(20,120,72),Rk='open',Lk='open',Rf=(-.2,.2,1),Lf=(.2,.2,1),Ra=(-10,60,64),La=(10,66,60),Rft=(0,-60,0),Lft=(0,-60,0),face=dict(mouth='schrei',wide=1.,pin=1,brow=(2.1,1.6)),brv=[(3*i,3*i,16*i) for i in(1,2,3)])
        G(m,x,z,0,**q); (lambda r:stampv(m,r,rot(0),1.))(V(x,0,z)+V(q['Rh'])+V(0,4,3)) if g<RE else None; 
    # them: each holding on to his own wall
    s_=pu*46 if g<RE else 0; hk=sm((g-BO+10)/8.)**2 if g>=RE else 0; dr=bl((g-DR)/9.)**2; dz_=sm((g-DR-9)/6.)
    jx=-LW+52+s_+(LW-52-12)*hk; yx=LW-74-s_*.7-(LW-74-26)*hk; by=1-dr
    fj=dict(mouth='grit',brow=(1.4,1.2),look=(.8,-.1)) if g<HT else dict(mouth='schrei' if g<RE else 'o',brow=(1.9,1.6),wide=.8,look=(.8,0),pin=1); fy_=dict(mouth='smirk',brow=(-1.,1.),look=(-.6,-.2)) if g<HT else dict(mouth='o' if g<ST else 'grit',brow=(1.4,1.4) if g<RE else (1.8,1.4),look=(-.7,-.1),wide=.6)
    if g<DR+9:
        fly=hk>0
        J=dict(root=(jx,150+(-46)*dr*1.,ZS),pel=(-90+90*hk,0,10*(1-hk)),che=(-90+90*hk*0-0*hk,0,8),hea=(-10,0,0),Rh=(-LW+12,216,ZS+16) if not fly else (jx-40,176,ZS+20),Lh=(-LW+12,206,ZS-20) if not fly else (jx-36,130,ZS+10),Rk='claw' if not fly else 'open',Lk='claw' if not fly else 'open',Rf=(-.4,1,0),Lf=(-.4,1,0),Ra=(-LW+22,86,ZS+14) if not fly else (jx-44,104,ZS+8),La=(-LW+22,78,ZS-14) if not fly else (jx-50,90,ZS-6),Rft=(-90,-40,0),Lft=(-90,-40,0),Rkn=(.6,.4,.6),Lkn=(.6,.4,-.6),Rel=(0,-1,.6),Lel=(0,-1,-.6),face=fj,g=g,fl=.4)
        if fly: J['che']=(-60,0,0); J['pel']=(-60,0,0)
        Y9=dict(hy=1.,root=(yx,150+(-90)*dr,ZS),pel=(90,0,0),che=(80,10,0),hea=(6,0,0),Rh=(LW-14,120,ZS+50) if not fly else (yx+60,190,ZS+40),Lh=(LW-14,236,ZS-20) if not fly else (yx+60,110,ZS+10),Rk='claw',Lk='claw',Rf=(.5,.9,0),Lf=(.5,.9,0),Ra=(LW-30,104,ZS+22) if not fly else (yx+34,110,ZS+16),La=(LW-30,96,ZS-22) if not fly else (yx+34,96,ZS-16),Rft=(90,-40,0),Lft=(90,-40,0),face=fy_,g=g)
        _,A=gent({**GQ,**J},m2,'jk'); _,B=gent({**GQ,**Y9},m2,'yd'); a,b=V(A['back']),V(B['back'])
        if g>=HT and g<RE: gstr(m2 if 0 else m,a,wst+V(-13,0,0),10,0,.42,g*(g>=ST),'gm',9,.8); gstr(m,wst+V(13,0,0),b,10,0,.42,g*(g>=ST)+3,'gm',9,.8); m.chain([wst+V(math.sin(t)*15,0,math.cos(t)*12) for t in np.linspace(-1.7,1.7,7)],[4.4]*7,GUM,'gm','s',None,0)
        else: gstr(m,a,b,11+5*hk,10*(g<HT)*1.+8*math.sin(g*2.4)*(RE<=g<BO-6)*(1-hk),.5+.5*hk,g if g>=RE else 0,'gm',15,.8)
    else:                                                      # down. dazed. back to back
        w_=math.sin(g*.22); _,A=gent(gp9(dict(root=(0,24,0),Rh=(-26,30,30),Lh=(30,14,18),Rk='relax',Lk='relax',Ra=(-20,10,74),La=(16,10,78),Rft=(-10,-50,0),Lft=(10,-50,0),Rkn=(-.2,1,.1),Lkn=(.2,1,.1),che=(0,4+3*w_,3*w_),hea=(8*w_,6,8*w_),face=dict(mouth='flat',mw=.8,look=(.8*math.cos(g*.4),.8*math.sin(g*.4)),pin=1,brow=(1.2,.8)),hatd=(1,-3,0)),-36,ZS+26,-46),m2,'jk'); _,B=gent(gp9(dict(hy=1.,root=(0,34,0),Rh=(-52,20,46),Lh=(56,20,40),Rk='relax',Lk='relax',Ra=(-34,14,56),La=(34,14,54),Rft=(-16,-40,0),Lft=(16,-40,0),Rkn=(-.4,1,.1),Lkn=(.4,1,.1),che=(0,10+3*w_,-3*w_),hea=(-8*w_,8,-8*w_),face=dict(mouth='o',mw=.8,look=(.8*math.cos(g*.4+2),.8*math.sin(g*.4+2)),pin=1,brow=(1.2,1.)),hatd=(-5,0,0)),36,ZS+14,44),m2,'yd'); gob(m2,(V(A['back'])+V(B['back']))/2,17,2,g,'gm')
    im=show(im,m2,CZ4,LK(pal=PALD,lw=4.8)); 
    if m.P: im=show(im,m,CZ4,LK(pal=PALD,lw=4.8 if z<0 else 6.))
    fx=Fx(); hz=RE+12
    if HT<=g<RE and g<RE+9 and m.decals: nose(fx,CZ4,m.decals[0],g)
    if hz<=g<hz+16: dusty(fx,CZ4,(0,60,-1150),(g-hz)/16.,.55,9,4)
    if BO<=g<BO+10: t=(g-BO)/10.; s=CZ4.pr(V(8,170,ZS+30))[0]; star(fx,s[0],s[1],230*(1-t*.6),n=11,cols=(('#241a38',1.2),('#ff8cba',1.),('#fff4d0',.6)),seed=t)
    if g>=DR+9: [star(fx,CZ4.pr(V(0+math.cos(g*.24+i*1.26)*78,150+14*math.sin(g*.24+i*1.26),ZS+20))[0][0],CZ4.pr(V(0,150+14*math.sin(g*.24+i*1.26),ZS+20))[0][1],24,n=5,cols=(('#241a38',1.25),('#ffe05a',1.)),seed=.2) for i in range(5)]
    if RE<=g<RE+8: streaks(fx,g,1.57 if 0 else 0,0,'#ffd8ea',80,g)
    sa,sb=shake(f,BO,14,10),shake(f,hz,7,8); return gr(lay(im,fx),(sa[0]+sb[0],sa[1]+sb[1]))
# ------------------------------------------------------------------ one thing after another
CZ5=Cam((14,122,322),(20,96,0),48)
def hyd5(m,g,face,hea=(0,0,0),che=(0,0,0),Lh=(56,20,40),Lk='relax',Rh=(-52,20,46),Lf=(0,-1,.2),Lp=(-1,0,.1),dx=0,Rk='relax'):
    return gent(gp9(dict(hy=1.,g=g,root=(0,34,0),Rh=Rh,Lh=Lh,Rk=Rk,Lk=Lk,Lf=Lf,Lp=Lp,Ra=(-34,14,56),La=(34,14,54),Rft=(-16,-40,0),Lft=(16,-40,0),Rkn=(-.4,1,.1),Lkn=(.4,1,.1),che=(che[0],10+che[1],che[2]),hea=hea,face=face,hatd=(-5,0,-2)),14+dx,-10,34),m,'yd')
def jek5(m,g,face,hea=(0,0,0),Rh=(-26,30,30),Rk='relax',hat=1): return gent(gp9(dict(g=g,root=(0,24,0),Rh=Rh,Lh=(30,14,18),Rk=Rk,Lk='relax',Rf=(-.2,1,0) if Rk=='pinch' else (0,-1,.2),Ra=(-20,10,74),La=(16,10,78),Rft=(-10,-50,0),Lft=(10,-50,0),Rkn=(-.2,1,.1),Lkn=(.2,1,.1),che=(0,4,0),hea=hea,face=face,hatd=(1,-3,0),hat=hat),-70,-16,-56),m,'jk')
@shot('z5',286)
def z5(f):
    """first the stamp. then the hand. then the foot. then the cat"""
    g=two(f); im=hallz('oz5',CZ5).copy(); m=Mod(); HT=28; H2=74; H3=108; H4=142; CT=206; TI=244; j=lambda a,b:sm((g-a)/float(b)); tw=lambda t0,A=1.:A*math.exp(-(g-t0)/5.)*math.sin((g-t0)*1.5) if g>=t0 else 0
    pl=(math.sin(g*1.1) if 40<g<66 else 0)*4+(math.sin(g*1.3)*3 if H3+8<g<H4-4 else 0); yk=sum(tw(t,8) for t in(HT,H2,H3))
    hx=-4*j(HT,3)*(1-j(HT+4,10)); fy=dict(mouth='flat',mw=.8,look=(.6,.3),brow=(-.4,1.2)) if g<HT-6 else dict(mouth='o',mw=.8,look=(.4,.4),brow=(1.8,1.4),wide=.5) if g<HT else dict(eyes='zu',mouth='flat',mw=.7) if g<HT+9 else dict(mouth='flat',mw=.8,look=(-.2,1.2),brow=(.6,1.2)) if g<H2 else dict(eyes='zu',mouth='grit',mw=.8) if g<H2+8 else dict(mouth='grit',mw=.9,look=(.6,.2),brow=(-1.,.9)) if g<H4 else dict(mouth='smirk',look=(.5,.5),brow=(-.8,1.2)) if g<H4+20 else dict(mouth='o',mw=.7,look=(.5,.6),brow=(1.4,1.4)) if g<CT+8 else dict(mouth='flat',look=(.1,-.9),brow=(1.2,1.))
    lh=lp((56,20,40),(46,157,80),j(H4-10,10)); _,Y=hyd5(m,g,fy,(8+yk*.6+pl*1.4+(-14 if CT<=g<TI-6 else 0),4+yk+(14 if CT<=g<TI-6 else 0),yk*.3),(yk*.3+pl*.5,0,0),lh,'open' if H4-10<=g else 'relax',Lf=(.35,-.1,1) if g>=H4-10 else (0,-1,.2),Lp=(0,-1,0) if g>=H4-10 else (-1,0,.1))
    tp=j(CT-34,8)*(1-j(CT-14,8)); hatup=tp>.3; _,J=jek5(m,g,dict(mouth='smirk' if g>=CT-34 else 'flat',mw=.8,look=(.6*(g>=CT-40),0),brow=(.6,1.2) if g<CT else (1.4,1.)),(56*j(CT-44,8)*(1-j(CT+2,8)),0,0),lp((-26,30,30),(-34,128,20),tp),'pinch' if tp>.3 else 'relax',0 if hatup else 1); hatup and tophat(m,rot(-56)@V(-34,132,22)+V(-70,0,-16),rot(-56,10,8),1.26,'ht2')
    gob(m,(V(J['back'])+V(Y['back']))/2,17,2,g,'gm')
    # her
    E=bl((g-0)/20.); X=lp((330,0,0),(112,0,0),1-(1-E)**2)[0]; Z=34; br=V(Y['brow']); up=j(4,14); dh=bl((g-HT+4)/4.); rl9=j(HT+42,8)
    off=j(48,16)*(1-j(64,5))*9; bx=V(X+off,0,Z)
    hs_=lp((-20,152,24),tuple(rot(66)@(br+V(9,8,5)-bx)),dh) if g>=HT-4 else lp((-24,110,30),(-20,156,20),up); hs_=V(hs_); 
    if g>=HT: hs_=rot(66)@(br+V(9,8,5)-bx)+V(0,0,0)
    let=j(68,1) if 0 else 0
    q=dict(root=(0,83,0),pel=(0,4,0),che=(0,6,-2+pl*.4),hea=(0,2,0),Rh=tuple(hs_),Rk='fist',Rf=(0,.1,1) if g<HT-4 else (.1,-.1,1),Lh=(24,90,14),Lk='relax',face=dict(mouth='grit',brow=(-1.7,.7),look=(0,.1),mark=0) if g<HT+6 else dict(mouth='flat',mw=.8,brow=(.8,1.3),look=(0,.1)) if g<44 else dict(mouth='grit',mw=1.1,brow=(-1.4,.9)) if g<66 else dict(mouth='flat',mw=.7,look=(-.6,0),brow=(-.6,1.2)) if g<H2 else dict(mouth='grit',brow=(-1.5,.8),mw=1.1) if g<H4 else dict(mouth='o',mw=.8,brow=(1.8,1.3),wide=.5,look=(0,.8)) if g<H4+16 else dict(mouth='flat',mw=.7,brow=(.6,.8),open=.7),brv=[(2*i,-12*i,-5*i) for i in(1,2,3)])
    l2=j(H2-8,8); ck=rot(66)@(V(Y['h'](9.6,-10,9))-bx); 
    if l2>0: q.update(Lh=lp((24,90,14),tuple(ck),l2),Lk='open',Lf=(-.2,.9,.5),Lp=(0,0,1))
    l3=j(H3-9,9); bl9=V(Y['c'](6,-6,34)); 
    if l3>0: ft=rot(66)@(bl9-bx); q.update(La=lp((8,16,0),tuple(ft+V(0,0,-8)),l3),Lft=(8,70*l3,0),Lkn=(.3,1,.4),root=(0,83+3*l3,-8*l3),che=(0,-6*l3+4*math.sin(g*1.3)*(H3+8<g<H4-4),pl*.4))
    if g>=H4: q['hea']=(-8,16-6*math.exp(-(g-H4)/5.),6); 
    G(m,X+off,Z,-66,**q); stampv(m,br+V(10,8,6) if g>=HT else bx+rot(-66)@V(hs_)+rot(-66)@V(0,2,8),frame(-nz(br-V(X+off,0,Z)-rot(-66)@V(hs_)*0-V(0,br[1],0)+V(X+off,0,Z)*0) if 0 else nz(V(.72,.30,.42)),(0,1,0)) if g>=HT-4 else rot(-66,-20,0),1.05)
    W9=lambda P_,s_=1.,sd=0:gob(m,P_,8.5*s_,sd,g,'gm',4)
    if g>=HT+1: W9(br+V(3,2,2),1.,1)
    if g>=H2: W9(V(Y['h'](9,-10,10)),.95,2)
    if g>=H3: W9(bl9+V(1,-2,0),1.5,3)
    if g>=H4: W9(bx+V(-6,158,6),.9,4)
    # the cat has a look. he should not have
    cx=lp((-10,0,190),(44,0,120),j(176,1))[0]; ci=j(178,16); 
    if g>=172:
        co=V(146+150*(1-ci),0,92); dst=V(97,14,42); R_=rot(-62); pw=j(CT-5,5); pr_=co+R_@V(-5.4,3,14); st_=j(CT+12,8)*(1-j(CT+24,4))*10; pp=V(lp(tuple(pr_),tuple(dst),pw))+V(st_,st_*.6,st_)
        cat(m,dict(o=tuple(co),yaw=-62,k=1.04,g=g,tail=.5,face=dict(open=.55 if g<CT else 1. if g<CT+10 else .5,look=(-.6,-.5) if g<CT+14 else (0,0),pup=.5),hea=(-40*(g<CT+14)+(58 if CT+28<=g else 0),16*pw*(g<CT+20),0),paws=[tuple(pp),tuple(co+R_@V(5.4,3,14))])); g>=CT and gstr(m,dst-V(2,2,2),pp,6,0,.6,g,'gm',5,.8)
    if g>=TI: t=(g-TI)/42.; an=-7*math.sin(bl(t*2.2)*math.pi) if t<.45 else 100*((t-.45)/.55)**2; rotm(m,(0,0,0),V(118 if t>=.45 else -80,0,0),rot(0,0,an)); t>=.45 and shiftm(m,(0,0,0),V(190*((t-.45)/.55)**2,0,0))
    im=show(im,m,CZ5,LK(pal=PALD,lw=5.)); fx=Fx(); d9=[d for d in m.decals if d['obj']=='head']; d9 and g<H4 and nose(fx,CZ5,d9[0],g)
    for t0,P_ in((HT,br),(H2,Y['h'](10,-10,12)),(H3,bl9),(H4,bx+V(0,160,8)),(CT,V(97,14,42))):
        if t0<=g<t0+7: t=(g-t0)/7.; s=CZ5.pr(V(P_))[0]; [fx.ink([(s[0]+math.cos(a)*(60+60*t),s[1]+math.sin(a)*(60+60*t)),(s[0]+math.cos(a)*(100+110*t),s[1]+math.sin(a)*(100+110*t))],np.array([8.,2.])*(1-t)+1,'#ffd8ea') for a in np.linspace(.2,6.4,10)]
    return gr(lay(im,fx),shake(f,HT,8,7))
# ------------------------------------------------------------------ rolling stock
def stick9(m,fn,o,D,r,roll,spin=0.):
    """somebody who is half in it: his waist at the skin of the ball, head out. D: where on the ball, roll: how it has turned"""
    i0=m.snap(); wy=fn(m); D=nz(D); U=frame(D,(0,0,1) if abs(D[2])<.9 else (0,1,0))@rot(spin); shiftm(m,i0,V(0,-wy+r*.86,0)); rotm(m,i0,V(0,0,0),roll@U); shiftm(m,i0,V(o))
CDR=dict(G=(.80,.45,.42),J=(-.86,.22,.46),Y=(-.05,.98,-.15),C=(.12,-.42,.90)); CWY=dict(G=78,J=104,Y=66,C=13)
def cfr(who,r,roll): D=nz(V(CDR[who])); return roll@(frame(D,(0,0,1) if abs(D[2])<.9 else (0,1,0))@rot(20 if who=='J' else 0)),V(0,-CWY[who]+r*.86,0)
def cw2l(who,p,o,r,roll): U,d=cfr(who,r,roll); return U.T@(V(p)-V(o))-d
def cl2w(who,p,o,r,roll): U,d=cfr(who,r,roll); return V(o)+U@(V(p)+d)
def crowd(m,o,r,roll,g,panic=1.,who='GJYC',faces={},arms={},books=14,seed=2,k=1.,sq=1.):
    """a ball of gum, and what it has met"""
    o=V(o); wv=lambda i,a=1.:math.sin(g*.9+i*1.7)*a*panic; m.ell(o,roll,(r,r*sq,r),GUM,'gm','g',(gg:=m.grp()),0); rn=np.random.default_rng(77); [m.ell(o+roll@(nz(rn.normal(0,1,3))*r*.86*V(1,sq,1)),np.eye(3),(r*rn.uniform(.22,.36),)*3,GUM,'gm','g',gg,r*.16) for _ in range(9)]
    DR=CDR; pn=dict(mouth='schrei',wide=1.,pin=1,brow=(2.,1.6)); arms={k_:dict(v) for k_,v in arms.items()}
    for k_ in arms:                                            # somebody reaches for a place in the room
        for h_,p_ in arms[k_].pop('w',{}).items(): arms[k_][h_]=tuple(cw2l(k_,p_,o,r,roll))
    if 'G' in who: stick9(m,lambda m:(girl({**dict(root=(0,83,0),Rh=(-44,132+wv(1,12),16+wv(2,10)),Lh=(46,130+wv(3,12),14+wv(4,10)),Rk='open',Lk='open',Rf=(-.4,1,.2),Lf=(.4,1,.2),Ra=(-9,30,4),La=(9,30,4),face=pn,brv=[(8*i,-8*i+wv(i,5),-6*i) for i in(1,2,3)]),**arms.get('G',{}),**({'face':faces['G']} if 'G' in faces else {})},m,''),78)[1],o,DR['G'],r,roll)
    if 'J' in who: stick9(m,lambda m:(gent({**GQ,'g':g,'Rh':(-46,160+wv(5,14),18),'Lh':(46,162+wv(6,14),16),'Rk':'open','Lk':'open','Rf':(-.3,1,.1),'Lf':(.3,1,.1),'Ra':(-9,50,0),'La':(9,50,0),'face':pn,'hatd':(0,-3,0),**arms.get('J',{}),**({'face':faces['J']} if 'J' in faces else {})},m,'jk'),104)[1],o,DR['J'],r,roll,20)
    if 'Y' in who: stick9(m,lambda m:(gent({**gp9(dict(hy=1.,g=g,root=(0,64,0),che=(0,6,0),Rh=(-92,130+wv(7,20),26),Lh=(92,126+wv(8,20),26),Rk='open',Lk='open',Rf=(-.6,1,.2),Lf=(.6,1,.2),Rel=(-1,-.5,-.3),Lel=(1,-.5,-.3),Ra=(-20,30,0),La=(20,30,0),face=dict(mouth='schrei',brow=(1.8,1.6),wide=.8,pin=1),hatd=(-4,0,0))),**arms.get('Y',{}),**({'face':faces['Y']} if 'Y' in faces else {})},m,'yd'),66)[1],o,DR['Y'],r,roll)
    if 'C' in who:
        if panic>.5: stick9(m,lambda m:(cat(m,dict(o=(0,0,0),k=1.05,g=g,tail=0,face=faces.get('C',dict(open=.5,look=(0,0),pup=.5)),paws=[(-9,17,15),(9,17,15)])),13)[1],o,DR['C'],r,roll)
        else: p_=o+V(.16*r,-.62*r,.96*r); cat(m,dict(o=tuple(p_),yaw=-4,k=1.05,g=g,tail=0,face=faces.get('C',dict(open=.5,look=(0,0),pup=.5)),paws=[tuple(p_+V(-13,24,16)),tuple(p_+V(13,24,16))]))
    rn=np.random.default_rng(seed); cs=(INKR,GLB,BLT,LMPG,COT,TG2,CDGD)
    for i in range(books): D=nz(rn.normal(0,1,3)); p=o+roll@(D*r*V(1,sq,1)*.98); bk9(m,p,roll@frame(D,(0,.3,1))@rot(rn.uniform(0,360),rn.uniform(-30,30),0),cs[i%7],.9*k,('b9',i))
CZ6=Cam((0,74,330),(0,128,-300),55)
@shot('z6',144)
def z6(f):
    """down the hall. it takes what it finds"""
    g=float(f); im=hallz('oz6',CZ6).copy(); m=Mod(); z=-1180+1500*(g/122.)**1.45; r=66+44*bl((g-20)/90.); th=(z+1180)/r*.62; roll=np.array([[1,0,0],[0,math.cos(th),-math.sin(th)],[0,math.sin(th),math.cos(th)]])@rot(20*math.sin(g*.05)); x=16*math.sin(g*.11); y=r*.96+7*abs(math.sin(g*.36)); n=3+int(24*bl((g-14)/90.))
    # what stands in the way
    for i,(bx,bz,c) in enumerate(((-52,-700,INKR),(40,-540,GLB),(-30,-380,BLT),(64,-330,COT),(-66,-210,LMPG),(24,-150,TG2))):
        if z<bz-r*.4: [m.box((bx+2*j,3+6.4*j,bz),rot(20*i+9*j),(13,3,10),.6,(c,CRD,CDGD)[j%3] if j!=1 else GLB,('pl',i),j,None,0) for j in range(4)]
    tz=-250; 
    if z<tz-r: trolley(m,(-104,0,tz),24,1.1)
    if z<330-r*.55:
        crowd(m,(x,y,z),r,roll,g,1.,books=n,k=1.05); 
        if z>=tz-r: D=nz(V(-.9,-.1,.42)); i0=m.snap(); trolley(m,(0,0,0),0,1.0); shiftm(m,i0,V(0,r*.8,0)); th0=(tz-r+1180)/66*.62; rotm(m,i0,V(0,0,0),roll@frame(D,(0,0,1))); shiftm(m,i0,V(x,y,z))
        # one passenger has understood how it works
        bowl(m,(x+4*math.sin(g*.5),y+r*1.06+16+2*math.sin(g*.9),z+10),rot(6*math.sin(g*.31),8*math.sin(g*.44),8*math.sin(g*.52)),1.25,g=g,face=1); 
    ulim=z>150; im=show(im,m,CZ6,LK(pal=PALD,lw=4.8 if z<0 else 5.6)); fx=Fx()
    for q in range(3): t0=(g*.09+q/3.)%1.; z<240 and dusty(fx,CZ6,(x+(60 if q%2 else -60),6,z+r*.5),t0,.55*bl((z+1300)/900.),6,int(g*.09+q/3.)*3+q)
    im=lay(im,fx); c=bl((g-116)/9.)
    if c>0: fx=Fx(); R_=1500*c**1.2; fx.blob([(960+math.cos(a)*R_*(1+.04*math.sin(a*7)),560+math.sin(a)*R_*.9*(1+.04*math.sin(a*5))) for a in np.linspace(0,6.283,60)[:-1]],'#ff8cba'); fx.ink([(960+math.cos(a)*R_*(1+.04*math.sin(a*7)),560+math.sin(a)*R_*.9*(1+.04*math.sin(a*5))) for a in np.linspace(0,6.283,60)],9.,'#5a1a4a'); im=lay(im,fx)
    amp=9*bl((z+900)/900.); return gr(im,(amp*math.sin(g*2.3),amp*math.cos(g*2.9)))
# ------------------------------------------------------------------ hic
CZ7=Cam((0,118,470),(0,190,0),53)
RL7=rot(0,0,0)
@shot('z7',214)
def z7(f):
    """one of them has swallowed some"""
    g=two(f); im=hallz('oz7',CZ7).copy(); H1,H2,B0,LI=44,74,98,166; m=Mod(); r=84; hic=lambda t0:max(0,1-abs(g-t0-3)/3.) if t0<=g<t0+7 else 0; hp=hic(H1)+hic(H2); wb=1-.10*math.exp(-g/7.)*math.cos(g*.9)-.05*hp; u=bl((g-B0)/(LI-B0-4.)); ub=u**.7; y=r*.88*wb+0; li=max(0,g-LI); Y=.11*li**2; sw=3*math.sin(g*.12)
    lk=lambda a,b,t:(a if g<t else b)
    faces=dict(Y=dict(mouth='flat',look=(.3,-.4),brow=(1.,1.)) if g<H1 else dict(mouth='o',mw=1.1,wide=.7,brow=(2.,1.5),pin=1) if hp>.2 else dict(mouth='flat',mw=.7,look=(0,-.3),brow=(1.8,1.)) if g<B0-10 else dict(mouth='o',mw=.8 if u<.05 else .7,look=(0,1.1) if u<1 else (0,1.),brow=(1.9,1.5),wide=.5),
      G=dict(mouth='flat',mw=.7,open=.6,brow=(.4,1.)) if g<H1 else dict(mouth='flat',mw=.7,look=(-.7,.6),brow=(1.2,1.4)) if g<LI-6 else dict(mouth='o',mw=.8,look=(0,-.9),brow=(1.9,1.4),wide=.5),J=dict(mouth='flat',mw=.8,look=(0,-.2),brow=(1.2,.8)) if g<H1 else dict(mouth='flat',mw=.7,look=(.7,.7),brow=(1.6,1.2)) if g<LI-6 else dict(mouth='o',look=(0,-.8),brow=(1.8,1.5),wide=.6),C=dict(open=.55 if g<LI else .75,look=(0,.2) if g<LI else (0,-.6),pup=.5))
    arms=dict(Y=dict(Rh=(-80,46+12*hp,38),Lh=(80,46+12*hp,38),Rk='relax',Lk='relax',Rf=(-.2,-1,.3),Lf=(.2,-1,.3),Rp=(.3,0,-1),Lp=(-.3,0,-1),hea=(0,-6-8*hp-22*sm((g-B0+6)/8.),0),che=(0,6-10*hp,0)),G=dict(Rh=(-40,104,20),Lh=(36,96,22),Rk='relax',Lk='relax',Rf=(0,-1,.3),Lf=(0,-1,.3),hea=(0,0,-20)),J=dict(Rh=(-36,120,24),Lh=(36,116,24),Rk='relax',Lk='relax',Rf=(0,-1,.3),Lf=(0,-1,.3),hea=(0,0,16)))
    crowd(m,(0,y,0),r,rot(-14,0,sw*(li>0)),g,0.,faces=faces,arms=arms,books=18,sq=wb,k=1.05); bowl(m,(-64,8 if 0 else y+r*.80,42),rot(0,10,14),1.1,g=g,face=1)
    if Y>0: shiftm(m,(0,0,0),V(0,Y,0))
    d=[d_ for d_ in m.decals if d_['obj']=='ydh'][0]; mo=V(d['o'])+V(d['R'])@V(0,-13,18)*d.get('sc',1.); Rb=4+122*ub; bc=mo+nz(V(d['R'])@V(0,.75,.6)*V(1,1,.2))*(Rb*.94)
    if Y<430: im=show(im,m,CZ7,LK(pal=PALD,lw=4.8))
    if g>=B0 and bc[1]-Rb<560: im=bubble9(im,CZ7,tuple(bc),Rb,.46,.03*math.sin(g*.3)*(1-u*.5),g)
    fx=Fx()
    if hp>.3: s=CZ7.pr(mo)[0]; [fx.ink([(s[0]+a*60,s[1]-90+b*10),(s[0]+a*92,s[1]-130+b*24)],np.array([7.,3.]),'#fff0c8') for a,b in((-1,1),(-.35,-1),(.35,-1),(1,1))]
    if g<14: [dusty(fx,CZ7,(sx*70,8,30),g/14.,.9,7,3+sx) for sx in(-1,1)]
    im=lay(im,fx); return gr(im,shake(f,0,14,9))
LZ9=LZ1
CZ8=Cam((0,226,-420),(0,290,-1000),51)
Z8Z,Z8Y,Z8R=-960,196,50
def adrift(m,g,x=0.,y=0.,faces={},arms={},tw=0.,sw=5.): c=V(x,Z8Y+y,Z8Z); ro=rot(-14+tw,0,sw*math.sin(g*.06)); crowd(m,tuple(c),Z8R,ro,g,0.,faces=faces,arms=arms,books=9,k=.9); return c,ro
def ymouth(m): d=[d_ for d_ in m.decals if d_['obj']=='ydh'][0]; return V(d['o'])+V(d['R'])@V(0,-13,16)*d.get('sc',1.)
@shot('z8',92)
def z8(f):
    """from up here everything is quiet"""
    g=two(f); im=hallz('oz8',CZ8).copy(); m=Mod(); x=-112+.72*g; y=7*math.sin(g*.05)+.04*g; HD=62; PT=94; LKG=146
    hold=sm((g-HD)/10.); pat=7*math.sin(g*.6)*(g>=PT); c0=V(x,Z8Y+y,Z8Z); ro=rot(-14,0,5*math.sin(g*.06)); hY=lp((-80,46,38),(-84,34,10),hold); hw=cl2w('Y',hY,c0,Z8R,ro)
    faces=dict(Y=dict(mouth='o',mw=.6,look=(0,-1.),brow=(2.,1.2),wide=.4) if g<HD-14 else dict(eyes='zu',mouth='o',mw=.5,brow=(1.8,1.)) if g<PT+20 else dict(mouth='smirk',mw=.8,look=(-.5,-.3),brow=(1.4,1.)),J=dict(mouth='flat',mw=.7,look=(-.2,-.6),brow=(1.2,1.2)) if g<HD+6 else dict(mouth='smirk',look=(.7,.5),brow=(1.2,1.4)),G=dict(mouth='flat',mw=.7,look=(0,-.6),brow=(1.,1.2)) if g<LKG else dict(mouth='o',mw=.6,look=(.9,.2),brow=(1.6,1.4)) if g<LKG+16 else dict(mouth='smirk',look=(.9,.1),brow=(.4,1.3)),C=dict(open=.35,look=(0,0),pup=.7))
    arms=dict(Y=dict(Rh=hY,Lh=(80,46,38),Rk='relax',Lk='relax',Rf=(-.4,-1,0),Lf=(.2,-1,.3),Rp=(.3,0,-1),Lp=(-.3,0,-1),hea=(-10*hold,16-8*hold,0),che=(0,8,0)),J=dict(Rh=(-30,98,22),Lk='relax' if g<PT-8 else 'open',Rk='relax',Rf=(0,-1,.3),Lf=(0,-1,.3) if g<PT-8 else (.5,.8,-.2),Lp=(-1,0,.1) if g<PT-8 else (0,-.2,-1),hea=(20*hold,0,12)),G=dict(Rh=(-36,100,20),Lh=(36,96,20),Rk='relax',Lk='relax',Rf=(0,-1,.3),Lf=(0,-1,.3),hea=(24*sm((g-LKG)/6.),0,-18)))
    u=sm((g-PT+10)/9.); rest=cl2w('J',(34,104,20),c0,Z8R,ro); arms['J']['w']=dict(Lh=lp(tuple(rest),tuple(hw+V(-4,10+pat,14)),u))
    adrift(m,g,x,y,faces,arms); mo=ymouth(m); BR=84; bc=V(x+5*math.sin(g*.06)+10,Z8Y+y+158+BR,Z8Z); gstr(m,mo,bc-V(0,BR-4,0),7,0,.5,g,'gmz',7,.8)
    im=bubble9(im,CZ8,tuple(bc),BR,.5,.012*math.sin(g*.21),g); im=show(im,m,CZ8,LK(pal=PALD,lw=4.4,ground=None)); return gr(im,(0,2.5*math.sin(g*.05)))
# ------------------------------------------------------------------ closer: two backs and a hand
ICE9={GUM:('#c4ecf8','#7ab4dc','#ffffff'),GUMI:('#8cc4e4','#5a8ac0',None)}
PALI={**{k:(mixh(v[0],'#cfe8f8',.34),mixh(v[1],'#6a8ac8',.34),v[2]) for k,v in PALD.items() if isinstance(v,(tuple,list)) and isinstance(v[0],str)},**ICE9}
CZ9=Cam((0,256,-540),(0,262,-900),46)
def float9(m,g,Yf,Jf,Gf,Cf,Yh=None,Jl=None,ga=None,Yhea=(0,0,0),Jhea=(0,0,0),bob=0,Yk='relax',Jk='open',cpaw=None,hats=1):
    """the four of them in the air: he looks left, he looks right, she is under them, the cat is in front. all numbers in the room"""
    X,Y,Z=0,214+bob,-880; o=V(X,Y,Z); T9=lambda x,y,z,w:rot(-w)@(V(x,y,z))      # room -> his own directions
    yx,jx=46,-50; Yh=V(Yh if Yh is not None else (-8,8,52)); Jl=V(Jl if Jl is not None else (-14,30,40))
    i0=m.snap(); _,A=gent(gp9(dict(hy=1.,g=g,root=(0,30,0),Rh=tuple(rot(-46)@(Yh-V(yx,0,6))),Lh=(62,14,34),Rk=Yk,Lk='relax',Rf=tuple(rot(-46)@V(-.8,-.5,.3)),Lf=(0,-1,.2),Rp=(0,-1,.1),Ra=(-34,-14,52),La=(34,-14,50),Rft=(-16,10,0),Lft=(16,10,0),Rkn=(-.4,1,.1),Lkn=(.4,1,.1),Rel=(-.6,-.2,-1),che=(0,6,0),hea=Yhea,face=Yf,hatd=(-5,0,-2)),yx,6,46),m,'yd')
    _,B=gent(gp9(dict(g=g,root=(0,24,0),Rh=(-30,24,30),Lh=tuple(rot(52)@(Jl-V(jx,0,2))),Rk='relax',Lk=Jk,Lf=tuple(rot(52)@V(.8,.1,.4)),Lp=tuple(rot(52)@V(0,-1,.2)),Ra=(-16,-24,66),La=(16,-26,70),Rft=(-10,-10,0),Lft=(10,-10,0),Rkn=(-.2,1,.1),Lkn=(.2,1,.1),che=(0,4,0),hea=Jhea,face=Jf,hatd=(1,-3,0)),jx,2,-52),m,'jk')
    gg=m.grp(); [m.ell(p_,np.eye(3),r_,GUM,'gm','g',gg,16) for p_,r_ in(((0,4,-6),(66,30,40)),((0,44,-14),(24,34,22)),((34,-8,4),(36,22,30)),((-34,-6,2),(36,22,30)),((4,-34,10),(44,30,34)),((4,-76,44),(50,38,34)),((-26,-92,30),(34,26,26)),((34,-90,34),(32,28,26)))]
    shiftm(m,i0,o); i1=m.snap(); girl(gplace(dict(dict(root=(0,83,0),Rh=(-40,102,34),Lh=(40,102,34),Rk='relax',Lk='relax',Rf=(-.2,.4,1),Lf=(.2,.4,1),Rp=(0,-1,.2),Lp=(0,-1,.2),face=Gf,brv=[(9*i,-9*i,4*i) for i in(1,2,3)]),**(ga or {})),0,0,0),m,''); shiftm(m,i1,o+V(4,-142,34))
    cat(m,dict(o=tuple(o+V(-76,-84,44)),yaw=8,k=1.0,g=g,tail=.0,face=Cf,hea=(0,0,0),paws=cpaw)); return A,B
def bub9(im,g,ice=0.,x=0,crk=0,al=.5): return bubble9(im,CZ9,(10+x+4*math.sin(g*.06),214+262,-890),118,al+.25*ice,.012*math.sin(g*.21)*(1-ice),g,ice)
@shot('z9',236)
def z9(f):
    """he is afraid of heights. somebody is behind him: he has always known that"""
    g=two(f); im=hallz('oz9',CZ9).copy(); LK1,GR,FD,PT=20,50,78,112; bob=5*math.sin(g*.07); m=Mod(); gr_=sm((g-GR)/8.); fd=sm((g-FD)/6.); gp=math.sin(g*.7)*10*(gr_*(1-fd)); pt=0; LG=176
    Yh=lp((22,14,72),(4+gp,30+gp*.3,60),gr_); Yh=lp(Yh,(-14,34,58),fd); Jl=lp((-24,18,50),(-24,40,70),sm((g-PT+12)/8.)); Jl=tuple(V(Jl)+V(0,9*abs(math.sin((g-PT)*.33)) if PT<=g<PT+48 else 0,0))
    Yf=dict(mouth='flat',look=(.3,.2),brow=(-.6,1.)) if g<LK1 else dict(mouth='o',mw=.8,look=(0,-1.2),brow=(2.,1.5),wide=.8,pin=1) if g<GR else dict(eyes='zu',mouth='grit',mw=.8) if g<FD+4 else dict(eyes='zu',mouth='o',mw=.5) if g<PT else dict(mouth='flat',mw=.7,look=(-.7,0),brow=(1.6,1.2),open=.8) if g<PT+36 else dict(mouth='smirk',eyes='froh',brow=(1.2,1.))
    Jf=dict(mouth='flat',mw=.8,look=(.2,-.2),brow=(1.,1.1)) if g<FD+4 else dict(mouth='o',mw=.8,look=(1.1,-.6),brow=(1.8,1.5),wide=.6) if g<PT-8 else dict(mouth='smirk',look=(.9,-.4),brow=(1.3,1.3)) if g<PT+40 else dict(mouth='smirk',eyes='froh',brow=(1.2,1.3))
    Gf=dict(mouth='flat',mw=.7,look=(.5,.8),brow=(1.,1.2)) if g<GR else dict(mouth='flat',mw=.7,look=(0,1.),brow=(1.6,1.2)) if g<PT+20 else dict(mouth='smirk',look=(0,.9),brow=(1.4,1.1)) if g<LG else dict(mouth='o',mw=.8,look=(1.1,.4),brow=(1.8,1.5),wide=.4) if g<LG+24 else dict(mouth='smirk',look=(1.,.4),brow=(-.2,1.4))
    dk_=g>=LG; ga=dict(hea=(-14*(g<GR)+(44*sm((g-LG)/6.)),-16+6*dk_,0)); 
    if dk_: ga.update(Lh=lp((40,102,34),(74,128,16),sm((g-LG-22)/10.)),Lk='point',Lf=(.9,.5,0))
    float9(m,g,Yf,Jf,Gf,dict(open=.4 if g<LG+30 else .6,look=(0,0) if g<LG+30 else (.8,.4),pup=.6),Yh,Jl,ga,(-10*gr_+0,18*(LK1<=g<GR)+4,0),(30*fd*(1-sm((g-PT-44)/8.)),6*fd,0),bob,'claw' if g<FD else 'relax','relax' if g<PT-10 else 'open')
    if pt>0: pass
    im=bub9(im,g); im=show(im,m,CZ9,LK(pal=PALD,lw=5.,ground=None)); return gr(im,(0,0))
CZ10=Cam((-70,372,-452),(212,366,-740),37)
def snowbk(m,o,R,op=0.,k=1.,tag='sw'):
    """the coldest book in the house"""
    o=V(o); f=lambda x,y,z:o+R@V(x,y,z)*k; a=op*78
    for s in(-1,1): Q=R@rot(s*a); g_=lambda x,y,z:o+Q@V(x,y,z)*k; m.box(g_(s*3.4,0,11),Q,(1.*k,19*k,13*k),.7*k,CLD9,tag,('c',s),None,0); m.box(g_(s*1.6,0,10.6),Q,(1.4*k,17.6*k,12*k),.5*k,MAR,tag,('p',s),None,0)
    m.cone(f(0,-19,-1),f(0,19,-1),3.8*k,3.8*k,CLD9,tag,'s',None,0,cap=.6*k); [m.cone(f(0,y-1.2,-1),f(0,y+1.2,-1),4.3*k,4.3*k,MAR,tag,('r',y),None,0,cap=.4*k) for y in(-13,13)]
    if op<.3: [m.cone(f(-4.6,-6*math.cos(q),11-6*math.sin(q)),f(-4.6,6*math.cos(q),11+6*math.sin(q)),.8*k,.8*k,MAR,tag,'fl',None,0) for q in(0,1.047,2.094)]
CLD9=111
for d in(PALO,PALN,PALD,PALG): d[CLD9]=('#7fc4e8','#3a7ab8','#d8f4ff')
@shot('z10',176)
def z10(f):
    """page one: it is snowing"""
    g=two(f); im=hallz('oz10',CZ10,.72).copy(); m=Mod(); GB,PU,OP=52,64,88; dr=bl(g/50.); X=lp((-40,0,0),(150,0,0),dr**.8)[0]; bo=4*math.sin(g*.08); BK=V(LW-18,376,-722); rc=sm((g-14)/20.); pl=sm((g-PU)/9.); o9=sm((g-OP)/7.); bl9=bl((g-OP-4)/6.)
    hp=lp(tuple(BK),(214,384+bo,-700),pl); wob=3*math.sin(g*1.9)*(PU-8<g<PU); snowbk(m,V(hp)+V(-wob,0,0),rot(-90+34*pl),o9,1.25) if g<999 else None
    yaw=74-30*pl; B0=V(X,250+bo,-706); hl=V(hp)+rot(-90+34*pl)@V(0,-8,12 if pl<.3 else 0)+V(-6,0,3); q=dict(root=(0,83,0),face=dict(mouth='zunge',mw=1.,look=(.3,.3),brow=(-.4,1.2)) if g<GB else dict(mouth='grit',brow=(-1.2,1.),look=(.2,.2)) if g<PU+6 else dict(mouth='smirk',look=(.3,.1),brow=(.5,1.3)) if g<OP+4 else dict(eyes='zu',mouth='schrei' if g<OP+40 else 'flat',mw=.9),Lk='claw' if g<GB else 'pinch',Rk='open' if bl9 else 'relax',Rh=(-34,106,-16) if not bl9 else (-50,134,-20),brv=[(3*i,-12*i,-6*i) for i in(1,2,3)] if not bl9 else [(-6*i+4*math.sin(g*1.3+i),8*i+5*math.sin(g*.9+i),-20*i) for i in(1,2,3)],che=(0,4-18*bl9,0),hea=(0,-10-8*bl9,0))
    lw=rot(-yaw)@(hl-(B0-V(0,0,0))); rest=V(30,110,40); q['Lh']=lp(tuple(rest),tuple(lw),rc if g<GB else 1.) ; 
    if g<GB-4: q['Lh']=tuple(V(q['Lh'])+V(3*math.sin(g*.9),0,3*math.cos(g*.9))*rc)
    q['Lf']=(.1,.2,1); i0=m.snap(); girl(gplace(q,0,0,yaw),m,''); shiftm(m,i0,B0); gob(m,B0+V(-4,52,0),46,5,g,'gm',7); fz=bl((g-OP-30)/40.); pal={**PALD,GUM:(mixh('#ff8cba','#c4ecf8',fz),mixh('#d85a98','#7ab4dc',fz),None)} if fz<.98 else PALI
    im=show(im,m,CZ10,LK(pal=pal,lw=5.2,ground=None)); fx=Fx(); c=CZ10.pr(V(hp))[0]
    if g>=OP:                                                   # weather
        rn=np.random.default_rng(5); im=glow(im,c[0]-60,c[1],700,'#d8f0ff',.45*bl9); 
        for i in range(70):
            sp=rn.uniform(.05,.10); t=((g-OP)*sp+rn.random())%1.; t0=(g-OP)*sp+0; a=rn.uniform(2.5,3.9); 
            if (g-OP)*sp<t*.9 and (g-OP)<16: continue
            r=80+1700*t; x,y=c[0]-40+math.cos(a)*r,c[1]+math.sin(a)*r*.8; L_=60+190*t; fx.ink([(x,y),(x+math.cos(a)*L_*.5,y+math.sin(a)*L_*.4),(x+math.cos(a)*L_,y+math.sin(a)*L_*.8)],np.array([1.,5+5*t,1.]),'#ffffff' if i%3 else '#bfe6ff',200)
            if i%2: k9=5+13*t; fx.blob([(x+math.cos(b)*k9,y+math.sin(b)*k9) for b in np.linspace(0,6.283,11)[:-1]],'#ffffff',235)
    im=lay(im,fx); u=bl((g-OP-26)/50.)
    if u>0:                                                     # the picture freezes from the edges
        if 'frost' not in _bg:
            rn=np.random.default_rng(8); F_=np.zeros((H//2,W//2),np.float32); yy,xx=np.mgrid[0:H//2,0:W//2]; d_=np.minimum(np.minimum(xx,W//2-xx),np.minimum(yy,H//2-yy)*1.3).astype(np.float32); N=cv2.GaussianBlur(rn.random((H//2,W//2)).astype(np.float32),(0,0),7); N=(N-N.min())/(N.max()-N.min()); _bg['frost']=cv2.resize(d_/280.+.35*(N-.5),(W,H))
        a=np.clip((u*1.55-_bg['frost'])*1.9,0,1)[...,None]**.55*.97; im=(im*(1-a)+np.array((236,248,255),np.float32)*a).astype(np.uint8)
    return gr(im,(5*math.sin(g*2.1)*bl9,4*math.cos(g*2.7)*bl9) if g<OP+70 else (0,0))
def crack9(fx,p0,u,seed=1,n=7,L=420,w=6.,c='#3a5a9a'):
    """lines that run"""
    rn=np.random.default_rng(seed)
    for i in range(n):
        a=i/n*6.283+rn.uniform(-.3,.3); P=[tuple(p0)]; l=0
        while l<L*rn.uniform(.7,1.2): s=rn.uniform(26,64); a+=rn.uniform(-.7,.7); P.append((P[-1][0]+math.cos(a)*s,P[-1][1]+math.sin(a)*s)); l+=s
        k=max(2,int(1+u*len(P))); Q=P[:k]; k>=2 and (fx.poly_line(Q,w,c) if hasattr(fx,'poly_line') else [fx.ink([Q[j],((Q[j][0]+Q[j+1][0])/2,(Q[j][1]+Q[j+1][1])/2),Q[j+1]],w*(1-.5*j/len(P)),c) for j in range(len(Q)-1)])
@shot('z11',172)
def z11(f):
    """one claw"""
    g=two(f); im=hallz('oz9',CZ9).copy(); TK=62; BR=TK+42; m=Mod(); sh=.8*math.sin(g*2.9)*(g<TK or 1); cu=bl((g-TK)/36.); fall=max(0,g-BR); up=sm((g-TK+18)/8.); tk=bl((g-TK+3)/3.)*(1-sm((g-TK-2)/5.)); 
    see=g>=TK+6; Yf=dict(mouth='grit',mw=.9,look=(.2,0) if not see else (-.6,-.8),brow=(1.,1.2) if not see else (2.,1.4),pin=see); Jf=dict(mouth='grit',mw=.9,look=(0,0) if not see else (.8,-.8),brow=(1.2,1.2) if not see else (1.9,1.5),pin=see); Gf=dict(mouth='grit',mw=.9,look=(.8,.1) if g<TK else (.9,-.2) if g<TK+14 else (0,.8),brow=(1.4,1.2)) if g<BR-10 else dict(mouth='flat',mw=.7,look=(0,0),brow=(1.6,.8))
    o=V(0,214,-880); co=o+V(-76,-84,44); R_=rot(8); p0=co+R_@V(5.4,3,14); ps=lp(tuple(p0),(-52,160,-806),up); ps=lp(ps,(-38,158,-814),tk)
    if fall<26:
        A,B=float9(m,g if fall else 0,Yf if not fall else dict(mouth='schrei',brow=(2.,1.6),wide=.8,pin=1),Jf if not fall else dict(mouth='schrei',wide=1,pin=1,brow=(2,1.6)),Gf if fall<2 else dict(mouth='schrei',wide=1,pin=1,brow=(2,1.6)),dict(open=.55,look=(.8,.1) if g<TK+14 else (0,0),pup=.5),(-14,34,58),(-24,40,70),dict(hea=(sh+30*(g<TK),0,0),Lh=(44,104,34)),(sh,4,0),(-sh+20,4,0),0,'relax','open',cpaw=[tuple(co+R_@V(-5.4,3,14)),tuple(ps)])
        # where it dripped it is hanging
        if not fall: [m.cone(o+V(x,y,z),o+V(x,y-l,z),5.6,.5,GUM,'gm',('ic',x),None,0) for x,y,z,l in((-58,-14,10,40),(-34,-24,22,58),(-12,-44,24,34),(30,-46,26,44),(52,-26,20,30))]
        if fall: shiftm(m,(0,0,0),V(0,-.95*fall**2,0)); fall>3 and rotm(m,(0,0,0),o-V(0,.95*fall**2,0),rot(0,0,1.6*fall))
    if g<BR: im=bub9(im,0,1.); fx=Fx(); c=CZ9.pr(V(10,476,-890))[0]; [fx.ink([(c[0]+dx+math.cos(a)*r9*.4,c[1]+dy+math.sin(a)*r9*.4),(c[0]+dx+math.cos(a)*r9,c[1]+dy+math.sin(a)*r9)],3.,'#ffffff',200) for dx,dy,r9 in((-120,170,50),(130,120,40),(20,230,34)) for a in np.linspace(0,6.283,7)[:-1]]; im=lay(im,fx)
    pal=PALI; im=show(im,m,CZ9,LK(pal=pal,lw=5.,ground=None)) if m.P else im; fx=Fx(); tp=CZ9.pr(V(-32,158,-812))[0]
    if TK<=g<TK+8: t=(g-TK)/8.; [fx.ink([(tp[0]+math.cos(a)*(16+20*t),tp[1]+math.sin(a)*(16+20*t)),(tp[0]+math.cos(a)*(40+50*t),tp[1]+math.sin(a)*(40+50*t))],np.array([6.,1.5])*(1-t)+1,'#ffffff') for a in np.linspace(0,6.283,9)[:-1]]
    if TK+2<=g<BR:                                              # only the ice cracks
        fc=Fx(); crack9(fc,tp,cu,3,9,900,7.); cu>.45 and crack9(fc,CZ9.pr(V(0,380,-860))[0],(cu-.45)/.55,5,7,420,6.); i_=im.astype(np.int16); M=((i_[...,2]>i_[...,0]+24)&(i_[...,2]>165)&(i_[...,1]>i_[...,0]+8)).astype(np.uint8)*255; M=cv2.GaussianBlur(cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),(0,0),1.2).astype(np.float32)[...,None]/255.; im=np.clip(im*(1-M)+lay(im,fc)*M,0,255).astype(np.uint8)
    if g<TK:                                                    # breath
        for px,s0 in(((60,300,-830),0),((-66,300,-830),17),((6,214,-800),9)): t=((g+s0)%34)/34.; p=CZ9.pr(V(px)+V(10*t,14*t,20))[0]; a=int(150*(1-t)); [fx.blob([(p[0]+d*22*(1+t)+math.cos(b)*(16+26*t),p[1]+math.sin(b)*(12+20*t)) for b in np.linspace(0,6.283,15)[:-1]],'#eaf6ff',a) for d in(-1,0,1)]
    rn=np.random.default_rng(4)
    for i in range(46):                                         # the last of the snow
        x=(rn.uniform(0,W)+18*math.sin(g*.05+i)+g*.6*(i%3-1))%W; y=(rn.uniform(0,H)+g*rn.uniform(2.,4.4))%H; r=rn.uniform(3,8); fx.blob([(x+math.cos(b)*r,y+math.sin(b)*r) for b in np.linspace(0,6.283,9)[:-1]],'#ffffff',210)
    if g>=BR:                                                   # it was only ice
        t=(g-BR); rn=np.random.default_rng(9)
        for i in range(70):
            a=rn.uniform(0,6.283); v=rn.uniform(8,46); x0,y0=960+rn.uniform(-420,460),rn.uniform(0,760); x=x0+math.cos(a)*v*t*.6; y=y0+math.sin(a)*v*t*.35+1.5*t*t; k=rn.uniform(16,60); q0=rn.uniform(0,6.28)+t*rn.uniform(-.3,.3); 
            if y>H+80: continue
            P=[(x+math.cos(q0+j*2.1+rn.uniform(-.4,.4))*k,y+math.sin(q0+j*2.1)*k*rn.uniform(.6,1.)) for j in range(3)]; fx.poly(P,'#d8f2fc' if i%2 else '#a8d8f0'); fx.ink(P+[P[0]],3.4,'#3a5a9a')
        if t>8: hy=-60+16*(t-8); hy<H+100 and None
    im=lay(im,fx); return gr(im,shake(f,BR,16,9))
# ------------------------------------------------------------------ how do you do
CZ12=Cam((0,112,306),(0,102,0),46)
def watchers(m,g,look=(-.6,.1),mouth='flat',happy=0,x=196,z=-120):
    girl(gplace(dict(face=dict(mouth=mouth,look=look,brow=(.8,1.2)),Rh=(-12,112,24),Lh=(24,86,10),Rk='relax',Rf=(.7,.4,.3),brv=[(3*i,-13*i,-3) for i in(1,2,3)]) if not happy else dict(face=dict(mouth='smirk',look=look,brow=(1.,1.3)),Rh=(-8,116,24),Lh=(8,114,26),Rk='fist',Lk='fist',Rf=(.4,1,.2),Lf=(-.4,1,.2),hea=(0,0,10),brv=[(3*i,-13*i,-3) for i in(1,2,3)]),x,z,-54),m,'wg'); cat(m,dict(o=(x-52,0,z+50),yaw=-48,k=.98,g=g,tail=.5,face=dict(open=.55,look=(look[0],0),pup=.5)),'wc')
@shot('z12',368)
def z12(f):
    """they have shared a coat, a hat and a front door key for years"""
    g=two(f); im=hallz('oz12',CZ12).copy(); m=Mod(); LA=6; FB,TU,SE,ST=44,82,98,124; H1,H2,H3=146,184,224; SHK=268; HUG=300
    # down they come
    y=0 if g>=LA else 300*(1-g/LA)
    tn=sm((g-TU)/10.); up=sm((g-ST)/12.); jmp=(lambda t:30*4*t*(1-t) if 0<=t<=1 else 0)(bl((g-SE)/9.) if SE<=g<SE+9 else 0)
    A1=sm((g-H1)/6.)*(1-sm((g-H1-26)/6.)); B1=sm((g-H1-9)/6.)*(1-sm((g-H1-30)/6.)); A2=sm((g-H2)/6.)*(1-sm((g-H2-26)/6.)); B2=sm((g-H2-9)/6.)*(1-sm((g-H2-30)/6.)); A3=sm((g-H3)/7.)*(1-sm((g-H3-26)/7.)); B3=sm((g-H3-9)/7.)*(1-sm((g-H3-31)/7.)); sk=sm((g-SHK)/8.); hg=sm((g-HUG)/8.); swy=5*math.sin(g*.22)*hg
    if g<ST:
        fl=(-28,20,-26) if 0 else None; ha=sm((g-FB)/6.)*(1-sm((g-TU+4)/6.)); gp=6*math.sin(g*.8)
        Jq=dict(root=(0,24+jmp,0),Rh=(-26,30+jmp,30),Lh=lp((30,14,18),(20+gp,52,-32),ha),Rk='relax',Lk='open' if ha>.4 else 'relax',Lf=(.3,.2,-1) if ha>.4 else (0,-1,.2),Ra=(-20,10+jmp,74),La=(16,10+jmp,78),Rft=(-10,-50,0),Lft=(10,-50,0),Rkn=(-.2,1,.1),Lkn=(.2,1,.1),che=(20*tn,4,0),hea=(96*tn if g<SE else 100,0,0),hatd=(1,-3,0),face=dict(eyes='zu',mouth='flat') if g<14 else dict(mouth='flat',mw=.8,look=(.6*math.cos(g*.3),0),brow=(1.,1.)) if g<FB else dict(mouth='flat',mw=.7,look=(.8,.3),brow=(1.6,1.2)) if g<SE else dict(mouth='schrei',wide=1.,pin=1,brow=(2.,1.6)))
        Yq=dict(hy=1.,root=(0,34+jmp*.8,0),Rh=lp((-52,20,46),(-44-gp,60,-44),ha),Lh=(56,20,40),Rk='relax',Lk='relax',Rf=(0,-.3,-1) if ha>.4 else (0,-1,.2),Ra=(-34,14+jmp*.8,56),La=(34,14+jmp*.8,54),Rft=(-16,-40,0),Lft=(16,-40,0),Rkn=(-.4,1,.1),Lkn=(.4,1,.1),che=(-20*tn,10,0),hea=(-88*tn,4,0),hatd=(-5,0,-2),face=dict(eyes='zu',mouth='flat') if g<14 else dict(mouth='flat',look=(-.5*math.cos(g*.3),0),brow=(-.2,1.)) if g<FB else dict(mouth='flat',mw=.8,look=(-.8,.3),brow=(1.6,1.)) if g<SE else dict(mouth='schrei',wide=.8,pin=1,brow=(1.9,1.6)))
        i0=m.snap(); gent(gp9({**Jq,'g':g},-44,0,-52),m,'jk'); gent(gp9({**Yq,'g':g},48,2,46),m,'yd'); y>0 and shiftm(m,i0,V(0,y,0))
    else:
        b=math.sin(g*.16)*1.2; jx,yx=-70+22*sk*(1-hg)+62*hg+swy*.5,66-6*sk; hatJ=A3<.35; hatY=B3<.35; jy=10*hg
        Jq=dict(root=(0,lerp1(up,70,104)+b,0),pel=(0,10*hg,0),che=(0,6*(1-up)+8*hg,0),hea=(0,-2+14*A2*0,24*A2-6*hg),Rh=lp((-26,92,12),(-40,168,30),A1),Lh=lp(lp((26,92,12),(20,150,10),A3),(4,112,60),sk),Rk='open' if A1>.3 else 'relax',Lk='pinch' if A3>.3 else 'open' if sk>.3 else 'relax',Rf=(-.1,1,.1) if A1>.3 else (0,-1,.2),Rp=(0,0,1) if A1>.3 else (1,0,.1),Lf=(0,1,.2) if A3>.3 else (0,-.1,1) if sk>.3 else (0,-1,.2),Lp=(-1,0,0),Ra=(-9,12,0),La=(9,12,0),hat=1 if hatJ else 0,face=dict(mouth='o',mw=.7,look=(0,0),brow=(1.8,1.5),wide=.5) if g<H1 else dict(mouth='flat',mw=.7,look=(0,.1),brow=(1.5,1.3)) if g<H3 else dict(mouth='smirk',look=(0,.1),brow=(1.1,1.3)) if g<HUG+4 else dict(mouth='o',wide=.8,brow=(2.,1.5),pin=1) if g<HUG+22 else dict(eyes='froh',mouth='smirk',brow=(1.2,1.2)))
        if hg>0: Jq.update(Rh=lp((-26,92,12),(-34,130,58),hg),Lh=lp((4,112,60),(34,140,52),hg),Rk='open',Lk='open',Rf=(.5,.1,1),Lf=(-.4,.1,1),Rft=(-14,50*hg,0),Lft=(14,50*hg,0),Ra=(-9,12-6*hg,-10*hg),La=(9,12-6*hg,-18*hg))
        Yq=dict(hy=1.,root=(0,lerp1(up,50,66)+b,0),che=(0,24-10*hg-8*A3*0,0),hea=(44*hg,-14-12*hg,-24*B2+8*hg),Lh=lp(lp((66,36,26),(76,146,52),B1),(58,84,62),hg),Rh=lp(lp(lp((-66,36,26),(-26,176,30),B3),(-12,112,84),sk),(-50,110,66),hg),Lk='open' if B1>.3 or hg>.3 else 'relax',Rk='pinch' if B3>.3 or sk>.3 and hg<.3 else 'open' if hg>.3 else 'relax',Lf=(.1,1,.1) if B1>.3 else (0,-1,.2) if hg<.3 else (-1,.1,.6),Lp=(0,0,1) if B1>.3 else (-1,0,.1) if hg<.3 else (0,0,-1),Rf=(0,1,.2) if B3>.3 else (0,-.2,1) if sk>.3 and hg<.3 else (0,-1,.2) if hg<.3 else (1,.1,.6),Rp=(1,0,.1) if hg<.3 else (0,0,-1),Ra=(-24,13,0),La=(24,13,0),hatd=(-4,0,0),hat=1 if hatY else 0,face=dict(mouth='o',mw=.8,look=(0,0),brow=(1.8,1.5),wide=.6) if g<H1+9 else dict(mouth='flat',mw=.8,look=(0,.2),brow=(1.4,1.2)) if g<H3+9 else dict(mouth='smirk',look=(0,.2),brow=(1.2,1.2)) if g<HUG-8 else dict(mouth='smirk',eyes='froh',mw=1.1,brow=(1.6,1.4)))
        shk=5*math.sin((g-SHK-8)*.8)*(SHK+8<=g<HUG-4)
        if shk: Jq['Lh']=tuple(V(Jq['Lh'])+V(0,shk,0)); Yq['Rh']=tuple(V(Yq['Rh'])+V(0,shk,0))
        i0=m.snap(); _,J=gent(gp9({**Jq,'g':g},jx,0,62,0),m,'jk'); hg>0 and shiftm(m,i0,V(0,jy,0)); _,Y=gent(gp9({**Yq,'g':g},yx,0,-62),m,'yd')
        if not hatJ: tophat(m,V(jx,0,0)+rot(62)@(V(Jq['Lh'])+V(-1,4,5)),rot(62,10,8),1.26,'ht2')
        if not hatY: tophat(m,V(yx,0,0)+rot(-62)@(V(Yq['Rh'])+V(4,6,10)),rot(-62,10,-8),1.24,'ht3')
    hp=g>=HUG+6; watchers(m,g,(-.5,.1) if g<HUG else (-.4,.1),'flat' if g<H3 else 'smirk',hp)
    im=show(im,m,CZ12,LK(pal=PALD,lw=5.)); fx=Fx()
    # bits of ice on the floor, and the last ones on their way
    rn=np.random.default_rng(12)
    for i in range(34):
        x,z=rn.uniform(-230,230),rn.uniform(-150,130); k=rn.uniform(3,8); t0=rn.uniform(0,16); q=CZ12.pr(V(x,max(1.,260-26*max(0,g-t0)*1.),z))[0] if g<t0+10 else CZ12.pr(V(x,1.,z))[0]; K=CZ12.F/((V(x,1,z)-CZ12.p)@CZ12.f)*k*(1-.6*bl(g/360.)); a=rn.uniform(0,6.28); 
        if abs(x)<96 and -40<z<70: continue
        P=[(q[0]+math.cos(a+j*2.1)*K,q[1]+math.sin(a+j*2.1)*K*.5) for j in range(3)]; fx.poly(P,'#d8f2fc'); fx.ink(P+[P[0]],2.2,'#3a5a9a')
    if LA<=g<LA+14: [dusty(fx,CZ12,(sx*60,8,40),(g-LA)/14.,1.,8,5+sx) for sx in(-1,1)]
    if SE<=g<SE+12: [ [fx.ink([(c[0]+a*70,c[1]-130),(c[0]+a*100,c[1]-190)],np.array([7.,3.]),'#fff0c8') for a in(-.6,0,.6)] for c in(CZ12.pr(V(-52,110,0))[0],CZ12.pr(V(66,110,10))[0])]
    im=lay(im,fx)
    if hg>.5: p=CZ12.pr(V(0,120,0))[0]; im=glow(im,p[0],p[1],520,'#ffd084',.20*hg)
    return gr(im,shake(f,LA,14,9))
# ------------------------------------------------------------------ both of you
CZ13=Cam((-14,112,318),(16,92,0),47)
@shot('z13',250)
def z13(f):
    """one for you. and one for you"""
    g=two(f); A_,B_=40,62; FO=92; T=[bl((g-FO-6)/8.),bl((g-FO-15)/8.),bl((g-FO-24)/7.)]; DG=FO+32; li=sm((g-B_-6)/8.); a_=hallz('oz13',CZ13); b_=bg('oz13l',lambda c:olib(c),CZ13); im=warm(a_,b_,li).copy(); pal=PALD if li<.5 else PALN; m=Mod(); X,Z=-112,36
    bw=sm(g/12.); up=sm((g-B_-14)/8.); m0=Mod(); kn=bw*(1-up)
    k1=6*math.exp(-(g-A_)/3.) if g>=A_ else 0; k2=6*math.exp(-(g-B_)/3.) if g>=B_ else 0
    _,J=gent(gp9(dict(g=min(g,FO),root=(0,104-40*kn,-4*kn),che=(0,34*kn+k1,0),hea=(0,10*kn+k1,0),Rh=(-26,92-26*kn,14+10*kn),Lh=(20,96-30*kn,24+10*kn),Rkn=(-.3,.3,1),Lkn=(.3,.3,1),hat=0,face=dict(mouth='smirk',look=(-.2,.1 if g<A_ else 1.1),brow=(.8,1.2)) if g<A_-3 or g>A_+6 else dict(eyes='zu',mouth='flat')),16,6,-34),m0,'jk'); tophat(m0,V(16,0,6)+rot(-34)@V(22,90-26*kn,32+8*kn),rot(-34,24,0),1.26,'h1')
    _,Y=gent(gp9(dict(hy=1.,g=min(g,FO),root=(0,64-16*kn,0),che=(0,24+14*kn+k2,0),hea=(0,-6+16*kn+k2,0),hat=0,face=dict(mouth='smirk',mw=1.,look=(-.3,.2 if g<B_ else 1.1),brow=(1.,1.)) if g<B_-3 or g>B_+6 else dict(eyes='zu',mouth='flat')),118,-8,-40),m0,'yd'); tophat(m0,V(118,0,-8)+rot(-40)@V(66,30,40),rot(-40,14,-8),1.24,'h2')
    b1,b2=V(J['h'](0,7.6,11.6)),V(Y['h'](0,7.2,12.6))
    for t0,b,Rh_,sk_,s in((A_,b1,J['Rh'],JSK,1.),(B_,b2,Y['Rh'],YSK,1.2)):
        if g>=t0: Q=Rh_@rot(0,-22,0); m0.box(b,Q,(9*s,4.4*s,1.3),.6,INKR,'mk%d'%t0,'m',None,0); m0.box(b+Q@V(0,0,.5),Q,(7.4*s,2.9*s,1.2),.5,sk_,'mk%d'%t0,'n',None,0)
    if g<FO: im=show(im,m0,CZ13,LK(pal=pal,lw=5.)); q_=None
    else:
        if 'st13' not in _bg: st=sticker(m0,CZ13,LK(pal=PALN,lw=5.)); a8=st[...,3].astype(np.uint8); cs_,_h=cv2.findContours((a8>60).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); fl_=np.zeros((H,W),np.uint8); cv2.drawContours(fl_,cs_,-1,255,-1); ho=(fl_>0)&(a8<200); st[ho]=(250,242,224,255); ys,xs=np.where(st[...,3]>40); _bg['st13']=st; _bg['bx13']=(max(0,xs.min()-4),max(0,ys.min()-4),min(W,xs.max()+4),min(H,ys.max()+4))
        q_,cx,cy=foldpaint(_bg['st13'],_bg['bx13'],T)
    gx=X+72*(sm((g-A_-6)/10.)-sm((g-B_-12)/12.)); r1,r2=b1-V(gx,0,Z)+V(-8,8,10),b2-V(gx,0,Z)+V(-8,10,12); rs=V(-26,96,16); up_=V(-24,146,6)
    if g<A_-4: hb=lp(tuple(rs),tuple(up_),sm((g-A_+16)/9.))
    elif g<A_+7: hb=lp(tuple(up_),tuple(r1),bl((g-A_+4)/4.))
    elif g<B_-4: hb=lp(tuple(r1),tuple(up_+V(6,6,0)),sm((g-A_-7)/8.))
    elif g<B_+8: hb=lp(tuple(up_+V(6,6,0)),tuple(r2),bl((g-B_+4)/4.))
    else: hb=lp(tuple(r2),tuple(rs),sm((g-B_-8)/9.))
    hit=A_-4<=g<A_+7 or B_-4<=g<B_+8; q=dict(pel=(50,0,0),che=(54,4,0),hea=(40,2 if g<FO+30 else 16,0),Rh=hb,Rk='fist',Rf=(.8,-.2,.1) if hit else (0,.6,.6),Lh=(20,86,16),Lk='relax',face=dict(mouth='zunge' if g<B_ else 'smirk' if g<FO+30 else 'grins',look=(.5,0) if g<FO+34 else (.3,-.7),brow=(.2,1.) if g<B_ else (.6,1.2)),brv=[(-3*i,-13*i,-3) for i in(1,2,3)]); G(m,gx,Z,0,**q); fd=nz(V(.55,-.8,-.1)); stampv(m,V(gx,0,Z)+V(hb)+fd*(8 if hit else 3),frame(-fd,(0,0,1)) if g<B_+12 else rot(0),1.05)
    CL=DG+72; o9=1-bl((g-CL)/4.); bo=V(-36,0,74); tome(m,tuple(bo),rot(4),o9,1.3,c=BTS); cat(m,dict(o=(-150 if 0 else 176,0,100),yaw=-44,k=1.02,g=g,tail=.5,face=dict(open=.55,look=(-.6,.3) if g<DG else (-.7,-.4),pup=.5),hea=(-14,-6 if g<DG else 10,0)))
    im=show(im,m,CZ13,LK(pal=pal,lw=5.)); fx=Fx()
    if q_ is not None:                                          # one sheet for the two of them: it takes its time, and it goes in
        if g<DG: im=paste(im,q_,cx,cy,0,1.)
        elif g<CL-2: u=(g-DG)/float(CL-2-DG); e=sm(u); tb=CZ13.pr(V(-6,22,74))[0]; x=cx+(tb[0]-cx)*e+70*math.sin(u*9.4)*(1-u); y=cy-150*math.sin(min(1,u*1.3)*math.pi)*.8+(tb[1]-cy)*e**1.6; im=paste(im,q_,x,y,18*math.sin(u*9.4+1.)*(1-u)+90*e**3*0,1-.62*e)
    for t0,b in((A_,b1),(B_,b2)):
        if t0<=g<t0+9: t=(g-t0)/9.; s=CZ13.pr(b)[0]; [fx.ink([(s[0]+math.cos(a)*(70+80*t),s[1]+math.sin(a)*(70+80*t)),(s[0]+math.cos(a)*(120+140*t),s[1]+math.sin(a)*(120+140*t))],np.array([9.,2.])*(1-t)+1,'#ff8a80') for a in np.linspace(.2,6.4,11)]
    g>=CL+3 and g<CL+14 and dusty(fx,CZ13,(-10,6,96),(g-CL-3)/11.,.6,8,3)
    im=lay(im,fx); s1,s2,s3=shake(f,A_,6,6),shake(f,B_,9,7),shake(f,CL+3,7,6); return gr(im,(s1[0]+s2[0]+s3[0],s1[1]+s2[1]+s3[1]))
# ------------------------------------------------------------------ page forty and page forty-one
def chair9(m,o,R,k=1.,tag='ch',c=INKR,w=1.):
    f=lambda x,y,z:V(o)+R@V(x*w,y,z)*k; m.box(f(0,26,2),R,np.array((25*w,9,24))*k,5*k,c,tag,'s',None,0); m.box(f(0,62,-22),R@rot(0,-8,0),np.array((27*w,40,7))*k,6*k,c,tag,'b',None,0); [(m.box(f(s*29,38,0),R,np.array((7,16,25))*k,5.6*k,c,tag,('a',s),None,0),m.cone(f(s*24,16,20),f(s*25,0,21),3.*k,2.*k,BTS,tag,('l',s),None,0)) for s in(-1,1)]
def cup9(m,p,k=1.,R=None,tag='cu'): R=np.eye(3) if R is None else R; f=lambda x,y,z:V(p)+R@V(x,y,z)*k; m.cone(f(0,-5,0),f(0,4,0),3.6*k,6.4*k,MAR,tag,'c',None,0,cap=.8*k); m.ell(f(7.4,0,0),R,np.array((3.,3.4,1.2))*k,MAR,tag,'h',None,0)
def twoplates():
    if 'two9' in _bg: return _bg['two9'].copy()
    im,_=plate(0,0.,0); im=im.copy(); P=Pt(W,H,731); 
    for s in(-1,1): P.fill(R(960 if s>0 else 176,88,784,916),'#efe2c4','#d8c4a0',tex=.09,line=4); P.air(960+s*30,540,120,520,'#7a5a44',.42)
    a=P.out()[...,:3]; im[90:1002,178:1742]=a[90:1002,178:1742]
    for q,(x0,x1) in enumerate(((236,916),(1004,1684))):
        y0,y1=170,930; w,h=x1-x0,y1-y0; Q=Pt(w,h,740+q); rng=np.random.default_rng(3+q); Q.fill(R(0,0,w,h),'#dccaa4','#c4ae86',tex=.07); [Q.line([(x,0),(x,h*.74)],2.,'#b8a27c') for x in range(18,w,34)]; [Q.fill(ring_(x+17,y,5,8),'#b09a74',a=.7) for x in range(18,w,68) for y in range(40,int(h*.7),76)]
        Q.fill(R(0,h*.74,w,h*.26),'#a08a68','#80694f',tex=.07,line=3.4); Q.fill([(w*.06,h*.98,1),(w*.18,h*.80,1),(w*.86,h*.80,1),(w*.97,h*.98,1)],'#c4ae86','#a08a68',line=3)
        if q==0: Q.fill(R(54,60,190,250),'#6a5a50','#4a3c3c',line=5); Q.fill(ring_(184,140,34,20),'#f6ecd2',line=2.4); Q.line([(149,60),(149,310)],4.); Q.line([(54,180),(244,180)],4.)
        else: Q.fill(R(w-250,h*.36,200,h*.38),'#8a745c','#5a4840',tex=.06,line=5); Q.fill(R(w-214,h*.48,128,h*.26),'#2e2426',line=4); Q.fill([(w-190,h*.74,1),(w-196,h*.64),(w-168,h*.58),(w-160,h*.64),(w-140,h*.53),(w-124,h*.63),(w-104,h*.60),(w-108,h*.74,1)],'#f6ecd2',line=2.6); Q.fill(R(w-266,h*.33,232,22),'#b39c78',line=4)
        im[y0:y1,x0:x1]=Q.out()[:,:,:3]; fx=Fx(); [fx.ink([(a_,b_),((a_+c)/2,(b_+d)/2),(c,d)],np.array([5.,5.,5.]),'#4a3a3c') for a_,b_,c,d in((x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0))]; im=lay(im,fx)
    _bg['two9']=im; return im.copy()
IK5={JSK:('#ecdcb8','#b8a27c',None),YSK:('#a89470','#75624f',None),YSKD:('#8a745c','#5a4840',None),TCO:('#6a5648','#44363a',None),TCOD:('#554440','#382c30',None),WCO:('#c4ae86','#8f7a62',None),TRS:('#8a745c','#5f4c44',None),TRSD:('#75624f','#4a3c3c',None),SHW:('#f6ecd2','#c9b793',None),CRV:('#75624f','#4a3c3c',None),TOP:('#3e3230','#261d1f',None),TOPB:('#8a745c','#5a4840',None),NAIL:('#f6ecd2','#c9b793',None),WHS:('#8a6a4c','#584238',None),MAR:('#f8f0d8','#cbb793',None),INKR:('#8f7a62','#5f4c44',None),GUM:('#f0b8b0','#c08a88',None)}