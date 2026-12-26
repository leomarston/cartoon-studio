"""cast.py: Tove (she catches lost things at night), Squall (a weathercock that came off its roof), the Echo (as big as the noise you make).
python3 cast.py -> cast.jpg"""
from nj import *
BO,BOD='#F4EBD6','#8C84B4';SK,SKD='#C47F4A','#7C3F35';OR,ORD='#FF8420','#B23F1C';LG,LGD='#39356B','#141126';HR,HRD='#2E2960','#100E20';PK,PKD='#235A66','#12303F';BR,BRD='#E9B44C','#8E5A2A'
IR,IRD='#46557E','#161A33';RU,RUD='#E8562A','#8F2A22';LM,LMD='#FF5C9E','#A3246F';DG,DGD='#3A1238','#1A0820'   # LM: the colour of everything one can hear
# ------------------------------------------------------------------ Tove
T0=dict(at=(0.,0.,0.),yaw=0.,pel=(0.,.80,0.),pr=(0.,0.,0.),ch=(0.,4.,0.),hd=(0.,0.,0.),bow=0.,
 fl=(.02,0.,.13,0.,12.,0.),fr=(-.04,0.,-.13,0.,-12.,0.),kl=(1.,.15,.12),kr=(1.,.15,-.12),
 hl=(.10,-.42,.24),hr=(.10,-.42,-.24),el=(-.7,-.5,.5),er=(-.7,-.5,-.5),gl='rest',gr='rest',wl=None,wr=None,
 lid=(.17,.17),low=(0.,0.),px=0.,py=0.,pu=1.,brow=0.,frown=.15,mouth='line',mc=.2,mw=1.,mo=0.,
 pole=None,open=0.,squall=True)
TH,SH,UA,FA,AK=.375,.365,.240,.235,.085
HS=1.27   # how big a head is
FING=dict(rest=(.42,.5,.5,.45),open=(0.,0.,0.,-.1),fist=(1.35,1.45,1.45,.9),flat=(.06,.06,.06,.3),point=(0.,1.4,1.4,.9),claw=(.55,.55,.55,.25),shh=(0.,1.45,1.45,1.))
PT=dict(th=TH,sh=SH,ua=UA,fa=FA,ak=AK,t1=.240,t2=.120,hd=(.030,.200),sho=(.070,.122),hip=(.035,.078))
PE=dict(th=.235,sh=.225,ua=.25,fa=.27,ak=.055,t1=.185,t2=.10,hd=(.0,.115),sho=(-.01,.150),hip=(.02,.085))
def solve(q,lint=None,t=0,who='Tove',B_=PT):
    """from a pose to joints in space"""
    J={};TH,SH,UA,FA,AK=B_['th'],B_['sh'],B_['ua'],B_['fa'],B_['ak'];R0=basis(q['yaw']);o=V(q['at']);w=lambda p:o+R0@V(p);J['R0'],J['o']=R0,o;y=q['yaw'];B=lambda a:basis(y+a[0],a[1],a[2]);Rp,Rc,Rh=B(q['pr']),B(q['ch']),B(q['hd']);pel=w(q['pel']);Rm=B([(a+b)/2 for a,b in zip(q['pr'],q['ch'])]);chest=pel+Rm@V(q.get('bow',0.),B_['t1'],0);neck=chest+Rc@V(-.005,B_['t2'],0);head=neck+Rh@V(*B_['hd'],0);J.update(pel=pel,Rp=Rp,Rc=Rc,Rh=Rh,Rm=Rm,chest=chest,neck=neck,head=head);J['socket']=(chest+Rc@V(-.155,.12,.127),nz(Rc@V(-.10,1.,q.get('sqt',.20))))
    for k,s in(('l',1),('r',-1)):
        S=chest+Rc@V(0.,B_['sho'][0],B_['sho'][1]*s);J['S'+k]=S;hip=pel+Rp@V(0,-B_['hip'][0],B_['hip'][1]*s);f=q['f'+k];fw=q.get('fw'+k);p=V(f[:3]) if fw else w(f[:3]);Rf=basis((0 if fw else y)+f[4],0,0);sl=f[5] if len(f)>5 else 0.;pt=rad(f[3]);piv=p+Rf[:,0]*(.15 if f[3]>0 else -.07);v=p-piv;F,U=Rf[:,0],Rf[:,1];c,s_=cos(pt),sin(pt);F2,U2=F*c-U*s_,U*c+F*s_;L=Rf[:,2];U3,L3=U2*cos(rad(sl))+L*sin(rad(sl)),L*cos(rad(sl))-U2*sin(rad(sl));sole=piv+F2*(v@F);an=sole+U3*AK
        kn,an2,g=ik3(hip,an,TH,SH,Rp@V(q['k'+k]),1.06);sole=sole+(an2-an);J['foot'+k]=(sole,np.stack([F2,U3,L3],1));J['hip'+k],J['knee'+k],J['ank'+k]=hip,kn,an2;J['got'+k]=sole
        if lint: lint.bone(t,who+' leg '+k,g,1.05);lint.pin(t,who+' foot '+k,(0,0),(ln(an2-an)*400,0),4.)
    P=q.get('pole')
    if P:
        if P.get('world'): c,d=V(P['p']),nz(V(P['d']))
        else: c,d=chest+Rc@V(P['p']),nz(Rc@V(P['d']))
        J['pole']=(c,d)
    for k,s in(('l',1),('r',-1)):
        S=J['S'+k];pl=Rc@V(q['e'+k]);gp=P['g'][0 if k=='l' else 1] if P else None;big=1.22 if k=='r' else 1.
        if gp is not None:
            G=c+d*gp;tw=q.get('w'+k);v=(Rc@V(tw[:3])) if tw else (G-S);dd=perp(v,d);dd=nz(dd) if ln(dd)>.03 else nz(perp(Rc[:,0],d));up=d*(1 if (P.get('th',(1,1))[0 if k=='l' else 1])>0 else -1);n=nz(np.cross(dd,up))*(1 if s<0 else -1);W_=G-n*(.018+.020*big)-dd*.050*big;H=(dd,n);J['grip'+k]=(G,d)
        else:
            hh=q['h'+k];W_=V(hh[:3]) if q.get('hw'+k) else chest+Rc@V(hh[:3]);H=None
        e,W2,g=ik3(S,W_,UA,FA,pl,1.10);J['elb'+k],J['wri'+k]=e,W2
        if H is None:
            tw=q.get('w'+k);fd=nz(W2-e)
            if tw: dd=nz(Rc@V(tw[:3]));n=nz(perp(Rc@V(tw[3:6]),dd)) if len(tw)>3 else nz(perp(Rc@V(0,0,-s),dd))
            else: dd=fd;m=perp(Rc@V(0,0,-s),dd);n=nz(m) if ln(m)>.25 else nz(perp(Rc@V(0,-1,0),dd))
            H=(dd,n)
        J['H'+k]=H
        if lint: lint.bone(t,who+' arm '+k,g,1.08);gp is not None and lint.pin(t,who+' grip '+k,(0,0),(ln(W2-W_)*400,0),6.)
    return J
