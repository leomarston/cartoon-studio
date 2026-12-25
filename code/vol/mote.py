"""mote.py: the small one, constructed. A ball of lint with one ear, and a button where others have a face. Everything it feels has to go through the button's two holes, the ear and the whole body"""
from fluff import *
M0=dict(pos=(0,0,0),yaw=0.,hip=(0,55,0),sq=1.,ls=0.,lf=0.,hy=0.,hp=0.,hr=0.,btn=1.,hole=(1.,1.),smile=0.,gl=(0,0),ear=dict(sp=.0,bk=.10,bb=.2,bo=.15,l=1.),handL=((50,34,14),'d'),handR=((-50,34,14),'d'),footL=((17,0,8),.3,0.),footR=((-17,0,8),-.3,0.),shadow=1.,brow=None)
BU,BUD,BUL='#E3A53A','#B4731F','#FFD680'
def drawm(c,vw,p,w=4.0,shcol='#2B1B3A',sha=.35):
    q={**M0,**p};B=RY(q['yaw']);root=np.asarray(q['pos'],float);W=lambda v:root+B@np.asarray(v,float);I=Ink(c,w*max(.7,vw.s**.5),None,3);k=vw.s
    H=B@rot((1,0,0),q['lf'])@rot((0,0,1),-q['ls'])@RY(q['hy'])@rot((1,0,0),-q['hp'])@rot((0,0,1),-q['hr']);hc=W(q['hip']);r=42.;sx=q['sq']**-.55;T=lambda v:hc+H@(np.asarray(v,float)*V(sx,q['sq'],sx))
    if q['shadow']: o=vw(V(hc[0]+5,0,hc[2]));c.drawPath(topath(np.array(ell(o[0],o[1],54*k*q['shadow'],54*k*q['shadow']*max(.12,abs(vw.M[2][1])),30))),fillp(shcol,sha))
    def ear1():
        G={'H':H,'hc':T((0,-34,0)),'hr':77*.98*q['sq']};fake={**D0,'earL':q['ear'],'earR':q['ear']};e=dict(q['ear']);e['l']=e['l']*.52
        N=12;Lg=196*e['l'];P=T((0,36,-4));C=[]
        for i in range(N+1):
            t=i/N;f=H@rot((0,0,1),-(e['sp']+e['bo']*t*t))@rot((1,0,0),-(e['bk']+e['bb']*t*t));up=f@V(0,1,0);nn=f@V(0,0,1);sd=np.cross(up,nn);wd=19*max(0.,(1-abs(2*(.13+.87*t)-1)**2.3))**.62*(.80+.30*t);C.append((P,sd,nn,wd));P=P+up*Lg/N
        Q=np.array([vw(a[0]) for a in C]);d=np.gradient(Q[:,:2],axis=0);d/=np.hypot(*d.T)[:,None]+1e-6;NN=np.c_[-d[:,1],d[:,0]];hw=np.array([max(abs((vw.n(s)[:2]*V(1,-1))@n2)*wd*k,.42*wd*k) for (p_,s,nn,wd),n2 in zip(C,NN)]);tt=np.linspace(0,1,30);tn=np.linspace(0,1,N+1);qx,qy,hh=[np.interp(tt,tn,v) for v in(Q[:,0],Q[:,1],hw)]
        X=smooth(blob(np.c_[qx,qy,np.maximum(hh,3.4*k)],2*k,step=1.6*max(.6,k)),1.5);I.flat(X,FU);c.save();c.clipPath(topath(X),doAntiAlias=True)
        if np.mean([vw.n(a[2])[2] for a in C[2:9]])>.05: I.flat(smooth(blob(np.c_[qx[:-3],qy[:-3],np.maximum(hh[:-3]*.56,1.5*k)],2*k,step=1.6*max(.6,k)),1.5),IN)
        I.shade(X,FUD,(-5*k,-6*k),.85);c.restore();I.go(X)
    def foot(sg):
        p_,yw,pt=q['footL' if sg>0 else 'footR'];R=B@RY(yw)@rot((1,0,0),pt);a=W(p_);tube2(c,I,vw,[hc+H@V(sg*16,-26,0),(hc+H@V(sg*16,-30,0)+a+R@V(0,12,0))/2,a+R@V(0,12,-2)],(15,14,13),FU,FUD);C_=[(*vw(a+R@V(*v))[:2],rr*vw.k(a)) for v,rr in(((0,9,-6),9),((0,10,6),11),((0,10,17),10))];X=smooth(blob(C_,7*k),1.6);I.flat(X,LI);c.save();c.clipPath(topath(X),doAntiAlias=True);I.shade(X,LID,(-4*k,-6*k));c.restore();I.go(X)
    def arm1(sg):
        h=W(q['handL' if sg>0 else 'handR'][0]);s_=T((sg*34,4,8));m=(s_+h)/2+B@V(sg*8,-4,0);Q=vw(h);tube2(c,I,vw,[s_,m,h],(12,11,11),FU,FUD,extra=[(Q[0],Q[1],8.5*vw.k(h))],kk=4.)
    def ball():
        C_=[(*vw(T(v))[:2],rr*vw.k(hc)) for v,rr in(((0,0,0),r),((0,-10,0),r*1.02),((0,14,0),r*.86))];X=smooth(blob(C_,14*k),2.2);p=topath(X);ct=vw(hc)[:2]
        for a_,s_ in((-2.70,25),(-.36,22),(2.70,22),(.42,23)):  # lint that doesn't lie down
            a2=a_+q['ls']*.9+q['hr']*.6;v=V(cos(a2),sin(a2));b=ct.copy()
            for _ in range(90):
                if not p.contains(float(b[0]),float(b[1])): break
                b=b+v*1.2*k
            tn_=V(-v[1],v[0])*(1 if cos(a2)>0 else -1);S_=s_*k;P_=[(*(b-tn_*S_*.75-v*S_*.6),0),tuple(b-tn_*S_*.1+v*S_*.12),(*(b+tn_*S_*.55+v*S_*.62),0),tuple(b+tn_*S_*.22-v*S_*.05),(*(b+tn_*S_*1.05+v*S_*.12),0),(*(b+tn_*S_*.9-v*S_*.7),0)];u_=skia.Op(p,topath(cr(P_,True,5)),skia.kUnion_PathOp);p=u_ or p
        it=skia.Path.Iter(p,False);pts=[];best=[];vb,P=it.next()
        while vb!=skia.Path.kDone_Verb:
            if vb==skia.Path.kMove_Verb: pts=[P[0]]
            elif vb==skia.Path.kLine_Verb: pts.append(P[1])
            elif vb==skia.Path.kClose_Verb: best=pts if len(pts)>len(best) else best
            vb,P=it.next()
        best=pts if len(pts)>len(best) else best;Y=np.array([(a.x(),a.y()) for a in best]);I.flat(Y,FU);c.save();c.clipPath(p,doAntiAlias=True);I.shade(Y,FUD,(-12*k,-14*k));c.restore();I.go(Y,I.w*1.05)
        F=H@V(0,0,1);fz=vw.n(F)[2]
        if fz<-.25: return
        if q['btn']<.05:                                         # where it sat: a paler round place, and two ends of thread
            if fz>.0:
                ct0=T((0,2,41));U=H@V(0,1,0);S_=np.cross(U,F);Z=lambda u,v,z=0.:vw(ct0+S_*u*27+U*v*27+F*(z-3.*(u*u+v*v)))[:2];o_=[Z(cos(t),sin(t)) for t in np.linspace(0,2*pi,30,endpoint=False)];I.flat(np.array(o_),'#C3B3E6');I.go(cr([tuple(a) for a in o_],True,2),I.w*.55,True,(0,0),FUD);tw_=q.get('thr',0.)
                for sg in(-1,1):
                    th_=cr([tuple(Z(sg*.27,.04)),tuple(Z(sg*.42+tw_*.2,.20,8)),tuple(Z(sg*.66+tw_*.5,.10,11)),tuple(Z(sg*.70+tw_*.8,-.16,11)),tuple(Z(sg*.54+tw_*.9,-.26,11)),tuple(Z(sg*.46+tw_,-.12,11))],False,7)
                    I.go(th_,I.w*2.0,False,(.05,.2));I.go(th_,I.w*.95,False,(.05,.2),'#FFD680');I.flat(np.array([Z(sg*.27+cos(t)*.09,.04+sin(t)*.10) for t in np.linspace(0,2*pi,12,endpoint=False)]),INK)
            return
        # the button: a disc with a rim, sewn on in front. It has a thickness, so it turns
        ctb=T((q['gl'][0]*6,2+q['gl'][1]*6,40));R_=27*q['btn'];U=H@V(0,1,0);S_=np.cross(U,F);D_=lambda z,rr:[ctb+F*z+S_*rr*cos(t)+U*rr*sin(t) for t in np.linspace(0,2*pi,36,endpoint=False)];f_=np.array([vw(x)[:2] for x in D_(6,R_)]);bk=np.array([vw(x)[:2] for x in D_(-3,R_)]);hl=cv2.convexHull(np.vstack([f_,bk]).astype(np.float32))[:,0];I.flat(hl,BUD);I.go(hl,I.w)
        if fz>.03:
            I.flat(f_,BU);c.save();c.clipPath(topath(f_),doAntiAlias=True);I.shade(f_,BUD,(-5*k,-6*k),.7);c.restore();inn=np.array([vw(x)[:2] for x in D_(6.5,R_*.76)]);I.flat(inn,BUL,.35);I.go(cr([tuple(a) for a in inn],True,2),I.w*.45,True,(0,0),BUD);I.go(cr([tuple(a) for a in f_],True,2),I.w*.8)
            Z=lambda u,v:vw(ctb+F*7.5+S_*u*R_+U*v*R_)[:2]
            for i,sg in((1,1),(0,-1)):
                h_=q['hole'][i]
                if h_>.15 and q['smile']<.5: I.flat(np.array([Z(sg*.27+cos(t)*.115,.02+sin(t)*.21*h_) for t in np.linspace(0,2*pi,18,endpoint=False)]),INK)
                else:
                    g=1 if q['smile']>=.5 else -.3;I.go(cr([tuple(Z(sg*.27-.15,.0)),tuple(Z(sg*.27,.17*g)),tuple(Z(sg*.27+.15,.0))],False,6),I.w*1.05,False,(.15,.15))
    F=vw.n(H@V(0,0,1))[2];hz=vw(hc)[2];J=[(hz-20,ear1),(hz,ball)]+[(vw(W(q['footL' if s>0 else 'footR'][0]))[2]-24,lambda s=s:foot(s)) for s in(1,-1)]+[(vw(W(q['handL' if s>0 else 'handR'][0]))[2]+2,lambda s=s:arm1(s)) for s in(1,-1)];[f() for z,f in sorted(J,key=lambda j:j[0])]
