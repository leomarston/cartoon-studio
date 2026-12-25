"""croc.py: the crocodile, constructed. A hood with two jaws, two lamps that are never the same size, a hose for a neck, a motor on wheels, a bag that shows what he feels. drawc(c,view,pose)"""
from fluff import *
EN_,END_,ENL_='#4FA79A','#2F7C76','#8AD0BF';HO,HOD,HOL='#4A4560','#322E45','#746D8C';RE,RED,REL='#C4473F','#8E2B35','#E27862';GU_,GUD_,GUL_='#9A93AC','#6B6482','#C6C0D2';LAM,LAMD='#FFD23F','#E9A21E';TE='#FFF6DF';MA,MAD='#4A1230','#2C0A20'
C0=dict(pos=(0,0,0),yaw=0.,head=(0,150,120),hy=0.,hp=0.,hr=0.,jaw=0.,sq=1.,look=(0,0),pup=1.,lu=(.18,.18),la=(0,0),ll=(0.,0.),on=1.,ls=(1.,1.),stalk=(0.,0.),bag=1.,bsw=(0.,0.),grin=0.,puff=0.,neck=0.,shadow=1.,lk2=None,cold=0.,refl=None)
def sup(a,h,b,e1=.75,e2=.70,up=1,n=26,m=7):
    """half of a rounded box: points on it, and its rim"""
    s=lambda v,e:np.sign(v)*abs(v)**e;P=[]
    for j in range(m+1):
        f=j/m*pi/2
        for i in range(n): t=i*2*pi/n;P.append((a*s(cos(f),e1)*s(sin(t),e2),up*h*s(sin(f),e1),b*s(cos(f),e1)*s(cos(t),e2)))
    return np.array(P)
def hull(Q): return cv2.convexHull(np.asarray(Q)[:,:2].astype(np.float32))[:,0].astype(float)
def soft(X,s): 
    Y,L=even(np.asarray(X),max(2.,3*s),True);return smooth(Y,2.2)
