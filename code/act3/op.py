"""Packed Lunch: how every episode starts. Twenty seconds, 144 beats a minute, ten pictures to the beat"""
from ep6 import *
import ep2
from cast2 import TIN as TINM
CPOSE,pg4=ep2.CPOSE,ep2.pg4
E9={}
def shot9(name,n):
    def d(fn): E9[name]=(n,fn); SH[name]=(n,fn); return fn
    return d
SUN=('#fff0a8','#f7b23c','#d9702c')
@shot9('o1',44)
def o1(f):
    """shut it. go"""
    g=two(f); cam=Cam((0,150,120),(0,92,30),40,roll=-2); im=bgk('o1',kitchen,cam); m=Mod(); counter(m,34,0,150,86); hopy=keys(g,[(0,0),(10,0),(12,-1),(15,16,'out'),(20,0,'in'),(24,0)]); z=keys(g,[(24,36),(28,30,'io'),(40,112,'in')]); y=keys(g,[(28,86.5),(40,122,'in')]); lid=keys(g,[(0,96),(7,100,'io'),(10,0,'in'),(15,30,'out'),(20,0,'in')]); R_=rot(0,keys(g,[(28,0),(40,62,'in')]),keys(g,[(10,0),(15,-14,'out'),(20,0,'in')])); lunchtin(m,V(0,y+hopy,z),R_,lid,(1,1,1,1) if lid>12 else (0,0,0,0),1.15)
    if g<16: hy=keys(g,[(0,150),(6,158,'io'),(10,104,'in'),(16,150,'io')]); ghand(m,V(6,hy,48),'open') if 0 else gran(GR(root=(0,96,-20),che=(0,14,0),hea=(0,22,0),Lh=(16,hy,34),Lf=(-.3,-.2,.9),Lp=(0,-1,0),Lk='open',Rh=(-40,92,26),face=dict(smile=1.1,lens=1)),m)
    else: gran(GR(root=(0,96,-20),che=(0,keys(g,[(16,14),(24,4,'io'),(32,18,'in')]),0),hea=(0,14,0),Rh=(-24,96,min(z-4,60)),Lh=(24,96,min(z-4,60)),Rf=(0,.2,1),Lf=(0,.2,1),Rk='open',Lk='open',face=dict(smile=1.2,lens=1)),m)
    im=show(im,m,cam,klook(lw=5.)); fx=Fx(); c=cam.pr(V(0,100,40))[0]
    if 10<=g<14: ploing(fx,c[0],c[1],210,14,12)
    if g>=30: rays(fx,c[0],c[1],g,30,300,1700,'#fff0dc',(3,12),a=170)
    return grade(lay(im,fx),shake(f,10,14,8,2),vig=.24)