def fpt(J,s,v,f=0.): R,h=J['Rh'],J['head'];return h+R@V(.120-2.4*s*s-.35*max(0,-v-.09)+f,v,s)*HS
def hand(J,k,kind,grip,cl,cd):
    """palm, three big fingers and a thumb, corners everywhere. returns (palm part, finger parts)"""
    s=1 if k=='l' else -1;big=1.22 if k=='r' else 1.;W_=J['wri'+k];d,n=J['H'+k];a=np.cross(n,d)*(1 if s>0 else -1);a=nz(a);g=.001
    # a: towards the thumb
    q=lambda x,y,z:W_+(d*x+a*y+n*z)*big
    palm=Part([q(-.012,.026,-.018),q(-.012,-.026,-.018),q(-.012,.026,.016),q(-.012,-.026,.016),q(.045,.046,-.022),q(.050,-.040,-.020),q(.045,.046,.014),q(.050,-.040,.014),q(.082,.038,-.018),q(.080,-.036,-.017),q(.080,.036,.010),q(.078,-.034,.010)],cl,cd,.07*big,j=[(W_,.034*big)]);F=[]
    seg=lambda p0,p1,r0,r1,j:Part(np.vstack([ring(p0,p1-p0,r0*big,4,n,.9,pi/4),ring(p1,p1-p0,r1*big,4,n,.9,pi/4)]),cl,cd,(r0+r1)*big,j=j)
    if grip is not None:
        G,ax=grip;R=.018+.013*big
        for i in range(3):
            y=(.031-.030*i);b=q(.074,y,-.004);c=G+a*(y*big-(G-q(.05,0,0)-perp(G-q(.05,0,0),a))@a);c=G+a*y*big;p1=c+d*(R+.016)-n*.004;p2=c+d*.016+n*(R+.004);p3=c-d*.024+n*(R+.000);F+=[seg(b,p1,.0165,.0165,[(b,.02*big)]),seg(p1,p2,.0165,.016,[(p1,.018*big)]),seg(p2,p3,.016,.0135,[(p2,.018*big)])]
        b=q(.018,.034,.0);p1=G+a*.052*big-d*(R*.4)+n*.004;p2=G+a*.048*big+d*.012+n*(R);T=[seg(b,p1,.018,.0165,[(b,.022*big)]),seg(p1,p2,.0165,.013,[(p1,.018*big)])];return palm,F+T
    cu=FING[kind] if isinstance(kind,str) else kind;sp=(.10 if kind!='open' else .30)
    for i in range(3):
        y=.031-.030*i;b=q(.074,y,-.004);an=(1-i)*sp;c=cu[i];d0=d*cos(an)+a*sin(an);d1=d0*cos(c*.75)+n*sin(c*.75);d2=d0*cos(c*1.9)+n*sin(c*1.9);l=(.052,.056,.046)[i]*big;p1=b+d1*l;p2=p1+d2*l*.92;F+=[seg(b,p1,.0170,.0160,[(b,.022*big)]),seg(p1,p2,.0160,.0120,[(p1,.018*big)])]
    c=cu[3];b=q(.016,.034,.0);d1=nz(d*.62+a*(.85-.7*max(0,c))+n*.30*max(0,c)*2);p1=b+d1*.046*big;d2=nz(d*(.9-.2*c)+a*(.45-1.0*max(0,c))+n*.5*max(0,c));p2=p1+d2*.040*big;return palm,F+[seg(b,p1,.0190,.0165,[(b,.024*big)]),seg(p1,p2,.0165,.012,[(p1,.018*big)])]
def pole_items(I,J,q,lw,prev=None):
    """the lamp on a stick: brass, telescopes, and its lantern opens like a mouth with four lids"""
    c,d=J['pole'];P=q['pole'];l0,l1=P.get('l',(-.55,.75));o=q.get('open',0.);it=[];a=c+d*l0;b=c+d*l1
    parts=[limb(a,b,.0165,.0165,BR,BRD,n=6)];
    for u in(.30,.62): m=lerp(l0,l1,u);parts.append(limb(c+d*(m-.02),c+d*(m+.02),.024,.024,OR,ORD))
    parts.append(limb(a-d*.03,a+d*.05,.026,.022,LG,LGD));it.append((0.,lambda:I.solid(parts,lw*.8,inner=.8)))
    if P.get('lamp',1): lantern(I,b,d,o,lw,P.get('roll',0.),P.get('lit',1.),it,P.get('in'))
    return it
def lantern(I,b,d,o,lw,roll,lit,it,inside=None):
    x=nz(perp(V(.2,.1,1.),d));y=np.cross(d,x);r=rad(roll);x,y=x*cos(r)+y*sin(r),y*cos(r)-x*sin(r);w,h=.085,.24;cam=I.cam;base=b+d*.03;fire=lambda:(I.solid([Part([base+d*(.04+.02),base+d*.17,base+d*.09+x*.032,base+d*.09-x*.032,base+d*.09+y*.032,base+d*.09-y*.032],'#FFD23F','#FF8A1F',.05)],lw*.5,rim=False) if lit>.3 else None)
    foot=lambda:I.solid([Part([b-d*.03+x*.03,b-d*.03-x*.03,b-d*.03+y*.03,b-d*.03-y*.03]+[base+x*sx*w*.8+y*sy*w*.8 for sx in(-1,1) for sy in(-1,1)]+[base+d*.03+x*sx*w*.8+y*sy*w*.8 for sx in(-1,1) for sy in(-1,1)],BR,BRD,.15)],lw*.9)
    # four lids, hinged at the foot; each has its share of the roof
    for i,(u,v) in enumerate(((x,y),(y,-x),(-x,-y),(-y,x))):
        g=o*1.25;out=u*cos(g)-d*sin(g);up=d*cos(g)+u*sin(g);e=base+d*.03+u*w*.8;W1,W2=w*.8,w*1.05;A=[e+v*W1,e-v*W1,e+up*h*.72-v*W2+out*.02,e+up*h-v*.018-out*(w*.95),e+up*h+v*.018-out*(w*.95),e+up*h*.72+v*W2+out*.02];ze=cam.z(V(A).mean(0))
        def lid(A=A,out=out,e=e,up=up,v=v):
            sees=float(out@(I.cam.pos-e))>0;A_=V(A);m=A_[[0,1,2,5]].mean(0);G=[m+(A_[i_]-m)*(.84 if inside else .70) for i_ in(0,1,2,5)];
            if not inside: I.solid([Part(A_,OR if sees else ORD,ORD,.10,flat=True,over=[(G,'#FFC23A' if lit>.3 else '#2A5560')])],lw*.8,rim=sees);return
            a1,g1=cam.clip(A_),cam.clip(V(G))
            if a1 is None or g1 is None: return
            z=skia.Path();z.setFillType(skia.PathFillType.kEvenOdd);[z.addPoly([skia.Point(float(x_),float(y_)) for x_,y_ in w_],True) for w_ in(a1,g1)];I.c.drawPath(path(a1),I.stroke(INK,2*lw*.8,fill=False));I.poly2(g1,'#FFC23A',.30 if sees else .85);I.c.drawPath(z,I.stroke(INK,lw*.8,fill=False));I.c.drawPath(z,I.paint(OR if sees else ORD))
        it.append((ze-cam.z(b),lid))
    inside or it.append((cam.z(base+d*.10)-cam.z(b)+(.0 if o<.15 else -.02),fire));it.append((cam.z(base)-cam.z(b)+(.03 if float(d@cam.f)<0 else -.03),foot))
    if inside: it.append((cam.z(base+d*.10)-cam.z(b),lambda:inside(base+d*.05,x,y,d)))