def disc(ctr,F,U,r,n=30): S_=np.cross(U,F);return [ctr+S_*r*cos(t)+U*r*sin(t) for t in np.linspace(0,2*pi,n,endpoint=False)]
def drawc(c,vw,p,w=4.6,shcol='#2B1B3A',sha=.35):
    q={**C0,**p};B=RY(q['yaw']);root=np.asarray(q['pos'],float);W=lambda v:root+B@np.asarray(v,float);I=Ink(c,w*max(.7,vw.s**.5),None,2);k=vw.s;pr=lambda L:np.array([vw(x) for x in L])
    H=B@RY(q['hy'])@rot((1,0,0),-q['hp'])@rot((0,0,1),-q['hr']);hc=W(q['head']);sqx=q['sq']**-.5;T=lambda v:hc+H@(np.asarray(v,float)*V(sqx,q['sq'],sqx))
    if q['shadow']:
        for ctr,rx in((W((0,0,-10)),92),(V(hc[0],0,hc[2]),112*min(1.,1.2-hc[1]/900.))): o=vw(ctr);c.drawPath(topath(np.array(ell(o[0]+10*k,o[1],rx*k,rx*k*max(.14,abs(vw.M[2][1])),36))),fillp(shcol,sha))
    A,D,b_=98.,66.,104.                                          # half width, height, half length of the hood
    # ------------------------------------------------ parts, each knows how far away it is
    def bag():
        g=q['bag'];sx,sz=q['bsw'];base=W((0,52,-26));pts=[];n=9;pf=np.interp(np.linspace(0,1,n),[0,.12,.38,.66,.88,1],[20,44,62,50,24,9])*(.62+.38*g)
        for i in range(n): t=i/(n-1);pts.append(base+B@V(sx*70*t*t,205*t*(.86+.14*g),-26*t+sz*70*t*t))
        C=[(*vw(x)[:2],r*vw.k(x)) for x,r in zip(pts,pf)]+[(*vw((pts[i]+pts[i+1])/2)[:2],(pf[i]+pf[i+1])/2*vw.k(pts[i])) for i in range(n-1)];X=smooth(blob(C,10*k),2.4)
        t0=pts[-1];tp=t0+B@V(sx*30,70,-10);tube2(c,I,vw,[t0-B@V(0,14,0),t0+B@V(0,30,-4),tp],(12,12,13),GU_,GUD_);tube2(c,I,vw,[tp+B@V(0,-6,0),tp+B@V(0,26,4),tp+B@V(0,34,34)],(19,19,17),HO,HOD,ends=(1,1))
        I.flat(X,RE);c.save();c.clipPath(topath(X),doAntiAlias=True);I.shade(X,RED,(-22*k,-20*k))
        for s_ in(-.5,.42):
            L=[vw(x+B@V(s_*r*.98*(1 if abs(cos(q['yaw']))>.5 else 1),0,r*.80)) for x,r in zip(pts,pf)];I.go(np.array(cr([(a[0],a[1]) for a in L[1:-1]],False,4)),I.w*.6,False,(.3,.3),RED)
        c.restore();I.go(X)
    def motor():
        M=[W((x,y+42,z-6)) for x,y,z in np.vstack([sup(50,40,60),sup(50,24,60,up=-1)])];X=soft(hull(pr(M)),k)
        def wheel(sg,z,r):
            ax=B@V(sg,0,0);ct=W((sg*50,r,z));d1=disc(ct+ax*7,ax,V(0,1,0),r);d0=disc(ct-ax*9,ax,V(0,1,0),r);h_=soft(hull(pr(d1+d0)),k);I.flat(h_,HOD);I.go(h_)
            if vw.n(ax)[2]>-.05: O=pr(disc(ct+ax*7,ax,V(0,1,0),r*.52));I.flat(O,'#EFE3C8');I.go(cr([(a[0],a[1]) for a in O],True,2),I.w*.7);I.flat(pr(disc(ct+ax*7,ax,V(0,1,0),r*.17)),INK)
        W_=[(1,-40,25),(-1,-40,25),(1,34,18),(-1,34,18)];far=[u for u in W_ if vw.n(B@V(u[0],0,0))[2]<0];near=[u for u in W_ if u not in far];[wheel(*u) for u in far]
        I.flat(X,GU_);c.save();c.clipPath(topath(X),doAntiAlias=True);I.shade(X,GUD_,(-15*k,-18*k));c.restore();I.go(X)
        for sg in(-1,1):
            if vw.n(B@V(sg,0,0))[2]>.2: [I.go(pr([W((sg*50,56,z)),W((sg*51,36,z-2))]),I.w*.75,False,(.2,.2)) for z in(-18,-4,10,24)]
        [wheel(*u) for u in near]
    a=W((0,48,46));e=T((0,-4,-b_*.86));dd=np.linalg.norm(e-a);sag=max(0.,170-dd)*.55
    nk=[a,a+B@V(0,6+sag*.35,34),(a+e)/2+B@V(q['neck']*60,sag*.55+10,-sag*.25),e-H@V(0,-2,34),e]
    def hose():
        Q=tube2(c,I,vw,nk,(56,50,48,50,56),HO,HOD,ends=(0,1));C=curve3(nk,40);P2=np.array([vw(x) for x in C]);d=np.gradient(P2[:,:2],axis=0);d/=np.hypot(*d.T)[:,None]+1e-6;N=np.c_[-d[:,1],d[:,0]]
        for i in range(4,len(C)-4,4): r=25*vw.k(C[i])*.97;I.go(cr([tuple(P2[i,:2]+N[i]*r),tuple(P2[i,:2]+d[i]*r*.24),tuple(P2[i,:2]-N[i]*r)],False,5),I.w*.55,False,(.1,.1),HOL)
    def head():
        J=q['jaw'];hz=V(0,-2,-b_*.80);RJ=rot((1,0,0),J*1.05);TJ=lambda v:T(hz+RJ@(np.asarray(v,float)-hz));rim=[(x,0,z) for x,y,z in sup(A,D,b_)[:26]]
        up=pr([T(v) for v in sup(A,D,b_)]);ru=pr([T((x,0,z)) for x,_,z in rim]);rl=pr([TJ((x*.95,-7,z*.97)) for x,_,z in rim]);low=pr([TJ((x*.95,y-7,z*.97)) for x,y,z in sup(A,30,b_,up=-1)])
        Fz=vw.n(H@V(0,0,1))[2];Uz=vw.n(H@V(0,1,0))[2]
        X=soft(hull(low),k);
        if J>.03:                                                # what one sees when it's open
            zz=np.array([z for _,_,z in rim]);bk=zz<b_*(.30 if J<.5 else .12);cav=soft(hull(np.vstack([ru[bk],rl[bk]])),k);I.flat(cav,MA);c.save();c.clipPath(topath(cav),doAntiAlias=True);I.flat(np.array([(a_[0]*.55+b2[0]*.45,a_[1]*.55+b2[1]*.45) for a_,b2 in zip(ru,rl)]),MAD,.8);c.restore()
            I.go(cav,I.w*.9)
            c.save();c.clipPath(topath(cav),doAntiAlias=True);c.restore()
        # lower jaw: a tray. One looks into it when it is lower than the eye
        I.flat(X,HO);c.save();c.clipPath(topath(X),doAntiAlias=True);I.shade(X,HOD,(-10*k,-13*k));c.restore();I.go(X)
        if J>.03:
            inn=soft(hull(rl),k);I.flat(inn,MA);c.save();c.clipPath(topath(inn),doAntiAlias=True);tg=pr([TJ(v) for v in[(-46,-2,-30),(-52,4,20),(-36,8,66),(0,10,80),(36,8,66),(52,4,20),(46,-2,-30)]]);t_=cr([(a_[0],a_[1]) for a_ in tg],True,6);I.flat(t_,TO);I.shade(t_,'#B8475E',(-8*k,-10*k));I.go(cr([tuple(vw(TJ((0,11,-10)))[:2]),tuple(vw(TJ((0,13,30)))[:2]),tuple(vw(TJ((0,12,62)))[:2])],False),I.w*.6,False,(.3,.4));c.restore();I.go(inn,I.w*.8)
        def tooth(f,x,z,tx,tz,ln,wd,sg):
            nrm=H@V(x/A,0,z/b_);
            P_=pr([f((x-tx*wd,0 if sg<0 else -7,z-tz*wd)),f((x*.97,sg*ln*.75 -(0 if sg<0 else 7),z*.97)),f((x+tx*wd,0 if sg<0 else -7,z+tz*wd))]);t_=[(P_[0][0],P_[0][1],0),(P_[0][0]*.45+P_[1][0]*.55,P_[0][1]*.45+P_[1][1]*.55),(P_[1][0],P_[1][1],0),(P_[2][0]*.45+P_[1][0]*.55,P_[2][1]*.45+P_[1][1]*.55),(P_[2][0],P_[2][1],0)];Y=cr(t_,True,4);I.flat(Y,TE);I.go(Y,I.w*.72);return P_[1][2]
        def row(f,sg,ln):
            R_=[];n=11
            for i in range(n):
                t=(i/(n-1)-.5)*pi*1.18;s=lambda v,e:np.sign(v)*abs(v)**e;x=A*.93*s(sin(t),.7);z=b_*.93*s(cos(t),.7);g=np.array([cos(t)*A,-sin(t)*b_]);g/=np.hypot(*g);R_.append((vw(f((x,0,z)))[2],x,z,g[0],g[1],i))
            for zz,x,z,tx,tz,i in sorted(R_): 
                if J>.03 or vw.n(H@V(x/A,0,z/b_))[2]>-.1: tooth(f,x,z,tx,tz,ln*(1.18 if i in(1,9,5) else .9),11.5,sg)
        if J>.12: row(TJ,1,24)
        # upper jaw with its lip
        rd=pr([T((x*1.02,-13,z*1.02)) for x,_,z in rim]);lip=soft(hull(np.vstack([ru,rd])),k);I.flat(lip,END_);I.go(lip,I.w*.95)
        if J>.03 and Uz<-.02: pa=soft(hull(pr([T((x*.93,-13,z*.93)) for x,_,z in rim])),k);I.flat(pa,MA);c.save();c.clipPath(topath(pa),doAntiAlias=True);I.shade(pa,MAD,(14*k,16*k));c.restore();I.go(pa,I.w*.8)
        if J>.03 or q['grin']>.03: row(lambda v:T(np.asarray(v,float)-V(0,11,0)),-1,(28 if J>.03 else 24)*(1. if J>.03 else min(1.,q['grin'])))
        Y=soft(hull(np.vstack([up,ru])),k);I.flat(Y,EN_);c.save();c.clipPath(topath(Y),doAntiAlias=True);I.shade(Y,END_,(-26*k,-24*k));hl=pr([T((-A*.55,D*.80,b_*.10)),T((-A*.50,D*.72,b_*.45)),T((-A*.30,D*.62,b_*.72))]);I.go(cr([(a_[0],a_[1]) for a_ in hl],False),I.w*2.2,False,(.4,.4),ENL_);c.restore();I.go(Y)
        for sg in(-1,1):                                         # nostrils, two folds on his nose, a rivet at the corner
            n_=T((sg*22,D*.52,b_*.86));vw.n(H@V(0,.5,1))[2]>.05 and I.flat(np.array(ell(*vw(n_)[:2],7*k,4.5*k,12)),INK)
            if vw.n(H@V(sg,0,0))[2]>-.35:
                rv=T((sg*A*.99,-3,-b_*.42));o=pr(disc(rv+H@V(sg*4,0,0),H@V(sg,0,0),H@V(0,1,0),15)) if abs(vw.n(H@V(sg,0,0))[2])>.25 else np.array(ell(*vw(rv)[:2],7*k,15*k,18));I.flat(o,GU_);I.go(cr([(a_[0],a_[1]) for a_ in o],True,2),I.w*.8);s1=vw(rv+H@V(sg*5,6,-8))[:2];s2=vw(rv+H@V(sg*5,-6,8))[:2];I.go(np.array([s1,s2]),I.w*.7,False,(.1,.1))
        if Uz>-.6: [I.go(cr([tuple(vw(T((x_,D*(.93-.10*j),z0)))[:2]) for x_ in(-26,0,26)],False),I.w*.6,False,(.4,.4)) for j,z0 in enumerate((34,52))] if Fz>-.3 else None
    LM_=mix(LAM,'#D5E8D2',q['cold']);LMD_=mix(LAMD,'#A9CBBE',q['cold'])
    def lamp(i):
        sg=(-1,1)[i];r=(47,38)[i]*q['ls'][i];F=H@V(0,0,1);U=H@V(0,1,0);ct=T((sg*(46 if i==0 else 44),D+30+q['stalk'][i]*26,-6));st_=[T((sg*40,D*.80,-8)),T((sg*43,D+8,-7)),ct-U*r*.55];tube2(c,I,vw,st_,(26,20,22),GU_,GUD_)
        fr_=disc(ct+F*16,F,U,r);bk=disc(ct-F*24,F,U,r*.66);X=soft(hull(pr(fr_+bk)),k);I.flat(X,GU_);c.save();c.clipPath(topath(X),doAntiAlias=True);I.shade(X,GUD_,(-9*k,-11*k));c.restore();I.go(X)
        if vw.n(F)[2]<-.05: return
        S_=np.cross(U,F);G_=lambda u,v:vw(ct+F*18+S_*u*r*.82+U*v*r*.82)[:2];O=np.array([G_(cos(t),sin(t)) for t in np.linspace(0,2*pi,40,endpoint=False)]);op=topath(O);on=q['on'];I.flat(O,mix(GUD_,LM_,on) if on<1 else LM_);c.save();c.clipPath(op,doAntiAlias=True)
        on>.3 and I.flat(np.array([G_(.10+cos(t)*1.0,-.16+sin(t)*1.0) for t in np.linspace(0,2*pi,30)]),LM_) ;on>.3 and I.shade(O,LMD_,(6*k,8*k),.9);on>.3 and I.flat(np.array([G_(-.42+cos(t)*.24,.44+sin(t)*.17) for t in np.linspace(0,2*pi,18)]),mix('#FFF3B8','#F6FFF4',q['cold']))
        if q['refl'] is not None:                                # what stands before him, small, in the glass
            ru_,rv_,rs_=q['refl'][:3];o_=[G_(ru_-sg*.08+cos(t)*rs_*.82,rv_+sin(t)*rs_) for t in np.linspace(0,2*pi,26,endpoint=False)];I.flat(np.array(o_),'#D9932F');I.go(np.array(cr([tuple(a_) for a_ in o_],True,2)),I.w*.6);len(q['refl'])>3 or [I.flat(np.array([G_(ru_-sg*.08+x_*rs_+cos(t)*rs_*.13,rv_+sin(t)*rs_*.2) for t in np.linspace(0,2*pi,12,endpoint=False)]),INK) for x_ in(-.26,.26)]
        lx,ly=q['lk2'] if (i==0 and q['lk2'] is not None) else q['look'];pu=q['pup']
        if pu>0: pc=lambda t,m=1.:G_(np.clip(lx,-1,1)*.52-sg*.08+cos(t)*.25*pu*m,np.clip(ly,-1,1)*.48+sin(t)*.32*pu*m);I.flat(np.array([pc(t) for t in np.linspace(0,2*pi,24,endpoint=False)]),'#1D1426');I.flat(np.array([G_(np.clip(lx,-1,1)*.52-sg*.08-.08*pu+cos(t)*.07*pu,np.clip(ly,-1,1)*.48+.13*pu+sin(t)*.08*pu) for t in np.linspace(0,2*pi,10,endpoint=False)]),'#FFFFFF')
        lu,la,ll=q['lu'][i],q['la'][i],q['ll'][i]
        if lu>.02: Yf=lambda u:1.05-2.1*lu+la*(u*sg)*.55-.14*(1-u*u)*(1 if lu<.5 else -1);I.flat([G_(u,1.3) for u in np.linspace(-1.2,1.2,7)]+[G_(u,Yf(u)) for u in np.linspace(1.2,-1.2,13)],EN_);I.flat([G_(u,Yf(u)) for u in np.linspace(-1.2,1.2,13)]+[G_(u,Yf(u)+.18) for u in np.linspace(1.2,-1.2,13)],END_,.9);I.go(np.array([G_(u,Yf(u)) for u in np.linspace(-1.2,1.2,17)]),I.w,False)
        if ll>.02: Y2=lambda u:-1.06+2.*ll+.28*(1-u*u);I.flat([G_(u,-1.4) for u in np.linspace(-1.2,1.2,7)]+[G_(u,Y2(u)) for u in np.linspace(1.2,-1.2,13)],EN_);I.go(np.array([G_(u,Y2(u)) for u in np.linspace(-1.2,1.2,17)]),I.w*.85,False)
        c.restore();I.go(cr([(a_[0],a_[1]) for a_ in O],True,2),I.w*.85)
    zh=vw(hc)[2];zm=vw(W((0,40,0)))[2];zb=vw(W((0,140,-40)))[2];Pj=[(zb,bag),(zm,motor),((zh+zm)/2,hose)]
    fr=vw.n(H@V(0,0,1))[2];li=sorted((0,1),key=lambda i:vw(T(((-1,1)[i]*46,D+30,0)))[2])
    def hd():
        if fr<-.1: [lamp(i) for i in li];head()
        else: head();[lamp(i) for i in li]
    Pj.append((zh+(6 if fr>=-.1 else -6),hd));[f() for z,f in sorted(Pj,key=lambda j:j[0])]
