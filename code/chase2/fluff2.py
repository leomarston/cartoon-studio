"""FLUFF, second drawing: a scruffy ball of lint with long ears, three-quarter view to the right. Ground at y=0, about 210 high without ears."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from ink import *
FU,FUD='#A596C4','#7F6FA3';LI='#E6DDEE';PK,PKD='#7B689D','#5A4368';CA,CAL,CAD='#3F86B5','#7DB9DC','#27587E';MO,TO='#5A1628','#D8596B';WH='#FBF7EE'
BASE=dict(bend=0.,sx=1.,sy=1.,taper=.10,lean=0.,up=0.,rot=0.,earN=(-.30,.45,1.),earF=(.16,.35,.96),eye=(1.,1.),es=1.,look=(.15,.1),pup=1.,lid=(0.,0.),lida=(0.,0.),low=(0.,0.),brow=(0.,0.),browa=(0.,0.),browk=0.,mouth='smile',m=1.,puff=0.,chew=0.,hN=(-86,-26,'rest',0.),hF=(112,-34,'rest',0.),eN=1.,eF=-1.,fN=(-26,0,0.),fF=(44,-3,0.),legs=True,cap=(0,0,0.),thread=0.,sway=0.,hide='',shad=False,over='',btn=11.,form=1.,turn=None,nod=None,stance=1.)
HANDS=dict(
 open=([(0,-9),(9,-13),(13,-26),(18,-37),(27,-37),(28,-26),(27,-17,0),(40,-24),(55,-29),(62,-23),(56,-15),(41,-9,0),(58,-8),(69,-1),(60,7),(41,5,0),(53,12),(58,21),(49,26),(33,19),(16,15),(0,10)],[[(12,-6),(18,2),(17,10)]]),
 fist=([(0,-9),(9,-17),(24,-20),(37,-13),(42,0),(38,13),(24,19),(9,15),(0,10)],[[(41,-3),(33,-4),(26,-3)],[(41,6),(33,6),(27,6)],[(14,-15),(24,-9),(28,-1),(20,2)]]),
 point=([(0,-9),(8,-16),(22,-18),(44,-17),(66,-16),(73,-9),(65,-3),(42,-3,0),(43,7),(36,16),(21,18),(8,14),(0,10)],[[(41,5),(33,5),(27,4)],[(14,-9),(26,-6),(30,2),(20,6)]]),
 rest=([(0,-8),(10,-13),(20,-22),(27,-19),(25,-9,0),(38,-12),(49,-8),(46,0,0),(48,7),(38,12,0),(32,17),(18,15),(6,12),(0,9)],[[(46,-1),(36,-1),(30,0)],[(39,10),(32,8),(26,7)]]),
 flat=([(0,-9),(14,-13),(16,-24),(24,-27),(29,-19),(30,-13,0),(48,-13),(62,-9),(63,-1),(50,3,0),(56,8),(46,14),(28,13),(12,12),(0,10)],[[(50,2),(38,1),(32,1)]]))
def hand(P,x,y,a,kind,mir=1,s=1.,col=FU):
    O,Cs=HANDS[kind];ca,sa=cos(a),sin(a);T=lambda L:[(x+(q[0]*ca-q[1]*mir*sa)*s,y+(q[0]*sa+q[1]*mir*ca)*s,*q[2:]) for q in L];w=P.warp;P.warp=None;X=P.shape(T(O),col);[P.line(T(c_),P.w*.75) for c_ in Cs];P.warp=w;return X
def band(P,S,w,col=FU,step=2.):
    """an arm: a band along S that gets narrower inside a tight bend, so that an elbow is round and nothing crosses itself"""
    X,L=even(cr(S,False,10),step,False);m=len(X)
    if m<8: P.tube(S,w,col,ends=(False,True));return
    d=np.gradient(X,axis=0);l=np.hypot(d[:,0],d[:,1])+1e-9;nx,ny=d[:,1]/l,-d[:,0]/l;W=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(w)),np.array(w,float))*.5;pw=lambda V,r:np.convolve(np.pad(V,r,'edge'),np.ones(2*r+1)/(2*r+1),'valid');ka=pw(np.gradient(np.unwrap(np.arctan2(d[:,1],d[:,0])))/step,4);WA=pw(np.minimum(W,.78/np.maximum(-ka,1e-4)),4);WB=pw(np.minimum(W,.78/np.maximum(ka,1e-4)),4)
    A=np.c_[X[:,0]+nx*WA,X[:,1]+ny*WA];B=np.c_[X[:,0]-nx*WB,X[:,1]-ny*WB];P.c.drawPath(topath(np.vstack([A,B[::-1]])),fillp(col));P.stroke(A,P.w*.9,False,(.05,0.));P.stroke(B,P.w*.9,False,(.05,0.))
def arm(P,S,H,elbow,kind,rot,mir,s=1.,w=(21,17,15),col=FU,join=True):
    """from the shoulder S to the wrist H, elbow = how far the arm bows"""
    (x0,y0),(x1,y1)=S,H;dx,dy=x1-x0,y1-y0;d=hypot(dx,dy)+1e-6;nx,ny=-dy/d,dx/d;b=elbow*min(46.,18+.22*d,8+.52*d);M=(x0+dx*.45+nx*b,y0+dy*.45+ny*b);ww=P.warp;P.warp=None;band(P,[(x0,y0),(x0+dx*.20+nx*b*.66,y0+dy*.20+ny*b*.66),M,(x0+dx*.74+nx*b*.62,y0+dy*.74+ny*b*.62),(x1,y1)],w,col);P.warp=ww;a=atan2(y1-M[1],x1-M[0])+rot;hand(P,x1,y1,a,kind,mir,s,col)
def foot(P,x,y,a,m=1,s=1.,col=LI):
    ca,sa=cos(a),sin(a);T=lambda L:[(x+(q[0]*m*ca-q[1]*sa)*s,y+(q[0]*m*sa+q[1]*ca)*s,*q[2:]) for q in L];w=P.warp;P.warp=None;P.shape(T([(-24,-4),(-25,-16),(-12,-26),(12,-27),(38,-25),(60,-18),(68,-7),(58,1),(20,2),(-12,2)]),col);P.line(T([(60,-15),(52,-11),(48,-5)]),P.w*.75);P.line(T([(47,-20),(40,-14),(38,-7)]),P.w*.75);P.warp=w
def ear(P,bx,by,a,bend,L,far=False):
    """a = away from upright, bend = how far the tip hangs over"""
    n=8;S=[];an=a-pi/2;x,y=bx,by;st=152*L/n
    for i in range(n+1): S.append((x,y,an));x+=cos(an)*st;y+=sin(an)*st;an+=bend*(.25+1.7*i/n)/n*1.35
    W=[15,22,27,29.5,29,26,20,12,3];lf=[(q[0]+sin(q[2])*w,q[1]-cos(q[2])*w) for q,w in zip(S,W)];rt=[(q[0]-sin(q[2])*w,q[1]+cos(q[2])*w) for q,w in zip(S,W)];P.shape(lf+[(x+cos(an)*3,y+sin(an)*3)]+rt[::-1],FU if not far else FUD if 0 else FU)
    k=.56;o=3;lf=[(q[0]+sin(q[2])*(w*k-o),q[1]-cos(q[2])*(w*k-o)) for q,w in zip(S[1:],W[1:])];rt=[(q[0]-sin(q[2])*(w*k+o),q[1]+cos(q[2])*(w*k+o)) for q,w in zip(S[1:],W[1:])];X=P.fill(lf[:-1]+[(S[-1][0],S[-1][1])]+rt[:-1][::-1],PK);P.line(lf[:-1],P.w*.55,(.5,.5),INK)
def body(sway=0.,seed=0):
    """a lump of lint: soft lobes of different sizes, a few loose wisps on the side away from the face"""
    V=[-104,-80,-58,-41,-24,-6,14,33,50,70,92,113,131,152,170,190,211,232];B=[.10,.12,.09,.075,.06,.05,.055,.07,.09,.075,.10,.09,.13,.12,.15,.13,.14,.11];WI={12:.17,14:.22,16:.20,1:.13}
    q=lambda a,r:(2+96*r*cos(math.radians(a))*(1+.05*sin(math.radians(a))),-110+97*r*sin(math.radians(a))*(1 if math.sin(math.radians(a))<0 else .97));O=[]
    for i,a in enumerate(V):
        b=V[(i+1)%len(V)]+(360 if i==len(V)-1 else 0);h=B[i]*(1+.14*sin(seed*2.3+i*1.9));d=b-a;s_w=5*sway
        O+=[(*q(a,.985),0),q(a+d*.20,1+h*.62),q(a+d*.50+s_w*.4,1+h),q(a+d*.82,1+h*.66)]
        if i in WI: O[-1:]=[(*q(b-3+9+s_w,1+h+WI[i]),0),(*q(b-2,1+h*.42),0)]
    return O
FUZZ=[([(-78,-120),(-68,-112),(-66,-100)],),([(-70,-86),(-58,-80),(-54,-68)],),([(-46,-150),(-38,-142),(-38,-130)],),([(-56,-48),(-44,-46),(-36,-36)],),([(-20,-34),(-10,-32),(-4,-24)],),([(-14,-196),(-8,-188),(-10,-178)],),([(-84,-92),(-74,-90),(-70,-80)],)]
LIGHT=[1.,-1.]                                               # where the light comes from: right, above
def formshade(c,B,flip,k=1.,dx=30.,dy=26.,rim=True,rr=7.):
    """what is turned away from the light, in one flat tone with the edge of his own lobes; and a thin bright rim on the other side"""
    if not isinstance(B,skia.Path): B=topath(np.asarray(B)[:,:2])
    lx,ly=LIGHT[0]*(1 if flip>0 else -1),LIGHT[1];A=skia.Path();A.addPath(B);A.offset(lx*dx,ly*dy);q=skia.Op(B,A,skia.PathOp.kDifference_PathOp);q and c.drawPath(q,skia.Paint(AntiAlias=True,Color=C('#6B5796',.42*k)))
    if rim: A=skia.Path();A.addPath(B);A.offset(-lx*rr,-ly*rr*1.15);q=skia.Op(B,A,skia.PathOp.kDifference_PathOp);q and c.drawPath(q,skia.Paint(AntiAlias=True,Color=C('#CDBFE6',.62*k)))
def clip_(P,x,y,a,s=1.):
    """a paper clip that has been in there for years"""
    ca,sa=cos(a),sin(a);X=cr([(x+(q[0]*ca-q[1]*sa)*s,y+(q[0]*sa+q[1]*ca)*s) for q in((-6,14),(-8,-14),(0,-22),(9,-14),(9,18),(2,26),(-5,20),(-4,-8),(1,-12),(4,-8),(4,12))],False,6);P.stroke(X,3.2+P.w*1.3,False);P.stroke(X,3.2,False,col='#C9C3B4')
# ---- the head turns. turn: 1 the usual three-quarter view, 0 straight at us, -1 three quarters the other way, 2.3 profile. nod: 1 up, -1 chin on the chest. stance 0: he stands facing us
YAW=24.
def _i(t,*q): return float(np.interp(t,[a for a,_ in q],[b for _,b in q]))
def onball(t,x0,R=100.):
    """something that sits on the ball at x0 in the usual view: where it is now and how narrow"""
    a0=math.asin(x0/R);a=a0+math.radians(YAW*(t-1));return (R*sin(a) if abs(a)<pi/2 else R*(1 if a>0 else -1)),max(0.,cos(a))/cos(a0),a
def nose_x(t): return 147.*sin(math.radians(YAW*min(2.6,abs(t))))+.21*min(1.,abs(t))
def muzzle_map(t,nod):
    a=abs(t);sg=1 if t>=0 else -1;nx=nose_x(a);wn=(50+17.2*sin(math.radians(YAW*a)))/57.;wf=50*max(.10,cos(math.radians(min(85.,YAW*a*1.35))))/42.216;wf=wf if a!=1 else 1.;wn=wn if a!=1 else 1.;nx=nx if a!=1 else 60.
    def T(L): return [(sg*(nx+(q[0]-60)*(wn if q[0]<60 else wf)),q[1]-32*nod,*q[2:]) for q in L]
    return T
def eye_at(t,i):
    if t==1: return ((14,28.),(62,18.5))[i]
    a=math.radians(YAW*t+(-15,15)[i]);return 100*sin(a)-(1.6,.9)[i]*max(-1,min(1,t)),28.4*max(0.,cos(a))**1.6
# ---- he turns his head to what he looks at: the eyes go first, the head follows, the ears come last. CLK is set by the renderer: [shot, frame, how many times drawn in this frame]
CLK=[None,0,0];_ST={};AUTO=[True]
def head(p,flip):
    if not AUTO[0]: p['turn']=1. if p['turn'] is None else p['turn'];p['nod']=p['nod'] or 0.;return 0.
    lx,ly=p['look'];free=p['turn'] is None and not p['over'];T=(_i(lx,(-1,-.45),(-.5,.32),(0,.88),(.35,1.),(1,1.45)) if free else 1. if p['turn'] is None else p['turn']);N=(_i(ly,(-1,.42),(0,0),(.35,-.08),(1,-.5)) if free else 0.) if p['nod'] is None else p['nod']
    key=CLK[2];CLK[2]+=1;o=_ST.get(key);v=0.
    if CLK[0] is not None:
        if o and o[0]==CLK[0] and o[1]==CLK[1]:                  # the same drawing again, for a second frame
            p['turn'],p['nod']=o[2],o[3]
            if free: p['look']=(max(-1,min(1,lx-.30*(o[2]-1))),max(-1,min(1,ly+.35*o[3])))
            return o[5]
        if o and o[0]==CLK[0] and 1<=CLK[1]-o[1]<=2:
            dt=CLK[1]-o[1]
            t0,n0=o[2],o[3]
            if o[4]!=flip: t0=-t0                                # he has turned round: the head comes after, past us
            a=1-(1-(.60 if free else .70))**dt;v=(T-t0)*a;T=t0+v;N=n0+(N-n0)*(1-.66**dt);v/=dt
        _ST[key]=(CLK[0],CLK[1],T,N,flip,v)
    if abs(T-1)<.012: T=1.
    if abs(N)<.012: N=0.
    p['turn'],p['nod']=T,N
    if free: p['look']=(max(-1,min(1,lx-.30*(T-1))),max(-1,min(1,ly+.35*N)))
    return v
def sewnear(P,W,bx,by,a):
    """the far ear is sewn on again: five stitches with yellow thread across its root"""
    an=a-pi/2;ex,ey=bx+cos(an)*20,by+sin(an)*20;nx,ny=-sin(an),cos(an)
    for i in range(5):
        u=-20+10*i;q=3 if i%2 else -3;L=W(np.array([(ex+nx*u-cos(an)*8,ey+ny*u-sin(an)*8),(ex+nx*(u+q)+cos(an)*9,ey+ny*(u+q)+sin(an)*9)],float));ww=P.warp;P.warp=None;P.stroke(L,4.6+P.w*.9,False);P.stroke(L,4.2,False,col='#D9AE57');P.warp=ww
def fluff(c,x,y,s=1.,w=4.6,flip=1,seed=0,**k):
    p={**BASE,**k};v_=head(p,flip)
    if abs(v_)>.02: p['earN']=(p['earN'][0]-.55*v_,p['earN'][1]-.8*v_,p['earN'][2]);p['earF']=(p['earF'][0]-.55*v_,p['earF'][1]-.8*v_,p['earF'][2])
    c.save();c.translate(x,y-p['up']*s);c.rotate(math.degrees(p['rot']));c.scale(s*flip,s);W=bender(p['bend'],210.,0.,p['sx'],p['sy'],p['taper']*-1,p['lean']);P=Pen(c,w/s,W,seed);at=lambda X,Y:tuple(W(np.array([[X,Y]],float))[0]);lo=at(0,-20)
    # behind
    ts=p['thread'];tn,nd,stc=p['turn'],p['nod'],p['stance'];eb_=(_i(tn,(-1,-34),(0,-31),(1,-22),(2.3,-9)),_i(tn,(-1,22),(0,31),(1,34),(2.3,24)))
    def leg(f,hx,m): (h:=at(hx,-22));P.warp=None;P.tube([(h[0],h[1]),((h[0]+f[0])/2+4,(h[1]+f[1]-18)/2),(f[0]-6*m,f[1]-16)],(22,19,18),FU,ends=(False,False));P.warp=W;foot(P,*f,m)
    if p['legs']: leg(p['fF'],42 if stc==1 else 36,1);'L' in p['over'] or leg(p['fN'],-26 if stc==1 else -36,1 if stc>.5 else -1)
    P.line([(-40,-190),(-66,-226),(-104,-232),(-128,-206),(-112,-186)],P.w*.62,(.0,.35));ear(P,eb_[1],-196+6*nd,*p['earF'],far=True)
    hF,hN=p['hF'],p['hN'];back=p['over']
    if 'F' not in back and 'F' not in p['hide']: arm(P,at(80 if stc==1 else 84,-86),hF[:2],p['eF'],hF[2],hF[3],1,hF[4] if len(hF)>4 else 1.)
    nr=lambda: arm(P,at(-50,-92),hN[:2],p['eN'],hN[2],hN[3],-1,hN[4] if len(hN)>4 else 1.)
    'n' in back and 'r' not in back and 'N' not in p['hide'] and nr()
    'e' in p['hide'] or ear(P,eb_[0],-198+6*nd,*p['earN'])
    'n' in back and 'r' in back and nr()                        # 'nr': the near hand holds something on his head, in front of the ear
    # the ball
    B=P.shape(body(p['sway'],seed),FU);tp_=0. if tn==1 else 86*(sin(math.radians(YAW*tn))-sin(math.radians(YAW)));P.fill([(q[0]+tp_,q[1]-16*nd,*q[2:]) for q in[(-22,-50,0),(-16,-66),(0,-72,0),(12,-84),(34,-84,0),(50,-92),(70,-82,0),(86,-76),(90,-56,0),(92,-40),(76,-28,0),(62,-16),(38,-18,0),(18,-10),(-2,-20,0),(-20,-30)]],LI,1.,B)
    if p['form']>0: formshade(c,B,flip,p['form']);P.stroke(B,None,True)
    [P.line(L[0],P.w*.8,(.45,.55)) for L in FUZZ];P.warp=None;ck=onball(tn,-70.);bk=onball(tn,-34.);'k' in p['hide'] or ck[2]<-1.35 or clip_(P,*at(ck[0],-62)[:2],-.7+.3*sin(ts),1.);bx_,by_=at(bk[0],-104-12*nd);bw_=1. if tn==1 else max(.0,min(1.06,bk[1]))
    if bk[2]<-1.38: pass                                         # round the corner
    elif p.get('bisc'):                                          # a button made of biscuit
        from props_b import cookiebtn;c.save();c.translate(bx_,by_);c.scale(max(.25,bw_),1.);cookiebtn(c,0,0,p['bisc'],.05,P.w*.9,0.,.25);c.restore()
    elif p['btn']>0:
        r_=p['btn'];P.shape([(bx_+r_*bw_*cos(a),by_+r_*sin(a)) for a in np.linspace(0,2*pi,10 if r_<12 else 16,endpoint=False)],'#C9A24A',P.w*.7)
        if r_>=12: P.stroke(cr([(bx_+r_*.70*bw_*cos(a),by_+r_*.70*sin(a)) for a in np.linspace(0,2*pi,14,endpoint=False)],True),P.w*.45,True,col='#8E6528')
        [P.fill([(bx_+(dx_*r_/11.+2.1*r_/11.*cos(a))*bw_,by_+dy_*r_/11.+2.1*r_/11.*sin(a)) for a in np.linspace(0,2*pi,8,endpoint=False)],INK) for dx_,dy_ in((-3,-3),(3,3))]
    else:                                                        # two loose threads and a dent where it was
        P.fill([(bx_+13*bw_*cos(a),by_+10*sin(a)) for a in np.linspace(0,2*pi,10,endpoint=False)],FUD);[P.line([(bx_+q,by_),(bx_+q*3-6,by_+12+3*sin(ts+q)),(bx_+q*2.2-10,by_+30),(bx_+q*4-6,by_+42+4*sin(ts+q))],P.w*.7,(.0,.4),'#C9A24A') for q in(-3,4)]
    P.warp=W
    face(P,c,p,B)
    if 'c' not in p['hide']: cap(P,c,p,W,at)
    if p.get('sew') and 'e' not in p['hide']: sewnear(P,W,eb_[1],-196+6*nd,p['earF'][0])
    if 'L' in back:                                              # the near leg in front of him: he scratches himself with it
        f=p['fN'];h=at(-52,-26);P.warp=None;P.tube([h,(h[0]*.4+f[0]*.6-34,h[1]*.45+f[1]*.55+6),(f[0]-2,f[1]-10)],(24,22,19),FU,ends=(False,False));foot(P,*f,1);P.warp=W
    if 'F' in back and 'F' not in p['hide']: arm(P,at(92,-58),hF[:2],p['eF'],hF[2],hF[3],1,hF[4] if len(hF)>4 else 1.)
    if 'n' not in back and 'N' not in p['hide']:
        S=at(-46 if stc==1 and tn>=1 else -78 if stc!=1 else _i(tn,(-1,-82),(0,-70),(1,-46)),-88);arm(P,S,hN[:2],p['eN'],hN[2],hN[3],-1,hN[4] if len(hN)>4 else 1.)
    c.restore();return at
def cap(P,c,p,W,at):
    ox,oy,r=p['cap'];cx_=2 if p['turn']==1 else _i(p['turn'],(-1,-2),(1,2));up_=max(0.,p['nod']);dn_=max(0.,-p['nod']);b=at(cx_-22*up_*p['turn']+8*dn_*p['turn'],-212+4*up_+5*dn_);r=r-.30*up_*p['turn']+.10*dn_*p['turn'];t=at(cx_-22*up_*p['turn']+8*dn_*p['turn'],-222+4*up_+5*dn_);an=atan2(t[1]-b[1],t[0]-b[0])+pi/2+r;ca,sa=cos(an),sin(an);T=lambda L:[(b[0]+ox+q[0]*ca-q[1]*sa,b[1]+oy+q[0]*sa+q[1]*ca,*q[2:]) for q in L];P.warp=None;n=9;z=[]
    for i in range(n+1):
        t=pi-pi*i/n;z.append((41*cos(t),4+12*sin(t),.0));
        if i<n: t2=pi-pi*(i+.5)/n;z.append((43*cos(t2),9+13*sin(t2)))
    P.shape(T([(-31,-15),(-40,-2)]+z+[(40,-2),(31,-15),(16,-23),(-16,-23)]),CA)
    [P.line(T([(38*cos(pi-pi*i/n),6+11*sin(pi-pi*i/n)),(31*cos(pi-pi*i/n),-6+8*sin(pi-pi*i/n))]),P.w*.55,(0.,.5)) for i in range(1,n)];e=[(29*cos(a),-15+8.5*sin(a)) for a in np.linspace(0,2*pi,12,endpoint=False)];P.shape(T(e),CAL,P.w*.6);P.warp=W
def face(P,c,p,B):
    es=p['es'];kind=p['mouth'];m=p['m'];pf=p['puff'];tn,nd=p['turn'],p['nod'];M=muzzle_map(tn,nd);MS=lambda L,*a:P.shape(M(L),*a);ML=lambda L,*a:P.line(M(L),*a);MF=lambda L,*a:P.fill(M(L),*a)
    # eyes: two tall ovals leaning on each other
    E=[]
    for i,(ex,ey,rx,ry) in enumerate(((14,-147,28.,38),(62,-150,18.5,31))):
        o=p['eye'][i]
        if tn!=1: ex,rx=eye_at(tn,i);ry=22+16*(rx/28.)**.6 if rx>3 else 0.
        ey-=(17 if nd>0 else 25)*nd;ry*=1-.12*abs(nd)
        if .14<=o<.66: p['lid']=tuple(max(p['lid'][j],1-o) if j==i else p['lid'][j] for j in(0,1));o=1.                # half shut is a lid, not a squeezed eye
        k=es*(1. if o<=1 else o);ry2=ry*(o if o<1 else 1.)*es*(o if o>1 else 1.);rx2=rx*(1+.18*(es-1))*(1+.10*max(0,1-o));E.append((ex+(-3 if i==0 else 3)*(es-1)*3,ey-(es-1)*20-max(0,o-1)*20,rx2,ry2,o,i))
    for ex,ey,rx,ry,o,i in (E[::-1] if tn>=0 else E):
        if rx<6.5: continue                                      # round the corner
        if o<.14: P.line([(ex-rx*.95,ey+8),(ex-rx*.3,ey-3),(ex+rx*.35,ey-3),(ex+rx*.95,ey+7)],P.w*1.25,(.25,.25));P.line([(ex-rx*.5,ey+16),(ex,ey+13),(ex+rx*.5,ey+16)],P.w*.6,(.5,.5));continue
        O=[(ex+rx*cos(a)*(1+(.07 if i==0 else -.10)*sin(a)),ey+ry*sin(a)*(1+(.0 if i==0 else .06)*cos(a))) for a in np.linspace(0,2*pi,14,endpoint=False)];X=P.shape(O,WH,P.w*.85);lk=p['look'];pr=(10.2 if i==0 else 8.2)*p['pup'];px,py=ex+lk[0]*(rx-pr*.75),ey+lk[1]*(ry-pr*1.2)
        def pup():
            if pr>.5: P.fill([(px+pr*cos(a)*.92,py+pr*1.42*sin(a)) for a in np.linspace(0,2*pi,12,endpoint=False)],INK)
            l,la=p['lid'][i],p['lida'][i]
            if l: yy=ey-ry+2*ry*l;q=[(ex-rx*1.5,ey-ry*1.7,0),(ex+rx*1.5,ey-ry*1.7,0),(ex+rx*1.5,yy+la*rx*1.5,0),(ex,yy-5*(1-abs(la))),(ex-rx*1.5,yy-la*rx*1.5,0)];P.fill(q,FU);P.line([q[4][:2],q[3],q[2][:2]],P.w*.95,(0,0))
            lo=p['low'][i]
            if lo: yy=ey+ry-2*ry*lo;q=[(ex-rx*1.5,ey+ry*1.7,0),(ex+rx*1.5,ey+ry*1.7,0),(ex+rx*1.5,yy+5,0),(ex,yy-5),(ex-rx*1.5,yy+5,0)];P.fill(q,FU);P.line([q[4][:2],q[3],q[2][:2]],P.w*.8,(0,0))
        P.clip(X,pup)
    # muzzle
    ch=5*sin(p['chew']) if kind=='chew' else 0;ny=-112+(-3 if kind in('scream','laugh') else 0)+ch*.4;drop=dict(scream=46,laugh=30,o=10,gulp=4).get(kind,0)*m
    if kind in('scream','laugh'):
        h=52*m if kind=='scream' else 34*m;Z=MS([(14,-92),(34,-98),(58,-99),(84,-95),(99,-88),(97,-70+h*.15),(90,-76+h*.8),(72,-72+h),(46,-72+h),(24,-78+h*.8),(12,-74+h*.15)],MO)
        def ins(): MS([(26,-70+h*.78),(40,-78+h*.62),(56,-73+h*.66),(72,-79+h*.62),(88,-70+h*.8),(76,-60+h),(40,-60+h)],TO,P.w*.6);ML([(57,-73+h*.68),(56,-68+h*.9)],P.w*.6,(0,.5))
        P.clip(Z,ins)
    elif kind=='o': MS([(58+13*m*cos(a),-66+17*m*sin(a)) for a in np.linspace(0,2*pi,12,endpoint=False)],MO)
    elif kind=='gulp': MS([(60+6*m*cos(a),-72+7*m*sin(a)) for a in np.linspace(0,2*pi,10,endpoint=False)],MO)
    tx,ty=60,-80+ch*.6+(2 if kind in('scream','laugh') else 0)
    if kind not in('flat','gulp','o','wobble','grit'): MS([(tx-15,ty-6),(tx-17,ty+15),(tx-10,ty+20),(tx-2,ty+18,0),(tx-1,ty-6)],WH,P.w*.75);MS([(tx-1,ty-6),(tx-1,ty+18,0),(tx+7,ty+19),(tx+12,ty+14),(tx+12,ty-6)],WH,P.w*.75)
    a,b=pf*14,(ch if kind=='chew' else 0);wd=8 if kind in('scream','laugh','smile') else 0
    far=[(62,-106),(78,-109),(94,-102),(101+a*.6,-90-b),(97+a*.6,-78+b*.4),(82,-74),(66,-80)];near=[(58,-104),(40,-109),(18-wd*.3,-104),(3-a-wd,-91+b),(6-a-wd,-77+b),(22,-70+b*.5),(46,-74),(60,-82)]
    X=cr(far+[(0,0)],False);MS(far,LI,P.w*.85);MS(near,LI,P.w*.9);MF([(50,-101),(66,-101),(66,-83),(50,-83)],LI);ML([(59,-98),(60,-88),(61,-81)],P.w*.75,(.1,.2))
    [MF([(q+2*cos(a_),r+2*sin(a_)) for a_ in np.linspace(0,2*pi,6,endpoint=False)],FUD) for q,r in((26,-92),(35,-87),(27,-83),(84,-91),(79,-86))]
    if kind=='smile' and abs(tn)<.5: ML([(114+wd,-86),(121+wd,-92),(127+wd,-91)],P.w*.9,(.2,.4))
    if kind=='smile': ML([(6-wd,-86),(-1-wd,-92),(-7-wd,-91)],P.w*.9,(.2,.4));ML([(8,-74),(24,-62),(42,-62)],P.w*.8,(.5,.3))
    if kind=='smirk': ML([(4,-84),(-8,-94),(-15,-92)],P.w*1.05,(.2,.4));ML([(6,-76),(18,-64),(40,-63)],P.w*.85,(.4,.4))
    if kind=='flat': ML([(42,-64),(58,-61),(74,-64)],P.w*1.05,(.3,.3))
    if kind=='wobble': P.stroke(P.pts(M([(34+i*6,-64+(4.5*m if i%2 else -4.5*m)) for i in range(9)]),False),P.w,False)
    if kind=='grit':
        Z=MS([(26,-72),(58,-76),(92,-72),(94,-54),(60,-50),(24,-54)],WH);P.clip(Z,lambda:([ML([(q,-80),(q-1,-46)],P.w*.6,(0,0)) for q in(36,47,58,69,80)],ML([(20,-62),(60,-64),(98,-62)],P.w*.6,(0,0))))
    if kind=='chew': ML([(30,-68+b),(46,-64+b),(60,-67)],P.w*.9,(.3,.3));pf and ML([(-8-a,-96),(-14-a,-86),(-10-a,-76)],P.w*.7,(.4,.4))
    MS([(46,ny-7),(60,ny-11),(74,ny-7),(69,ny+3),(60,ny+8),(51,ny+3)],PKD,P.w*.8)
    # brows
    for (ex,ey,rx,ry,o,i) in E:
        if rx<6.5: continue
        bh,ba=p['brow'][i],p['browa'][i]
        if bh or ba or p['browk']: by=ey-ry-9-24*bh;L=[(ex-rx*.95,by+5-ba*rx*.95),(ex-rx*.1,by-6+p['browk']*8),(ex+rx*.95,by+5+ba*rx*.95)];P.stroke(P.pts(L,False),P.w*2.1,False,(.35,.45))
if __name__=='__main__':
    POS=[dict(),
     dict(mouth='chew',chew=1.2,puff=1.,eye=(.05,.05),hN=(20,-62,'fist',-.5),hF=(104,-58,'fist',2.6),eN=.8,eF=-.9,over='F',earN=(-.55,.8,1.),earF=(.5,-.5,1.),bend=.06),
     dict(sy=1.34,sx=.82,taper=-.12,mouth='scream',m=1.25,eye=(1.22,1.2),es=1.12,pup=.38,look=(.05,.0),brow=(.45,.45),browa=(-.35,.3),earN=(-.16,-.15,1.4),earF=(.18,.1,1.4),hN=(-150,-210,'open',-.2,1.1),hF=(178,-215,'open',.2,1.1),eN=-1.,eF=1.,up=46,fN=(-34,34,-.35),fF=(50,32,.4),bend=-.10,cap=(-6,-70,.5)),
     dict(bend=.42,lean=.20,mouth='scream',m=.85,look=(-.95,-.05),eye=(1.1,1.08),pup=.7,brow=(.2,.2),browa=(-.3,.25),earN=(-1.35,-.55,1.1),earF=(-1.10,-.5,1.1),hN=(-116,-96,'fist',0.),hF=(196,-150,'open',0.),eN=1.1,eF=.9,fN=(-112,-32,.95),fF=(104,-22,-.5),sx=1.04),
     dict(bend=-.16,mouth='smirk',lid=(.46,.44),lida=(.04,-.02),look=(.55,.12),brow=(.02,.30),browa=(.12,-.12),earN=(-.25,-.9,1.),earF=(.42,.95,1.),hN=(-104,-52,'fist',2.2),eN=-1.5,hF=(132,-172,'point',-.3),eF=1.1),
     dict(sy=.84,sx=1.12,taper=.2,mouth='wobble',eye=(1.05,1.05),pup=.42,look=(0.,-.1),brow=(.05,.05),browa=(-.5,.45),earN=(-1.25,-.9,.95),earF=(1.2,.9,.95),hN=(30,-52,'fist',-.4),hF=(92,-52,'fist',2.9),eN=.7,eF=-.7,over='F')]
    F=[]
    for i,p in enumerate(POS): fr=Frame('#C9B27C');fr.c.drawPath(circle(960,985,360,40),fillp('#A48D5A'));fluff(fr.c,930,985,2.9,9.,seed=i,**p);F.append(fr.arr())
    sheet(F,'fluff2.png',3,640)