def loosebtn(c,vw,ct,F,R_=27.,w=4.0,up=(0,1,0)):
    """the button by itself: middle in the world, which way it looks"""
    I=Ink(c,w*max(.7,vw.s**.5),None,3);k=vw.s;ct=np.asarray(ct,float);F=unit(np.asarray(F,float));U=np.asarray(up,float);U=unit(U-F*(U@F));S_=np.cross(U,F);s_=1 if vw.n(F)[2]>=0 else -1;D_=lambda z,rr:np.array([vw(ct+F*z*s_+S_*rr*cos(t)+U*rr*sin(t))[:2] for t in np.linspace(0,2*pi,36,endpoint=False)]);f_=D_(5,R_);hl=cv2.convexHull(np.vstack([f_,D_(-5,R_)]).astype(np.float32))[:,0];I.flat(hl,BUD);I.go(hl,I.w)
    I.flat(f_,BU);c.save();c.clipPath(topath(f_),doAntiAlias=True);I.shade(f_,BUD,(-5*k,-6*k),.7);c.restore();inn=D_(5.5,R_*.76);I.flat(inn,BUL,.35);I.go(cr([tuple(a) for a in inn],True,2),I.w*.45,True,(0,0),BUD);I.go(cr([tuple(a) for a in f_],True,2),I.w*.8)
    for sg in(-1,1): I.flat(np.array([vw(ct+F*6*s_+S_*R_*(sg*.27+cos(t)*.115)+U*R_*(.02+sin(t)*.21))[:2] for t in np.linspace(0,2*pi,18,endpoint=False)]),INK)
