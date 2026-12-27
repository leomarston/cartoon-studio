"""FIVE O'CLOCK SHADOW b: after it"""
from fsb import *
from fsb import _pc
from fsp1 import case9,hat9,frm
G5=GY5
def step9(X):
    """how high the ground of the wall is there: the steps in the lane"""
    if 2700<=X<3440: n=int((X-2700)//123.4); return -78.*(n+1) if 0 else 0
    return 0
def fold9(c,A):
    if c.pk: return A
    """the wall isn't flat everywhere. the shadow is on a sheet as big as the picture, and gets moved about"""
    xs=np.arange(W,dtype=np.float32); wx=(xs-960)/c.z+c.x; dy=np.zeros(W,np.float32); dx=np.zeros(W,np.float32)
    a=(wx>1500)&(wx<2700); dy[a]+=16                              # the house stands further forward
    b=wx>=4700; dy[b]+=12*np.sin(wx[b]*.045)+7*np.sin(wx[b]*.11); 
    mx=np.repeat((xs+dx*c.z)[None],H,0); my=np.arange(H,dtype=np.float32)[:,None]-(dy*c.z)[None]; return cv2.remap(A,mx,my,cv2.INTER_LINEAR)
KYS=((-200,.54),(1470,.54),(1570,1.10),(2620,1.10),(2730,.16),(3380,.50),(3490,.93),(4620,.93),(4740,.44),(9000,.44))
def kyf(X): return gl(X,*KYS,two=False)
class C(C):
    pk=0
def shade9(c,fn,X,yg=G5,K=.56,a=.60,kx=1.,al=None,up=0.,ky=1.):
    """on whatever there is"""
    q=K/KS; M_=aff(c,X,yg+up,q*kx,q*ky)
    def f(G):
        s=Sheet(); s.lw=.85; fn(s); s.c=None; A=cv2.warpAffine(np.ascontiguousarray(s.a[:,:,3]),np.float32(M_),(W,H),flags=cv2.INTER_LINEAR); A=fold9(c,A); 
        if al is not None: A=cv2.multiply(A,al,scale=1/255.)
        x,y,w,h=cv2.boundingRect((A>2).astype(np.uint8))
        if w<2 or h<2: return G
        q=A[y:y+h,x:x+w].astype(np.uint16); k=np.stack([256-((q*int(a*(255-cc)))//255) for cc in SHC_],-1); o=G.copy(); o[y:y+h,x:x+w]=((G[y:y+h,x:x+w].astype(np.uint16)*k)>>8).astype(np.uint8); return o
    return fs_cast.g_(f)
def shadeU(c,U,K,al=None,a=.60,yg=G5,fold=None):
    """many, and where they meet it isn't darker"""
    def f(G):
        A=None
        for u in U:
            fn,X=u[:2]; o=u[2] if len(u)>2 else {}
            q=K/o.get('ks',KS); s=Sheet(); s.lw=.85; fn(s); s.c=None; B=cv2.warpAffine(np.ascontiguousarray(s.a[:,:,3]),np.float32(aff(c,X,yg+o.get('up',0),q*o.get('kx',1.),q*o.get('ky',1.),q*o.get('ln',0.))),(W,H),flags=cv2.INTER_LINEAR); A=B if A is None else cv2.max(A,B)
        if fold: A=fold(c,A)
        if al is not None: A=cv2.multiply(A,al,scale=1/255.)
        x,y,w,h=cv2.boundingRect((A>2).astype(np.uint8))
        if w<2 or h<2: return G
        p=A[y:y+h,x:x+w].astype(np.uint16); k=np.stack([256-((p*int(a*(255-cc)))//255) for cc in SHC_],-1); o=G.copy(); o[y:y+h,x:x+w]=((G[y:y+h,x:x+w].astype(np.uint16)*k)>>8).astype(np.uint8); return o
    return fs_cast.g_(f)
def walls(c,pl='lane'):
    A=alp(c,pl).copy(); y=int(max(0,min(H,round(c.p(0,G5+8)[1])))); A[y:]=0; return A
def runs(i,per=13,hat=True,cs=True,lean=9,look=0):
    """the other one, running with its suitcase"""
    f_,dy=_pc.wk(i,per,120,74); sw=math.sin(i*2*math.pi/per); M_=Mo(960,1000,KS,lean,1,dy*.8+30*abs(math.cos(i*2*math.pi/per))*-1)
    m=pose(P(MH),hs(M_,-150-50*sw,-230,120,'fist',-1),hs(M_,70+110*sw,-330-60*abs(sw),-40,'fist',1)); m['head']['r']=m['head'].get('r',0)-8
    def f(s):
        mm(s,M_.x,M_.y,M_.k,1,m,f_,M_.r,dy=M_.dy); 
        if hat: hx,hy=u9(M_,-6,-640); hat9(s,hx-12*abs(sw),hy-16*abs(sw)*KU,.84*KU,-4)
        if cs: X,Y=u9(M_,-150-50*sw,-230); case9(s,X,Y+94*KU,.72*KU,0,14*sw)
    return f
def swim(M_,i,m,per=26):
    """through the air, breaststroke"""
    u=(i%per)/float(per); k=S(u/.45) if u<.45 else 1-S((u-.45)/.55); a=k; m=pose(m,hs(M_,-60-180*a,-520+190*a,-90-60*a,'open',-1),hs(M_,60+180*a,-520+190*a,-90+60*a,'open',1)); f_=((820-70*(1-a),1085-60*(1-a),0),(980+70*(1-a),1085-60*(1-a),0)); return him9(M_,m,f_,dy=0)
def b1():
    """up hill and down dale: it knows every wall in the street"""
    d=404; V=13.6; K=.44
    def f(i):
        xs=900+V*i+40*math.sin(i*.03); c=C(max(1064.,min(6040,xs-600)),730,.86); G=c.bg('skya',.1,-200,-160,1.2); c.cut(G,'lane',1.,0,0,1.); L=[]
        al=walls(c); ky=kyf(xs); L.append(shade9(c,runs(i),xs,al=al,ky=ky,kx=max(.4,ky**.55),up=-0*ky))
        # him, swimming, and her on the string
        mx=xs-690-40*math.sin(i*.05); my=G5-470+26*math.sin(i*.09); M_=Mo(mx,my+230*.9,K,0,1); M_.r=74+5*math.sin(i*.24); 
        cx_,cy_=mx,my; rr=math.radians(M_.r); M_.x=cx_-math.sin(rr)*230*K/.5; M_.y=cy_+math.cos(rr)*230*K/.5
        m=P(MH,eyes=ey(.9,-.5,.1),x=T(i,(0,dict(m='tight')),(90,dict(m='grin',br=(0,-14))),(200,dict(m='tight')),(270,dict(m='grin',br=(0,-14))))); m['head']['r']=m['head'].get('r',0)-44; m=blink(i,m,60,170,300); 
        nx=mx-560+20*math.sin(i*.11); hp=0.
        for a,b in((2680,3480),): 
            if a<nx<b: hp=300*math.sin(math.pi*(nx-a)/(b-a))                 # over the steps
        ny=G5+150-hp-abs(8*math.sin(i*.9))*(hp<1); r=0 if hp<1 else -26*math.cos(math.pi*(nx-2680)/800.); n=blink(i,nn(eyes=T(i,(0,dict(px=.8,py=-.2,up=.35)),(140,dict(px=.0,py=.0,up=.4)),(170,dict(px=.8,py=-.2,up=.3)),(230,dict(px=.8,py=.0,up=.0)),(300,dict(px=.0,py=.0,up=.45))),mouth='shut'),100,250); S_=Sn(nx,ny,.42,r,-1); hold=(nx+74,ny-140); nm=P(n,af=S_.h(hold[0],hold[1],-20,'fist','af',1,30))
        so=M_.tip(m)
        def BK(s): sn(s,nm,nx,ny,.42,-1,r,cosy_=False,sh=False); hp<1 and [s.ell(nx-120-26*q-(i*7%26),ny-6-7*q,13+5*q,11+4*q,'#efd9a8',5) for q in range(3)]
        def FG(s): swim(M_,i,m)(s); s.line([hold,((hold[0]+so[0])/2,(hold[1]+so[1])/2+14),so],7,0,0); s.line([hold,((hold[0]+so[0])/2,(hold[1]+so[1])/2+14),so],3,0,0,c='#f4e6c8')
        L.append(shad(lambda s:sn(s,n,960,1000,KS,-1,cosy_=False,sh=False),aff(c,nx,G5+150,.52*.8/KS,-.14*.8/KS,.9*.8/KS),.5*(1 if hp<1 else .8)))
        return pic(G,*L,c.L(BK),c.L(FG),vign(.16))
    return d,f
# ------------------------------------------------------------------ the park
def dial9(s,x,y,k=1.):
    with s.at(x,y,0,k): s.shape([(-70,0,1),(70,0,1),(58,-24,1),(-58,-24,1)],'#d8d0be',8); s.shape([(-34,-24,1),(34,-24,1),(26,-230,1),(-26,-230,1)],'#d8d0be',8); s.shape([(-96,-236),(0,-262),(96,-236),(0,-214)],'#e8e0cc',8); s.shape([(-10,-240,1),(44,-238,1),(40,-300,1)],'#b89a4a',7)
def tree9(s,x,y,k=1.,lv=1,sw=0.):
    """bare, but for five leaves"""
    b='#7a5a44'
    with s.at(x,y,sw,k):
        s.limb([(-6,-420),(-70,-540),(-150,-600),(-190,-690)],[56,42,30,14],b,8.5); s.limb([(10,-440),(90,-540),(130,-650),(210,-700)],[56,42,28,12],b,8.5); s.limb([(-90,-560),(-70,-650),(-96,-730)],[28,20,9],b,8); s.limb([(112,-590),(80,-690),(100,-760)],[26,18,9],b,8)
        s.shape([(-84,6),(-50,-40),(-40,-200),(-44,-430),(-10,-480),(44,-430),(40,-200),(52,-40),(90,6),(30,-6),(0,8),(-34,-6)],b,9); [s.line([(q,-90-60*j),(q+4,-130-60*j)],5,1,1,c='#543a2a') for j,q in enumerate((-12,14,-6,10))]
        if lv: [s.shape([(a-15,b_),(a,b_-13),(a+17,b_-2),(a+2,b_+12)],c_,6) for a,b_,c_ in((-196,-706,'#e8923a'),(216,-712,'#d9603a'),(96,-776,'#e8b04a'),(-98,-746,'#d9603a'),(150,-660,'#e8923a'))]
def ped9(s,x,y,k=1.): 
    with s.at(x,y,0,k): s.shape([(-130,0,1),(130,0,1),(120,-34,1),(-120,-34,1)],'#cfc8ba',8.5); s.shape([(-100,-34,1),(100,-34,1),(92,-220,1),(-92,-220,1)],'#ddd6c8',8.5); s.shape([(-116,-220,1),(116,-220,1),(116,-250,1),(-116,-250,1)],'#cfc8ba',8.5); s.shape([(-46,-160,1),(46,-160,1),(44,-90,1),(-44,-90,1)],'#c0b8a8',6)
def stat9(s,x,y,k=1.):
    """a gentleman who pointed at something once"""
    st='#c4beb0'; ped9(s,x,y,k)
    with s.at(x,y-250*k,0,k):
        for q in(-34,30): s.limb([(q,-120),(q,-60),(q,-14)],[50,44,42],st,8.5); s.shape([(q-26,-22),(q+34,-22),(q+44,0,1),(q-28,0,1)],st,8)
        s.shape([(-74,-110),(-88,-200),(-56,-300),(0,-320),(56,-300),(84,-200),(70,-110),(0,-96)],st,9); s.limb([(40,-280),(110,-300),(190,-340)],[50,42,38],st,8.5); s.shape([(180,-362),(212,-366),(262,-388),(262,-372),(216,-340),(190,-326)],st,7.5); s.limb([(-54,-270),(-104,-220),(-70,-160)],[48,42,38],st,8.5)
        s.shape([(-44,-330),(-50,-400),(0,-432),(48,-400),(66,-372),(46,-330)],st,8.5); s.shape([(-84,-414),(0,-400),(84,-414),(60,-430),(-60,-430)],st,8); s.shape([(-50,-426,1),(50,-426,1),(54,-520,1),(-54,-520,1)],st,8.5); s.line([(20,-388),(30,-386)],8,1,1); s.shape([(6,-362),(40,-370),(70,-352),(36,-344)],'#aaa294',6); s.line([(0,-290),(4,-130)],5,1,1)
def b1b():
    """it's in there somewhere"""
    d=424; HID,IN_,STP,LK,US,ON,SC,FZ,ON2,TP1,TP2,ST2,PT,RN=40,40,96,122,146,176,196,214,236,244,262,316,342,372; TX,SX,DX_=1160,2330,470; K=.44; TY,OF2=G5+66,360
    def f(i):
        c=C(gl(i,(0,1240),(ON2,1330),(ST2,1980),(d,2060)),gl(i,(0,770),(d,770)),gl(i,(0,.84),(ST2,.88),(d,.88))); G=c.bg('skya',.1,-400,-160,1.2); c.cut(G,'park',1.,0,0,1.); c.pk=1; al=walls(c,'park'); L=[]
        ob=lambda fn,x,k:(lambda s:fn(s,960,1000,KU*k),x); U=[]
        U.append(ob(dial9,DX_+OF2*.9,1.1))
        # it
        M_=lambda x=0,y=0,r=0:Mo(960+x,1000+y,KS,r,1)
        kx_=.62; ky_=.44; XT,XS=TX+OF2,SX+OF2
        def tw(s): tree9(s,960,1000,KU*1.0,0)
        def pose_(s):
            if i<HID:                                          # comes in, stops
                pass
            sc=sm9_(i,SC,FZ,4.); m=pose(P(MH),hs(M_(),-190,-560,-130,'open',-1,-50),hs(M_(),190-170*sc,-560+150*sc+10*math.sin(i*1.4)*sc,-50 if sc<.5 else 200,'open',1,-50)); mm(s,960,1000,KS,1,m,((880,1085),(930,1085)),0); hx,hy=u9(M_(),-6,-640); hat9(s,hx,hy,.84*KU,-6)
        if i<HID-8: xs=-160+(XT+160)*S(i/float(HID-8)); U.append((runs(i),xs))
        T_in=HID-8<=i<TP1
        if T_in:
            q=(i-HID+8); jx=0 if q>8 else 0; U.append((lambda s:(tw(s),pose_(s) if q>=3 else runs(HID-8,cs=False)(s)),XT))
        else: L.append(ob(tree9,XT,1.0) if 0 else shade9(c,tw,XT,al=al,K=.5))
        # behind their backs, on tiptoe, to the next
        if TP1<=i<ST2-14:
            w=i-TP1; u=S(w/float(ST2-14-TP1)); f_,dy=_pc.wk(w,12,70,90); m=pose(P(MH),hs(M_(),-150,-520+20*math.sin(w*.6),-130,'open',-1),hs(M_(),150,-520-20*math.sin(w*.6),-50,'open',1)); U.append((lambda s:(mm(s,960,1000,KS,1,m,f_,7,dy=dy),hat9(s,u9(M_(r=7),-6,-640)[0],u9(M_(r=7),-6,-640)[1],.84*KU,-4),case9(s,960-70*KU,1000-140*KU,.62*KU,0,4*math.sin(w*.6))),XT+(XS-XT)*u))
        on_=ST2-14<=i<RN
        KV=.5
        def SG(s):
            if on_:
                ped9(s,960,1000,1.); N9=Mo(960,1000-250*1.,KV*.74,0,1); tip=sm9_(i,PT+6,RN-2,6.); m=pose(P(MH),hs(N9,-96,-170,90,'fist',-1),hs(N9,250-150*tip,-470-120*tip,-20-60*tip,'point' if tip<.1 else 'open',1)); mm(s,N9.x,N9.y,N9.k,1,m,FT,0); hx,hy=u9(N9,-6,-640); hat9(s,hx+66*1.*tip,hy-60*1.*tip,.66*1.,-6+30*tip)
            else: stat9(s,960,1000,1.)
        U.append((SG,XS,dict(ks=.5)))
        if i>=RN: U.append((runs(i),XS+60+19.*(i-RN)))
        L.append(shadeU(c,U,.5,al))
        # they
        mx=gl(i,(0,-560),(IN_,-420),(STP,TX-290),(ON,TX-270),(ON2+30,SX-420),(ST2-6,SX-330),(RN,SX-320),(d,SX-260)); mv=abs(mx-gl(i-2,(0,-560),(IN_,-420),(STP,TX-290),(ON,TX-270),(ON2+30,SX-420),(ST2-6,SX-330),(RN,SX-320),(d,SX-260)))
        my=G5-330+16*math.sin(i*.09); M8=Mo(mx,my+230*K/.5,K,gl(i,(0,34),(STP-10,30),(STP+10,-4),(ON,0),(ON+12,24),(ST2-16,20),(ST2+4,-6),(d,4)),1); 
        e=T(i,(0,ey(.9,.2,.1)),(STP,ey(.3,.5,.2)),(LK,ey(.95,.2,.05)),(LK+20,ey(.8,.6,.3)),(ON,ey(.95,.0,.3)),(FZ-2,ey(-.7,.1,.1)),(ON2,ey(.95,.1,.3)),(ST2,ey(.4,.4,.4)),(PT,ey(.95,.2,.0)),(PT+16,ey(.95,.0,.0)),(RN,ey(.95,.3,.0))); x=T(i,(0,dict(m='tight')),(LK,dict(m='o',br=(8,0))),(LK+20,dict(m='tight',br=(-8,10))),(FZ-2,dict(m='tight',br=(8,-8))),(ON2,dict(m='tight')),(ST2,dict(m='tight')),(PT,dict(m='o',br=(24,0))),(PT+16,dict(m='smile',cheek=.8)),(RN,dict(m='o',br=(24,0))))
        fl=1 if not(FZ-4<=i<ON2) else -1; M8.flip=fl; e=dict(e); 
        if fl<0: e['px']=.9
        m=blink(i,P(MH,eyes=e,x=x),STP+12,ON+12,ST2+10); scr=sm9_(i,LK+16,ON,6.)
        if mv>3: fnm=swim(M8,i,m)
        else: 
            wv=sm9_(i,PT+16,RN,5.); m=pose(m,hs(M8,-150,-330+14*math.sin(i*.12),150,'open',-1),hs(M8,150-90*scr+0*wv,-330-250*scr-190*wv+14*math.sin(i*1.2)*scr,-20-60*(scr+wv)+20*math.sin(i*.8)*wv,'open',1)); fnm=him9(M8,m,((800,1085-10,0),(1000,1085-30,0)))
        nx=gl(i,(0,-900),(IN_,-760),(STP+4,TX-590),(ON+2,TX-590),(ON2+36,SX-660),(d,SX-620)); ny=G5+140; n=blink(i,nn(eyes=T(i,(0,dict(px=.8,py=-.2,up=.35)),(STP+8,dict(px=.7,py=-.5,up=.3)),(LK+6,dict(px=.8,py=-.1,up=.0)),(US,dict(px=.0,py=.0,up=.4)),(ON,dict(px=.8,py=-.2,up=.4)),(FZ,dict(px=.3,py=-.2,up=.1)),(FZ+12,dict(px=.0,py=.0,up=.5)),(ON2,dict(px=.8,py=-.1,up=.4)),(ST2+4,dict(px=.8,py=-.5,up=.2)),(PT+4,dict(px=.0,py=.0,up=.45)),(RN,dict(px=.8,py=-.1,up=.0))),mouth='shut'),STP+14,US+14,ST2+12); S_=Sn(nx,ny,.42,0,-1); hold=(nx+74,ny-140); nm=P(n,af=S_.h(hold[0],hold[1],-40,'fist','af',1,30)); so=M8.tip(m)
        L.append(shad(lambda s:sn(s,n,960,1000,KS,-1,cosy_=False,sh=False),aff(c,nx,ny,.52*.8/KS,-.14*.8/KS,.9*.8/KS),.5))
        for fn_,x_,k_ in((dial9,DX_,1.1),(tree9,TX,1.),(stat9,SX,1.)): L.append(shad(lambda s,fn_=fn_,k_=k_:fn_(s,960,1000,KU*k_),aff(c,x_,TY,.5/KS,.30*.5/KS,2.6*.5/KS),.5,clip=lambda A:_cl(A,c.p(0,G5)[1],0,None)))
        def BK(s): dial9(s,DX_,TY,1.1); tree9(s,TX,TY,1.); stat9(s,SX,TY,1.)
        def FG(s): sn(s,nm,nx,ny,.42,-1,0,cosy_=False,sh=False); fnm(s); s.line([hold,((hold[0]+so[0])/2,(hold[1]+so[1])/2+24),so],7,0,0); s.line([hold,((hold[0]+so[0])/2,(hold[1]+so[1])/2+24),so],3,0,0,c='#f4e6c8')
        return pic(G,*L,c.L(BK),c.L(FG),vign(.16))
    return d,f
from fsb import _cl
def sm9_(i,a,b,r=7.): return S((i-a)/r)*(1-S((i-b+r)/r))
SHOTS=[b1,b1b]