def tove(I,q,J=None,cloth=None,lw=4.,prev=None,ghost=None):
    """draw her. cloth: dict(tl,tr: tails, hair) of points; prev: joints a moment ago for a smear: set of names"""
    q={**T0,**q};J=J or solve(q);c,cam=I.c,I.cam;R,Rp,Rh=J['Rc'],J['Rp'],J['Rh'];ch,pel,nk,hd=J['chest'],J['pel'],J['neck'],J['head'];z=lambda p:cam.z(p);it=[];C=lambda *p:ch+R@V(p);E=lambda *p:pel+Rp@V(p);H=lambda *p:hd+Rh@V(p)*HS;sees=lambda p,n:float(n@(cam.pos-p))>0
    pj=(lambda P:cam(P)) ;PV={}
    def smear(name,parts):
        if not prev or name not in prev.get('_who',()): return None
        return prev['_parts'].get(name)
    store={}
    def add(depth,name,parts,**k): store[name]=[cam(p.P) for p in parts] if not any(p.flat for p in parts) else None;pv=smear(name,parts);it.append((depth,lambda:I.solid(parts,k.get('lw',lw),prev=pv,**{a:b for a,b in k.items() if a!='lw'})))
    # legs: legging, and a boot with corners
    for k,s in(('l',1),('r',-1)):
        hip,kn,an=J['hip'+k],J['knee'+k],J['ank'+k];so,Rf=J['foot'+k];f=lambda *p:so+Rf@V(p);out=nz(kn-(hip+an)/2) if ln(kn-(hip+an)/2)>.03 else Rp[:,0];kc=kn+out*.056;cl,cd=LG,LGD;D=nz(an-kn);cu=kn+(an-kn)*.44;fw=Rf[:,0]
        th=limb(hip,kn,.074,.043,cl,cd,mid=(.3,.078),corner=[kc]);sh=limb(kn,an,.042,.030,cl,cd,mid=(.35,.047),corner=[kc],j=[(kn,.050)])
        shaft=limb(cu,an+D*.0,.080,.052,OR,ORD,corner=[cu+fw*.098-D*.034,cu-fw*.080+D*.012]);cuf=limb(cu-D*.016,cu+D*.030,.086,.082,'#FF9A4A',ORD,corner=[cu+fw*.106-D*.044,cu+fw*.100+D*.002,cu-fw*.086+D*.006,cu-fw*.082+D*.040]);foot=Part([f(-.072,.115,.040),f(-.072,.115,-.040),f(-.086,.030,.046),f(-.086,.030,-.046),f(.060,.130,.036),f(.060,.130,-.036),f(.215,.088,.052),f(.215,.088,-.052),f(.256,.030,.044),f(.256,.030,-.044),f(.14,.03,.074),f(.14,.03,-.074)],OR,ORD,.15,j=[(an,.056)])
        Uf,Lf=Rf[:,1],Rf[:,2];qs=[([f(.098,.122,.042),f(.098,.122,-.042),f(.140,.111,-.045),f(.140,.111,.045)],Uf)]+[([f(.098,.122,.042*g),f(.140,.111,.045*g),f(.148,.040,.074*g),f(.098,.040,.069*g)],nz(Lf*g+Uf*.4)) for g in(1,-1)]
        foot.over=tuple((Q_,LGD) for Q_,n_ in qs if float(n_@(cam.pos-Q_[0]))>0)
        sole=Part([f(-.094,.034,.050),f(-.094,.034,-.050),f(-.088,.0,.046),f(-.088,.0,-.046),f(.264,.040,.048),f(.264,.040,-.048),f(.240,.0,.042),f(.240,.0,-.042),f(.15,.034,.079),f(.15,.034,-.079),f(.15,.0,.074),f(.15,.0,-.074)],LG,LGD,.05,amt=.7)
        zz=(z(hip)+2*z(kn)+z(an))/4;zz=min(zz,z(an)*.7+z(kn)*.3);add(zz,'leg'+k,[th,sh]);add(zz-.0006,'boot'+k,[sole,foot,shaft,cuf],lw=lw)
    # the trunk: coat
    wa=E(0,.10,0);W1=ring(wa,Rp[:,1],.072,6,Rp[:,2],.84);HP=[E(.095,-.055,.075),E(.095,-.055,-.075),E(-.09,-.055,.085),E(-.09,-.055,-.085),E(.0,-.05,.120),E(.0,-.05,-.120)]
    CH=[C(.0,.108,.085),C(.0,.108,-.085),C(.0,.05,.145),C(.0,.05,-.145),C(.074,.045,.068),C(.074,.045,-.068),C(-.076,.055,.08),C(-.076,.055,-.08),C(.060,-.05,.068),C(.060,-.05,-.068),C(-.066,-.05,.072),C(-.066,-.05,-.072),C(.0,-.04,.104),C(.0,-.04,-.104)]
    bel=[E(.0,.115,0),E(.0,.070,0)];BL=np.vstack([ring(bel[0],Rp[:,1],.081,6,Rp[:,2],.86),ring(bel[1],Rp[:,1],.088,6,Rp[:,2],.86)])
    ft=[(C(.085,.10,.030),),];chest=Part(np.vstack([CH,W1]),BO,BOD,.30,j=[(wa,.10)]);hips=Part(np.vstack([W1,HP]),BO,BOD,.24,j=[(wa,.105)]);belt=Part(BL,OR,ORD,.18,j=[]);zt=z((ch+pel)/2)
    add(zt,'trunk',[hips,chest,belt],inner=.7)
    def front():
        n=R[:,0]
        if sees(C(.08,0,0),n): I.line3([C(.080,.085,-.004),C(.082,.03,-.010),E(.085,.12,-.012)],lw*.9,t=(.6,.3));I.flat([C(.081,.10,-.055),C(.083,.10,.050),C(.086,.018,-.010)],INK)
        if sees(E(.09,.09,0),Rp[:,0]): I.solid([Part([E(.092,.112,.028),E(.092,.112,-.028),E(.096,.070,-.028),E(.096,.070,.028)],BR,BRD,.03,flat=True)],lw*.5,rim=False)
    def belts():
        for g in(1,-1):
            for L_,n_ in(([C(.030,.109,.050*g),C(.030,.109,.082*g),C(.078,.045,.078*g),C(.078,.050,.046*g)],V(.6,.8,0)),([C(.078,.050,.046*g),C(.078,.045,.078*g),C(.052,-.045,.092*g),C(.066,-.045,.062*g)],V(1,0,.25*g))):
                if sees(L_[0],R@n_): I.flat(L_,PKD);I.line3([L_[0],L_[3]],lw*.7,t=(.8,.8));I.line3([L_[1],L_[2]],lw*.7,t=(.8,.8))
    q.get('pack',True) and it.append((zt-.0015,belts));it.append((zt-.002,front))
    # coat tails: two long ones behind, two short ones in front
    for k,s in(('l',1),('r',-1)):
        T=(cloth or {}).get('t'+k)
        if T is None: T=np.array([E(-.075,-.01,.055*s)+(-Rp[:,1]*.8-Rp[:,0]*.25+Rp[:,2]*.18*s)*.15*i for i in range(4)])
        lat=nz(Rp[:,2]+Rp[:,0]*.42*s);wd=[(.060,.052),(.052,.074),(.030,.078),(-.045,.052)];Pn=[T[i]-lat*s*a for i,(a,b) in enumerate(wd)]+[T[i]+lat*s*b for i,(a,b) in reversed(list(enumerate(wd)))];Pn=np.array(Pn);v0=np.cross(T[2]-T[0],lat);back=float(v0@(cam.pos-T[1]))<0
        # the cloth's outside looks backwards: v0 = down x left = ... sign tested in the cast sheet
        cl,cd=(BO,BOD) if back else (LGD,INK);zc=z(T[1]) ;behind=float(Rp[:,0]@(cam.pos-pel))>0;zc=zt+.12 if behind else min(zc,zt-.03);add(zc,'tail'+k,[Part(Pn,cl,cd,.16,flat=True)],lw=lw*.9)
        fold=[lerp(0,1,u) for u in(0,)]
        if back or 1: it.append((zc-.001,lambda T=T,s=s,lat=lat:I.line3([T[0]+lat*s*.02,T[1]+lat*s*.03,T[2]+lat*s*.035],lw*.8)))
        kn=J['knee'+k];hp=J['hip'+k];dn=nz((nz(kn-hp)*.75-Rp[:,1]*.45));A=[E(.094,-.02,.012*s),E(.066,-.02,.105*s),E(.0,-.02,.122*s)];L=[A[0]+dn*.11+Rp[:,0]*.030,A[1]+dn*.215+Rp[:,2]*.035*s+Rp[:,0]*.03,A[2]+dn*.17+Rp[:,2]*.045*s];add(min(zt,z(kn)*.55+z(hp)*.45)-.03 if behind or 1 else zt+.05,'flap'+k,[Part(np.array(A+L[::-1]),BO,BOD,.12,flat=True)],lw=lw*.8)
    # the pack with the brass tube Squall stands in
    PK_=q.get('pack',True)
    pk=Part([C(f,u,s_) for f in(-.082,-.185) for u in(-.135,.075) for s_ in(.085,-.085)]+[C(-.10,.098,.07),C(-.10,.098,-.07),C(-.17,.098,.07),C(-.17,.098,-.07)],PK,PKD,.2);flp=Part([C(f,u,s_) for f in(-.082,-.193) for u in(.02,.078) for s_ in(.090,-.090)]+[C(-.10,.102,.07),C(-.10,.102,-.07),C(-.17,.102,.07),C(-.17,.102,-.07)],OR,ORD,.14);tb=limb(C(-.15,-.09,.112),C(-.155,.13,.128),.017,.017,BR,BRD);PK_ and add(z(C(-.14,0,0)),'pack',[pk,flp]);PK_ and add(z(C(-.15,0,.12)),'tube',[tb],lw=lw*.7)
    sk0,sk1=J['socket'];q.get('squall') and PK_ and it.append((z(sk0)-.002,lambda:I.solid([Part(np.vstack([ring(sk0,V(0,1,0),.026,6),ring(sk0,V(1,0,0),.026,6),ring(sk0,V(0,0,1),.026,6)]),BR,BRD,.05)],lw*.7)))
    if q.get('squall') and q['squall'] is not True: sq=q['squall'];it.append((z(sk0+sk1*.2)+.0,lambda:squall(I,dict(sq,base=sk0-sk1*.10,up=sk1),lw)))
    # arms
    gz={}
    for k,s in(('l',1),('r',-1)):
        S,e,w=J['S'+k],J['elb'+k],J['wri'+k];out=nz(e-(S+w)/2) if ln(e-(S+w)/2)>.03 else -R[:,1];ec=e+out*.058;sh_=S+R@V(0,.034,.026*s);G=J.get('grip'+k);fd=nz(w-e)
        U_=limb(S,e,.056,.043,BO,BOD,corner=[ec,sh_],j=[(S,.080)],amt=.9)
        if k=='l': fo=limb(e,w-fd*.012,.043,.070,BO,BOD,corner=[ec],j=[(e,.050)]);band=limb(w-fd*.050,w-fd*.006,.068,.075,OR,ORD,amt=.8);arm=[U_,fo,band];cl,cd=SK,SKD
        else: fo=limb(e,e+fd*.12,.043,.050,BO,BOD,corner=[ec],j=[(e,.050)]);cuff=limb(e+fd*.075,w+fd*.01,.090,.048,OR,ORD,corner=[e+fd*.030+out*.090],j=[]);arm=[U_,fo,cuff];cl,cd=OR,ORD
        palm,fing=hand(J,k,q['g'+k],G,cl,cd);za=(z(S)+2*z(e)+3*z(w))/6;zw=z(w)
        inside=float((cam.pos-ch)@(R[:,2]*s))<-.0   # the far arm
        za=za-(.10 if not inside and z(w)<zt else 0);palm.j=[(w,.050)];ro=[(C(.0,.045,.072*s),.078)]
        if G is not None:
            zp=z(G[0]);pb=zw>zp
            if pb: add(max(za,zp+.004) if za<zp+.3 else za,'arm'+k,arm+[palm],root=ro);it.append((None,'fing',k,fing))
            else: it.append((None,'fingb',k,fing));add(min(za,zp-.006),'arm'+k,arm+[palm],root=ro)
            gz[k]=(zp,pb)
        else: add(za,'arm'+k,[palm]+fing+arm,root=ro)
        store['fing'+k]=[cam(p.P) for p in fing]
    # collar and neck
    nb=nk+R@V(0,-.030,0);ang=[rad(a) for a in(28,75,125,180,235,285,332)];lo=[nb+R@V(.060*cos(a),-.012,.074*sin(a)) for a in ang];hi=[nb+R@V(.112*cos(a)-.004,.086+(.022 if i in(0,6) else .016 if i==3 else 0),.128*sin(a)) for i,a in enumerate(ang)];zh=z(hd)
    qb,qf=[],[]
    for i in range(6):
        Pq=np.array([lo[i],lo[i+1],hi[i+1],hi[i]]);m=Pq.mean(0);n=R@V(cos((ang[i]+ang[i+1])/2),0,sin((ang[i]+ang[i+1])/2));o_=float(n@(cam.pos-m))>0;(qf if o_ else qb).append(Part(Pq,BO if o_ else '#5B3340',BOD if o_ else INK,.09,flat=True,amt=.8))
    aw=float(R[:,0]@(cam.pos-ch))<0;zh=zh if aw else min(zh,zt-.035)
    neck=limb(nb-R[:,1]*.03,hd+Rh@V(-.01,-.09,0),.036,.036,SK,SKD,amt=1.8);zn=z(nk)
    znk=min(zh+.15,zt-.010) if not aw else min(zh+.012,zt-.002)
    if qb: add(min(zh+.16,zt-.008) if not aw else znk+.001,'colb',qb,lw=lw*.8,inner=.5,rim=False)
    it.append((znk,lambda:I.solid([neck],lw*.8,rim=False)))
    # head
    mir=lambda L:[(a,b,s_*c_) for a,b,c_ in L for s_ in(1,-1)]
    skull=[H(*p) for p in mir([(.118,.085,.062),(.100,.02,.114),(-.02,.05,.128),(-.115,.05,.075),(.088,-.048,.116),(.030,-.090,.094),(.100,-.148,.016),(.108,-.138,.012),(-.08,-.075,.07),(0,.13,.08)])];nose=[H(*p) for p in((.114,-.028,0),(.148,-.056,0),(.112,-.066,.012),(.112,-.066,-.012))];ears=[[H(*p) for p in((.012,.002,.118*s),(-.050,.030,.162*s),(-.042,-.030,.150*s),(.006,-.066,.112*s))] for s in(1,-1)]
    yh=float(Rh[:,0]@nz(cam.pos-hd));fs=[H(*p) for p in((.2,-.16,.2),(.2,.12,.2),(-.2,.12,.2),(-.2,-.16,.2))]
    head=Part(skull,SK,SKD,.20,amt=.85);ns=Part(nose,SK,SKD,.034,j=[(H(.112,-.048,0),.040)],amt=1.0);er=[Part(e_,SK,SKD,.05,j=[(H(.0,-.02,.118*s),.032)]) for e_,s in zip(ears,(1,-1))]
    vis=[e_ for e_,s in zip(er,(1,-1)) if float((cam.pos-hd)@(Rh@V(-.05,0,s)))>-.02]
    # hair: a cap, a wing behind, three teeth in front, a lock before each ear
    HT=(cloth or {}).get('hair');rt=H(-.075,.115,.035)
    if HT is None: HT=np.array([rt+nz(Rh@V(-1.,.75,.35))*.135*i for i in range(4)])
    e1=nz(HT[3]-HT[0]);vw=nz(cam.pos-HT[1]);
    def wing():
        W=[];
        for i in range(4): t_=nz(HT[min(3,i+1)]-HT[max(0,i-1)]);W.append(nz(np.cross(t_,vw)))
        r_=[.070,.130,.108,.0];A=[HT[i]+W[i]*r_[i] for i in range(4)];B=[HT[i]-W[i]*r_[i]*.72 for i in range(4)]
        up_=float(W[1]@V(0,1,0))>0
        if not up_: A,B=B,A
        Pn=[A[0],A[1],A[1]*.45+A[2]*.55+W[1]*(.030 if up_ else -.030),A[2]*.98+HT[2]*.02,HT[3]+(HT[3]-HT[2])*.35,B[2]*.35+HT[2]*.65,B[2]+(HT[3]-HT[2])*.22,B[1]*.45+B[2]*.55,B[1],B[0]];return Part(np.array(Pn),HR,HRD,.16,flat=True,amt=1.)
    cap=[H(*p) for p in mir([(.114,.092,.055),(.095,.055,.112),(.02,.010,.134),(-.055,-.055,.112),(-.105,-.070,.050),(.035,.168,.055),(.095,.140,.050),(-.075,.165,.055),(-.145,.075,.060),(-.135,.0,.075),(-.03,.09,.142)])]
    ff=[[H(.050,.165,.050),H(.104,.122,.100),H(.112,.036,.110),H(.128,.100,.040)],[H(.050,.170,.034),H(.126,.115,.056),H(.137,.040,.034),H(.128,.110,-.022)],[H(.050,.170,-.004),H(.126,.110,-.008),H(.127,.054,-.074),H(.104,.122,-.098)]]
    lk=[[H(.092,.085,.112*s),H(.030,.085,.138*s),H(.018,-.030,.142*s),H(.062,-.128,.118*s),H(.080,-.01,.128*s)] for s in(1,-1)]
    zw=z(HT[1]);tie=limb(HT[0]-(HT[1]-HT[0])*.12,HT[0]+(HT[1]-HT[0])*.16,.072,.066,OR,ORD);zwg=zh+.14 if yh>-.15 or zw>zh else zh-.16;add(zwg,'wing',[wing()],lw=lw);add(zwg-.001,'tie',[tie],lw=lw*.8)
    CP=Part(cap,HR,HRD,.24,amt=.9)
    if yh<-.35:   # from behind: all hair
        add(zh,'head',[head]+vis,rim=True);add(zh-.02,'cap',[CP]);
    else:
        add(zh+.05,'cap',[CP]);add(zh,'head',[head]+vis+[ns]);it.append((zh-.001,lambda:face(I,J,q,lw)))
        # scalp line in front: the hair above the forehead lies on the face
        fr=[Part(p,HR,HRD,.07,amt=.8) for p in ff];sc=Part([H(*p) for p in mir([(.122,.088,.055),(.100,.060,.115),(.035,.170,.055),(.095,.142,.050),(.0,.09,.138),(.0,.15,.09)])],HR,HRD,.2,amt=.6)
        lv=[Part(l_,HR,HRD,.06,j=[(H(.05,.085,.12*s),.05)]) for l_,s in zip(lk,(1,-1)) if float((cam.pos-hd)@(Rh@V(.10,0,s)))>-.05];sd=[Part([H(.075,.075,.122*s),H(.0,.10,.139*s),H(.0,.040,.137*s),H(-.055,.010,.134*s),H(-.115,-.02,.088*s),H(-.12,.08,.075*s)],HR,HRD,.14,amt=.9) for s in(1,-1) if float((cam.pos-hd)@(Rh@V(-.10,0,s)))>0];add(zh-.02,'fringe',sd+[sc]+lv+fr,inner=.55);it.append((zh-.021,lambda:brows(I,J,q,lw)))
    if qf: add(min(zh-.03,znk-.004) if aw else zh-.03,'colf',qf,lw=lw*.9,inner=.55)
    # pole last: it lies between palms and fingers
    if 'pole' in J:
        zp=[v[0] for v in gz.values()] or [z(J['pole'][0])];zb=sum(zp)/len(zp);am=[e for e in it if e[0] is not None]
        PI=pole_items(I,J,q,lw);cP,dP=J['pole'];l0,l1=q['pole'].get('l',(-.55,.75))
        zb=q['pole'].get('zb',0)+zb
        it=[e for e in it if e[0] is not None]+[(None,)+e[1:] for e in it if e[0] is None]
        fi=[e for e in it if e[0] is None];it=am+[(zb,PI[0][1])]+[(z(cP+dP*l1)+dz,f) for dz,f in PI[1:]]
        for e in fi:
            zp_,pb=gz[e[2]];it.append(((min(zp_,zb)-.004) if pb else max(zp_,zb)+.004,lambda P=e[3]:I.solid(P,lw*.72,inner=.5)))
        if q.get('zfix'): it=[e for e in it]
    it.sort(key=lambda e:-e[0])
    for e in it: e[1]()
    J['_parts']=store;return J