if __name__=='__main__':
    E1=lambda sp=0.,bk=.1,bb=.2,bo=.15,l=1.:dict(sp=sp,bk=bk,bb=bb,bo=bo,l=l)
    P=[('front',{}),('3/4',dict(yaw=.7)),('side',dict(yaw=1.5)),('back',dict(yaw=2.8)),
     ('glad',dict(yaw=.3,hip=(0,74,0),sq=1.12,smile=1.,handL=((52,96,10),'u'),handR=((-52,96,10),'u'),footL=((22,24,6),.4,.5),footR=((-22,20,2),-.4,.5),ear=E1(.1,-.2,-.5,.2,1.1),shadow=.8)),
     ('scared',dict(yaw=-.3,sq=1.16,hip=(0,50,0),btn=1.04,hole=(1.35,1.35),ear=E1(0,0,0,0,1.15),handL=((30,58,44),'u'),handR=((-30,58,44),'u'))),
     ('shy',dict(yaw=.5,ls=-.22,hp=-.25,hr=-.18,hole=(.6,.6),ear=E1(-.7,.3,.5,-.8),handL=((10,30,50),'u'),handR=((-8,28,50),'u'),footL=((8,0,10),-.3,0),footR=((-14,0,6),.3,0))),
     ('no!',dict(yaw=.6,lf=.18,sq=.94,hip=(0,42,0),hole=(.5,.5),ear=E1(.1,.9,.4,.1),handL=((46,20,-16),'u'),handR=((-46,20,-16),'u'),footL=((26,0,14),.4,0),footR=((-24,0,-10),-.3,0)))]
    W_,H_=360,330;S=skia.Surface(W_*4,H_*2);c=S.getCanvas();c.clear(C('#DED6C8'));f=skia.Font(None,16)
    for i,(n,p) in enumerate(P): c.save();c.clipRect(skia.Rect.MakeXYWH(W_*(i%4),H_*(i//4),W_,H_));drawm(c,View(W_*(i%4)+W_/2,H_*(i//4)+290,1.45),p);c.restore();c.drawString(n,W_*(i%4)+8,H_*(i//4)+20,f,fillp('#333333'))
    cv2.imwrite('/tmp/mo.jpg',S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,92])
