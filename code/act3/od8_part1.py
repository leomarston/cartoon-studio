"""OVERDUE 8, "Jam": he can lick his own eyes. he can lick his ears. he can not lick the one place"""
from od7 import *
from odwolf import *
from od7 import _bg
SH8={}
def wash(im,a,c=(255,244,214)): return im if a<=0 else cv2.addWeighted(im,1-a,np.full_like(im,c),a,0)
def shot(name,n):
    def d(fn): SH8[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
def WF(m,x,z,yaw=0,tag='wf',y=0,**p): return wolf(wpl(p,x,z,yaw,y),m,tag)[1]
def ant3(m,p,g=0,j=0,k=1.,yaw=0,carry=None):
    """excuse us"""
    R=rot(yaw); q=V(p); w=1.2*math.sin(g*1.4+j); f=lambda x,y,z:q+R@V(x,y,z)*k; t='an%d'%j
    [m.ell(f(0,1.6,dz),R,(r_*.92*k,r_*.9*k,r_*k),ANT,t,('b',dz),None,0) for dz,r_ in((-2.9,1.8),(0,1.25),(2.9,1.9))]; [m.world([f(-3.4,0,dz+w*.6),f(-1.2,1.9,dz),f(1.2,1.9,dz),f(3.4,0,dz-w*.6)],1.1,1.4) for dz in(-1.4,.3,1.9)]; [m.world([f(s*.7,2.8,4.2),f(s*1.7,4.8,5.8+.4*w)],1.1,1.4) for s in(-1,1)]
    if carry is not None: carry(f(0,3.4,0),R)
def crumbc(m,j): return lambda p,R:m.box(V(p)+V(0,1.6,0),R@rot(17*j,0,8),(2.8,1.7,2.2),.6,(BRDW,JAM,CRD)[j%3],'an%d'%j,'c',None,0)
def antline(m,path,n,g,sp=11.,v=1.1,k=1.,off=0,every=3,j0=0,t0=0):
    """along a line of points"""
    P=[V(p) for p in path]; L=np.r_[0,np.cumsum([np.linalg.norm(b-a) for a,b in zip(P,P[1:])])]
    for j in range(n):
        s=(g-t0)*v-j*sp+off
        if not 0<s<L[-1]: continue
        i=min(len(P)-2,int(np.searchsorted(L,s)-1)); u=(s-L[i])/(L[i+1]-L[i]+1e-6); p=P[i]+(P[i+1]-P[i])*u; d=P[i+1]-P[i]; ant3(m,p+V(0,0,1.4*math.sin(s*.13)),g,j0+j,k,math.degrees(math.atan2(d[0],d[2])),crumbc(m,j) if j%every==0 else None)
def goo(m,a,b,k=1.,tag='goo',sag=.2,n=2):
    """what is between two things that have jam on them"""
    a,b=V(a),V(b); L=np.linalg.norm(b-a)
    for i in range(n): d=V(3*math.cos(i*2.4),0,3*math.sin(i*2.4)); m.chain([a+d,(a+b)/2+d*.5-V(0,L*sag,0),b+d],[2.4*k,max(.5,1.7-L*.012)*k,2.4*k],JAM,tag,i,None,0)
def bookh(m,o,R,g=0,op=0.,k=1.05,tag='jb'): jamb(m,V(o),R,k,tag,g) if op<=0 else tome(m,V(o),R,op,k*1.0,c=INKR,tag=tag)
# ------------------------------------------------------------------ somebody has been reading at breakfast
CJ1=Cam((-72,150,78),(-62,122,-180),39)
@shot('j1',250)
def j1(f):
    """it comes off the one hand. on to the other"""
    g=two(f); X=-80; SH1,SW,SH2,BO,PU2,SN,LG,OPN,FLY=36,70,82,112,122,150,176,190,206; dk=sm((g-LG)/3.); im=warm(bg('jq1',lambda c:odesk(c,-60.,1.,top=0),CJ1),bg('jq1d',lambda c:odesk(c,-60.,.42,top=0),CJ1),dk).copy(); pal=PALN if dk<.5 else PALD; m=Mod(); Z=-224
    k1=sm((g-SH1)/5.)*(1-sm((g-SW)/6.)); k2=sm((g-SH2-4)/5.)*(1-sm((g-BO)/5.)); w1=math.sin(g*1.25); 
    # where the book is, from where she stands
    B1=V(-8,103,44) if g<14 else V(lp((-8,103,44),(-42,112,38),sm((g-14)/10.)))
    if k1>0: B1=V(-40+16*w1,124+12*math.cos(g*1.25),42)
    sw=sm((g-SW)/9.); B2=V(34,118,42) if k2<=0 else V(40-16*w1,128+12*math.cos(g*1.25),42); B=V(lp(tuple(B1),tuple(B2),sw)); bo=sm((g-BO)/6.); pull=sm((g-PU2)/6.)*(1-sm((g-LG+4)/6.)); tr=1.6*math.sin(g*2.7)*pull; B=V(lp(tuple(B),(0+tr,118,46),bo))
    R9=rot(6+26*w1*(k1-k2),-58,-14*w1*(k1+k2)); R9=rot(6,-62+6*pull,0) if bo>.5 else R9
    hR=B+R9@V(-15,2,4) if g<SW+4 or bo>.3 else V(lp(tuple(B+R9@V(-15,2,4)),(-40,132,34),sm((g-SW-4)/6.))); hL=B+R9@V(15,2,4) if g>=SW-2 else V(lp((26,99,30),tuple(B+R9@V(15,2,4)),sm((g-SW+10)/8.)))
    if g<14: hR=V(-14,104,42)
    if pull>0: hR=hR+V(-7*pull,2*pull,0); hL=hL+V(7*pull,2*pull,0)
    op=sm((g-OPN)/7.)*(1-sm((g-FLY-17)/3.)); e=max(0,(g-FLY)/14.); fly=min(e*e,1.9); gone=g>=FLY+18
    if g>=OPN: B=B+V(0,8*op-2,0)
    if fly>0: d_=V(26*fly,60*fly*(1-fly)*2.6-96*fly*fly,190*fly); B=B+d_; hR=hR+d_*.94; hL=hL+d_*.94
    fc=dict(mouth='flat',look=(.0,-.8),brow=(.4,1.4)) if g<26 else dict(mouth='flat',mw=.8,look=(-.7,-.4),brow=(-.4,1.4)) if g<SH1 else dict(mouth='grit',look=(-.8,-.2),brow=(-1.6,.6)) if g<SW-4 else dict(mouth='smirk',look=(.2,-.5),brow=(.8,1.4)) if g<SH2 else dict(mouth='flat',mw=.8,look=(.8,-.3),brow=(-1.8,.2),open=.7) if g<SH2+8 else dict(mouth='grit',look=(.8,-.2),brow=(-1.8,.4)) if g<BO else dict(mouth='flat',mw=.7,look=(0,0),brow=(.2,.2),open=.55) if g<PU2 else dict(mouth='zunge',look=(0,-.8),brow=(-1.4,.6)) if g<SN+4 else dict(mouth='flat',look=(.8,-.6),brow=(.2,1.4)) if g<LG else dict(mouth='o',wide=.7,look=(0,-.8),brow=(1.8,1.6),pin=1) if g<FLY-3 else dict(mouth='schrei',look=(.2,-.6),brow=(2.,1.8),pin=1,wide=.9)
    gone or G(m,X,Z,0,root=tuple(V(0,83,0)+V(14*fly,70*bl(fly*2.4)-10*fly,150*fly)),pel=(0,70*bl(fly*2),0),che=(6*w1*(k1-k2),6+4*pull+62*bl(fly*2),0),hea=(10*w1*(k1-k2),6-40*bl(fly*2),0),Rh=tuple(hR),Lh=tuple(hL),Rk='relax' if g<SW+4 or bo>.3 else 'open',Lk='relax',Rf=(.9,.1,.5) if g<SW+4 or bo>.3 else (-.3,1,.2),Lf=(-.9,.1,.5) if g>=SW-2 else (-.4,-.2,1),Rp=(.2,-.2,-1),Lp=(-.2,-.2,-1) if g>=SW-2 else (0,-1,0),face=fc,brv=[(3*i,-13*i+20*fly*i*.4,-3+4*w1*(k1+k2)*.4) for i in(1,2,3)],Rft=(-10,90*bl(fly*2),0),Lft=(10,90*bl(fly*2),0),Ra=lp((-7,16,0),(-14,150,-10),bl(fly*1.6)),La=lp((7,16,0),(14,168,-30),bl(fly*1.6)))
    if fly<=0: im=show(im,m,CJ1,LK(pal=pal,lw=5.2)); im=odtop(im,CJ1,1-.58*dk); m=Mod()
    else: im=odtop(im,CJ1,1-.58*dk)
    W=lambda v:V(X,0,Z)+V(v); bw=W(B); gone or bookh(m,bw,R9@(rot(0) if op<=0 else rot(0)),g,0 if op<.05 else op)
    if g>=24 and op<.05 and not gone: goo(m,W(hR),bw+R9@V(-8,6,2),1.,'g1',.10); (g>=SW+2) and goo(m,W(hL),bw+R9@V(8,6,2),1.,'g2',.10)
    if g>=20 and (fly<=0 or gone): goo(m,(X-8,98,-180),(X-8+2*math.sin(g*.2),98+7*math.sin(g*.13),-178),1.3,'g3',.3,3); m.ell((X-6,97.6,-178),np.eye(3),(13,.9,8),JAM,'pud','p',None,0)
    lampdesk(m); 
    # they were here before the shop opened
    (fly<=0 or gone) and antline(m,[(-4,97.6,-196),(-30,97.6,-150),(-70,97.6,-168),(-84,97.6,-178)],18,g,12.5,.95,1.05,120,3); (fly<=0 or gone) and g>=60 and antline(m,[(-84,97.6,-178),(-120,97.6,-150),(-190,97.6,-160)],14,g,12.5,.95,1.05,0,2,30,60)
    sn=sm((g-SN)/8.)*(1-sm((g-LG+2)/4.)); aw=sm((g-FLY-22)/5.); cat(m,dict(o=(-14,97,-150),yaw=-44,k=1.02,g=g,tail=.5+.4*dk*(1-aw),puff=.7*dk*(1-aw),face=dict(open=.6 if g<LG else 1.-.45*aw if not(238<=g<241) else .08,look=(-.7+.75*aw,.2+.3*sn-.2*aw) if g<242 else (-.1,.6),pup=.5 if g<LG else .3+.2*aw,mouth='cat'),hea=(-14-10*sn+52*aw,-10*sn+(6 if g>=242 else 0),0)))
    im=show(im,m,CJ1,LK(pal=pal,ground=97.3,lw=5.2)); fx=Fx()
    if k1+k2>.5: s=CJ1.pr(bw)[0]; [fx.ink([(s[0]+sx*(130+12*w1),s[1]-60),(s[0]+sx*(156+12*w1),s[1]),(s[0]+sx*(130+12*w1),s[1]+60)],np.array([1.5,6,1.5]),'#fff0c8',200) for sx in(-1,1)]
    im=lay(im,fx); p9=CJ1.pr(V(50,132,-158))[0]; im=glow(im,p9[0],p9[1],420,'#ffd084',.22*(1-dk)) if dk<1 else im
    if g>=OPN and op>.02 and bw[2]<20: s=CJ1.pr(bw+V(0,10,0))[0]; im=glow(im,s[0],s[1],520+30*math.sin(g),'#a8c8ff',.45*op); fx=Fx(); rays_(fx,s[0],s[1],g,13,(150+90*op)*(1+fly),'#cfe0ff'); im=lay(im,fx)
    s1=shake(f,LG,7,6); return gr(im,s1)
# ------------------------------------------------------------------ what big ears
CJ2=Cam((-40,104,330),(-22,112,0),50)
def wallshadow(im,cam,shape,sc,at,a=.72,c=(14,10,34),key=None):
    """shape: outline in picture units. drawn large on whatever is behind"""
    fx=Fx(); P=[(at[0]+x*sc,at[1]+y*sc) for x,y in shape]; M=Fx(); M.blob(P,'#000000'); z=lay(np.full((H,W,3),255,np.uint8),M)[:,:,0].astype(np.float32)/255.; z=cv2.GaussianBlur(z,(0,0),3); return (im.astype(np.float32)*(1-a*(1-z[...,None]))+np.array(c,np.float32)*(a*(1-z[...,None]))).astype(np.uint8)
def shapeof(key,fn,cam):
    if key not in _bg:
        m=Mod(); fn(m); z=np.full((H,W,3),255,np.uint8); a=show(z.copy(),m,cam,LK(pal=PALN,lw=4,ground=None)); d=(np.abs(a.astype(int)-255).sum(2)>24).astype(np.uint8); d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); cs,_=cv2.findContours(d,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); fl=np.zeros((H,W),np.uint8); cv2.drawContours(fl,cs,-1,255,-1); _bg[key]=fl
    return _bg[key]