def pr(f): return dict(runc(f,12),tin=1,face=dict(open=.9,mouth='grins',brow=(-1.2,.8)))
@shot9('o2',60)
def o2(f):
    """late"""
    g=f; zc=60+15*f; cam=Cam((60-90*E_('io',f/60.),44,zc+190),(0,86,zc),46,roll=5-9*f/60.); im=street(cam); m=Mod(); p=place(pr(g),0,60+15*g,0); boy(loose('o2',lambda x:place(pr(x),0,60+15*x,0),62,wind=(0,20,-360),d=(.1,.2,-1))(p,g),m); im=show(im,m,cam,LK(lw=5.)); fx=Fx(); rays(fx,W/2,H*.42,f//2,20,760,1700,'#ffe9cf',(2,9),a=120); return grade(lay(im,fx),((f%4-1.5)*2,0))
@shot9('o3',24)
def o3(f):
    """what is it today"""
    g=two(f); cam=Cam((0,96,104),(0,102,0),44,roll=-3); im=cv2.GaussianBlur(bgof('o3',Cam((0,70,300),(0,190,-300),50,roll=-3)),(0,0),4.5); m=Mod(); lid=keys(g,[(0,2),(4,2),(10,84,'out')]); k=E_('out',(g-5)/5.); p=dict(root=(0,72,0),che=(0,6,0),hea=(0,keys(g,[(0,12),(10,4,'out')]),0),Rh=(-17,70,38),Lh=(17,70,38),Rf=(.5,.2,.8),Lf=(-.5,.2,.8),Rk='claw',Lk='claw',tin=0,face=dict(open=.6,mouth='flat',brow=(.2,.4),look=(0,-1)) if g<8 else dict(open=1.,wide=.8,mouth='schrei' if g>=14 else 'o',brow=(1.,1.6),look=(0,-1))); boy(p,m); lunchtin(m,(0,60,42),rot(0,0,0),lid,(0,0,0,0),.86); im=show(im,m,cam,look((0,-.7,.8),lw=5.4,rim=RIM,ground=None) if g>=6 else LK(lw=5.4,ground=None)); c=cam.pr(V(0,72,40))[0]
    if g>=5: im=glow(im,c[0],c[1],700,'#ffe9a0',.75*k); fx=Fx(); rays(fx,c[0],c[1],g,22,120,1500,'#fff6c8',(4,18),a=150); im=lay(im,fx)
    if g>=20: im=cv2.addWeighted(im,1-(g-19)/6.,np.full_like(im,255),(g-19)/6.,0)
    return grade(im)
def flash_form(name,cols,make,cam,n=18,yoff=60):
    def fn(f):
        g=f; im=hot(g,cols,spin=2.6); fx=Fx(); c0=cam.pr(V(0,yoff,0))[0]; rays(fx,c0[0],c0[1],g//2,34,380,1700,cols[0],(4,18),a=170); im=lay(im,fx); k=E_('back',min(1,g/7.)); mm=make(g,k)
        if g<3: cel,T,O=draw(mm,cam,look(ground=None),lines=False); return over(im,sil(cel,'#fffdf0',(cols[1],5)))
        im=show(im,mm,cam,look((-.5,.72,.55),lw=5.,rim=((.5,.3,-.8),.62,cols[0],.8),ground=None)); return grade(im,shake(f,3,16,7,3),vig=.2)
    E9[name]=(n,fn); SH[name]=(n,fn)
C1=Cam((-30,50,250),(4,104,0),50,roll=-6)
flash_form('q1',('#e2ffb0','#7fbf4c','#2f6a4a'),lambda g,k:celery(P(CPOSE,root=(0,78+26*k,0),Rh=(-30-30*(1-k),130+56*k,14)))[0],C1,yoff=90)
flash_form('q2',('#fffbe8','#f2c063','#a8623e'),lambda g,k:egg(P(pg4(9+0*g),root=(0,74-12*k,0),rot=(-14+8*math.sin(g*.5),0,14*math.sin(g*.45)),face=dict(mouth='smile',open=1.,brow=(.2,.4))))[0],Cam((26,40,215),(-2,60,0),44,roll=5),yoff=60)
flash_form('q3',('#ffd45a','#f0672a','#8e1e34'),lambda g,k:chilli(P(HP,root=(0,60+24*k,0)))[0],Cam((-34,46,240),(4,106,0),52,roll=-5),yoff=96)
flash_form('q4',('#d8ffb0','#8f7ac8','#46306e'),lambda g,k:leftover(P(LFD,jsq=.7+.3*k+.06*math.sin(g*.9),claw=(-50,60+34*k,24),clop=.2+.6*(g//5%2),noo=(50,50+22*k,24),nf=g,face=dict(mouth='schrei',open=1.,wide=.6,brow=(1.2,1.4))))[0],Cam((24,48,205),(0,66,0),46,roll=5),yoff=60)
flash_form('q5',('#fff0b8','#f58a3a','#a8283a'),lambda g,k:soupboy(dict(hd=(0,40+34*k,2),R=(-6,-6,4),ra=V(-46,70+34*k,16),la=V(46,58+20*k,24),f=g,face=dict(mouth='grins',open=.8,brow=(-1.6,.9))))[0],Cam((-22,50,205),(0,58,0),46,roll=-5),yoff=56)
# ------------------------------------------------ and who is waiting outside
@shot9('o5',64)
def o5(f):
    """they were hungry too"""
    g=two(f); w=g*.262; cam=Cam((14,15,330),(0,148,-60),56,roll=-3+3*f/64.); im=bgof('o5',cam); mk=maw(W/2+60+30*math.sin(g*.15),300,1.16,.5+.5*math.sin(g*.4)); im=im.copy(); P_=SW.pts(mk); P2=np.concatenate([P_,P_+[17,21]]); Swarm(len(P2),8).draw(im,P2,g,7.,8.,fill=mk,fa=.82); im=pup(im,W/2+60+30*math.sin(g*.15),300-243+91,1.35,g); m=Mod(); zz=-150+g*1.6; b=abs(math.sin(w))
    skip(P(ep2.S5S,root=(30,150+7*b,zz),rot=(0,3,3*math.sin(w)),Rh=(-126,54+12*math.sin(w),zz+100),Lh=(186,54-12*math.sin(w),zz+100),Ra=(-30,14+34*max(0,math.sin(w)),zz-10+30*math.cos(w)),La=(90,14+34*max(0,-math.sin(w)),zz-10-30*math.cos(w)),lid=10+10*abs(math.sin(w)),frown=30),m)
    s=march(g,24); p=place(dict(root=(0,72,0),che=(4*math.sin(w),4,0),hea=(8,-2,0),Ra=tuple(V(s['Ra'])*(1,.6,1)),La=tuple(V(s['La'])*(1,.6,1)),Rh=(-28,74,20*math.sin(w)),Lh=(28,74,-20*math.sin(w)),Rk='fist',Lk='fist',face=dict(mouth='grins',open=.8,brow=(-1.6,.8))),-128,zz+130,12); rob(m,p)
    im=show(im,m,cam,LK(lw=5.)); fx=Fx()
    for i in range(3):
        b_=i*24+(4 if i else 0); Puff(40,3,zz+20,8,16,150,.3,10,seed=400+i,born=b_).draw(fx,cam,g) if b_>0 else None
    return grade(lay(im,fx),shake(f%24,4,9,7,1))
import shots as _S
_s7,_s10=_S.s7,_S.s10
@shot9('o6',46)
def o6(f):
    """no"""
    if f<26: return _s7(f+4)
    im=_s10(f-26)
    if f>=40: im=cv2.addWeighted(im,max(0,1-(f-39)/6.),np.full_like(im,255),min(1,(f-39)/6.),0)
    return im
# ------------------------------------------------ the name, cut out of paper with her kitchen scissors
GL=dict(P=([(0,0),(0,10),(5.4,10),(7.2,8.6),(7.4,6.2),(6,4.2),(3,4),(3,0)],[(2.9,8),(4.6,7.9),(4.6,6),(2.9,6)]),A=([(0,0),(2.6,10),(5.6,10),(8.2,0),(5.3,0),(4.9,1.9),(3.2,1.9),(2.9,0)],[(3.6,3.9),(4.6,3.9),(4.1,6.9)]),C=([(7.2,6.8),(4.9,6.4),(4.2,7.7),(3.1,7.2),(2.8,4.9),(3.2,2.6),(4.3,2.3),(5,3.7),(7.3,3.2),(6.6,.9),(4,-.2),(1.2,.8),(0,4),(.2,7.4),(1.8,9.8),(4.4,10.3),(6.6,9.2)],),K=([(0,0),(0,10),(2.8,10),(2.8,6.4),(4.9,10),(8,10),(5,5.4),(8.2,0),(5,0),(2.8,3.9),(2.8,0)],),E=([(0,0),(0,10),(6.6,10),(6.4,7.7),(2.8,7.6),(2.8,6.2),(5.6,6.2),(5.5,4),(2.8,4),(2.8,2.4),(6.7,2.3),(6.7,0)],),D=([(0,0),(0,10),(4,10),(6.7,8.4),(7.5,5),(6.7,1.7),(4,0)],[(2.8,2.3),(2.8,7.7),(4,7.3),(4.6,5),(4,2.7)]),L=([(0,0),(0,10),(2.9,10),(2.9,2.5),(6.4,2.5),(6.4,0)],),U=([(0,10),(2.8,10),(2.8,3.6),(3.7,2.4),(4.7,3.6),(4.7,10),(7.5,10),(7.5,3),(6.2,.4),(3.7,-.3),(1.3,.4),(0,3)],),N=([(0,0),(0,10),(2.7,10),(5,5),(5,10),(7.7,10),(7.7,0),(5.2,0),(2.7,5.2),(2.7,0)],),H=([(0,0),(0,10),(2.8,10),(2.8,6.3),(4.8,6.3),(4.8,10),(7.6,10),(7.6,0),(4.8,0),(4.8,3.9),(2.8,3.9),(2.8,0)],))
def letter(fx,ch,x,y,s,r,c,back,k=1.):
    """k: how far it has landed"""
    sc=s*(1+1.5*(1-k)); a=math.radians(r+(1-k)*24); P_=GL[ch]; w_=max(p[0] for p in P_[0]); T=lambda p,d=(0,0):(x+((p[0]-w_/2)*math.cos(a)-(-(p[1]-5))*math.sin(a))*sc+d[0],y+((p[0]-w_/2)*math.sin(a)+(-(p[1]-5))*math.cos(a))*sc+d[1])
    O=[T(p) for p in P_[0]]; al=int(255*min(1,k*1.6)); import skia as sk
    def grow(Q,o): ct=np.mean(Q,0); return Q
    pa=sk.Path(); pa.addPoly([sk.Point(*p) for p in O],True); cn=fx.L.cv if hasattr(fx,'L') and hasattr(fx.L,'cv') else None
    return O,[T(p) for p in P_[1]] if len(P_)>1 else None
def word(im,txt,x0,y0,s,cols,back,ts,g,seed=1):
    """letters land one after the other"""
    import skia as sk
    a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy(); sf=sk.Surface(a,colorType=sk.kRGBA_8888_ColorType); cn=sf.getCanvas(); r=random.Random(seed); x=x0; col_=lambda c,al=255:sk.Color(*[int(c[i:i+2],16) for i in(1,3,5)],al)
    for i,ch in enumerate(txt):
        w_=max(p[0] for p in GL[ch][0])*s; an=r.uniform(-5,5); dy=r.uniform(-.5,.5)*s; q=g-ts[i]
        if q>=0:
            k=E_('back',min(1,q/5.)); O,I=letter(None,ch,x+w_/2,y0+dy,s,an,None,None,min(1.,k) if q<5 else 1.); pt=sk.Path(); pt.addPoly([sk.Point(*p) for p in O],True); 
            if I: pt.addPoly([sk.Point(*p) for p in I],True); pt.setFillType(sk.PathFillType.kEvenOdd)
            st=lambda w,c,al=255:sk.Paint(Color=col_(c,al),AntiAlias=True,Style=sk.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=sk.Paint.kRound_Join); fl=lambda c,al=255:sk.Paint(Color=col_(c,al),AntiAlias=True)
            cn.save(); cn.translate(s*.55,s*.75); cn.drawPath(pt,st(s*1.5,'#2a1430',150)); cn.drawPath(pt,fl('#2a1430',150)); cn.restore(); cn.drawPath(pt,st(s*1.5,'#1c1424')); cn.save(); cn.translate(s*.18,s*.62); cn.drawPath(pt,st(s*1.0,'#1c1424')); cn.drawPath(pt,fl('#1c1424')); cn.restore(); cn.drawPath(pt,st(s*.62,'#1c1424')); cn.drawPath(pt,fl(cols[i%len(cols)])); cn.save(); cn.clipPath(pt,sk.ClipOp.kIntersect,True); cn.drawRect(sk.Rect.MakeLTRB(x-s*3,y0+dy-s*.2,x+w_+s*3,y0+s*9),fl('#1c1424',34)); cn.restore()
        x+=w_+s*1.25
    sf.flushAndSubmit(); return np.ascontiguousarray(a[:,:,:3])
def wlen(txt,s): return sum(max(p[0] for p in GL[c][0])*s+s*1.25 for c in txt)-s*1.25
@shot9('o7',150)
def o7(f):
    """packed lunch"""
    g=two(f); cam=Cam((0,96,330),(0,98,0),46); im=hot(g,SUN,spin=.9,cy=H*.62); m=Mod(); jump=lambda t0:(E_('back',min(1,max(0,(g-t0)/8.)))); by=lambda i:2.4*abs(math.sin((g+i*3)*math.pi/20)); Y=lambda t0,i:-150*(1-jump(t0))+(by(i) if g>t0+10 else 0)
    # the tin, as big as a stage
    ty=keys(g,[(0,-120),(6,0,'back')]); m.box((0,42+ty,46),np.eye(3),(150,46,30),9,TINM,'T','b',None,0); m.box((0,92+ty,46),np.eye(3),(152,5,32),4,TINM,'T','l',None,0); m.box((0,90+ty,79),np.eye(3),(13,9,3),2,KNOB,'T','c',None,0)
    if g>=6: celery(P(CPOSE,root=(-150,104+Y(8,0),-34),Rh=(-172,190+Y(8,0),-20),Lh=(-126,118+Y(8,0),-20),Ra=(-160,8,-34),La=(-136,8,-34)),m); chilli(P(HP,root=(-88,100+Y(12,1),-60),Rh=(-140,114+Y(12,1),-30),Lh=(-44,176+Y(12,1),-40),Ra=(-100,16,-60),La=(-70,16,-60)),m); egg(dict(root=(100,104+Y(16,2),-46),rot=(-10,0,6*math.sin(g*.31)),Rh=(50,120+Y(16,2),-36),Lh=(150,140+Y(16,2),-36),Rf=(-.5,.7,.3),Lf=(.5,.7,.3),Ra=(80,40,-46),La=(104,40,-46),face=dict(mouth='smile',open=1.,brow=(.2,.4))),m)
    if g>=18: y=Y(20,3); soupboy(dict(o=(170,52+y,-20),hd=(170,122+y,-16),pud=0,R=(-10,-4,0),ra=V(134,130+y,-6),la=V(204,150+y+5*math.sin(g*.6),-6),f=g,face=dict(mouth='grins',open=.8,brow=(-1.4,.9))),m)
    if g>=22: y=Y(24,4); boy(dict(root=(0,112+y,34),pel=(0,-4,0),che=(0,0,4*math.sin(g*.31)),hea=keys(g,[(0,(0,-4,0)),(104,(0,-4,0)),(110,(24,-2,8),'snap'),(150,(24,-2,8))]),Ra=(-14,100+y*0,84),La=(14,100+y*0,84),Rkn=(-.3,.8,1),Lkn=(.3,.8,1),Rh=(-34,102+y,52),Lh=(34,102+y,52),Rf=(-.4,-.6,.6),Lf=(.4,-.6,.6),Rk='relax',Lk='relax',tin=0,Rft=(-14,0,0),Lft=(14,0,0),face=keys(g,[(0,dict(open=.9,mouth='grins',brow=(-1.2,.8))),(108,dict(open=1.,mouth='grins',brow=(-.4,1.2),look=(1.,0)),'snap'),(126,dict(eyes='froh',mouth='grins',rot=1),'snap')])),m)
    if g>=100: y=-90*(1-E_('back',min(1,(g-100)/9.))); gran(GR(root=(50,118+y,8),che=(-24,6,0),hea=(-34,4,-6),Rh=(20,150+y,34) if g<126 else (14,176+y+5*math.sin(g*1.2),34),Lh=(80,124+y,30),Rf=(-.6,.4,.4),Rk='open',Rp=(0,-1,0),face=dict(smile=1.2,lens=1)),m)
    im=show(im,m,cam,look((-.4,.7,.6),lw=4.8,rim=((.3,.5,-.8),.64,'#fff0a8',.7),ground=None)); s1=22.; s2=22.; w1,w2=wlen('PACKED',s1),wlen('LUNCH',s2); 
    if g>=36: im=word(im,'PACKED',W/2-w1/2-96,H-372,s1,('#fff6e2',),None,[36+i*3 for i in range(6)],g,3); im=word(im,'LUNCH',W/2-w2/2+110,H-158,s2,('#e2452f','#f7a92c','#5aa84c','#e2452f','#3f8f8a'),None,[56+i*3 for i in range(5)],g,5)
    sh_=(0,0)
    for t in [36+i*3 for i in range(6)]+[56+i*3 for i in range(5)]:
        q=shake(f,t+4,6,4,t); sh_=(sh_[0]+q[0],sh_[1]+q[1])
    fin=grade(im,sh_,vig=.16)
    if f<4: fin=cv2.addWeighted(fin,.25+f*.18,np.full_like(fin,255),.75-f*.18,0)
    return fin
ORDER9='o1 o2 o3 q1 q2 q3 q4 q5 o5 o6 o7'.split()
for n,(a,b) in E9.items(): SH[n]=(a,b)
if __name__=='__main__':
    t=0
    for n in ORDER9: print(n,t,SH[n][0],end=' | '); t+=SH[n][0]
    print(t,t/24)