def face(I,J,q,lw):
    c,cam=I.c,I.cam;P=lambda s,v,f=0.:fpt(J,s,v,f);hd,Rh=J['head'],J['Rh'];g=q['frown']
    for i,s in enumerate((1,-1)):
        n=Rh@nz(V(1,0,.62*s))
        if float(n@(cam.pos-P(.06*s,-.01)))<.02: continue
        lid,lo=q['lid'][i],q['low'][i];a,b_=.0455,.0415;x0,y0=.0585*s,-.014
        if lid>.92:
            I.line3([P(x0-s*.045,y0+.004,.002),P(x0-s*.018,y0-.014,.002),P(x0+s*.022,y0-.014,.002),P(x0+s*.052,y0+.006,.001),P(x0+s*.068,y0+.004,.0)],lw*1.9,t=(.4,.2),pk=.5);continue
        O=[(-.98,.18),(-.62,.92),(.45,1.12),(1.16,.72),(.98,-.42),(.30,-1.),(-.66,-.86)];sh=lambda L:np.array([P(x0+s*u*a,y0+v*b_) for u,v in L]);E2=cam(sh(O));e=path(E2);I.c.drawPath(e,I.stroke(INK,lw*.55));I.poly2(E2,'#FFF9E6');c.save();c.clipPath(e,True)
        pr=.0215*q['pu'];ux,uy=x0+q['px']*.021,y0-.002+q['py']*.018;w_=1.;[I.poly2(cam(np.array([P(ux+g_*.92*cos(k*pi/3+pi/6),uy+g_*1.25*sin(k*pi/3+pi/6)) for k in range(6)])),h_) for g_,h_ in((pr*1.22,INK),(pr*1.05,'#E07B1E'),(pr*.74,INK))];I.poly2(cam(np.array([P(ux+d1*.0065+.004*s*0-.007,uy+d2*.0075+.012) for d1,d2 in((-1,-1),(1,-1),(1,1),(-1,1))])),'#FFF9E6')
        yy=y0+b_*(1.15-2.25*lid);sl=g*.016
        if lid>-.05: I.poly2(cam(np.array([P(x0-s*.07,y0+.09),P(x0+s*.07,y0+.09),P(x0+s*.055,yy+sl*.5),P(x0-s*.055,yy-sl*1.4)])),SKD)
        if lo>0: yl=y0-b_*(1.1-2.*lo);I.poly2(cam(np.array([P(x0-s*.07,y0-.09),P(x0+s*.07,y0-.09),P(x0+s*.055,yl-.004),P(x0,yl+.006),P(x0-s*.055,yl-.004)])),SK);I.line3([P(x0-s*.045,yl-.004),P(x0,yl+.006),P(x0+s*.05,yl-.004)],lw*.8,t=(.5,.5))
        c.restore();yq=yy if lid>.02 else y0+b_*1.4
        # the upper lid is the heaviest line in the face, with a corner outside
        L=[P(x0-s*.046,min(y0+b_*.30,yq-sl*1.3),.001),P(x0-s*.027,min(y0+b_*.95,yq-sl*.6),.002),P(x0+s*.021,min(y0+b_*1.14,yq+sl*.3),.002),P(x0+s*.054,min(y0+b_*.74,yq+sl*.5),.001),P(x0+s*.070,min(y0+b_*1.02,yq+sl*.6+.010),.0)];I.line3(L,lw*2.1,t=(.35,.2),pk=.66)
        if lid>.9: pass
    # under the nose, and the mouth
    
    m,mw,mc,mo=q['mouth'],.034*q['mw'],q['mc'],q['mo'];y=-.100;side=q.get('ms',0.)*.014
    if mo<.05: I.line3([P(mw+side,y+mc*.016,.002),P(mw*.4+side,y-mc*.006,.004),P(-mw*.4+side,y-mc*.006,.004),P(-mw+side,y+mc*.016+q.get('smirk',0)*.012,.002)],lw*1.1,t=(.5,.3))
    else:
        T=[P(mw+side,y+mc*.016,.002),P(mw*.5+side,y+.006,.004),P(-mw*.5+side,y+.006,.004),P(-mw+side,y+mc*.016,.002),P(-mw*.62+side,y-.012-mo*.030,.002),P(0+side,y-.016-mo*.040,.0),P(mw*.62+side,y-.012-mo*.030,.002)];M=cam(np.array(T));p=path(M);I.c.drawPath(p,I.stroke(INK,lw*1.1));I.poly2(M,'#4A1420');c.save();c.clipPath(p,True);I.poly2(cam(np.array([P(.06,y+.03),P(-.06,y+.03),P(-.06,y-.004),P(.06,y-.004)])),'#FFF9E6') if mc>-.3 else None;I.poly2(cam(np.array([P(.03,y-.03-mo*.024),P(-.03,y-.03-mo*.024),P(-.03,y-.09),P(.03,y-.09)])),'#E2553F');c.restore()