def castsh(im,mask,k,dx,dy,a=.74,c=(16,10,36),px=960,py=1000,blur=5):
    """the mask, k times as big, standing at px+dx, py+dy"""
    M=np.float32([[k,0,px+dx-k*px],[0,k,py+dy-k*py]]); z=cv2.warpAffine(mask,M,(W,H),flags=cv2.INTER_LINEAR); z=cv2.GaussianBlur(z,(0,0),blur).astype(np.float32)[...,None]/255.*a; return (im.astype(np.float32)*(1-z)+np.array(c,np.float32)*z).astype(np.uint8)
def wstep(g,sp=.5,A=20,up=14,y=94):
    s,c=math.sin(g*sp),math.cos(g*sp); return dict(root=(0,y+3*abs(c)-3,0),Ra=(-17,17+max(0,c)*up,2+A*s),La=(17,17+max(0,-c)*up,2-A*s),Rft=(-10,14*max(0,c),0),Lft=(10,14*max(0,-c),0),pel=(4*s,0,-3*s),swg=(6*s,-4*s))
T0=[(2,-13,40),(4,-19,54)]
def ton(u,kind='u'):
    """the tongue, on its way. u 0..1.2"""
    A=dict(l=[(6,-14,38),(18,-15,46),(27,-4,42),(28,8,32)],r=[(-6,-14,38),(-18,-15,46),(-27,-4,42),(-28,8,32)],u=[(4,-15,42),(13,-17,57),(15,-4,63),(12.5,6,60)],d=[(0,-16,44),(0,-26,56),(2,-38,58),(3,-48,54)],e=[(8,-14,38),(22,-13,42),(28,4,34),(16,15,26)])[kind]; B=[(0,-11,24),(0,-11,30),(0,-11,34),(0,-11,38)]; return [tuple(V(b)*(1-u)+V(a)*u) for a,b in zip(A,B)]