def sheetc(P,out,cols=4,W_=480,H_=470,s=.86,oy=420,pitch=.12,bg='#DED6C8'):
    rows=(len(P)+cols-1)//cols;S=skia.Surface(W_*cols,H_*rows);c=S.getCanvas();c.clear(C(bg));f=skia.Font(None,18)
    for i,(nm,p) in enumerate(P): c.save();c.clipRect(skia.Rect.MakeXYWH(W_*(i%cols),H_*(i//cols),W_,H_));drawc(c,View(W_*(i%cols)+W_/2+p.get('ox',0),H_*(i//cols)+oy,s,pitch),p);c.restore();c.drawString(nm,W_*(i%cols)+10,H_*(i//cols)+22,f,fillp('#333333'))
    cv2.imwrite(out,S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,92])
if __name__=='__main__':
    sheetc([('3/4',dict(yaw=.75,ox=-70)),('front',dict(yaw=0.)),('side',dict(yaw=1.57,ox=-70)),('back 3/4',dict(yaw=2.5,ox=-30)),
     ('roar',dict(yaw=.8,head=(0,190,110),hp=.35,jaw=.95,lu=(.12,.12),la=(1,1),pup=.6,bag=1.2,ox=-70)),('asleep',dict(yaw=.9,head=(0,42,140),hp=-.05,lu=(1,1),bag=.55,bsw=(.4,-.3),ox=-80)),('kind',dict(yaw=-.7,head=(0,120,130),hp=-.25,hr=.22,lu=(.30,.30),la=(-.6,-.6),ll=(.2,.2),look=(0,-.3),pup=1.25,ox=70)),('what',dict(yaw=.5,head=(20,230,60),hr=-.35,hy=.2,lu=(0,.4),pup=.6,stalk=(.8,0),bag=1.1,ox=-40))],'/tmp/cr.jpg')