def brows(I,J,q,lw):
    cam=I.cam;P=lambda s,v,f=0.:fpt(J,s,v,f);hd,Rh=J['head'],J['Rh'];b=q['brow'];g=q['frown']
    for i,s in enumerate((1,-1)):
        if float((Rh@nz(V(1,0,.62*s)))@(cam.pos-P(.06*s,-.01)))<.02: continue
        x0=.0585*s;b=q['brow'] if not isinstance(q['brow'],(tuple,list)) else q['brow'][i]
        yb=.044+(b*.012 if b>0 else b*.026);B=[P(x0-s*.046,yb-.010-g*.030,.014),P(x0-s*.044,yb+.011-g*.030,.014),P(x0+s*.026,yb+.024+g*.012,.014),P(x0+s*.060,yb+.000+g*.010,.010),P(x0+s*.022,yb+.004+g*.010,.014)];B=cam(np.array(B));I.poly2(B,INK)
# ------------------------------------------------------------------ Squall
Q0=dict(base=(0,0,0),up=(0,1,0),yaw=0.,arrow=None,jaw=0.,wing=0.,tail=0.,lid=.25,bx=.3,by=0.,neck=0.,sq=1.,hop=0.,rod=.30,s=1.18)
def squall(I,q,lw=4.):
    """cut out of one sheet of iron. He turns on his rod; edge-on he's a line. His eye is a hole with a loose bolt in it"""
    q={**Q0,**q};c,cam=I.c,I.cam;b,u=V(q['base']),nz(V(q['up']));B=basis(q['yaw']);f=nz(perp(B[:,0],u));n=np.cross(f,u);s=q['s'];h=q['rod']*s;o=b+u*(h+q['hop']);X=lambda x,y,dz=0.:o+f*x*s*(2-q['sq'])+u*y*s*q['sq']+n*dz*s
    toward=1 if float(n@(cam.pos-o))>0 else -1;th=.010*toward
    PL=lambda L,dz=0.:np.array([X(x,y,dz) for x,y in L])
    rod=limb(b,o+u*.05*s,.0105*s,.0105*s,BR,BRD);items=[lambda:I.solid([rod],lw*.7)]
    # arrow below him, with its own mind; and the cross with four knobs
    ay=q['yaw'] if q['arrow'] is None else q['arrow'];A=nz(perp(basis(ay)[:,0],u));C_=np.cross(A,u);p=b+u*(h*.62);z0=cam.z(p)
    def arrow():
        I.solid([limb(p-A*.13*s,p+A*.15*s,.009*s,.009*s,RU,RUD),Part([p+A*.13*s+u*.042*s,p+A*.23*s,p+A*.13*s-u*.042*s,p+A*.155*s+C_*.006],RU,RUD,.05*s),Part([p-A*.10*s+u*.035*s,p-A*.10*s-u*.035*s,p-A*.19*s+u*.045*s,p-A*.16*s,p-A*.19*s-u*.045*s],RU,RUD,.05*s)],lw*.7,inner=0.)
    nk=q['neck'];t_=q['tail'];jw=q['jaw'];w=q['wing'];R2=lambda L,a,o_:[rot(p_,a,o_) for p_ in L];nr=-.55*nk
    body=[(.115,.055),(.085,.005),(.02,-.035),(-.055,-.025),(-.105,.030),(-.085,.075),(.01,.065),(.06,.095)]
    neck=R2([(.112,.050),(.118,.105),(.105,.165),(.060,.180),(.045,.130),(.010,.070),(.06,.02)],nr,(.05,.05));hd=[(.055,.150),(.050,.200),(.085,.222),(.125,.205),(.140,.180),(.130,.150),(.095,.140)];hc=rot((.09,.16),nr,(.05,.05));HD=lambda L:[(a+hc[0]-.09,b_+hc[1]-.16) for a,b_ in L]
    comb=HD([(.040,.170),(.018,.232),(.052,.222),(.058,.262),(.086,.232),(.108,.254),(.118,.212),(.10,.19)]);beak=HD(R2([(.128,.196),(.212,.170),(.128,.166)],.32*jw,(.128,.18)));bk2=HD(R2([(.128,.172),(.186,.158),(.124,.150)],-.75*jw,(.126,.165)));wat=HD(R2([(.118,.152),(.134,.150),(.132,.100),(.112,.118)],-.4*jw,(.12,.15)))
    tl=[];
    for i,(a,l) in enumerate(((2.55,.235),(2.95,.225),(3.40,.185))): a=a+t_*(i-.2)*-.16;b0=(-.075,.045);d=(cos(a),sin(a));m=(-d[1],d[0]);tl.append([(b0[0]-m[0]*.012,b0[1]-m[1]*.012),(b0[0]+d[0]*l*.55-m[0]*.050,b0[1]+d[1]*l*.55-m[1]*.050),(b0[0]+d[0]*l*1.05-m[0]*.022,b0[1]+d[1]*l*1.05-m[1]*.022-.0),(b0[0]+d[0]*l*.86+m[0]*.018,b0[1]+d[1]*l*.86+m[1]*.018),(b0[0]+d[0]*l*.4+m[0]*.022,b0[1]+d[1]*l*.4+m[1]*.022),(b0[0]+m[0]*.02,b0[1]+m[1]*.02)])
    fp=lambda L,cl,cd,wd=.08,amt=.8,j=():Part(PL(L),cl,cd,wd*s,flat=True,amt=amt,j=j);J1=[(X(.06,.09),.06*s)];J2=[(X(*rot((.07,.16),nr,(.05,.05))),.055*s)]
    def back(): I.solid([Part(PL(L,-th),IRD,IRD,.05*s,flat=True) for L in [body,neck,HD(hd)]+tl],lw,rim=False,inner=0.)
    ed=abs(float(n@nz(cam.pos-o)))
    def bird():
        back();I.solid([fp(L,IR if i%2==0 else mixc(IR,IRD,.45),IRD,.07) for i,L in enumerate(tl)],lw*.9,inner=.7);I.solid([fp(comb,RU,RUD,.05),fp(wat,RU,RUD,.03),fp(bk2,BRD,BRD,.02),fp(beak,BR,BRD,.035)],lw*.8,inner=.6)
        I.solid([fp(body,IR,IRD,.10),fp(neck,IR,IRD,.09,j=J1),fp(HD(hd),IR,IRD,.08,j=J2)],lw)
        if ed>.10:
            wg=R2([(.045,.062),(.050,.020),(-.040,-.012),(-.128,-.002),(-.085,.022),(-.120,.040),(-.060,.048),(-.075,.066)],-.9*w,(.030,.040));I.solid([Part(PL(wg,th*.7),mixc(IR,'#8FA3D6',.35),IRD,.05*s,flat=True)],lw*.7);I.poly2(cam(PL([(.028+.009*cos(k*pi/3),.040+.009*sin(k*pi/3)) for k in range(6)],th*.8)),INK)
            ex,ey=HD([(.092,.186)])[0];r=.027;E2=cam(PL([(ex+r*cos(k*pi/4+pi/8),ey+r*1.05*sin(k*pi/4+pi/8)) for k in range(8)],th*.8));e=path(E2);c.drawPath(e,I.stroke(INK,lw*.7));I.poly2(E2,'#FFE27A');c.save();c.clipPath(e,True);bx,by=ex+q['bx']*.012,ey+q['by']*.012;I.poly2(cam(PL([(bx+.0125*cos(k*pi/3),by+.0125*sin(k*pi/3)) for k in range(6)],th*.8)),INK);I.poly2(cam(PL([(bx-.005,by+.002),(bx+.005,by+.004),(bx+.005,by+.001),(bx-.005,by-.001)],th*.8)),'#FFE27A');L_=q['lid'];y_=ey+r*1.1-L_*r*2.2;tl_=q.get('tilt',.3)*.010
            if L_>.02: I.poly2(cam(PL([(ex-.05,ey+.05),(ex+.05,ey+.05),(ex+.05,y_-tl_),(ex-.05,y_+tl_)],th*.8)),IRD);I.line2(cam(PL([(ex-.03,y_+tl_*.6),(ex+.03,y_-tl_*.6)],th*.8)),lw*.7,t=(.8,.8))
            c.restore()
    zp=cam.z(p+A*.1);items+=[arrow,bird] if cam.z(p)>-9e9 else []
    for f_ in items: f_()