@shot('j2',226)
def j2(f):
    """what big claws. what a nice bow"""
    g=two(f); IN=74; STOP=112; JC=136; LK1=156; im=hallw('jq2',CJ2,.62,1.5).copy(); fx=Fx()
    sil=shapeof('jshw',lambda m:WF(m,0,0,38,'ws',g=3,jaw=.9,jam=0,cap=0,spec=0,ears=(1.,1.),hea=(48,-12,0),che=(10,12,0),Rh=(-70,160,40),Lh=(84,184,10),Rk='claw',Lk='claw',Rf=(-.1,1,.5),Lf=(.1,1,.5),Rp=(0,-.2,1),Lp=(0,-.2,1),tail=.5),Cam((0,110,330),(0,110,0),50))
    u=sm(g/52.); gone=sm((g-IN+4)/14.); 
    im=glow(im,960,400,900,'#9db4ff',.42*(1-gone))
    if gone<1: sw=6*math.sin(g*.09); im=castsh(im,sil,.50+.42*u,60+sw,-300+60*u,.92*(1-gone)*sm(g/8.),blur=2.5); 
    m=Mod()
    if g>=IN:
        t=g-IN; mv=g<STOP; x=lerp1(sm(t/float(STOP-IN))**.8,250,34); st=wstep(t,.62,20,16) if mv else dict(root=(0,94-1.4*abs(math.sin(g*.08)),0)); cj=sm((g-JC)/6.); lick=[(LK1,'l'),(LK1+16,'r'),(LK1+32,'u'),(LK1+50,'d')]; tg=None; jw=0
        for t0,kd in lick:
            q=(g-t0)/6.; a=sm(q)*(1-sm((g-t0-11)/4.))
            if a>.03: tg=ton(a*(1+.05*math.sin(g*1.7)),kd); jw=.5*a
        hold=mv or g<STOP+8; sp=sm((g-STOP-6)/6.)*(1-sm((g-JC+2)/6.))
        q=dict(che=(0,6,0),hea=(-26 if mv else 14*sm((g-STOP)/6.)-14*cj,4+8*cj-(10 if tg is not None and g>=LK1+32 else 0),0),Rh=(-26,70,34) if hold else lp((-46,86,26),(-26,168,48),sp),Rk='pinch',Rf=(.1,-1,.2) if hold else lp((0,-1,.2),(.5,.7,.3),sp),Rp=(.3,-.2,-1),Lh=(26,70,34) if hold else (44,88,30),Lk='pinch' if hold else 'relax',Lf=(-.1,-1,.2),Lp=(-.3,-.2,-1),look=(-.2,-.2) if g<JC else (0,-.55),brow=(1.2,1.6) if g<JC else (-.4,.8) if g<LK1 else (.8,.8),open=.72 if g<JC else 1.,pup=.9 if g<JC else .62,jaw=jw,tongue=tg,smile=0,wag=.4 if not mv else .1,tail=.3,g=g,ears=(1.,1.) if g<JC else (.8,.8)); q.update(st); WF(m,x,-10,-64*(1-sm((g-STOP+8)/12.)) if mv or g<STOP+6 else 0,'wf',**q)
    # her, behind the trolley she landed on
    pk=sm((g-8)/10.); tl=(-150,0,60); trolley(m,tl,82,1.,0,g,1); fc=dict(mouth='o',wide=.8,look=(.6,.7),brow=(1.8,1.8),pin=1) if g<IN else dict(mouth='flat',mw=.8,look=(.9,.3),brow=(1.6,.2)) if g<STOP+14 else dict(mouth='flat',mw=.7,look=(.9,.4),brow=(-.6,1.6),open=.75)
    G(m,-154,34,30,root=(0,83-30*(1-pk)-12*(g<IN+10),0),che=(0,16,0),hea=(6,-14,0),Rh=(-20,92,34),Lh=(22,92,34),Rk='claw',Lk='claw',Rf=(0,-.3,1),Lf=(0,-.3,1),Rp=(0,-1,0),Lp=(0,-1,0),Ra=(-9,16,10),La=(9,16,-14),face=fc,brv=[(3*i,-13*i,-3) for i in(1,2,3)]); cat(m,dict(o=(-196,0,84),yaw=40,k=1.02,g=g,tail=.5,puff=.5*(g<IN),face=dict(open=.9 if g<IN else .5,look=(.7,.4),pup=.4 if g<IN else .5)))
    bo=V(60,0,118); tome(m,tuple(bo),rot(20),1.,1.05,c=INKR,tag='jb'); im=show(im,m,CJ2,LK(pal=PALD,lw=5.)); s=CJ2.pr(bo+V(0,8,0))[0]; im=glow(im,s[0],s[1],460,'#a8c8ff',.30); im=lay(im,fx); return gr(im)
# ------------------------------------------------------------------ and what a long tongue
CJ3=Cam((26,188,196),(4,178,0),42)
@shot('j3',204)
def j3(f):
    """it has a go at everything else"""
    g=two(f); im=hallw('jq3',CJ3,.66,1.4).copy(); m=Mod(); E1,E2,PL,SNP,WS,LD=14,40,66,108,132,164
    a1=sm((g-E1)/7.)*(1-sm((g-E1-19)/5.)); a2=sm((g-E2)/7.)*(1-sm((g-E2-17)/5.)); pl=sm((g-PL)/10.)*(g<SNP); st=pl*(1+.05*math.sin(g*2.1)); sn=math.exp(-max(0,g-SNP)/5.) if g>=SNP else 0
    tg=None; jw=0; HD=None
    if a1>.03: tg=ton(a1,'e'); w=math.sin(g*.9)*3*a1; tg=[(x+w*(i/3.),y+abs(w)*.6*(i/3.),z) for i,(x,y,z) in enumerate(tg)]; jw=.5*a1
    if a2>.03: tg=[(-x,y+10*(i/3.)*a2,z-8*(i/3.)*a2) for i,(x,y,z) in enumerate(ton(a2,'e'))]; jw=.5*a2
    che=(0,6,0); hea=(0,2,0); Rh=(-44,96,30); Lh=(44,96,30)
    if g>=PL and g<SNP: tg=[(0,-13,38),(0,-16-3*st,48+10*st),(0,-17-7*st,54+26*st),(0,-18-9*st,58+38*st)]; jw=.55*st+.2
    if sn>.02: hea=(0,2-16*sn*math.cos((g-SNP)*.9),10*sn*math.sin((g-SNP)*1.1)); jw=.0
    wx=g>=WS; wu=(g-WS)/float(LD-WS); lk=(0,-.6) if g<E1 else (.4,.0) if a1>.1 else (-.4,.3) if a2>.1 else (0,-.8) if g<SNP else (0,0) if g<SNP+16 else (0,-.5) if g<WS else (lerp1(sm(wu),.9,0),lerp1(sm(wu),.7,-.55))
    ow=.35 if a1>.6 else 1.
    q=dict(che=che,hea=hea,look=lk,brow=(.6,1.) if g<PL else (-1.2,.6) if g<SNP else (1.8,1.8) if g<SNP+14 else (.8,.8) if g<LD else (1.6,1.6),pup=.7 if g<SNP else .4 if g<SNP+14 else .7 if g<LD else .45,open=ow if a1>.1 else 1.,tongue=tg,jaw=jw,g=g,ears=(1.,1.) if not a2>.4 else (.2,1.),wag=.2)
    # two hands on the tongue
    L=wolf(wpl(dict(q,jam=0),0,0,0),Mod(),'x')[1] if pl>0 else None
    if L: tip=V(L['h'](0,-18-9*st,56+36*st)); q.update(Rh=tuple(lp((-44,96,30),tuple(tip+V(-9,3,5)),pl)),Lh=tuple(lp((44,96,30),tuple(tip+V(9,3,5)),pl)),Rk='fist',Lk='fist',Rf=(.6,.6,-.3),Lf=(-.6,.6,-.3),Rp=(.4,-.2,-1),Lp=(-.4,-.2,-1))
    else: q.update(Rh=Rh,Lh=Lh) if g<SNP else q.update(Rh=(-46,120,40),Lh=(46,120,40),Rk='open',Lk='open',Rf=(-.3,1,.2),Lf=(.3,1,.2),Rp=(0,0,1),Lp=(0,0,1)) if g<SNP+18 else None
    T_=WF(m,0,0,0,'wf',**q)
    if wx:
        n9=V(T_['h'](0,13,43)); c=V(math.sin(g*.31)*26,18*math.sin(g*.47),14*math.cos(g*.31)); p=V(lp((90,236,90),tuple(n9+V(0,3,0)),sm(wu)))+c*(1-sm(wu))**.7; wasp(m,p,lerp1(sm(wu),-120,180) if g<LD else 180+20*math.sin(g*.2),g,1.15,'wp',0,1 if g<LD+3 else 0)
    im=show(im,m,CJ3,LK(pal=PALD,lw=5.4)); fx=Fx()
    if g>=SNP and g<SNP+7: s=CJ3.pr(V(T_['h'](0,-8,48)))[0]; rays_(fx,s[0],s[1],g,11,150+20*(g-SNP),'#fff0c8')
    if L and st>.8: s=CJ3.pr(tip)[0]; [fx.ink([(s[0]+sx*(96+5*math.sin(g*2)),s[1]-30),(s[0]+sx*(116+5*math.sin(g*2)),s[1]+4),(s[0]+sx*(96+5*math.sin(g*2)),s[1]+36)],np.array([1.5,5.,1.5]),'#fff0c8',200) for sx in(-1,1)]
    im=lay(im,fx); return gr(im,shake(f,SNP,6,6))
