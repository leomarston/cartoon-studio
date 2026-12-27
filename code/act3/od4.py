"""OVERDUE 4: the man in the margin"""
from od3 import *
from ep9 import turn9
from ep6 import _bg
WO4={}
def shot(name,n):
    def d(fn): WO4[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
INKB='#4a5a8a'; CHALK='#e4ecff'
def lil(fx,x,y,h,g=0,face=1,pose='walk',coat='#c8343c',i=0,carry=None):
    """a citizen of Lilliput, h pixels high, standing on (x,y)"""
    k=h/60.; s=math.sin(g*.8+i*1.3); b=abs(math.cos(g*.8+i*1.3))*2 if pose=='walk' else 0; D='#241a38'; p=lambda a,q:(x+a*k*face,y-(q+b)*k)
    if h<9: fx.poly([p(-6,0),p(6,0),p(7,34),p(-7,34)],D); fx.poly([p(-5,14),p(5,14),p(6,34),p(-6,34)],coat); fx.poly([p(-6,48),p(6,48),p(4,62),p(-4,62)],D); return
    lg=9*s if pose=='walk' else 3
    for q in(lg,-lg): fx.ink([p(q*.2,18),p(q*.8,9),(x+(q)*k*face,y)],np.array([7.,6.4,6.])*k+1.6,D); fx.ink([p(q*.2,18),p(q*.8,9),(x+(q)*k*face,y-1)],np.array([5.,4.4,4.])*k,'#f0e8f0')
    B=[p(-9,15),p(9,15),p(7.6,37),p(-7.6,37)]; fx.poly([(x+(a-x)*1.18,b_+(1.4*k if b_>y-26*k else -1.4*k)) for a,b_ in B],D); fx.poly(B,coat); fx.poly([p(-1.6,17),p(1.6,17),p(1.6,36),p(-1.6,36)],'#f0d080')
    # arms
    if pose=='up': A=((-8,34,-13,48),(8,34,13,48))
    elif pose=='salute': A=((-8,34,-12,22),(8,34,5,50))
    elif pose=='pull': A=((-8,33,8,30+2*s),(8,33,17,31+2*s))
    else: A=((-8,34,-11-5*s,23),(8,34,11+5*s,23))
    for a,c,d,e in A: fx.ink([p(a,c),p((a+d)/2+(1 if d>0 else -1),(c+e)/2),p(d,e)],np.array([5.4,5.,4.6])*k+1.2,D); fx.ink([p(a,c),p((a+d)/2+(1 if d>0 else -1),(c+e)/2),p(d,e)],np.array([3.6,3.2,3.])*k,coat)
    E=[(x+(math.cos(a)*7.4)*k,y-(43+b+math.sin(a)*7)*k) for a in np.linspace(0,6.283,13)[:-1]]; fx.blob([(x+(a-x)*1.22,(y-(43+b)*k)+(c-(y-(43+b)*k))*1.22) for a,c in E],D); fx.blob(E,'#f0c49a'); [fx.blob([p(q+math.cos(a)*1.1,44+math.sin(a)*1.5) for a in np.linspace(0,6.283,7)[:-1]],D) for q in(1.,5.)]
    H_=[p(-7,48),p(7,48),p(6,66),p(-6,66)]; fx.poly([p(-9,47),p(9,47),p(7.6,68),p(-7.6,68)],D); fx.poly(H_,'#3a4a8a'); fx.poly([p(-7,48),p(7.6,48),p(9.6,45.6),p(0,46)],'#f0d080'); fx.ink([p(0,66),p(1,73),p(3,76)],np.array([3.,3.6,1.])*k,'#f4ece0')
    if carry=='spear': fx.ink([p(11,8),p(12,40),p(13,76)],2.*k+.8,D)
    if carry=='flag': fx.ink([p(12,10),p(12,86)] and [p(12,10),p(12,48),p(12,86)],2.*k+.8,D); fx.poly([p(12,86),p(12,70),p(34,76+2*s)],'#c8343c')
def lilw(fx,cam,P_,g,**k):
    """at this place in the world, 13 centimetres high"""
    P_=V(P_); d=(P_-cam.p)@cam.f
    if d<20: return
    s=cam.pr(P_)[0]; h=cam.F/d*k.pop('hh',14.); -80<s[0]<W+80 and lil(fx,s[0],s[1],h,g,**k)
def marginw(fx,cam,P_,g,h=17.,**k): P_=V(P_); s=cam.pr(P_)[0]; margin(fx,s[0],s[1],g,cam.F/((P_-cam.p)@cam.f)*h/100.,k.get('pose','walk'),k.get('look',0),k.get('c',CHALK))
def thread(fx,cam,a,c,b,w=1.,col_='#f8f0dc'):
    """from a peg over the top (c) to the other peg"""
    P=spl([a,c[0],c[1],b] if isinstance(c,(tuple,list)) and hasattr(c[0],'__len__') else [a,c,b],14); S_=[tuple(cam.pr(q)[0]) for q in P]; k=cam.F/((V(a)-cam.p)@cam.f); fx.ink(S_,(1.1*k*w+2.2)*.9,'#4a3a50'); fx.ink(S_,1.1*k*w*.8+.6,col_)
def pegs(m,p,i=0): m.cone(V(p)+V(0,4,0),V(p)+V(0,-1,0),1.3,.6,WOODB,'pg','p%d'%(i%7),None,0,cap=.4)
# ------------------------------------------------------------------ asleep on duty
CY1=Cam((-96,150,46),(-100,128,-200),43)
def clipshow(im,m,cam,lk,keep):
    """only what is in front of something: keep(P) says which points"""
    lk.ground=None; cel,T,O=draw(m,cam,lk); hit=O>0
    if not hit.any(): return im
    ok=np.zeros((H,W),np.uint8); ok[lk.sl]=(keep(lk.P)&hit[lk.sl]).astype(np.uint8)*255; no=np.zeros((H,W),np.uint8); no[lk.sl]=((~keep(lk.P))&hit[lk.sl]).astype(np.uint8)*255; ok=cv2.dilate(ok,np.ones((7,7),np.uint8)); ok=cv2.min(ok,255-cv2.erode(no,np.ones((3,3),np.uint8))); a=cv2.GaussianBlur(ok,(0,0),.8).astype(np.float32)[...,None]/255.; return over(im,np.clip(cel.astype(np.float32)*a,0,255).astype(np.uint8))
ONDESK=lambda P:(P[...,2]>-190.5)&(P[...,1]>96.6)
def sleeper(m,g,up=0.,**k):
    """her cheek is on the desk"""
    br=1.2*math.sin(g*.09); q=dict(root=(0,79+br*.5,2),pel=(0,20,0),che=(-10,64-46*up,-6*(1-up)),hea=(-14,16*(1-up),74*(1-up)),neck=(0,1,3),Rh=(-46,101,38),Lh=(32,101,44),Rk='relax',Lk='relax',Rf=(.8,-.05,.5),Lf=(-.8,-.05,.6),Rp=(0,-1,0),Lp=(0,-1,0),face=dict(open=0.,mouth='o' if math.sin(g*.09)>0 else 'flat',mw=.6,brow=(.5,1.)),brv=[(-14*i,-9*i,8*i) for i in(1,2,3)]); q.update(k); G(m,-104,-214,0,**q)
GRN=LMPG
@shot('y1',222)
def y1(f):
    """who goes there"""
    g=two(f); im=bg('oy1w',lambda c:odesk(c,-150.,1.,top=0),CY1).copy(); fx=Fx(); OP=112
    # he comes along the wall, looks, climbs down behind the desk and is suddenly on it
    if g<62: x=lp((-10,0,0),(-150,0,0),bl(g/60.))[0]; mmw(fx,CY1,(x,170,-259),g,30,pose='walk',look=-1)
    elif g<78: mmw(fx,CY1,(-150,170,-259),g,30,pose='hush',look=1)
    elif g<92: mmw(fx,CY1,(-150,170-6*(g-78),-259),g,30,pose='climb')
    im=lay(im,fx); m=Mod(); sleeper(m,g); im=show(im,m,CY1,LK(lw=5.2)); im=odtop(im,CY1); im=clipshow(im,m,CY1,LK(lw=5.2),ONDESK); m=Mod(); lampdesk(m); bx=V(-178,97,-150); o_=sm((g-OP)/8.); tome(m,bx,rot(10),o_,1.25,c=GRN)
    cat(m,dict(o=(-24,97,-146),yaw=-14,k=1.,g=g*.6,sq=.9+.015*math.sin(g*.09),tail=.1,face=dict(open=0.),hea=(-10,16,14)))
    im=show(im,m,CY1,LK(ground=97.3,lw=5.2)); fx=Fx()
    if 92<=g: # on the desk: ink-blue on wood
        if g<OP-4: mmw(fx,CY1,(lp((-228,0,0),(-206,0,0),bl((g-92)/14.))[0],97.5,-138),g,22,pose='walk',look=1)
        elif g<OP+6: mmw(fx,CY1,(-204,97.5,-138),g,22,pose='climb')
        else: mmw(fx,CY1,(-206,97.5,-132),g,22,pose='hush' if g<OP+34 else 'point',look=1)
    s=CY1.pr(V(-116,113,-158))[0]; t=(g%46)/46.; r=8+34*math.sin(math.pi*min(1,t*1.1)); fx.blob([(s[0]+math.cos(b)*(r+4),s[1]+math.sin(b)*(r+4)) for b in np.linspace(0,6.283,17)[:-1]],'#241a38'); fx.blob([(s[0]+math.cos(b)*r,s[1]+math.sin(b)*r) for b in np.linspace(0,6.283,17)[:-1]],'#d8f0f8',215); fx.blob([(s[0]-r*.35+math.cos(b)*r*.2,s[1]-r*.4+math.sin(b)*r*.26) for b in np.linspace(0,6.283,9)[:-1]],'#ffffff')
    if o_>.6: p=CY1.pr(bx+V(14,10,0))[0]; im=glow(im,p[0],p[1],240,'#a8f0a0',.42)
    # and out they come, in step
    for i in range(22):
        t0=OP+14+i*4.4
        if g<t0: continue
        u=(g-t0)*1.15; R0=bx+V(16,12*max(0,1-u/16.),4-8*(i%2)); p=R0+V(u,0,10+6*(i%2)) if u<200 else None; mx=-4 if 0 else 0
        if p is not None and p[0]<-66: lilw(fx,CY1,(p[0],max(97.5,p[1]),p[2]),g,i=i%2*2,coat='#c8343c' if i%2 else '#3a8a6a',carry='flag' if i==0 else 'spear' if i%3==1 else None)
        elif p is not None: lilw(fx,CY1,(-66+3*math.sin(i*2.),97.5,p[2]+min(18,(p[0]+66)*.5)),g,pose='stand',i=i,coat='#c8343c' if i%2 else '#3a8a6a',carry='flag' if i==0 else 'spear' if i%3==1 else None)
    p=CY1.pr(V(50,132,-158))[0]; im=glow(lay(im,fx),p[0],p[1],420,'#ffd084',.26); return gr(im)
# ------------------------------------------------------------------ public works
CY2=Cam((-86,142,-34),(-98,108,-200),47)
@shot('y2',216)
def y2(f):
    """a hundred people who know what they are doing"""
    g=two(f); im=bg('oy2w',lambda c:odesk(c,-160.,1.,top=0),CY2).copy(); m=Mod(); sleeper(m,g,brv=[(-14,-9,8),(-26,-16,26),(-34,-24,44)]); im=show(im,m,CY2,LK(lw=5.6)); im=odtop(im,CY2); im=clipshow(im,m,CY2,LK(lw=5.6),ONDESK); fx=Fx()
    # threads: thrown one after the other. each needs three to pull it tight
    TH=[(20,(-160,97.5,-150),((-128,126,-172),(-92,128,-172)),(-58,97.5,-150)),(44,(-150,97.5,-136),((-122,122,-160),(-100,126,-164)),(-66,97.5,-136)),(66,(-168,97.5,-168),((-128,124,-184),(-90,126,-184)),(-50,97.5,-168)),(86,(-172,97.5,-150),((-162,106,-172),(-156,106,-176)),(-146,97.5,-184)),(102,(-40,97.5,-150),((-54,107,-168),(-64,106,-172)),(-74,97.5,-150)),(116,(-140,97.5,-132),((-116,122,-162),(-98,124,-180)),(-56,97.5,-182))]; EY=132
    froz=EY<=g<EY+44; gg=g if not froz else EY
    for i,(t0,a,c,b) in enumerate(TH):
        if g<t0: continue
        u=bl((g-t0)/12.); pts=spl([a,*c,b],14); n=max(2,int(1+u*13)); S_=[tuple(CY2.pr(q)[0]) for q in pts[:n]]; k=CY2.F/((V(a)-CY2.p)@CY2.f); len(S_)>2 and (fx.ink(S_,1.1*k+2.4,'#4a3a50'),fx.ink(S_,.9*k+.6,'#f8f0dc'))
        if u<1: e=S_[-1]; fx.blob([(e[0]+math.cos(q)*6,e[1]+math.sin(q)*6) for q in np.linspace(0,6.283,9)[:-1]],'#4a3a50')
        for j in range(3):
            if g>=t0+8: lilw(fx,CY2,V(b)+V(5+7*j,0,2+2*j),gg*1.1,face=-1,pose='pull' if g<t0+30 else 'stand',i=j,coat='#c8343c' if (i+j)%2 else '#3a8a6a')
    # a ladder against her elbow, and somebody on it. four of them have her glasses
    L0,L1=V(-150,97.5,-132),V(-140,116,-184); [fx.ink([tuple(CY2.pr(L0+V(s*3,0,0))[0]),tuple(CY2.pr((L0+L1)/2+V(s*3,0,0))[0]),tuple(CY2.pr(L1+V(s*3,0,0))[0])],4.,'#7a4a34') for s in(-1,1)]; [fx.ink([tuple(CY2.pr(L0+(L1-L0)*t+V(-3,0,0))[0]),tuple(CY2.pr(L0+(L1-L0)*t)[0]),tuple(CY2.pr(L0+(L1-L0)*t+V(3,0,0))[0])],3.,'#7a4a34') for t in np.linspace(.06,.96,9)]
    for j in range(3): t=((gg*.006+j*.33)%1.); p=L0+(L1-L0)*t; lilw(fx,CY2,p,gg,i=j,coat='#c8a03c')
    # the parade in front
    for j in range(9): x=-230+((gg*.85+j*17)%200); lilw(fx,CY2,(x,97.5,-114),gg,i=(j%2)*2,coat='#c8343c' if j%2 else '#3a8a6a',carry='spear' if j%2 else None)
    mmw(fx,CY2,(-176,97.5,-128),g,20,pose='hush' if froz else ('up' if (g//10)%2 else 'point'),look=1); im=lay(im,fx)
    # one eye
    m=Mod(); op=0. if g<EY else .55 if g<EY+36 else 0.; cat(m,dict(o=(-20,97,-134),yaw=-34,k=.95,g=g*.5,sq=.9,tail=.1,face=dict(open=op,look=(-.9,-.6),pup=.5),hea=(-16,14,10-4*(op>0)))); im=show(im,m,CY2,LK(ground=97.3,lw=5.6)); fx=Fx()
    if froz: [fx.blob([(CY2.pr(V(x,97.5+18,-112))[0][0]+math.cos(a)*3,CY2.pr(V(x,97.5+18+3*math.sin(g*.3+x),-112))[0][1]+math.sin(a)*5) for a in np.linspace(0,6.283,9)[:-1]],'#d8f0f8') for x in(-190,-150,-110,-80)] if g>EY+8 else None
    return gr(lay(im,fx))
def mm(fx,x,y,g,k=1.,pose='walk',look=0,c=CHALK,hat=1,face='dot',pen=None,cry=0):
    """the man in the margin, with everything he can do. (x,y) his feet, k: his size (100 k pixels high)"""
    ST_=[]; L=lambda P,w=4.2: ST_.append(([(x+a*k,y-b*k) for a,b in P],max(1.6,w*k**.55))); s=math.sin(g*.75); b=0; hx=0; hy=0; out=c==CHALK
    if pose=='walk': b=abs(math.cos(g*.75))*3; A,B=12*s,-12*s; L([(0,34+b),(A*.6,18+b),(A,3*max(0,s))]); L([(0,34+b),(B*.6,18+b),(B,3*max(0,-s))]); L([(0,60+b),(-9*s,48+b),(8*look-6*s,46+b)]); L([(0,60+b),(9*s,50+b),(-4*look+8*s,42+b)])
    elif pose=='run': b=abs(math.cos(g*1.2))*7; q=math.sin(g*1.2); hx=8*look; L([(0,34+b),(14*q,24+b),(24*q-6*look,8+b*.5)]); L([(0,34+b),(-14*q,24+b),(-24*q-6*look,8+b*.5)]); L([(6*look,60+b),(6*look-14*q,52+b),(6*look-8*q+12*look,56+b)]); L([(6*look,60+b),(6*look+14*q,52+b),(6*look+8*q+12*look,50+b)])
    elif pose=='climb': L([(0,34),(-9,24+5*s),(-6,10+7*s)]); L([(0,34),(9,24-5*s),(6,10-7*s)]); L([(0,60),(-10,70-6*s),(-7,84-8*s)]); L([(0,60),(10,70+6*s),(7,84+8*s)])
    elif pose=='sit': b=-16; L([(0,18),(12*(look or 1),20),(13*(look or 1),0)]); L([(0,18),(8*(look or 1),18),(8*(look or 1),0)]); L([(0,44),(6*(look or 1),30),(12*(look or 1),24)]); L([(0,44),(3*(look or 1),30),(9*(look or 1),22)]); hy=-3 if face=='sad' else 0; hx=4*(look or 1)*(face=='sad')
    else:
        L([(0,34),(-5,18),(-7,0)]); L([(0,34),(5,18),(7,0)])
        if pose=='hush': L([(0,60),(-9,50),(-8,38)]); L([(0,60),(13,60),(5,72)])
        elif pose=='draw': L([(0,60),(-9*look,50),(-8*look,38)]); L([(0,60),(12*look,62+4*s),(24*look,66+8*s)]); pen=(24*look,66+8*s,40)
        elif pose=='up': L([(0,60),(-13,72),(-17,88+3*s)]); L([(0,60),(13,72),(17,88-3*s)])
        elif pose=='laugh': b=2*abs(s); hy=0; L([(0,60),(-10,50),(-2,42)]); L([(0,60),(10,50),(2,42)])
        elif pose=='push': L([(0,60),(10*look,58),(20*look,56)]); L([(0,60),(10*look,52),(20*look,50)])
        elif pose=='point': L([(0,60),(-9*look,50),(-8*look,38)]); L([(0,60),(13*look,62),(26*look,66)])
        elif pose=='sad': hy=-4; hx=3*look; L([(0,58),(-6,46),(-5,34)]); L([(0,58),(6,46),(5,34)])
        else: L([(0,60),(-9,50),(-8,38)]); L([(0,60),(9,50),(8,38)])
    top=34+b if pose!='sit' else 18; nk=64+b if pose!='sit' else 48; L([(0,top),(1+hx*.4,(top+nk)/2),(hx*.8,nk+hy)]); cy=nk+11+hy; cx=hx
    L([(cx+math.cos(a)*10,cy+math.sin(a)*10.5) for a in np.linspace(0,6.5,21)])
    if face=='sad': [L([(cx+look*3+d-1.8,cy+(1.4 if d<0 else 2.8)),(cx+look*3+d+1.8,cy+(2.8 if d<0 else 1.4))],3.) for d in(-3.4,3.4)]; L([(cx-3+look*3,cy-5),(cx+look*3,cy-3.4),(cx+3+look*3,cy-5)],3.)
    elif face=='glad': [L([(cx+look*3+d-1.8,cy+1),(cx+look*3+d,cy+3),(cx+look*3+d+1.8,cy+1)],3.) for d in(-3.4,3.4)]; L([(cx-4+look*3,cy-3),(cx+look*3,cy-6),(cx+4+look*3,cy-3)],3.)
    if cry: 
        for i in range(2): t=((g*.05+i*.5)%1.); q=(cx+look*3+(-4 if i else 4),cy-2-34*t*t); fx.blob([(x+(q[0]+math.cos(a)*2.2)*k,y-(q[1]+math.sin(a)*3.4)*k) for a in np.linspace(0,6.283,9)[:-1]],'#8fc8f0')
    if hat: L([(cx-15,cy+10),(cx+15,cy+10)]); L([(cx-9,cy+10),(cx-8,cy+24),(cx+8,cy+24),(cx+9,cy+10)])
    if out: [fx.ink(P_,w_+max(3.,4.6*min(1.3,k)),'#2a1c3a') for P_,w_ in ST_]
    [fx.ink(P_,w_,c) for P_,w_ in ST_]
    if face=='dot': [fx.blob([(x+(cx+look*3.4+d+math.cos(a)*1.6)*k,y-(cy+1+math.sin(a)*2.1)*k) for a in np.linspace(0,6.283,8)[:-1]],c) for d in(-2.6,3.)]
    if pen: px,py,a=pen; fx.ink([(x+px*k,y-py*k),(x+(px+math.cos(math.radians(a))*(look or 1)*-16)*k,y-(py+16)*k)],max(3.,7*k),'#241a38'); fx.ink([(x+px*k,y-py*k),(x+(px+math.cos(math.radians(a))*(look or 1)*-15)*k,y-(py+15)*k)],max(2.,4.6*k),'#f0b030')
def mmw(fx,cam,P_,g,h=30.,**k): P_=V(P_); s=cam.pr(P_)[0]; K=cam.F/((P_-cam.p)@cam.f)*h/100.; mm(fx,s[0],s[1],g,K,**k); return s,K
# ------------------------------------------------------------------ good morning
CY3=Cam((-94,164,86),(-88,152,-200),45)
@shot('y3',206)
def y3(f):
    """she gets up. so do they"""
    g=two(f); im=bg('oy3w',lambda c:odesk(c,-200.,1.,top=0),CY3).copy(); m=Mod(); UP=sm((g-26)/18.); ST=sm((g-54)/12.)*(1-sm((g-104)/8.)); NO=sm((g-112)/5.); sw=math.sin(g*.16); ya=ST
    if UP<.5: q=dict(root=(0,79+4*UP*2,2),pel=(0,20*(1-UP*2),0),che=(-10,64-64*UP*2*.8,-6),hea=(-14,16,74*(1-UP*2)),neck=(0,1,3),Rh=(-46,101,38),Lh=(32,101,44),Rk='relax',Lk='relax',Rf=(.8,-.05,.5),Lf=(-.8,-.05,.6),Rp=(0,-1,0),Lp=(0,-1,0),face=dict(open=.0 if g<34 else .3,mouth='flat',mw=.6,brow=(.5,1.)))
    else: q=dict(root=(0,83,0),che=(6*sw*ST,-14*ST,6*sw*ST),hea=(0,-14*ST+(10 if g>=112 else 0),8*ST),Rh=lp((-30,96,14),(-52,176+4*sw,8),ST),Lh=lp((30,96,14),(48,182-4*sw,4),ST),Rk='fist' if ST>.4 else 'relax',Lk='fist' if ST>.4 else 'relax',Rf=(-.2,1,.1) if ST>.4 else (0,-1,.2),Lf=(.2,1,.1) if ST>.4 else (0,-1,.2),face=dict(open=.0 if ST>.3 else .3 if g<104 else 1.,mouth='schrei' if ST>.5 else 'flat' if g<116 else 'o',mw=.8,brow=(1.,1.2) if g<112 else (1.7,1.5),look=(0,-.7) if g<150 else (-.8,.2),wide=.0 if g<112 else .8))
    q.setdefault('brv',[(-14+8*UP*1)*1.0*i*(1-UP)+0*i for i in(1,2,3)] and [((-14*(1-UP)-3*UP)*i,-9*i-4*UP*i,8*i*(1-UP)-3*UP*i) for i in(1,2,3)]); X=-104; Z=-214-10*UP; G(m,X,Z,0,**q); im=show(im,m,CY3,LK(lw=5.)); im=odtop(im,CY3); im=clipshow(im,m,CY3,LK(lw=5.),ONDESK) if UP<.6 else im; m2=Mod(); tome(m2,(-196,97,-150),rot(10),1.,1.25,c=GRN); lampdesk(m2); al=g>=60; cat(m2,dict(o=(4,97,-142),yaw=-24,k=1.,g=g,sq=.94,tail=.4,face=dict(open=0. if not al else .55,look=(-.8,.5),pup=.5),hea=(-14,12 if not al else -14,0))); fx=Fx()
    # the ends of the threads: with people on them
    BL=((-60,40),(-44,26),(-28,34),(-12,20),(8,30),(24,22),(40,36),(56,28)); top=V(X,0,Z)
    for i,(dx,dz) in enumerate(BL):
        a0=V(X+dx*.42+5*sw*ST,97+(56+18*ST*(1 if abs(dx)>30 else .4))*UP-(4 if abs(dx)>50 else 0)*UP,Z+18); L_=16+34*UP*(.5+.5*((i*3)%5)/4.)+8; sg=math.sin(g*.22+i*1.1)*(8*UP); drop=g>=150+i*3; t=(g-150-i*3)
        if not drop:
            e=V(X+dx*1.15+sg,max(98,a0[1]-L_),-150+dz*.3) if UP>.05 else V(X+dx*1.2,97.5,-140); S_=[tuple(CY3.pr(a0+(e-a0)*u_+V(0,(-6 if UP<.3 else 0)*math.sin(u_*3.14)*0+10*(1-UP)*math.sin(u_*3.14),0))[0]) for u_ in np.linspace(0,1,8)]; fx.ink(S_,4.6,'#4a3a50'); fx.ink(S_,2.4,'#f8f0dc'); lilw(fx,CY3,e-V(0,14.*UP*(1 if e[1]>99 else 0),0),g,pose='up' if UP>.3 else 'pull',i=i,coat='#c8343c' if i%2 else '#3a8a6a',face=1 if dx<0 else -1)
            if UP>.6 and i%2==0: lilw(fx,CY3,e-V(0,28,0),g,pose='up',i=i+3,coat='#c8a03c') if e[1]-28>97 else None
        else:                                                    # a handkerchief is a parachute
            y=max(97.5,150-1.9*t); e=V(X+dx*1.15+10*math.sin(t*.12+i),y,-140+dz*.3); lilw(fx,CY3,e,g,pose='up' if y>98 else 'walk',i=i,coat='#c8343c' if i%2 else '#3a8a6a'); 
            if y>98: s=CY3.pr(e+V(0,25,0))[0]; k=CY3.F/((e-CY3.p)@CY3.f); fx.poly([(s[0]-15*k,s[1]+3*k),(s[0]-10*k,s[1]-6*k),(s[0],s[1]-9*k),(s[0]+10*k,s[1]-6*k),(s[0]+15*k,s[1]+3*k)],'#241a38'); fx.poly([(s[0]-13.6*k,s[1]+2*k),(s[0]-9*k,s[1]-5*k),(s[0],s[1]-7.8*k),(s[0]+9*k,s[1]-5*k),(s[0]+13.6*k,s[1]+2*k)],'#f8f0e4' if i%2 else '#f0c8a0'); [fx.ink([(s[0]+q_*13*k,s[1]+3*k),tuple(CY3.pr(e+V(q_*3,12,0))[0])] and [(s[0]+q_*13*k,s[1]+3*k),tuple((np.array((s[0]+q_*13*k,s[1]+3*k))+CY3.pr(e+V(q_*3,12,0))[0])/2),tuple(CY3.pr(e+V(q_*3,12,0))[0])],2.2,'#4a3a50') for q_ in(-1,1)]
    im=lay(im,fx); im=show(im,m2,CY3,LK(ground=97.3,lw=5.)); fx=Fx()
    # and there is the one who thought of it
    if g>=118: mmw(fx,CY3,(-196,97.5+15,-138),g,24,pose='up' if g<150 else 'hush' if g<168 else 'run',look=-1 if g>=168 else 1,c=CHALK) if g<172 else mmw(fx,CY3,(-196-3.4*(g-172),97.5+15 if g<176 else 112,-138),g,24,pose='run',look=-1,c=CHALK)
    p=CY3.pr(V(50,132,-158))[0]; im=glow(lay(im,fx),p[0],p[1],420,'#ffd084',.24); return gr(im)
# ------------------------------------------------------------------ doors
CY4=Cam((-10,176,56),(-6,190,-259),44)
def door9(fx,x,y,k,u=1.,op=0.,c=CHALK):
    """a door, as somebody draws one. u: how much of it is there; op: open"""
    P=[(-20,0),(-20,58),(-14,68),(0,72),(14,68),(20,58),(20,0)]; n=max(2,int(1+u*(len(P)-1)*8)); Q=np.array(P,float); t=np.linspace(0,len(P)-1,(len(P)-1)*8+1)[:n]; S_=[(x+np.interp(a,range(len(P)),Q[:,0])*k,y-np.interp(a,range(len(P)),Q[:,1])*k) for a in t]
    if op>.02: fx.poly([(x+a*k,y-b_*k) for a,b_ in P],'#1a1430'); w=1-.86*op; fx.poly([(x+(-20+(a+20)*w)*k,y-(b_+(a+20)*.10*op)*k) for a,b_ in P],'#5a3a58'); fx.ink([(x+(-20+(a+20)*w)*k,y-(b_+(a+20)*.10*op)*k) for a,b_ in P],4.,c)
    fx.ink(S_,5.,c); u>=1 and op<.02 and fx.blob([(x+(12+math.cos(a)*2.4)*k,y-(32+math.sin(a)*2.4)*k) for a in np.linspace(0,6.283,9)[:-1]],c); return S_[-1]
@shot('y4',300)
def y4(f):
    """for him it is a door"""
    g=two(f); im=bg('oy4w',lambda c:odesk(c,-205.,1.,top=0),CY4).copy(); fx=Fx(); yb=163; D1,D2=-66,74; s1=CY4.pr(V(D1,yb,-259))[0]; K=CY4.F/((V(D1,yb,-259)-CY4.p)@CY4.f)*.62; s2=CY4.pr(V(D2,yb,-259))[0]
    IN=66; PK=96; OUT=138; MO=196; u1=bl((g-20)/28.); o1=sm((g-54)/5.)*(1-sm((g-IN-6)/5.))+ (sm((g-PK-4)/6.)*(1-sm((g-182)/6.))); u2=bl((g-118)/12.); o2=sm((g-132)/5.)*(1-sm((g-150)/5.))
    if u1>0: pn=door9(fx,s1[0],s1[1],K,u1,o1)
    if u2>0: door9(fx,s2[0],s2[1],K,u2,o2)
    if g<20: mm(fx,lp((-120,0,0),(s1[0]-60*K,0,0),bl(g/18.))[0],s1[1],g,K,'run',1)
    elif g<50: mm(fx,s1[0]-46*K+30*K*(u1>.5)*0,s1[1],g,K,'draw',1)
    elif g<IN: u=bl((g-54)/12.); mm(fx,s1[0]-46*K+46*K*u,s1[1],g,K*(1-.12*u),'walk',1)
    if OUT-2<=g<156: u=bl((g-OUT)/14.); mm(fx,s2[0]-46*K*u*0+(-50*K)*u,s2[1],g,K,'walk' if g<150 else 'hush',-1)
    im=lay(im,fx)
    # her: she has never been good at doors this size
    m=Mod(); bend=sm((g-PK)/8.)*(1-sm((g-188)/8.)); X=lp((-190,0,0),(-104,0,0),sm((g-70)/16.))[0]; mus=g>=MO+34; tu=sm((g-MO-30)/7.); by=sm((g-212)/5.)
    if g<190: q=dict(root=(0,83,-2),pel=(110,0,0),che=(120,8*bend,0),hea=(120+16*bend,6*bend,0),face=dict(mouth='flat',look=(.2,0),open=.8,brow=(-.6,1.)),Rh=(20+10*bend,122+24*bend,-14-10*bend),Lh=(-10,96,-10),Rk='pinch' if bend>.3 else 'relax',Rf=(.5,.5,-.7))
    else: a=1-tu; q=dict(pel=(110*a,0,0),che=(110*a,0,0),hea=(110*a+(40 if 216<=g<232 else 0),0,0),face=dict(mouth='flat',mw=.7,look=(.0,0) if g>=MO+40 else (.6,.1),brow=(.6,1.2) if g<MO+60 else (1.4,.4),open=1. if not 262<=g<265 else 0.),Rh=(-24,88,10),Lh=(24,88,10))
    q.setdefault('brv',[(-3*i,-13*i,-3 if g>=190 else 5) for i in(1,2,3)]); G(m,X,-222,0,**q); im=show(im,m,CY4,LK(lw=5.4)); fx=Fx(); d=m.decals[0]; fc=lambda x,y,z=14:CY4.pr(V(d['o'])+V(d['R'])@V(x,y,z)*1.24)[0]; kf=CY4.F/((V(d['o'])-CY4.p)@CY4.f)*1.24
    # he walks up her braid, over her shoulder, onto the end of her nose
    if 160<=g<MO: u=(g-160)/float(MO-160); p=lp(tuple(CY4.pr(V(X+34,104,-206))[0])+(0,),tuple(CY4.pr(V(X+20,150,-206))[0])+(0,),u); mm(fx,p[0],p[1],g,K*.8,'climb',-1)
    elif MO<=g<MO+30: h=fc(8,-13); mm(fx,h[0]+24,h[1]+10,g,K*.7,'draw',-1)
    elif g<MO+44: u=(g-MO-30)/14.; h=CY4.pr(V(X+30,150-52*u,-205))[0]; mm(fx,h[0],h[1],g,K*.8,'climb',1)
    if g>=MO+6:                                                 # a very good moustache
        v=bl((g-MO-6)/20.); 
        if tu>.9 or g>=MO+37:
            for s in(-1,1): fx.ink([tuple(fc(s*a,-9.4+b_)) for a,b_ in((.4,0),(3.,.6),(6.,-1.2),(8.4,.8),(9.,3.),(7.6,3.6),(7.2,2.4))],np.array([2.,5.,5.,4.,3.,2.6,1.4])*kf*.42,CHALK)
    im=lay(im,fx); im=odtop(im,CY4); m=Mod(); cat(m,dict(o=(28,97,-146),yaw=-30 if g<MO+40 else -6,k=.98,g=g,tail=.5,face=dict(open=.55 if g<MO+40 else 1. if g<MO+66 else .5,look=(-.7,.6) if g<MO+66 else (0,0),pup=.5),hea=(-12,-14 if g<MO+66 else 0,0))); im=show(im,m,CY4,LK(ground=97.3,lw=5.4)); fx=Fx()
    if g>=MO+50: s=CY4.pr(V(86,97.5+13,-132))[0]; mm(fx,s[0],s[1]+16,g*1.6,K*.9,'laugh' if (g//16)%4<3 else 'point',-1,face='glad')
    return gr(lay(im,fx))
# ------------------------------------------------------------------ holes
def hole9(im,cam,x,z,r,y=0.,ceil=0,c=CHALK,u=1.):
    """a hole, as somebody draws one"""
    fx=Fx(); n=max(3,int(34*u)); E=[tuple(cam.pr(V(x+math.cos(a)*r,y,z+math.sin(a)*r))[0]) for a in np.linspace(0,6.283*u,n)]
    if u>=1: fx.poly(E,'#120a1e'); fx.poly([(a+(0),b+(-14 if ceil else 16)) for a,b in E],'#1f1432',0)
    fx.ink(E,6.,c); return lay(im,fx),E[-1]
def hn9(g):
    t=g-96-12; return 0. if t<0 else bl(((LH+230-(t*15+t*t*.35))%(LH+230)-200)/420.)
CY5=Cam((-30,122,352),(10,206,-160),67)
@shot('y5',292)
def y5(f):
    """he only draws them. she is the one who falls in"""
    g=two(f); BG=lambda c:olib(CY5); im=bg('oy5',BG,CY5).copy(); HX,HZ,HR=26,-70,62; CX,CZ,CR=30,-60,62; u1=bl((g-34)/16.); u2=bl((g-62)/16.); FL=96; RT=189; fx=Fx()
    pn1,pn2=CY5.pr(V(HX+HR,1,HZ))[0],CY5.pr(V(CX+CR,LH-2,CZ))[0]
    if u2>0: im,pn2=hole9(im,CY5,CX,CZ,CR,LH-2,1,u=u2)
    if u1>0: im,pn1=hole9(im,CY5,HX,HZ,HR,.6,0,u=u1)
    # him: flat on the floor, up the shelves, along the ceiling
    if g<34: mmw(fx,CY5,(lp((-230,0,0),(HX-HR,0,0),bl(g/30.))[0],1,HZ+10),g,44,pose='run',look=1)
    elif g<52: mm(fx,pn1[0]-30,pn1[1]+4,g,1.05,'draw',1)
    elif g<62: u=(g-52)/10.; mmw(fx,CY5,(lp((HX+HR,0,0),(250,0,0),u)[0],1+0*u,HZ),g,44,pose='run',look=1)
    elif g<80: mm(fx,pn2[0]-24,pn2[1]+60,g,1.0,'draw',1)
    elif g<112: mmw(fx,CY5,(LW-4,196,-60),g,62,pose='point' if g<94 else 'laugh',look=-1,face='glad')
    im=lay(im,fx); m=Mod(); rl=g<FL; X=lp((-420,0,0),(HX,0,0),bl((g-66)/(FL-66.))**1.0)[0] if rl else HX; keep=None
    # she comes at speed. there is no floor. there is a ceiling
    def fallp(y,g_,flip=0): return dict(root=(0,83,0),pel=(20,0,0),che=(10,-6,0),hea=(0,-20,0),Rh=(-46,168+6*math.sin(g_*1.3),6),Lh=(46,168-6*math.sin(g_*1.3),6),Rk='open',Lk='open',Rf=(-.3,1,0),Lf=(.3,1,0),Ra=(-16,24+7*math.sin(g_*1.2),10),La=(16,24-7*math.sin(g_*1.2),-8),face=dict(mouth='schrei',wide=1.,pin=1,brow=(2.,1.6)),brv=[(6*math.sin(g_*.9+i),16*i,-2) for i in(1,2,3)])
    if g<66: pass
    elif rl: q=pushpose(g,14,20,1.4); q=gplace({**q,'Rh':(-20,110,40),'Lh':(26,118,44),'Rk':'claw','Lk':'claw','Rf':(0,.3,1),'Lf':(0,.3,1),'face':dict(mouth='grit',brow=(-1.4,.9),look=(0,-.2))},X,HZ,82); girl(q,m); d=m.decals[0]
    else:
        # round and round: each trip is quicker. then she catches the edge
        t=g-FL
        if t<12: Y0=-14*t
        else: t2=t-12; Y0=(LH+230-(t2*15+t2*t2*.35))%(LH+230)-200
        if g>=RT: Y0=None
        if Y0 is not None: i0=m.snap(); G(m,HX,HZ,0,**fallp(Y0,g)); shift(m,i0,(0,Y0,0))
    CL=lambda P:(P[...,1]<LH-3)&((P[...,1]>1.) )
    if m.P and not rl and g<RT: im=clipshow(im,m,CY5,LK(lw=4.8),CL); m=Mod()
    elif m.P: im=show(im,m,CY5,LK(lw=4.8)); m=Mod()
    if g>=RT:                                                   # head and elbows
        a=sm((g-RT)/5.); hv=3*math.sin(g*.2); i0=m.snap(); cr=sm((g-RT-46)/12.); G(m,HX,HZ+6,0,root=(0,83,0),che=(0,6,0),hea=(8*math.sin(g*.13)*(1-cr),0,0),Rh=(-52,136,34),Lh=(52,136,34),Rk='relax',Lk='relax',Rf=(-.3,-.1,1),Lf=(.3,-.1,1),Rp=(0,-1,0),Lp=(0,-1,0),face=dict(mouth='flat' if g<RT+40 else 'grit',mw=.8,look=(.8*math.cos(g*.5),.8*math.sin(g*.5)) if g<RT+26 else (.9,.7),pin=1 if g<RT+26 else 0,brow=(1.4,1.2) if g<RT+36 else (-1.5,.9)),brv=[(-10*i,-6*i,8*i) for i in(1,2,3)]); shift(m,i0,(0,-128+hv*.3-60*(1-a),0)); im=clipshow(im,m,CY5,LK(lw=4.8),lambda P:P[...,1]>.8)
    m=Mod(); cat(m,dict(o=(-118,0,92),yaw=26,k=1.1,g=g,tail=.6,face=dict(open=.55 if g<FL or g>=RT+10 else 1.,look=(.6,.3) if g<FL else (.5,-.8+1.7*hn9(g)) if g<RT else (.6,-.2),pup=.5),hea=(14,-10 if g<FL else 10-38*hn9(g) if g<RT else 0,0))); im=show(im,m,CY5,LK(lw=4.8)); fx=Fx()
    if g>=RT+30: mmw(fx,CY5,(LW-4,196,-60),g,62,pose='laugh' if g<RT+62 else 'stand' if g<RT+72 else 'run',look=-1,face='glad' if g<RT+62 else 'dot') if g<RT+76 else mmw(fx,CY5,(LW-4,196,-60-9*(g-RT-76)),g,62,pose='run',look=-1)
    if RT<=g<RT+24: s=CY5.pr(V(HX,46,HZ))[0]; [star(fx,s[0]+math.cos(g*.24+i*1.57)*120,s[1]-60+math.sin(g*.24+i*1.57)*26,26,n=5,cols=(('#241a38',1.25),('#ffe05a',1.)),seed=.2) for i in range(4)]
    return gr(lay(im,fx),shake(f,RT,8,8))
# ------------------------------------------------------------------ the other end of the pencil
CY6=Cam((-26,170,70),(-4,184,-259),46)
def eraser(m,o,R_,k=1.): m.box(V(o),R_,(9*k,15*k,6*k),2.4*k,CATN,'er','e',None,0); m.box(V(o)+R_@V(0,7*k,0),R_,(9.8*k,8.4*k,6.8*k),1.*k,GLB,'er','s',None,0)
@shot('y6',330)
def y6(f):
    """she wins. it is not nice"""
    g=two(f); im=bg('oy6w',lambda c:odesk(c,-206.,1.,top=0),CY6).copy(); fx=Fx(); yb=163; B0=CY6.pr(V(40,yb,-259)); K=CY6.F/((V(40,yb,-259)-CY6.p)@CY6.f)*.66; px=lambda x:CY6.pr(V(x,yb,-259))[0]; HIT=44; UP=66; SEE=96
    # cornered between the clock and the shelf
    x=lp((-70,0,0),(78,0,0),bl(g/22.))[0]; s=px(x if g<22 else 78); hat=g<HIT+10; tr=2.4*math.sin(g*2.6)
    sad=g>=UP+6
    if g<22: mm(fx,s[0],s[1],g,K,'run',1)
    elif g<HIT: mm(fx,s[0]+tr,s[1],g,K,'up',-1,face='dot')
    elif g<UP: mm(fx,s[0]+tr,s[1],g,K,'sad',-1,hat=0 if g>=HIT+6 else 1,face='sad')
    elif g<176: mm(fx,s[0],s[1],g,K,'sit' if g>=UP+16 else 'sad',-1,hat=0,face='sad',cry=1 if g>=UP+22 else 0)
    # what is the matter: he shows it. the picture is full of people. he belongs to the edge
    fr=sm((g-184)/8.); FX,FY=px(6)[0],px(6)[1]; fw,fh=92*K,96*K; Q=[(FX-fw/2,FY-4)]
    if fr>0:
        u=bl((g-184)/22.); P4=[(FX-fw/2,FY-4),(FX-fw/2,FY-fh),(FX+fw/2,FY-fh),(FX+fw/2,FY-4),(FX-fw/2,FY-4)]; n=max(2,int(1+u*32)); t=np.linspace(0,4,33)[:n]; Q=[(np.interp(a,range(5),[p[0] for p in P4]),np.interp(a,range(5),[p[1] for p in P4])) for a in t]; fx.ink(Q,8.,'#2a1c3a'); fx.ink(Q,4.6,CHALK); mm(fx,FX-20*K,FY-6,g*.4,K*.46,'stand',1,hat=0) if u>.5 else None; mm(fx,FX+4*K,FY-6,g*.4,K*.52,'up' if (g//12)%2 else 'stand',-1,face='glad') if u>.65 else None; mm(fx,FX+26*K,FY-6,g*.4,K*.34,'stand',-1,hat=0,face='glad') if u>.8 else None; [fx.ink([(FX-34*K,FY-34*K),(FX-20*K,FY-60*K),(FX-6*K,FY-34*K)],3.6,CHALK) for _ in(0,)] if 0 else None
    if 176<=g<184: mm(fx,s[0],s[1],g,K,'stand',-1,hat=0,face='sad')
    elif 184<=g<208: e=Q[-1]; mm(fx,s[0]-14*K,s[1],g,K,'draw',-1,hat=0,face='sad')
    elif 208<=g<262:                                           # there is a wall where the line is
        c=(g-208)%18; hit=c<10; q=s[0]-(s[0]-(FX+fw/2+20*K))*bl(c/7.) if g<226 else FX+fw/2+20*K+16*K*abs(math.sin((g-226)*.35)); mm(fx,q,s[1],g,K,'push',-1,hat=0,face='sad'); 
        if (g-226)%9<3 and g>=226: fx.ink([(FX+fw/2+2,FY-70*K),(FX+fw/2-10,FY-54*K),(FX+fw/2+2,FY-38*K)],4.6,CHALK)
    elif g>=262: mm(fx,FX+fw/2+34*K,s[1],g,K,'sit',1,hat=0,face='sad',cry=1)
    im=lay(im,fx); m=Mod(); hv=bl((g-HIT+4)/4.) if g<HIT+20 else 1-sm((g-UP)/10.); rub=6*math.sin(g*1.5)*(HIT<=g<HIT+18); near=sm((g-14)/10.); X=lp((-150,0,0),(10,0,0),near)[0]-46*sm((g-UP-6)/12.)
    fc=dict(mouth='grit',brow=(-1.5,.9),look=(.7,.4)) if g<UP-4 else dict(mouth='flat',brow=(.6,1.2),look=(.7,.4),mw=.8) if g<SEE else dict(mouth='flat',mw=.6,brow=(2.0,.9),look=(.7,.5) if g<184 or g>=262 else (.4,.5))
    if 288<=g: fc=dict(mouth='flat' if g<300 else 'smirk',mw=.7,brow=(.4,1.3) if g>=300 else (1.2,1.2),look=(-.2,.7) if g<300 else (0,0))
    q=dict(pel=(150,0,0),che=(150-30*sm((g-UP)/12.),0,0),hea=(146-20*sm((g-UP)/12.)-(96*sm((g-288)/8.)),-8,0),face=fc,Rh=lp((24,132,-10),(tuple(V(78-X,184,-20)))[:3],hv) if g<UP+12 else (20,94,-8),Rk='fist',Rf=(.2,1,-.3),Lh=(-16,96,-14),Lk='relax',brv=[(-2*i,-13*i,6) for i in(1,2,3)]); q['Rh']=(q['Rh'][0]+rub,q['Rh'][1],q['Rh'][2])
    G(m,X,-216,0,**q); eraser(m,V(X,0,-216)+V(q['Rh'])+V(4,12,-6),rot(0,-10,-14+rub),1.) if g<UP+30 else None
    im=show(im,m,CY6,LK(lw=5.4)); fx=Fx(); d=m.decals[0]; kf=CY6.F/((V(d['o'])-CY6.p)@CY6.f)*1.24
    if g<300 or 1:                                             # it does not come off by itself
        f3=V(d['R'])[:,2]@nz(CY6.p-V(d['o']))
        if f3>.25: fcp=lambda x,y,z=14:CY6.pr(V(d['o'])+V(d['R'])@V(x,y,z)*1.24)[0]; [fx.ink([tuple(fcp(s_*a,-9.4+b_)) for a,b_ in((.4,0),(3.,.6),(6.,-1.2),(8.4,.8),(9.,3.),(7.6,3.6),(7.2,2.4))],np.array([2.,5.,5.,4.,3.,2.6,1.4])*kf*.42,CHALK) for s_ in(-1,1)]
    if HIT<=g<UP:                                              # crumbs
        r9=np.random.default_rng(3)
        for i in range(12): t=(g-HIT-r9.uniform(0,12))/14.; h=px(78); 0<t<1 and fx.blob([(h[0]+r9.uniform(-40,40)+math.cos(a)*5,h[1]-90*K+140*t*t+r9.uniform(-20,20)+math.sin(a)*3.4) for a in np.linspace(0,6.283,7)[:-1]],'#e08a92')
    im=lay(im,fx); im=odtop(im,CY6); m=Mod(); cat(m,dict(o=(-104,97,-146),yaw=24,k=.98,g=g,tail=.4 if g<UP else .2,face=dict(open=.55 if g<UP+20 else .7,look=(.8,.6) if not 128<=g<160 else (.4,.6),pup=.5 if g<UP+20 else .8,mouth='cat' if g<UP+20 else 'sad'),hea=(10,-14,0))); im=show(im,m,CY6,LK(ground=97.3,lw=5.4)); return gr(im,shake(f,HIT,7,6))
# ------------------------------------------------------------------ a book of his own
def pencil9(m,tip,d,k=1.): tip=V(tip); d=nz(d); m.cone(tip,tip+d*5*k,.4*k,2.2*k,CRD,'pn','t',None,0); m.cone(tip+d*5*k,tip+d*46*k,2.2*k,2.2*k,BLT,'pn','b',None,0,cap=.3*k); m.cone(tip+d*46*k,tip+d*51*k,2.3*k,2.3*k,CATN,'pn','e',None,0,cap=.6*k)
@shot('y7',300)
def y7(f):
    """there is one thing she can draw"""
    g=two(f); im=bg('oy6w',lambda c:odesk(c,-206.,1.,top=0),CY6).copy(); fx=Fx(); yb=163; K=CY6.F/((V(40,yb,-259)-CY6.p)@CY6.f)*.66; px=lambda x:CY6.pr(V(x,yb,-259))[0]; HT=26; HD=60; BK=112; IN_=196; s=px(48); FX,FY=px(6)[0],px(6)[1]; fw,fh=92*K,96*K
    fd=1-sm((g-BK+10)/16.)
    if fd>.03: Q=[(FX-fw/2,FY-4),(FX-fw/2,FY-fh),(FX+fw/2,FY-fh),(FX+fw/2,FY-4),(FX-fw/2,FY-4)]; a=int(255*fd); fx.ink(Q,8.,'#2a1c3a',a); fx.ink(Q,4.6,CHALK,a); fd>.6 and [mm(fx,FX+x*K,FY-6,g*.4,K*k_,'stand',l,hat=h,face='glad') for x,k_,l,h in((-20,.46,1,0),(4,.52,-1,1),(26,.34,-1,0))]
    # the hat goes back on
    hu=bl((g-HT-4)/20.); im_=None
    tip=(s[0]+13*K,s[1]-70*K)
    if g<HT+24: 
        mm(fx,s[0],s[1],g,K,'sit',1,hat=0,face='sad' if g<HT+10 else 'dot',cry=1 if g<HT else 0); hx,hy=s[0]+4*K*(g<HT+10),s[1]-(48+11+(-3 if g<HT+10 else 0))*K
        HP=[(-15,10),(15,10),(9,10),(8,24),(-8,24),(-9,10)]; n=max(2,int(1+hu*20)); t=np.linspace(0,5,21)[:n]; Q=[(hx+np.interp(a,range(6),[p[0] for p in HP])*K,hy-np.interp(a,range(6),[p[1] for p in HP])*K) for a in t]; hu>0 and (fx.ink(Q,9.,'#2a1c3a'),fx.ink(Q,4.6,CHALK)); tip=Q[-1]
    elif g<HD: mm(fx,s[0],s[1],g,K,'sit',1,face='dot')
    elif g<BK+34: mm(fx,s[0],s[1],g,K,'up' if g<HD+26 else 'stand',1 if g<BK else -1,face='glad' if g<HD+40 else 'dot')
    elif g<BK+66: mm(fx,s[0],s[1],g,K,'point' if g<BK+50 else 'stand',-1)
    elif g<IN_: mm(fx,s[0],s[1],g,K,'stand',-1,face='glad')
    im=lay(im,fx); m=Mod(); X=-36; hold=sm((g-BK)/10.); dn=sm((g-88)/8.)*(1-sm((g-BK+4)/8.)); P9=V(6,190,-240)
    if g<HT+26: h=V(*CY6.at(tip[0],tip[1],float((V(48,yb,-250)-CY6.p)@CY6.f))) if g>=HT+4 else V(40,190,-236); rh=h-V(X,0,-216)+V(6,-26,20)*.8; hv=sm((g-HT+12)/10.); rr=lp((20,94,-8),tuple(rh),hv); q=dict(Rh=rr,Rk='pinch',Rf=(.3,.9,-.3),face=dict(mouth='zunge' if g>HT else 'flat',mw=.8,look=(.6,.6),brow=(.2,1.)))
    elif g<BK-4: q=dict(Rh=(20,94,-8),Rk='relax',Rf=(0,-1,.2),face=dict(mouth='smirk',look=(.6,.5),brow=(.4,1.1)))
    else: q=dict(Rh=tuple(P9-V(X,0,-216)+V(-27,-24,6)),Lh=tuple(P9-V(X,0,-216)+V(-32,-14,10)) if 0 else (-16,96,-14),Rk='pinch',Rf=(.3,.9,-.2),face=dict(mouth='smirk',look=(.6,.5),brow=(.4,1.2)))
    nod=3*math.sin(g*.5)*(BK+50<g<BK+76); q={**dict(root=(0,83-60*dn,0),pel=(150,0,0),che=(130,0,0),hea=(130,-8+nod,0),Lh=(-16,96,-14),Lk='relax',brv=[(-2*i,-13*i,6) for i in(1,2,3)]),**q}; q['Rh']=tuple(V(q['Rh'])-V(0,60*dn,0)*(g<BK)); q['Lh']=(q['Lh'][0],q['Lh'][1]-60*dn,q['Lh'][2]); G(m,X,-216,0,**q)
    if HT-6<=g<HT+26: pencil9(m,V(X,0,-216)+V(q['Rh'])+V(-4,26,-18),V(.25,-.75,.5))
    if g>=BK-2:                                                # a new exercise book, wide open
        y0=-60*(1-hold); B=P9+V(0,y0,0); [m.box(B+V(sd*17,0,2.4),rot(sd*-8),(17,23,.9),.5,CRD,'eb',('p',sd),None,0) for sd in(-1,1)]; [m.box(B+V(sd*17.6,0,-.2),rot(sd*-8),(18,24,.9),.5,GLB,'eb',('c',sd),None,0) for sd in(-1,1)]
    im=show(im,m,CY6,LK(lw=5.4)); fx=Fx(); d=m.decals[0]; kf=CY6.F/((V(d['o'])-CY6.p)@CY6.f)*1.24; f3=V(d['R'])[:,2]@nz(CY6.p-V(d['o'])); fcp=lambda x,y,z=14:CY6.pr(V(d['o'])+V(d['R'])@V(x,y,z)*1.24)[0]
    if f3>.25: [fx.ink([tuple(fcp(s_*a,-9.4+b_)) for a,b_ in((.4,0),(3.,.6),(6.,-1.2),(8.4,.8),(9.,3.),(7.6,3.6),(7.2,2.4))],np.array([2.,5.,5.,4.,3.,2.6,1.4])*kf*.42,CHALK) for s_ in(-1,1)]
    if g>=IN_:                                                 # from the wall onto the page: he turns from chalk into pencil
        u=bl((g-IN_)/34.); a=s[0]; b=CY6.pr(P9+V(17,-18,4))[0]; e=CY6.pr(P9+V(20,-18,4))[0]; x=a+(e[0]-a)*u; edge=CY6.pr(P9+V(34,0,4))[0][0]; onp=x<edge; y=(s[1] if not onp else b[1]); jump=0
        mm(fx,x,y,g,K*.52 if onp else K,'walk' if u<1 else ('stand' if g<IN_+60 else 'up'),-1,CHALK if not onp else INKB,face='dot' if g<IN_+60 else 'glad')
    im=lay(im,fx); im=odtop(im,CY6); m=Mod(); cat(m,dict(o=(-104,97,-146),yaw=24,k=.98,g=g,tail=.5,face=dict(open=.6,look=(.8,.6),pup=.6),hea=(10,-14,0))); im=show(im,m,CY6,LK(ground=97.3,lw=5.4)); return gr(im)
# ------------------------------------------------------------------ page one
def paper1():
    if 'pp1' not in _bg: P=Pt(W,H,640); P.fill(R(0,0,W,H),'#fbf8ee','#f3eddf',tex=.012); [P.line([(0,150+i*62),(W,150+i*62)],3.,'#b4cfe4') for i in range(15)]; P.line([(210,0),(210,H)],3.4,'#e89a9a'); _bg['pp1']=P.out()[:,:,:3].copy()
    return _bg['pp1'].copy()
def drawn(fx,P_,u,w=7.,c=INKB):
    """a line that is being drawn. u 0..1. gives where the pencil is"""
    P_=np.array(P_,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]; 
    if u<=0: return tuple(P_[0])
    t=np.linspace(0,d[-1]*min(1,u),max(3,int(d[-1]*min(1,u)/9.))); Q=[(np.interp(a,d,P_[:,0])+1.3*math.sin(a*.05),np.interp(a,d,P_[:,1])+1.3*math.cos(a*.043)) for a in t]; fx.ink(Q,w,c); return Q[-1]
def sdog(fx,x,y,g,k=1.,look=1,c=INKB,wag=1):
    b=3*abs(math.sin(g*.5)); L=lambda P,w=6.: fx.ink([(x+a*k*look,y-(q)*k) for a,q in P],w,c); L([(-24,30+b),(22,30+b)]); [L([(a,30+b),(a+(3 if i%2 else -3)*math.sin(g*.5),0)]) for i,a in enumerate((-22,-14,14,22))]; L([(-24,30+b),(-38,46+b+8*math.sin(g*1.3)*wag)]); L([(22,30+b),(30,48+b)]); L([(30+math.cos(a)*11,56+b+math.sin(a)*10) for a in np.linspace(0,6.4,17)]); L([(24,63+b),(18,76+b),(27,66+b)]); L([(39,52+b),(46,52+b)]); fx.blob([(x+(34+math.cos(a)*2)*k*look,y-(59+b+math.sin(a)*2.4)*k) for a in np.linspace(0,6.283,8)[:-1]],c)
def sgirl(fx,x,y,g,k=1.,c=INKB):
    L=lambda P,w=6.,c=c: fx.ink([(x+a*k,y-q*k) for a,q in P],w,c); wv=6*math.sin(g*.5); L([(0,34),(-8,17),(-9,2)]); L([(0,34),(8,17),(9,2)]); L([(-14,34),(14,34),(6,54),(-6,54),(-14,34)]); L([(0,54),(0,66)]); L([(0,60),(-12,50),(-10,40)]); L([(0,60),(13,72),(16+wv,88)]); L([(math.cos(a)*12,78+math.sin(a)*12) for a in np.linspace(0,6.4,21)]); [L([(d+math.cos(a)*4,78+math.sin(a)*4) for a in np.linspace(0,6.4,13)],3.6) for d in(-4.6,4.6)]; L([(-4,71),(0,69),(4,71)],3.6); L([(10,84),(22,74),(18,62),(26,52),(22,42)],8.,'#d2602c'); L([(-12,82),(-4,90),(6,90),(12,82)],8.,'#d2602c')
def scat(fx,x,y,g,k=1.,c=INKB):
    L=lambda P,w=6.,c=c: fx.ink([(x+a*k,y-q*k) for a,q in P],w,c); L([(-13,0),(-14,22),(0,30),(14,22),(13,0),(-13,0)]); L([(math.cos(a)*15,42+math.sin(a)*12) for a in np.linspace(0,6.4,21)]); L([(-13,48),(-13,62),(-4,54)]); L([(13,48),(13,62),(4,54)]); [L([(d-4,44),(d+4,44)],4.4) for d in(-6,6)]; [fx.blob([(x+(d+math.cos(a)*1.8)*k,y-(41.6+math.sin(a)*2.2)*k) for a in np.linspace(0,6.283,8)[:-1]],c) for d in(-6,6)]; L([(-4,35),(0,36.6),(4,35)],3.6); L([(13,4),(26,8+3*math.sin(g*.2)),(28,20)])
@shot('y8',356)
def y8(f):
    """what do you put in it"""
    g=two(f); im=paper1(); fx=Fx(); GY=860; k=2.5; PN=46
    # empty. then a pencil as big as himself is held out to him
    if g<92:
        mm(fx,960,GY,g,k,'stand' if g<74 else 'up',(0 if g<14 else -1 if g<26 else 1 if g<38 else 0) if g<74 else 0,INKB,face='dot' if g<74 else 'glad'); im=lay(im,fx)
        if g>=PN-4 and g<92: u=sm((g-PN+4)/12.)*(1-sm((g-80)/8.)); cam=Cam((0,0,300),(0,0,0),40); K=cam.F/300.; m=Mod(); tip=V((lp((1900,0,0),(1130,0,0),u)[0]-W/2)/K,(H/2-640)/K,6); g<74 and pencil9(m,tip,V(.86,.42,.1),1.5); hp=tip+V(.86,.42,.1)*52; m.chain([hp+V(60,20,10),hp+V(24,10,10),hp+V(2,3,9)],[12,9,7.6],SKIN,'f1','f',None,0); m.chain([hp+V(58,4,2),hp+V(28,-6,0),hp+V(6,-6,-2)],[11,8.6,7.2],SKIN,'f2','f',None,0); m.cone(hp+V(52,10,6),hp+V(130,40,0),16,21,CDG,'s','s',None,0,cap=2,mat2=CDGD); im=show(im,m,cam,LK(lw=6.,ground=None))
        return gr(im,(0,0),.06)
    t=g-92; pos=960; tipp=None; TL=[(0,30),(30,62),(62,84),(84,106),(106,132),(132,160),(160,188)]
    U=[bl((t-a)/(b-a-4.)) for a,b in TL]
    # the ground, a house, a sun, a tree, a dog, and two people he knows
    P1=[(150,GY+4),(1780,GY+4)]; hs=[(330,GY),(330,GY-210),(470,GY-330),(610,GY-210),(330,GY-210),(610,GY-210),(610,GY)]; dr=[(430,GY),(430,GY-110),(500,GY-110),(500,GY)]; sn=[(1560+math.cos(a)*74,230+math.sin(a)*74) for a in np.linspace(0,6.4,33)]; tr_=[(1500,GY),(1500,GY-150),(1440,GY-170),(1410,GY-240),(1460,GY-300),(1520,GY-310),(1580,GY-270),(1590,GY-200),(1540,GY-160),(1500,GY-150)]
    if U[1]>.55: fx.poly([(332,GY-212),(470,GY-328),(608,GY-212)],'#e8604c',150)
    if U[2]>.95: fx.blob(sn[:-1],'#ffd45a',190); [drawn(fx,[(1560+math.cos(a)*92,230+math.sin(a)*92),(1560+math.cos(a)*(122+6*math.sin(g*.3)),230+math.sin(a)*(122+6*math.sin(g*.3)))],1.) for a in np.linspace(0,6.283,10)[:-1]]
    if U[3]>.95: fx.blob([(1410,GY-240),(1460,GY-300),(1520,GY-310),(1580,GY-270),(1590,GY-200),(1500,GY-150),(1440,GY-170)],'#8ab858',150)
    for i,(u,L_) in enumerate(((U[0],[P1]),(U[1],[hs,dr]),(U[2],[sn]),(U[3],[tr_]))):
        if u<=0: continue
        for j,l in enumerate(L_): v=bl(u*len(L_)-j); q_=drawn(fx,l,v) if v>0 else None; tipp=q_ if v>0 and v<1 else tipp
    KD,KG,KC=2.3,2.4,2.2; jd=U[4]>=1; 
    if U[4]>0: 
        if jd: jy=60*abs(math.sin((t-132)*.33))*(t<164); sdog(fx,900+0*t,GY-jy,g,KD,-1)
        else: tipp=drawn(fx,[(950,GY-70),(850,GY-70),(850,GY),(850,GY-70),(830,GY-120),(805,GY-145),(830,GY-165),(855,GY-140),(830,GY-120),(850,GY-70),(950,GY-70),(950,GY),(950,GY-70),(985,GY-110)],U[4])
    if U[5]>0:
        if U[5]>=1: sgirl(fx,1130,GY,g,KG)
        else: tipp=drawn(fx,[(1108,GY-4),(1130,GY-82),(1150,GY-4),(1130,GY-82),(1096,GY-82),(1116,GY-130),(1144,GY-130),(1164,GY-82),(1096,GY-82),(1130,GY-130),(1130,GY-158),(1101,GY-187),(1130,GY-216),(1159,GY-187),(1130,GY-158)],U[5])
    if U[6]>0:
        if U[6]>=1: scat(fx,1270,GY,g,KC)
        else: tipp=drawn(fx,[(1240,GY),(1238,GY-50),(1270,GY-66),(1300,GY-50),(1298,GY),(1240,GY),(1270,GY-66),(1237,GY-92),(1241,GY-136),(1262,GY-119),(1279,GY-119),(1298,GY-136),(1303,GY-92),(1270,GY-66)],U[6])
    end=t>=190
    if tipp is not None: lk=1; X=tipp[0]-24*k; mm(fx,X,GY if tipp[1]>GY-300 else GY-0,g,k,'draw',1,INKB); (fx.ink([(X+24*k,GY-70*k),tuple(tipp)],3.,'#f0b030') if tipp[1]<GY-300 else None)
    else: X=1010 if t>=132 and t<136 else 1010; mm(fx,760 if end else 1010,GY,g,k,'up' if end and (g//9)%2 else 'stand' if end else 'point',1,INKB,hat=1,face='glad')
    im=lay(im,fx); s=1.+.05*sm((t-190)/40.); return gr(cv2.warpAffine(im,np.float32([[s,0,960*(1-s)],[0,s,640*(1-s)]]),(W,H),flags=cv2.INTER_LINEAR),(0,0),.06)
# ------------------------------------------------------------------ good night
CY9=Cam((-104,150,60),(-100,134,-200),46)
@shot('y9',178)
def y9(f):
    """in step, home"""
    g=two(f); im=bg('oy9w',lambda c:odesk(c,-214.,1.,top=0),CY9).copy(); m=Mod(); CL=126; bx=V(-178,97,-150); lkx=-.8 if g<CL+10 else -.2
    a=sm((g-CL+14)/8.)*(1-sm((g-CL-8)/8.)); wi=sm((g-CL-22)/6.); rb=6*math.sin(g*1.1)*(CL+28<g<CL+48)
    q=dict(root=(0,82,0),che=(-20-14*a,14+12*a,0),hea=(-18,8,0),face=dict(mouth='smirk',look=(lkx,-.5),brow=(.4,1.1),eyes='froh' if 40<g<70 else None) if g<CL+26 else dict(mouth='flat',mw=.8,look=(0,-.8),brow=(1.,1.2)),Rh=lp((-34,99,34),(-60,108,52),a) if wi<=0 else lp((-34,99,34),(-9+rb,126,30),wi),Lh=(34,99,34),Rk='open' if a>.3 else 'relax' if wi<=.5 else 'fist',Lk='relax',Rf=(-.4,-.3,.9) if a>.3 else (-.3,-.2,1) if wi<=0 else (.5,.8,.1),Lf=(.3,-.2,1),Rp=(0,-1,0) if wi<=0 else (0,0,-1),Lp=(0,-1,0),brv=[(3*i,-13*i,-3) for i in(1,2,3)]); G(m,-104,-226,0,**q); im=show(im,m,CY9,LK(lw=5.2)); d=m.decals[0]; kf=CY9.F/((V(d['o'])-CY9.p)@CY9.f)*1.24; fcp=lambda x,y,z=14:CY9.pr(V(d['o'])+V(d['R'])@V(x,y,z)*1.24)[0]; fx=Fx()
    if wi<.9: [fx.ink([tuple(fcp(s_*a_,-9.4+b_)) for a_,b_ in((.4,0),(3.,.6),(6.,-1.2),(8.4,.8),(9.,3.),(7.6,3.6),(7.2,2.4))],np.array([2.,5.,5.,4.,3.,2.6,1.4])*kf*.42,CHALK) for s_ in(-1,1)]
    im=lay(im,fx); im=odtop(im,CY9); m=Mod(); lampdesk(m); o_=1-bl((g-CL)/5.); tome(m,bx,rot(10),o_,1.25,c=GRN); cat(m,dict(o=(-20,97,-146),yaw=-24,k=1.,g=g,tail=.5,face=dict(open=.55 if not 60<=g<63 else 0,look=(-.8,-.1)),hea=(-12,0,0))); im=show(im,m,CY9,LK(ground=97.3,lw=5.2)); fx=Fx()
    if o_>.5: p=CY9.pr(bx+V(14,10,0))[0]; im=glow(im,p[0],p[1],240,'#a8f0a0',.40)
    for i in range(26):
        x=-150+10.5*i-1.5*g; 
        if x<-164 or x>40: continue
        y=97.5+(13*(1-bl((x+164)/16.)) if x<-148 else 0); last=i==25; lilw(fx,CY9,(x,y,-128+7*(i%2)-10*bl((-148-x)/16.)),g,face=-1,i=i%2*2,coat='#c8343c' if i%2 else '#3a8a6a' if i%5 else '#c8a03c',carry='flag' if i==0 else 'spear' if i%3==1 else None,pose='walk')
    im=lay(im,fx); fx=Fx(); CL+4<=g<CL+12 and dusty(fx,CY9,(-158,100,-132),(g-CL-4)/9.,.7,8,3); p=CY9.pr(V(50,132,-158))[0]; im=glow(lay(im,fx),p[0],p[1],420,'#ffd084',.24); return gr(im,shake(f,CL+4,6,6))
CYA=Cam((70,128,54),(200,150,-26),50)
@shot('y10',270)
def y10(f):
    """a thin one, between two thick ones"""
    g=two(f); LO_=74; dk=g>=LO_; b1=bg('oya1',lambda c:olib(c),CYA); b0=bg('oya0',lambda c:olib(c,.55,0,1.2),CYA); im=(b0 if dk else b1).copy(); pal=PALD if dk else PALN; m=Mod(); PUL=110; Z0=-6; bx=LW-10; out=sm((g-PUL)/12.); pu=1-sm((g-22)/14.)
    # its place on the shelf, and it
    y0=142; m.box((bx+5,y0+18,Z0),np.eye(3),(8,20,15),1,BTSD,'gap','g',None,0); [m.box((bx-2,y0+17+dy,Z0+dz),np.eye(3),(11,18+dy,5.4),1.2,c,'nb',i,None,0) for i,(dz,dy,c) in enumerate(((10,2,INKR),(-10,0,LMPG)))]
    xb=bx-4-60*pu-9*out; m.box((xb,y0+16,Z0),rot(0,0,14*out),(11,16.4,2.6),.8,GLB,'eb','c',None,0); m.box((xb-1.4,y0+16,Z0),rot(0,0,14*out),(10.4,15.6,1.7),.5,CRD,'eb','p',None,0)
    if g<60: a=1-sm((g-40)/12.); q=gplace(dict(pel=(0,0,0),che=(0,0,0),hea=(0,-6,0),Rh=(-20,86,10),Lh=(20,86,10),face=dict(mouth='smirk',look=(.3,.3),brow=(.4,1.1))),xb-64,Z0-30*0+34,64); q['Lh']=tuple(lp((q['Lh']),(xb-9,y0+14,Z0+4),a)); q['Lk']='pinch'; q['Lf']=(1,.1,-.2); girl(q,m)
    elif g<LO_+26: u=(g-60)/40.; q=gplace(dict(pushpose(g,20,8,.8),Rh=(-24,100,20),Lh=(24,100,20),face=dict(mouth='smirk',look=(0,0))),xb-64-40*u,Z0+34-330*u,186); girl(q,m)
    ct=dict(o=(150,0,-96),yaw=-40,k=1.05,g=g,tail=.5,face=dict(open=.55 if g<PUL+20 else .9,look=(.9,.7) if g>=PUL else (.5,.3),pup=.5 if not dk else .85),hea=(24 if g>=PUL else 0,-18 if g>=PUL else -4,0)); 
    im=show(im,m,CYA,LK(pal=pal,lw=5.4)); fx=Fx(); sc=lambda x,y,z:CYA.pr(V(x,y,z))[0]
    # somebody is not sleepy
    if g>=PUL+16:
        t=g-PUL-16; K=CYA.F/((V(bx,y0,Z0)-CYA.p)@CYA.f)*.27; s=sc(xb-6,y0+30,Z0)
        if t<34: u=sm(t/8.); mm(fx,s[0],s[1]+(1-u)*70*K,g,K,'stand' if t<14 else 'hush',-1 if t<14 else 1)
        else: 
            u=(t-34)/70.; e=sc(LW-2,y0+36,Z0+90*u); e0=sc(LW-2,y0+36,Z0); x=s[0]+(e[0]-s[0])*min(1,u*1.6+.05); mm(fx,s[0]+(e[0]-e0[0])*1.,s[1]+(e[1]-e0[1]),g,K*(1+.5*u),'walk',1); u>.12 and sdog(fx,s[0]+(e[0]-e0[0])-66*K-20,s[1]+(e[1]-e0[1]),g,K*.9,1,CHALK); u>.12 and fx.ink([(s[0]+(e[0]-e0[0])-8*K,s[1]+(e[1]-e0[1])-44*K),(s[0]+(e[0]-e0[0])-26*K-10,s[1]+(e[1]-e0[1])-34*K),(s[0]+(e[0]-e0[0])-40*K-20,s[1]+(e[1]-e0[1])-42*K)],3.,CHALK)
    im=lay(im,fx)
    if g>=238: r=keys(g,[(238,1700.),(262,0.,'in')]); c=sc(xb-6,y0+20,Z0+40); M=np.zeros((H,W),np.uint8); r>1 and cv2.circle(M,(int(c[0]*16),int(c[1]*16)),int(r*16),255,-1,cv2.LINE_AA,4); im=(im*(M[...,None]/255.)).astype(np.uint8)
    return gr(im)
ORDO4='y1 y2 y3 y4 y5 y6 y7 y8 y9 y10'
if __name__=='__main__':
    t=0
    for n in ORDO4.split(): print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