def beak(q):
    """middle of his beak and where it points"""
    q={**Q0,**q};b,u=V(q['base']),nz(V(q['up']));f=nz(perp(basis(q['yaw'])[:,0],u));s=q['s'];o=b+u*(q['rod']*s+q['hop']);h=rot((.170,.172),-.55*q['neck'],(.05,.05));return o+f*h[0]*s+u*h[1]*s,f
# ------------------------------------------------------------------ the Echo: it listens with nearly all of itself, and what it hears it becomes
E0=dict(T0,pel=(0.,.46,0.),fl=(.02,0.,.12,0.,16.,0.),fr=(-.02,0.,-.12,0.,-16.,0.),hl=(.10,-.30,.24),hr=(.10,-.30,-.24),el=(-.4,-.3,.9),er=(-.4,-.3,-.9),ear=(0.,0.),fan=(0.,0.),aiml=(1.,.25,.45),aimr=(1.,.25,-.45),eye=1.,lid=(0.,0.),ch=(0.,2.,0.))
def mimic(q,**k):
    """whatever she does, it does: her pose for its body"""
    a=.46/.80;o={**T0,**q};o['pel']=(o['pel'][0]*a,o['pel'][1]*a,o['pel'][2]*a)
    for f in('fl','fr'): o[f]=(o[f][0]*a,o[f][1]*a,o[f][2]*a*1.25)+tuple(o[f][3:])
    o.update(pole=None,squall=None,ear=(0.,0.),fan=(0.,0.),eye=1.,**{a_:E0[a_] for a_ in('aiml','aimr')});o.update(k);o['pel']=(o['pel'][0],max(.16,o['pel'][1]),o['pel'][2]);return o