# ------------------------------------------------------------------ hold still
CJ4=Cam((0,160,262),(4,142,0),48)
def paper9(m,a,d,k=1.,tag='np',bend=0.):
    """last week's, rolled up"""
    a=V(a); d=nz(V(d)); m.chain([a-d*7*k,a+d*8*k,a+d*22*k+V(0,-bend*5,0),a+d*36*k+V(0,-bend*13,0)],[3.6*k,3.7*k,3.8*k,3.9*k],CRD,tag,'p',None,0); m.cone(a+d*7*k,a+d*9*k,4.2*k,4.2*k,INKR,tag,'r',None,0)
@shot('j4',300)
def j4(f):
    """there. no, there"""
    g=two(f); im=hallw('jq4',CJ4,.70,1.4).copy(); m=Mod(); X,WX=-72,62; W1,W2,W3,HOP_,GV,SM,BO,FLYA=42,78,102,136,166,206,236,262
    hit=[W1,W2,W3]; amp=0; ph=0
    for t0 in hit:
        if t0-12<=g<t0+18: ph=keys(g-t0,[(-12,0.),(-4,-1.,'io'),(0,1.,'in'),(6,.8),(18,0.,'io')]); amp=1
    kk=sum(math.exp(-(g-t0)/4.)*math.cos((g-t0)*.8) for t0 in hit if g>=t0); kk+=.5*math.exp(-(g-BO)/4.)*0
    # him
    nw=g<HOP_-4; sw=sm((g-GV)/12.); wh=keys(g-BO,[(-16,0.),(-5,-1.,'io'),(0,1.,'in'),(8,.9),(20,0.,'io')]) if BO-16<=g<BO+20 else 0
    lk=(0,-.5) if g<W1-14 else (-.7,-.3) if nw and ph<.2 else (0,.2) if kk>.15 else (-.6,-.5) if g<HOP_ else (-.95,-.35); op=1. if kk<.3 else .25; op=op if abs(kk)>.05 or g>=W1 else 1.
    br=(1.6,1.6) if g<W1 else (-.8,.6) if g<W2 else (-1.4,.4) if g<W3 else (-2.,.2) if g<HOP_ else (1.6,1.4) if g<GV else (.2,1.8)
    q=dict(root=(0,94,0),che=(-8,6-10*kk,0),hea=(-34+6*(g>=HOP_),4+16*max(0,kk)-8*min(0,kk),4*kk),look=lk,brow=br,open=op if not(g>=GV+8) else .72,pup=.7 if g<W1 else .8,jaw=.25*(kk>.4),g=g,ears=(1-.7*max(0,kk),1-.7*max(0,kk)) if g<HOP_ else (1.,1.),wag=.1 if g<GV else .8,smile=1. if g>=GV+10 else 0,tail=.2)
    pn=V(0,0,0)
    if g>=GV: hR=lp(lp((-46,92,26),(-52,128,46),sw),(-30,176,4),max(0,-wh)); hR=lp(hR,(-86,142,58),max(0,wh)); q.update(Rh=hR,Rk='fist',Rf=lp(lp((-.2,.8,.5),(-.1,1,.2),sw),(.4,1,-.4),max(0,-wh)) if wh<=0 else (-1,.1,.3),Rp=(.6,0,.7),Lh=(44,88,24),Lk='relax')
    else: q.update(Rh=(-42,84,26),Lh=(44,84,24),Rk='relax' if g<W2 else 'fist',Lk='relax' if g<W2 else 'fist')
    T_=WF(m,WX,-6,0,'wf',**q); nose=V(T_['h'](0,13,42))
    # her
    hold=g<GV+2; HP=lp((-30,100,34),(-16,154,10),max(0,-ph)); HP=lp(HP,(44,160,42),max(0,ph)); fz=HOP_<=g<FLYA+4
    fc=dict(mouth='zunge',look=(.6,.5),brow=(-1.2,.8)) if g<W1 else dict(mouth='smirk',look=(.7,.5),brow=(.4,1.2)) if g<W1+20 else dict(mouth='grit',look=(.7,.5),brow=(-1.6,.6)) if g<HOP_-6 else dict(mouth='flat',mw=.7,look=(0,-.5),brow=(1.8,1.8),pin=1,xe=1) if g<GV+6 else dict(mouth='grins',mw=.7,look=(.9,.4),brow=(1.8,1.6),pin=1) if g<SM+8 else dict(mouth='grit',mw=1.1,look=(.9,.3),brow=(2.,1.8),pin=1) if g<BO-2 else dict(eyes='zu',mouth='grit') if g<BO+12 else dict(mouth='flat',mw=.8,look=(.8,.4),brow=(-1.8,.2),open=.7)
    kb=math.exp(-(g-BO)/4.)*math.cos((g-BO)*.8) if g>=BO else 0; no=math.sin(g*.9)*10*sm((g-SM)/5.)*(g<BO-10)
    G(m,X,14,34,root=(6*max(0,ph),83,0),che=(10*max(0,ph)-12*max(0,-ph),4-6*kb,0),hea=(6+no,-6+12*max(0,kb)*(g>=BO),0),Rh=tuple(HP) if hold else lp((-30,100,34),(-26,92,22),sm((g-GV-2)/8.)),Rk='fist' if hold else 'relax',Rf=lp(lp((.2,1,.3),(-.4,1,-.4),max(0,-ph)),(.9,.4,.4),max(0,ph)) if hold else (0,-.6,.6),Rp=(0,0,1) if ph<.5 else (0,-1,0),Lh=(26,96,28) if not(SM<=g<BO) else (34,124,40),Lk='relax' if not(SM<=g<BO) else 'open',Lf=(0,-.4,1) if not(SM<=g<BO) else (.1,1,.2),Lp=(0,-1,0) if not(SM<=g<BO) else (0,0,1),face=fc,brv=[(3*i,-13*i-3*ph,-3) for i in(1,2,3)])
    Rg=rot(34); hw=V(X,0,14)+Rg@V(HP); gn=V(X,0,14)+Rg@V(6,137,26)
    # the paper goes from the one to the other
    if hold: paper9(m,hw+V(2,2,2),Rg@V(lp(lp((.1,1,.2),(-.5,.8,-.5),max(0,-ph)),(1.,.12,.4),max(0,ph))),.95,'np',.6*(ph>.6))
    else: h9=V(WX,0,-6)+V(q['Rh']); paper9(m,h9+V(-2,2,4),lp(lp((-.2,1,.2),(.5,.9,-.4),max(0,-wh)),(-1.,-.02,.35),max(0,wh)),.95,'np',.5*(wh>.6))
    # and the wasp
    up=lambda t0,dt=14:sm((g-t0+3)/4.)*(1-sm((g-t0-dt)/8.)); c=V(math.sin(g*.5)*10,26+6*math.sin(g*.9),8)
    if g<HOP_-10: a=max(up(W1,16),up(W2,4),up(W3,8)); p=nose+c*a+V(0,1.5,0); wasp(m,p,190+90*a*math.sin(g*.2),g,1.25,'wp',0,1 if a>.05 or g<14 else 0)
    elif g<FLYA: a=sm((g-HOP_+10)/12.); p=V(lp(tuple(nose+c),tuple(gn),a))+V(0,16*math.sin(math.pi*a),0); esc=sm((g-BO+4)/4.); p=p+V(4*esc,30*esc,6*esc); wasp(m,p,190-120*a,g,1.25,'wp',0,1 if a<1 or esc>0 else 0)
    im=show(im,m,CJ4,LK(pal=PALD,lw=5.2)); fx=Fx()
    for t0,P_,n9 in[(t,nose if g-t<1 else None,0) for t in hit]+[(BO,gn,1)]:
        if t0<=g<t0+7: s=CJ4.pr(nose if not n9 else gn)[0]; rays_(fx,s[0],s[1],g,11,110+16*(g-t0),'#fff0c8')
    if ph>.2 and any(t-3<=g<t+3 for t in hit): s0=CJ4.pr(hw)[0]; [fx.ink([(s0[0]-60+14*r9,s0[1]-250+16*r9),(s0[0]+120,s0[1]-210+16*r9),(s0[0]+270,s0[1]-80+10*r9)],np.array([.6,7.-r9,1.]),'#fff6de',170) for r9 in(0,2,4)]
    im=lay(im,fx); s=(0,0)
    for t0 in hit+[BO]: a=shake(f,t0,8 if t0!=BO else 6,6); s=(s[0]+a[0],s[1]+a[1])
    return gr(im,s)
# ------------------------------------------------------------------ don't touch anything
CJ5=Cam((-40,112,300),(-26,100,-10),50)
def shelfrow(m,x0,n,z,y,g,pull,tag='sr'):
    """books that have found out they like each other. pull: how far the first has come out"""
    cs=(INKR,GLB,SKT,LMPG,COT,TG2,CDGD,VLVD)
    for i in range(n):
        q=max(0,pull-i*9.); a=min(1,q/40.); p=V(x0+i*7.6*(1-a)+(-q*.9)*a*0,y,z)
    return
@shot('j5',196)
def j5(f):
    """the curtain. the globe. eleven books and the cat"""
    g=two(f); im=hallw('jq5',CJ5,.70,1.3).copy(); m=Mod(); WP=20; STK=44; PU=62; TG=112; RP=132; FALL=140
    # a trolley full of books, a wolf with an itch
    rub=sm((g-WP+8)/8.)*(1-sm((g-STK)/6.)); r=math.sin(g*.9)*rub; pl=sm((g-PU)/float(TG-PU)); snap=g>=RP; bk=math.exp(-(g-RP)/12.) if snap else 0
    TX=-120; BY=98; wx=-12+86*pl+ (14*bk*math.cos((g-RP)*.6) if snap else 0); lean=26*(1-pl)-30*pl*(not snap)-(18*bk if snap else 0); st=wstep(g,.7,16,12) if PU+4<g<TG else {}
    n0=V(TX+26+r*5,130+r*9,14)
    trolley(m,(TX,0,-6),90,1.05,0,g,1,'tr',0)
    bd=sm((g-4)/10.)*(1-sm((g-PU-2)/14.)); q=dict(che=(-lean*.2-50*bd,8+48*bd+4*r*bd,0),hea=(-62*(1-pl*.35)+0,6+22*bd-8*pl,8*r),look=(-.4,-.3) if g<STK else (-.6,-.6),brow=(.8,1.4) if g<STK else (1.6,1.6) if g<PU else (-1.8,.6) if not snap else (1.8,1.8),eyes=None,open=.5 if rub>.5 else 1. if g<PU else .6,pup=.8 if not snap else .4,g=g,wag=.8*rub,ears=(1.,1.) if g<PU else (.3,.3),Rh=(-44,92,34),Lh=(40,92,20),jaw=.2*(g>PU)*(not snap)); q.update(st)
    if pl>0 and not snap: q.update(Rh=(-34,66,36),Lh=(40,120,-10),Rk='claw',Lk='open')
    if snap: q.update(Rh=(-70,140,20),Lh=(66,146,10),Rk='open',Lk='open',che=(0,-22*bk,10*bk),hea=(-30,-10,0))
    T_=WF(m,wx,-6,0,'wf',**q); nz9=V(T_['h'](0,3,56))
    # first one book. then its neighbour
    cs=(VLVD,GLB,SKT,LMPG,COT,TG2,CDGD,INKR,GLB,SKT,LMPG); N9=11
    if g>=WP:
        A=nz9+V(-6,0,0); B=V(TX+4,BY+14,-2); 
        for i in range(N9):
            u=i/float(N9-1); 
            if g<PU: p=V(TX+24-i*6.2,BY+13,-4); R=rot(90) if i else rot(90+6*r,0,4*r)
            elif not snap: L=A+(B-A)*u-V(0,26*pl*math.sin(math.pi*u)*(1-.3*pl),0); t9=sm((pl*N9*1.1-i)/2.); p=V(lp((TX+24-i*6.2,BY+13,-4),tuple(L),t9)); R=rot(90+10*math.sin(g*1.3+i)*pl,0,(12*math.sin(i*1.3))*pl)
            else: t=g-RP; v=V(-3.2+1.1*i*.9,5.+((i*37)%7)*.5,((i*53)%9-4)*.7); p0=A+(B-A)*u; y=p0[1]+v[1]*t-.62*t*t; p=V(p0[0]+v[0]*min(t,24),max(6,y),p0[2]+v[2]*min(t,24)); R=rot(90+t*14*(y>6)+i*40,t*19*(y>6)+(90 if y<=6 else 0),i*13)
            m.box(p,R,(9.5,13,2.8),.6,cs[i],'sb%d'%i,'b',None,0); m.box(p+R@V(1.,0,0),R,(9.2,12,2.2),.4,CRD,'sb%d'%i,'p',None,0)
            if PU<=g<RP and i: q0=A+(B-A)*((i-1)/float(N9-1))-V(0,26*pl*math.sin(math.pi*(i-1)/float(N9-1))*(1-.3*pl),0); goo(m,p+V(3,2,0),q0+V(-3,2,0),.9,'go%d'%i,.12,2)
        if g<RP: goo(m,nz9,A+V(-3,2,0),1.3,'gon',.02,2)
    # the cat has a tail
    cx=108; tail_=sm((g-TG+4)/8.); cat(m,dict(o=(cx,0,64) if not(TG<=g) else (cx+0,0,64),yaw=-40,k=1.05,g=g,tail=.6,face=dict(open=.5 if g<TG else .8,look=(-.7,.4)),hea=(-10,-8,0)))
    X=-206; G(m,X,30,40,root=(0,83,0),che=(0,4,0),hea=(6,0,0),Rh=(-26,92,24),Lh=(24,110,32) if g<PU else (36,136,34),Lk='relax' if g<PU else 'open',Lf=(0,-.4,1) if g<PU else (.4,1,.2),Lp=(0,-1,0) if g<PU else (0,0,1),face=dict(mouth='flat',mw=.8,look=(.7,.3),brow=(.6,1.4)) if g<PU else dict(mouth='o',mw=.8,look=(.8,.2),brow=(1.8,1.6)) if g<RP else dict(eyes='zu',mouth='grit') if g<RP+14 else dict(mouth='flat',look=(.7,-.5),brow=(-1.2,.6)))
    im=show(im,m,CJ5,LK(pal=PALD,lw=5.)); fx=Fx()
    if RP<=g<RP+7: s=CJ5.pr(nz9)[0]; rays_(fx,s[0]-60,s[1],g,13,150+20*(g-RP),'#fff0c8')
    for i in(0,2,5): t=g-RP-13-i; 0<=t<9 and dusty(fx,CJ5,(-60+i*24,4,20),t/9.,.6,7,i)
    im=lay(im,fx); s1,s2=shake(f,RP,7,6),shake(f,RP+14,8,8); return gr(im,(s1[0]+s2[0],s1[1]+s2[1]))
# ------------------------------------------------------------------ excuse us
CJ6=Cam((-30,26,230),(6,34,0),46)
@shot('j6',176)
def j6(f):
    """a parade. nobody ordered one"""
    g=two(f); cam=Cam((lerp1(sm(g/176.),-46,-14),26,230),(lerp1(sm(g/176.),-10,22),36,0),46); im=hallw('jq6a',CJ6,.74,1.) if 0 else olib(cam,.74,0,1.); m=Mod(); v=1.7
    X=lambda j,v0=0:-205+3.3*g+v0-j
    # four abreast
    for r9 in range(2):
        for j in range(20):
            x=X(j*19.+9*r9); 
            if -190<x<200: ant3(m,(x,0,50+r9*20),g,r9*40+j,1.7,90,crumbc(m,j) if (j+r9)%3==0 else None)
    def under(x,z,w,n,j0): [ant3(m,(x-w+2*w*(i%n)/(n-1.),0,z+(-7 if i<n else 7)),g,j0+i,1.6,90) for i in range(2*n)]
    # what they've taken
    a=X(-30); under(a,0,14,4,200); bowl(m,(a,9+.8*math.sin(g*1.4),0),rot(-8,0,2*math.sin(g*.7)),1.05,g=g,tag='fb',face=1) if 0 else fbowl(m,a,0,22+.8*math.sin(g*1.4),g,1,'fb',1.05)
    b=X(70); under(b,2,16,5,230); stampv(m,V(b,20+.8*math.sin(g*1.4+1),2),rot(90,90,0),1.15)
    c=X(158); under(c,4,24,7,260); cat(m,dict(o=(c,8.4+.7*math.sin(g*1.4+2),2),yaw=74,k=1.04,g=0,tail=.5,face=dict(open=.55 if not(118<=g<124) else .05,look=(.0,.0) if g<96 else (-.9,.1),pup=.5),hea=(0 if g<96 else -26*sm((g-96)/8.),0,0)))
    d=X(262); under(d,0,20,5,300); lampg(m,(d,9+.8*math.sin(g*1.4+3),0),rot(-20,0,5*math.sin(g*.3)),1.05)
    e=X(352); under(e,4,20,6,330); mm9=V(e,10+.8*math.sin(g*1.4),4); bust(m,(mm9[0],8.6,4),rot(60,0,4*math.sin(g*.4)),1.1,'mb')
    im=show(im,m,cam,LK(pal=PALD,lw=5.)); return gr(im)