def echo(I,q,lw=4.,sz=1.,shells=0,pulse=0.,dark=0.,J=None,shell_w=1.,skin=True,hollow=None):
    """sz: how high it is in metres, ears not counted. shells: how many outlines of itself it wears (pulse: they travel). dark 0: small and lime, 1: big, black, only its edge can be seen"""
    q={**E0,**q};k=sz;cam=I.cam;c=I.c;o=V(q['at']);J=J or solve(dict(q,at=(0.,0.,0.)),B_=PE);S=lambda p:o+p*k;z=lambda p:cam.z(S(p));R,Rp,Rh=J['Rc'],J['Rp'],J['Rh'];ch,pel,hd=J['chest'],J['pel'],J['head'];px=cam.px(S(pel))*k
    A,B=(mixc(LM,'#C2217C',dark*2),mixc(LMD,'#5A1560',dark*2)) if dark<.5 else (mixc('#C2217C','#34205A',dark*2-1),mixc('#5A1560','#120A24',dark*2-1));G=[]
    def add(d,parts,tag=''): G.append((d,parts,tag))
    for s_,sn in(('l',1),('r',-1)):
        hip,kn,an=J['hip'+s_],J['knee'+s_],J['ank'+s_];so,Rf=J['foot'+s_];f=lambda *p:S(so+Rf@V(p));out=nz(kn-(hip+an)/2)
        add((z(hip)+2*z(kn)+z(an))/4+.02*k,[limb(S(hip),S(kn),.052*k,.034*k,A,B,corner=[S(kn+out*.062)],j=[(S(hip),.07*k)]),limb(S(kn),S(an),.034*k,.030*k,A,B,corner=[S(kn+out*.062)],j=[(S(kn),.044*k)]),Part([f(-.045,.075,.035),f(-.045,.075,-.035),f(-.060,0,.045),f(-.060,0,-.045),f(.04,.085,.032),f(.04,.085,-.032),f(.17,.045,.075),f(.20,0,.088),f(.225,0,.030),f(.225,0,-.030),f(.20,0,-.088),f(.17,.045,-.075)],A,B,.12*k,j=[(S(an),.045*k)])])
        Sh,e,w=J['S'+s_],J['elb'+s_],J['wri'+s_];out=nz(e-(Sh+w)/2);d,n=J['H'+s_];a=np.cross(n,d)*sn;hp=[S(w-d*.01+a*.032),S(w-d*.01-a*.032),S(w+d*.085+a*.070),S(w+d*.085-a*.062),S(w+d*.05+n*.03),S(w+d*.05-n*.03)];cs_=dict(fist=(1.,1.,1.),rest=(.35,.35,.35),shh=(0.,1.15,1.25)).get(q['g'+s_],(0.,0.,0.))
        fg=[Part([S(w+d*.055+a*(y-.026)),S(w+d*.055+a*(y+.026)),S(w+d*(l-.07*cl)+a*(y*1.5-.024)+n*(.02+.07*cl)),S(w+d*(l-.07*cl)+a*(y*1.5+.024)+n*(.02+.07*cl)),S(w+d*(l*.6)+a*y*1.4+n*.045)],A,B,.045*k,j=[(S(w+d*.07+a*y),.034*k)]) for y,l,cl in((.046,.185 if q['g'+s_]!='shh' else .27,cs_[0]),(0.,.21 if q['g'+s_]!='shh' else .165,cs_[1]),(-.046,.175 if q['g'+s_]!='shh' else .15,cs_[2]))]
        add((z(Sh)+2*z(e)+3*z(w))/6-.02*k,[limb(S(Sh),S(e),.040*k,.028*k,A,B,corner=[S(e+out*.055)],j=[(S(Sh),.06*k)]),limb(S(e),S(w),.029*k,.036*k,A,B,corner=[S(e+out*.055)],j=[(S(e),.036*k)]),Part(hp,A,B,.10*k,j=[(S(w),.042*k)])]+fg,'arm')
    C=lambda *p:S(ch+R@V(p));E=lambda *p:S(pel+Rp@V(p));H=lambda *p:S(hd+Rh@V(p));mir=lambda L:[(a_,b_,s__*c_) for a_,b_,c_ in L for s__ in(1,-1)]
    low=[E(*p) for p in mir([(.06,-.07,.045),(-.06,-.07,.045),(.0,-.05,.095)])];mid=[C(*p) for p in mir([(.105,.0,.085),(-.10,.0,.085),(.0,.0,.158)])];top=[H(*p) for p in mir([(.075,.125,.175),(-.075,.13,.165),(.125,.01,.150),(-.11,.0,.150),(.03,.0,.222),(.0,.155,.10)])]
    body=[Part(low+mid,A,B,.24*k,j=[(C(0,0,0),.16*k)]),Part(mid+top,A,B,.34*k,j=[(C(0,0,0),.17*k)])];er=[];inn=[]
    for i,s__ in enumerate((1,-1)):   # two horns. They turn to what they hear: aim; fold: laid back; fan: how wide the mouth of the horn is
        a_=q['ear'][i];g=rad(-95*a_);d0=V((.02,-.10)[i],1.,(.95,.55)[i]*s__);d0=V(d0[0]*cos(g)+d0[1]*sin(g),d0[1]*cos(g)-d0[0]*sin(g),d0[2]);D=nz(Rh@d0);am=nz(Rh@V(q['aiml' if i==0 else 'aimr'])) if not q.get('aimw') else nz(V(q['aimw'])-S(hd));mN=nz(am+D*.35);rt=hd+Rh@V(-.01,.105,.120*s__);big_=(.62,1.22)[i];wide=(.165+.050*q['fan'][i])*(1-.30*a_)*big_;le=(.24,.31)[i]*(1-.10*a_);M_=rt+D*le;md=rt+D*le*.42
        r0,r1,r2=[S(np.asarray(z_)) for z_ in(ring(rt,D,(.040,.060)[i],6),ring(md,D,(.048,.082)[i],6),ring(M_,mN,wide,8,ref=(.2,1.,.1)))]
        er+=[Part(np.vstack([r0,r1]),A,B,.10*k,j=[(S(rt),.06*k)]),Part(np.vstack([r1,r2]),A,B,.24*k,j=[(S(md),.056*k)])];inn.append((S(M_),mN,r2,wide*k))
    zb=(z(ch)+z(hd))/2;fr=float(Rh[:,0]@(cam.pos-S(hd)))>0;add(zb+(.01*k if fr else -.05*k),er+body);G.sort(key=lambda g:-g[0]);U=[orient(hull(cam(p.P))) for _,g,_t in G for p in g if cam.v(p.P)[:,2].min()>.08]
    if hollow and U:   # only the outline of what it was, going out
        u=path(*U);w,g=hollow;c.saveLayer(None,None);c.drawPath(u,I.stroke(INK,2*(g+w+lw*.5)));c.drawPath(u,I.stroke(LM,2*(g+w)));c.drawPath(u,I.stroke(INK,2*g+.01));k_=I.stroke(INK,2*max(.1,g-lw*.5));k_.setBlendMode(skia.BlendMode.kClear);c.drawPath(u,k_);c.restore();return J
    if shells and U:
        u=path(*U);w=shell_w*px*.050
        for i in range(shells,0,-1): r=(i-1+pulse)*w+lw;c.drawPath(u,I.stroke(DGD if dark>.3 else INK,2*(r+w*.62)));c.drawPath(u,I.stroke(LM,2*(r+w*.36)))
    if not skin: return J
    def horns():
        for M_,mN,r2,wd in inn:
            if float(mN@(cam.pos-M_))<=0: continue
            q_=cam(r2);m=cam.one(M_-mN*wd*.55);deep=[cam(M_-mN*wd*d_+(r2-M_)*g_) for d_,g_ in((0,.80),(.30,.55),(.55,.28))];c.drawPath(path(q_),I.stroke(INK,lw*.8));I.poly2(q_,A if dark<.5 else LM);[I.poly2(p_,h_) for p_,h_ in zip(deep,(('#5E1450',LMD,INK) if dark<.5 else ('#120A24',LM,'#120A24')))]
    def features():
        if not fr: return
        for i,s__ in enumerate((1,-1)):
            if float((Rh@nz(V(1,0,.7*s__)))@(cam.pos-H(.1,0,.09*s__)))<.03: continue
            F=lambda s,v:H(.130-1.1*s*s-.25*max(0,v-.03),v,s);x0,y0,r=.092*s__,.040,.066*q['eye'];lid=q['lid'][i];E2=cam(np.array([F(x0+r*a_*s__,y0+r*b_) for a_,b_ in((-.75,.62),(.30,1.),(1.0,.55),(.92,-.45),(.05,-1.),(-.80,-.55))]));e=path(E2);c.drawPath(e,I.stroke(INK,lw*1.2));I.poly2(E2,'#FFFBE8');c.save();c.clipPath(e,True);ux,uy=x0+q['px']*.028,y0+q['py']*.026;pr=.026*q['pu'];I.poly2(cam(np.array([F(ux+pr*a_,uy+pr*1.45*b_) for a_,b_ in((-1,0),(-.45,1.),(.45,1.),(1,0),(.45,-1.),(-.45,-1.))])),INK);I.poly2(cam(np.array([F(ux-.010+a_*.008,uy+.018+b_*.009) for a_,b_ in((-1,-1),(1,-1),(1,1),(-1,1))])),'#FFFBE8')
            if lid>0: yy=y0+r*(1.1-2.2*lid);g=q['frown']*.030;I.poly2(cam(np.array([F(x0-.12*s__,y0+.14),F(x0+.12*s__,y0+.14),F(x0+.12*s__,yy+g*1.),F(x0-.12*s__,yy-g*1.6)])),B);I.line3([F(x0-.07*s__,yy-g),F(x0+.07*s__,yy+g*.6)],lw,t=(.8,.8))
            c.restore()
        F=lambda s,v:H(.130-1.1*s*s,v,s) if v>-.02 else H(.130-1.1*s*s-(-.02-v)*.12,v,s);mo=q['mo'];mw=.050*q['mw'];y=-.060
        if mo<.05: I.line3([F(mw,y+q['mc']*.016),F(mw*.4,y-q['mc']*.004),F(-mw*.4,y-q['mc']*.004),F(-mw,y+q['mc']*.016)],lw*.9,h=INK if dark<.5 else LM,t=(.5,.4))
        else:   # the mouth is a loudspeaker
            h=.030+.075*mo;w=mw*(.7+1.1*mo);yc=y-.022-.02*mo;M=[cam(np.array([F(g*w*a_,yc+g*h*b_) for a_,b_ in((-1,.35),(-.55,1),(.55,1),(1,.35),(.85,-.6),(.4,-1),(-.4,-1),(-.85,-.6))])) for g in(1.,.70,.42)];c.drawPath(path(M[0]),I.stroke(INK if dark<.5 else LM,lw*1.4));[I.poly2(m,h_) for m,h_ in zip(M,('#2A0A2C',LMD if dark<.5 else LM,'#120A24'))]
    for d_,g,tg in G:
        if q.get('only') and tg!=q['only']: continue
        I.solid(g,lw,rim=dark<.5,inner=.6)
        if g is not G[0][1] or 1:
            if g[-1] is body[-1]: horns();features()
    return J