# ------------------------------------------------------------------ all of them at once
def anttile(v=0):
    def mk():
        w,h=W+400,H+400; rng=np.random.default_rng(70+v); P=Pt(w,h,300+v); P.fill(R(0,0,w,h),'#3a2848'); 
        for _ in range(5200):
            x,y=rng.uniform(0,w),rng.uniform(0,h); a=rng.uniform(0,6.283); c,s=math.cos(a),math.sin(a); k=rng.uniform(.8,1.25); 
            for dx,r_ in((-9,6.2),(0,4.2),(9,6.4)): P.fill(ring_(x+c*dx*k,y+s*dx*k,r_*k*1.08,9),'#1a0f26' if rng.random()<.8 else '#261736',line=0) 
            rng.random()<.5 and P.fill(ring_(x+c*9*k-1.6,y+s*9*k-2,1.7*k,7),'#8a6ea4',line=0)
        return P.out()[...,:3].copy()
    return cached('jant%d'%v,mk)
def swarm(im,mk,cam,g,edge=1.,seed=0,key=None):
    """what mk models, made of ants. several thousand of them, none of them standing still"""
    m=Mod(); L=mk(m); z=np.full((H,W,3),255,np.uint8); a=show(z,m,cam,LK(pal=PALD,lw=4,ground=None)); d=(np.abs(a.astype(np.int16)-255).sum(2)>30).astype(np.uint8)*255; d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); lum=cv2.GaussianBlur(a,(0,0),5)@np.array([.3,.5,.2],np.float32)
    # the edge is alive too
    yy,xx=np.mgrid[0:H//8,0:W//8].astype(np.float32); n1=cv2.resize((np.sin(xx*1.1+g*.9)+np.sin(yy*1.3-g*.7)+np.sin((xx+yy)*.8+g*.5)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); n2=cv2.resize((np.sin(yy*1.2+g*.8)+np.sin(xx*.9-g*.6)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); X_,Y_=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); d=cv2.remap(d,X_+n1*3.4*edge,Y_+n2*3.6*edge,cv2.INTER_LINEAR)
    t0,t1=anttile(0),anttile(1); ox,oy=int((g*5)%380),int((g*3.4)%380); q=((g//2)%2); A=t0[oy:oy+H,ox:ox+W]; B=t1[380-oy:380-oy+H,380-ox:380-ox+W]; mask=(np.sin(X_*.013+g*.05)+np.sin(Y_*.017-g*.04)>0)[...,None]; tx=np.where(mask,A,B).astype(np.float32)
    sh=np.clip((lum-60)/120.,0,1)[...,None]; tx=tx*(.62+1.05*sh); al=(d.astype(np.float32)/255.)[...,None]; o=im.astype(np.float32)*(1-al)+tx*al
    o=np.clip(o,0,255).astype(np.uint8); cs,_=cv2.findContours((d>120).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); fx=Fx(); rng=np.random.default_rng(seed)
    for c in cs:
        n=len(c); 
        if n<60: continue
        for i in range(0,n,13):
            x,y=c[(i+int(g*4)*(1 if i%2 else -1))%n,0]; r9=rng.uniform(-6,15); a9=rng.uniform(0,6.283)+g*.3; x+=math.cos(a9)*r9; y+=math.sin(a9)*r9; [fx.blob([(x+math.cos(a9)*dx+math.cos(b)*r_,y+math.sin(a9)*dx+math.sin(b)*r_) for b in np.linspace(0,6.283,8)[:-1]],'#1a0f26') for dx,r_ in((-8,5.4),(0,3.8),(8,5.6))]
    return lay(o,fx),L
def antwolf(im,cam,g,eyes=1.,key=0,mouth=1,**p):
    """they have only ever seen one wolf"""
    im,L=swarm(im,lambda m:wolf(dict(p,jam=0,spec=0,g=g,drip=0,eyes='zu',cap=1),m,'aw')[1],cam,g,1.,key); k=p.get('k',1.); fx=Fx(); c0=V(L['h'](0,11,20)); dp=max(30.,(c0-cam.p)@cam.f)
    if eyes>0:                                                  # wasps make very good eyes
        for s in(-1,1):
            e=V(L['h'](s*9.6,11.5,21)); 
            if (cam.p-e)@V(L['Rh'][:,2])<0: continue
            q=cam.pr(e)[0]; rr=cam.F/max(30.,(e-cam.p)@cam.f)*8.8*k; a_=lambda b,r9:(q[0]+math.cos(b)*rr*r9,q[1]+math.sin(b)*rr*r9*.9*eyes); E=[a_(b,1+.05*math.sin(g*1.3+b*3)) for b in np.linspace(0,6.283,23)[:-1]]; fx.blob(E,'#ffc22e'); fx.ink(E+[E[0]],max(3.,rr*.12),'#3a1a10'); [fx.ink([(q[0]-rr*.86,q[1]+dy*rr*eyes),(q[0]+rr*.86,q[1]+dy*rr*eyes+2*math.sin(g+dy))],max(2.,rr*.10),'#8a3a10',150) for dy in(-.42,.0,.42)]; fx.blob([(q[0]+math.cos(b)*rr*.28,q[1]+math.sin(b)*rr*.58*eyes) for b in np.linspace(0,6.283,15)[:-1]],'#1a0c14'); fx.ink([(q[0]-s*rr*1.3,q[1]-rr*1.05),(q[0],q[1]-rr*.80),(q[0]+s*rr*1.3,q[1]-rr*.30)] if 0 else [(q[0]-rr*1.3,q[1]-rr*(.72+.34*(1 if q[0]<cam.pr(c0)[0][0] else -1))),(q[0]+rr*1.3,q[1]-rr*(.72-.34*(1 if q[0]<cam.pr(c0)[0][0] else -1)))],max(5.,rr*.40),'#160c20')
    im=lay(im,fx); 
    if eyes>0: im=glow(im,*cam.pr(c0)[0][:2],max(60,cam.F/dp*50*k),'#ffb040',.24*eyes)
    return im,L
CJ7=Cam((0,44,330),(0,134,-40),60)
@shot('j7',176)
def j7(f):
    """it's the jam they want. there's only one place left with any"""
    g=two(f); im=hallw('jq7',CJ7,.58,1.5).copy(); RS=36; UP=96; LK9=110; RO=134
    # they come from everywhere
    fl=sm(g/30.)*(1-sm((g-RS-34)/20.)); 
    u=sm((g-RS)/float(UP-RS))
    if fl>0:
        fx=Fx(); rng=np.random.default_rng(4)
        for i in range(420):
            a=rng.uniform(0,1); sd=rng.choice((-1,1)); z=rng.uniform(-420,60); t=((g*.02*rng.uniform(.7,1.3)+a)%1.); 
            if rng.random()>fl: continue
            p=V(sd*(210-190*max(0,t-.45)/.55),max(0,170*(1-t/.45))if t<.45 else 0,z*(1-max(0,t-.45)*.9)-90*max(0,t-.45)); q,dp=CJ7.pr(p)[0],(p-CJ7.p)@CJ7.f; r9=CJ7.F/dp*1.6; an=math.pi/2 if t<.45 else (0 if sd<0 else math.pi)+.5*math.sin(i); [fx.blob([(q[0]+math.cos(an)*dx*r9+math.cos(b)*r_*r9,q[1]+math.sin(an)*dx*r9*.6+math.sin(b)*r_*r9*.8) for b in np.linspace(0,6.283,8)[:-1]],'#170d22') for dx,r_ in((-2.4,1.6),(0,1.1),(2.4,1.7))]
        im=lay(im,fx)
    if g>=RS:
        k=.5+1.95*u+.25*sm((g-RO)/6.); jw=.05+.95*sm((g-RO)/5.); ar=sm((g-LK9)/14.); by=-400; X9=6*math.sin(g*.06); im,L=antwolf(im,CJ7,g,sm((g-UP+6)/8.),7,**wpl(dict(k=k,root=(0,94*k*(.45+.55*u)-24*(1-u),0),Ra=(-19*k,17*k,2),La=(19*k,17*k,2),che=(0,14+10*sm((g-RO)/5.),0),hea=(4*math.sin(g*.08),16-14*sm((g-RO)/5.),0),jaw=jw,ears=(1.,1.),Rh=lp((-50*k,86*k,20*k),(-66*k,170*k,34*k),ar),Lh=lp((50*k,86*k,20*k),(66*k,176*k,34*k),ar),Rk='claw',Lk='claw',Rf=lp((0,-1,.2),(-.2,1,.4),ar),Lf=lp((0,-1,.2),(.2,1,.4),ar),Rp=(0,-.2,1),Lp=(0,-.2,1),tail=-1),X9,by,0))
    m=Mod(); shr=sm((g-RO)/4.); X=-112
    G(m,X,60,176,root=(0,83-9*shr,0),che=(0,-10-8*shr,0),hea=(-20*(g<LK9)+0,-26,0),Rh=(-30,100+22*shr,26),Lh=(26,100+22*shr,28),Rk='relax' if not shr else 'open',Lk='relax' if not shr else 'open',Rf=(0,-.4,1) if not shr else (0,1,.2),Lf=(0,-.4,1) if not shr else (0,1,.2),Rp=(0,-1,0) if not shr else (0,0,1),Lp=(0,-1,0) if not shr else (0,0,1),face=dict(mouth='flat'),brv=[(3*i,-13*i+6*shr*i,-3-9*shr*i) for i in(1,2,3)])
    WF(m,118,56,186,'wf',g=g,root=(0,94-8*shr,0),che=(0,-6-8*shr,0),hea=(20*(g<LK9),-22,0),ears=(1.-.8*shr,1.-.8*shr),Rh=(-46,86+30*shr,26),Lh=(46,86+30*shr,26),tail=.2-1.0*sm((g-LK9)/8.),wag=0,look=(0,.4),swg=(0,-16*shr)); 
    im=show(im,m,CJ7,LK(pal=PALD,lw=5.)); 
    if g>=RO: s=CJ7.pr(V(0,300,-440))[0]; fx=Fx(); [fx.ink([(s[0]+math.cos(a)*(300+20*math.sin(g*2+a*9)),s[1]+math.sin(a)*(270+16*math.sin(g*2+a*7))),(s[0]+math.cos(a)*620,s[1]+math.sin(a)*470)],np.array([1.,8.]),'#f6e6c8',120) for a in np.linspace(0,6.283,25)[:-1]]; im=lay(im,fx)
    a=6*math.exp(-(g-RO)/18.) if g>=RO else 0; return gr(im,(a*math.sin(g*2.3),a*math.cos(g*2.9)))
# ------------------------------------------------------------------ run
def ridew(g,by,zt,**k):
    """a wolf on a trolley, facing the way it goes. deck at 82"""
    w=math.sin(g*.7); return {**dict(root=(0,104+by,-2),pel=(0,-66,3*w),che=(4*w,-4+4*math.sin(g*1.1),4*w),hea=(6*math.sin(g*.31),2+4*math.sin(g*1.3),3*w),Ra=(-20,58+by+6*w,50),La=(20,58+by-6*w,52),Rft=(-14,-50,0),Lft=(14,-50,0),Rh=(-27,92+by,28),Lh=(27,92+by,28),Rk='claw',Lk='claw',Rf=(0,-.7,.6),Lf=(0,-.7,.6),Rp=(.2,-.5,-.8),Lp=(-.2,-.5,-.8),tail=.5,wag=.5,ears=(.35,.35),g=g,swg=(3*w,-6-5*abs(w))),**k}
def wtong(g,side=1): return [(0,-13,38),(side*9,-15,44+2*math.sin(g*1.1)),(side*24,-10+6*math.sin(g*1.3),36),(side*38,-4+9*math.sin(g*1.3-1),16)]
def fallb(m,g,z0,z1,seed,n,v=0,hall=196):
    """books coming down on both sides as it goes by"""
    rng=np.random.default_rng(seed); cs=(INKR,GLB,BLT,LMPG,COT,TG2,CDGD,SKT)
    for i in range(n):
        z=z0+(z1-z0)*rng.random(); t0=rng.uniform(-10,150); s=rng.choice((-1,1)); y0=rng.uniform(120,260); t=g-t0; 
        if t<0: continue
        y=y0-.7*t*t; x=s*(hall-min(t,20)*rng.uniform(1.5,4.5)); fl=y<5; y=max(4,y); m.box((x,y,z),rot(rng.uniform(0,360)+(0 if fl else t*14),(90 if fl else t*17),0),(9,12,3),.6,cs[i%8],'fb%d'%i,'b',None,0)
@shot('j8',150)
def j8(f):
    """it's not him they're after, it's his nose. it comes to the same thing"""
    g=float(f); v=14.; z0=-1050+v*g; sw=8*math.sin(g*.11); cam=Cam((-164+sw,96+2*math.sin(g*1.3),z0+262),(6,146+2*math.sin(g*1.1),z0-60),55); im=olib(cam,.62,0,1.3)
    lu=.5+.5*math.sin(g*.15); st=math.sin(g*.42); k=2.05; za=z0-270+40*lu; XA=34; reach=max(0,math.sin(g*.21))
    im,L=antwolf(im,cam,g,1.,8,**dict(k=k,root=(XA+10*st,94*k*.86+8*abs(st),za),pel=(8*st,10,0),che=(10*st,34+8*lu,5*st),hea=(-4*st,-6-10*lu,4*st),jaw=.55+.45*lu,ears=(.8,.8),Ra=(XA-19*k,17*k+34*max(0,math.cos(g*.42)),za+70*st),La=(XA+19*k,17*k+34*max(0,-math.cos(g*.42)),za-70*st),Rh=(XA-62*k+10*reach,120*k-30*reach,za+30*k+70*reach),Lh=(XA+62*k,128*k-26*(1-reach),za+30*k+70*(1-reach)),Rk='claw',Lk='claw',Rf=(.1,.4,1),Lf=(-.1,.4,1),Rp=(0,-1,.4),Lp=(0,-1,.4),tail=-10,swg=(0,-20)))
    m=Mod(); by=2.4*abs(math.sin(g*.9)); zg=z0+10; fallb(m,g,z0-500,z0+300,4,0); zt=zg+62; trolley(m,(0,by,zt),180,1.,3*math.sin(g*.8),g,1,roll=2*math.sin(g*.6)); q=pushpose(g,13,30,1.6); lb=sm((math.sin(g*.13)-.35)*3); q.update(Rh=(-12,95,28),Lh=(12,95,28),Rk='fist',Lk='fist',Rf=(0,.2,1),Lf=(0,.2,1),hea=(-126*lb,-24,0),face=dict(mouth='grit',brow=(-1.6,.8),look=(0,.2)) if g<96 else dict(mouth='schrei',brow=(1.6,1.4),look=(0,0),wide=.6)); G(m,0,zg,0,**q)
    q=ridew(g,by,zt,jaw=.75+.2*math.sin(g*1.1),tongue=wtong(g,1 if (int(g)//50)%2==0 else -1),look=(.9*math.sin(g*.19),.1),brow=(1.8,1.6),pup=.42,cap=1)
    if 60<=g<100: q.update(Rh=(-22,176+by,-2),Rk='claw',Rf=(.4,.6,-.3),Rp=(.3,-.7,.5))
    WF(m,0,zt+6,0,'wf',**q); cat(m,dict(o=(0,84+by,zt+34),yaw=6*math.sin(g*.2),k=.86,g=g,tail=.6,puff=.3,ear=.3,face=dict(open=.55,look=(0,0),pup=.5)))
    im=show(im,m,cam,LK(pal=PALD,lw=4.8)); fx=Fx(); streaks(fx,g,0,11,'#c8d0ff',52,3,(300,1100)); im=lay(im,fx); b=max([0]+[math.exp(-((g-t)%200)/5.) for t in(30,60,90,120) if g>=t]); return gr(im,(7*b*math.sin(g*2.7),9*b*math.cos(g*3.1)))
@shot('j9',214)
def j9(f):
    """have a book. it's a good one"""
    g=float(f); v=13.; z0=-1250+v*g; WI,TH,CA,EAT,UP=54,84,98,104,158; far=sm((g-CA)/24.); cz=sm((g-TH+4)/22.); zz=(z0-46)*(1-cz)+(-1250+v*CA-190+70)*cz; cam=Cam((-262,112,zz),(290,104,zz+30),56); im=olib(cam,.64,0,1.3); m=Mod(); lu=.5+.5*math.sin(g*.19); st=math.sin(g*.42); k=1.42
    # them: they stop for a snack
    zc=-1250+v*CA-190; eat=sm((g-CA)/6.); re=sm((g-UP)/26.); za=z0-214+46*lu if g<CA else zc+(v*.9*(g-UP-16) if g>UP+16 else 0)
    col=eat*(1-re); bkp=None
    P=dict(k=k*(1-.0*col),root=(0,94*k*(.92-.62*col)+7*abs(st)*(1-eat),za),pel=(0,12*(1-eat),0),che=(0,32+8*lu if g<CA else 32+60*col,0),hea=(-34,-4-10*lu if g<CA else 40*col-6*(1-col),0),jaw=.5+.5*lu if g<CA-2 else .15+.5*abs(math.sin(g*.9))*col+.6*re,ears=(.8,.8),Ra=(-19*k,17*k+30*max(0,math.cos(g*.42))*(1-eat),za+60*st*(1-eat)),La=(19*k,17*k+30*max(0,-math.cos(g*.42))*(1-eat),za-60*st*(1-eat)),Rh=(-40*k,lerp1(col,104*k,20*k),za+34*k+40*lu*(1-eat)),Lh=(40*k,lerp1(col,112*k,20*k),za+34*k+40*(1-lu)*(1-eat)),Rk='claw',Lk='claw',Rf=(0,.3,1),Lf=(0,.3,1),Rp=(0,-1,.4),Lp=(0,-1,.4),tail=-10,swg=(0,-24*(1-eat)))
    im,L=antwolf(im,cam,g,1-.75*col,9,**P)
    if col>.3:                                                  # they are not all needed for that
        fx=Fx(); rng=np.random.default_rng(6); [None for _ in ()]
        for i in range(150):
            a=rng.uniform(0,6.283); r9=(40+130*rng.random())*(.6+.4*math.sin(g*.13+i)); pq=cam.pr(V(math.cos(a+g*.02)*r9*.8,2,zc+60+math.sin(a+g*.02)*r9)); q_=pq[0]; r_=cam.F/max(60,(V(0,2,zc+60)-cam.p)@cam.f)*1.7; [fx.blob([(q_[0]+dx*r_+math.cos(b)*w_*r_,q_[1]+math.sin(b)*w_*r_*.8) for b in np.linspace(0,6.283,8)[:-1]],'#1a0f26') for dx,w_ in((-2.6,1.7),(0,1.2),(2.6,1.8))] if rng.random()<col else None
        im=lay(im,fx)
    by=2.4*abs(math.sin(g*.9)); zg=z0+10; zt=zg+62; trolley(m,(0,by,zt),180,1.,3*math.sin(g*.8),g,1,roll=2*math.sin(g*.6)); q=pushpose(g,13,30,1.6); lb=sm((g-CA-2)/6.)*(1-sm((g-CA-30)/8.)); q.update(Rh=(-12,95,28),Lh=(12,95,28),Rk='fist',Lk='fist',Rf=(0,.2,1),Lf=(0,.2,1),hea=(-130*lb,-22,0),face=dict(mouth='schrei',brow=(1.6,1.4),look=(0,0),wide=.6) if g<TH+8 else dict(mouth='o',mw=.8,brow=(1.6,1.6),look=(.3,0)) if g<CA+30 else dict(mouth='smirk',brow=(-.4,1.4),look=(0,0))); G(m,0,zg,0,**q)
    wi=sm((g-WI)/8.)*(1-sm((g-TH+8)/6.)); wb=sm((g-TH+10)/6.)*(1-sm((g-TH)/4.)); tn=sm((g-WI+18)/10.)*(1-sm((g-CA-34)/10.)); rb=math.sin(g*1.1)*wi
    q=ridew(g,by,zt,jaw=.6+.2*math.sin(g*1.1) if g<WI-10 else .1,tongue=wtong(g,-1) if g<WI-12 else None,look=(0,0),brow=(1.8,1.6) if g<WI-10 else (-.6,1.2),pup=.45 if g<WI-10 else .7,cap=1); q['hea']=(q['hea'][0]-150*sm((g-TH+6)/8.)*(1-sm((g-CA-30)/8.)),q['hea'][1]+16*wi,0); q['che']=(q['che'][0]-50*sm((g-TH+6)/8.)*(1-sm((g-CA-30)/8.)),q['che'][1],0)
    hb=V(-24,92+by,30) if g<WI-20 else V(lp((-24,92+by,30),(-10+9*rb,172+by,62),sm((g-WI+14)/12.))); th=sm((g-TH)/5.); hb=V(lp(tuple(hb),(-44,190+by,-24),wb)); hb=V(lp(tuple(hb),(-50,150+by,-64),th)) if g>=TH-2 else hb
    if g<TH+30: q.update(Rh=tuple(hb),Rk='fist',Rf=(.3,.6,.5) if g<TH-6 else (-.2,.7,-.6),Rp=(.5,-.3,-.7))
    T_=WF(m,0,zt+6,0,'wf',**q); cat(m,dict(o=(0,84+by,zt+34),yaw=-60 if g<CA else -120,k=.86,g=g,tail=.6,ear=.3,face=dict(open=.55,look=(-.3,0),pup=.5)))
    # the book
    if WI-16<=g:
        if g<TH: bp=V(0,0,zt+6)+hb+V(6,12,8*(1-wb)); R=rot(20+20*rb,-60,0)
        else: t=g-TH; p0=V(0,0,-1250+v*TH+78)+V(-50,162,-60); p1=V(0,150,zc+150); u=min(1.,t/float(CA-TH)); bp=p0+(p1-p0)*u+V(0,60*4*u*(1-u),0); R=rot(t*30,t*40,0)
        if g<CA: m.box(bp,R,(9.5,3,12.5),.6,VLVD,'bt','b',None,0); m.box(bp+R@V(1,0,0),R,(9.2,2.4,12),.4,CRD,'bt','p',None,0); g>=WI+6 and m.ell(bp+R@V(0,3,0),R,(7,1.6,8),JAM,'bt','j',None,0)
        elif g>=UP-6 and g<UP+20: t=g-UP+6; bp=V(-60-3*t,max(5,60+7*t-.7*t*t),zc+110+3*t); m.box(bp,rot(t*20,t*24,0),(9.5,.7,12.5),.4,VLVD,'bt','b',None,0)
    im=show(im,m,cam,LK(pal=PALD,lw=4.8)); fx=Fx(); streaks(fx,g,0,9,'#c8d0ff',52,3,(300,1100)) if g<CA else None
    if CA<=g<CA+7: s=cam.pr(V(0,150,zc+150))[0]; rays_(fx,s[0],s[1],g,11,150+16*(g-CA),'#fff0c8')
    im=lay(im,fx); return gr(im,shake(f,CA,7,8))
