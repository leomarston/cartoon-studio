"""act.py: the whole figure is a new drawing in every pose. The sack hangs on a line of action, the head and the ears come after it.
him(c,p)  p: S=[neck .. tail] the line of action, w=how fat, belly, head(rot,sx,sy,drag=(dx,dy)), h={face}, la/ra=([shoulder,elbow,wrist],hand,angle), lf/rf=([hip,knee,ankle],angle), order
small(c,p) the small one, any pose    cookie(I,...) the biscuit, also edge on    dry(c,...) a dry brush for what is too fast"""
from crumb import *
from turn import *
def spine(S,n=41): Q,L=even(spl([tuple(a) for a in S]),4.);t=np.linspace(0,1,n);d=np.linspace(0,1,len(Q));Q=np.c_[np.interp(t,d,Q[:,0]),np.interp(t,d,Q[:,1])];T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None]+1e-6;return Q,T,L
def smooth(A,n=9):
    B=np.vstack([np.repeat(A[:1],n,0),A,np.repeat(A[-1:],n,0)]);k=np.hanning(2*n+1);k/=k.sum();return np.vstack([A[:1],np.c_[np.convolve(B[:,0],k,'valid'),np.convolve(B[:,1],k,'valid')][1:-1],A[-1:]]) if len(A)>4 else A
def pick(A,f): d=np.r_[0,np.cumsum(np.hypot(*np.diff(A,axis=0).T))]/1.;d/=d[-1]+1e-9;return [(float(np.interp(t,d,A[:,0])),float(np.interp(t,d,A[:,1]))) for t in f]
def sack(S,w=1.,belly=1.,bot=1.,neck=1.,prof=None):
    """twelve points in the order of body.py: neck at the back, down, round, up to the neck in front"""
    Q,T,L=spine(S,61);k=w*(344./max(150.,L))**.42;N=np.c_[T[:,1],-T[:,0]];u=np.linspace(0,1,61);bk=prof[0] if prof else (42*neck,72,100,108,86);fr=prof[1] if prof else (92,128*belly,104*belly,64,44*neck)
    B_h=np.interp(u,(0,.17,.43,.70,.90,1.),(*bk,bk[-1]*.72))*np.where(u>0,k,1);F_h=np.interp(u,(0,.18,.45,.72,.93,1.),(*fr[::-1],fr[0]*.72))*np.where(u>0,k,1)
    A=clean(Q-N*B_h[:,None],Q,np.minimum(B_h,F_h),.80);C=clean(Q+N*F_h[:,None],Q,np.minimum(B_h,F_h),.80);A,C=smooth(A,5),smooth(C,7);o=pick(A,(0,.19,.45,.70,.93));o.append(tuple(Q[-1]+T[-1]*(24+10*w)*bot));o+=pick(C,(.94,.72,.46,.20,0.));o[0]=(*o[0],0);o[-1]=(*o[-1],0);return o
class TW:
    """the head goes where the neck is; what is far from the neck comes later (drag), and it can be pulled long"""
    def __init__(s,x,y,a,sx=1.,sy=1.,drag=(0.,0.),bend=0.,ax=0.): s.x,s.y,s.a,s.sx,s.sy,s.d,s.b,s.ax=x,y,math.radians(a),sx,sy,drag,bend,math.radians(ax)
    def __call__(s,P):
        r=[];c_,s_=cos(s.a),sin(s.a);ca,sa=cos(s.ax),sin(s.ax)
        for p in P:
            u,v=p[0]-680,p[1]-560;u,v=u*ca+v*sa,-u*sa+v*ca;u,v=u*s.sx,v*s.sy;u,v=u*ca-v*sa,u*sa+v*ca;h=max(0.,-v-60)/260.;g=s.b*h*h;u,v=u*cos(g)-v*sin(g),u*sin(g)+v*cos(g);x,y=s.x+u*c_-v*s_,s.y+u*s_+v*c_;k=(math.hypot(u,v)/300.)**1.6;r.append((x+s.d[0]*k,y+s.d[1]*k)+tuple(p[2:]))
        return r
PP=dict(S=[(0,-470),(0,-300),(4,-130)],w=1.,belly=1.,bot=1.,neck=1.,hd=(0.,1.,1.,(0.,0.)),bend=0.,ax=0.,view='side',h={},la=None,ra=None,lf=None,rf=None,flip=1,x=0.,y=0.,s=1.,noff=(0,0),aw=1.,lw=1.,ro='front',extra=None,behind=None,prof=None)
def shift(L,dx,dy): return [(a[0]+dx,a[1]+dy)+tuple(a[2:]) for a in L]
def him(c,p):
    p={**PP,**p};c.save();c.translate(p['x'],p['y']);c.scale(p['s']*p['flip'],p['s']);z=ZOOM[0];ZOOM[0]=z*p['s'];I=Pen(c,4.1,sd({k:v for k,v in p.items() if k not in('extra','behind')}))
    def arm(A,c_,sh,near):
        if not A: return
        k=p['aw']*(A[3] if len(A)>3 else 1.);limb(I,A[0],(52*k,46*k,40*k,34*k),c_,sh,((.2 if near else 1,.9),)*2);hand(I,A[1],*A[0][-1][:2],A[2],c_,A[4] if len(A)>4 else 1)
    def leg(A,c_,sh):
        if not A: return
        k=p['lw'];limb(I,A[0],(56*k,48*k,38*k),c_,sh);foot(I,*A[0][-1][:2],A[1],c_,A[2] if len(A)>2 else 1)
    def hd_():
        nx,ny=p['S'][0][:2];nx+=p['noff'][0];ny+=p['noff'][1];r,sx,sy,dr=p['hd']
        if p['view']=='side': head(c,I,{**F0,'px':0.,**p['h']},TW(nx,ny,r,sx,sy,dr,p['bend'],p['ax']))
        else: c.save();c.translate(nx,ny);c.scale(sx,sy);(front if p['view']=='front' else back)(c,{**p['h'],'rot':r},0,0);c.restore()
    p['behind'] and p['behind'](I)
    if p['view']=='back': hd_()
    arm(p['la'],GS,None,False);leg(p['lf'],GS,None);bd=sack(p['S'],p['w'],p['belly'],p['bot'],p['neck'],p['prof']);cx=np.mean([a[0] for a in bd]);cy=np.mean([a[1] for a in bd]);inn=lambda a,k:(cx+(a[0]-cx)*k,cy+(a[1]-cy)*k);I.fill(bd,G)
    if p['view']!='back': I.clip(bd,lambda:(I.fill([(*bd[-1][:2],0)]+[(a[0]+(a[0]-cx)*.3,a[1]+(a[1]-cy)*.3) for a in bd[-1:5:-1]]+[(*inn(bd[5],1.3),0)]+[inn(a,.30) for a in bd[6:-1]]+[(*bd[-1][:2],0)],GL),I.fill([(*inn(bd[0],1.3),0)]+[inn(a,1.35) for a in bd[1:6]]+[(*inn(bd[5],.80),0)]+[inn(a,.76) for a in bd[4:0:-1]],GS)))
    else: I.clip(bd,lambda:I.fill([(*inn(bd[0],1.3),0)]+[inn(a,1.35) for a in bd[1:6]]+[(*inn(bd[5],.80),0)]+[inn(a,.70) for a in bd[4:0:-1]],GS))
    I.line(bd[:7],ends=(.3,.3));I.line(bd[6:],ends=(.3,.3));leg(p['rf'],G,(GS,1))
    if p['ro']=='under': arm(p['ra'],G,(GS,-1),True)
    if p['view']!='back': hd_()
    if p['ro']=='front': arm(p['ra'],G,(GS,-1),True)
    p['extra'] and p['extra'](I);ZOOM[0]=z;c.restore()
# ------------------------------------------------------------------ the small one: (0,0) is the middle of it on the ground line of its feet
MD,MDS,MDT='#85746A','#6A5B55','#4E423F'
BD0=[(x-1130,y-770) for x,y,*_ in BD];BDc=[len(p)>2 for p in BD]
SM=dict(x=0.,y=0.,s=1.,flip=1,b=(0,-150,0.,1.,1.),sh=0.,g=(0.,0.),l=1.,r=1.,ear=0.,edrag=0.,la=None,ra=None,lf=None,rf=None,order='front',slant=0.,extra=None,behind=None,gs=1.,upright=False)
EAR0=[(-10,-102,0),(-4,-150),(30,-186),(76,-190),(96,-170,0),(66,-168),(38,-146),(30,-96,0)];EAR1=[(-12,-102,0),(-18,-160),(-12,-210),(6,-250),(20,-270,0),(28,-220),(30,-160),(30,-96,0)];EARm=[(-8,-94,0),(10,-130),(54,-140),(102,-110),(116,-54,0),(90,-86),(60,-102),(32,-80,0)]
def small(c,p):
    p={**SM,**p};c.save();c.translate(p['x'],p['y']);c.scale(p['s']*p['flip'],p['s']);z=ZOOM[0];ZOOM[0]=z*p['s'];I=Pen(c,3.9,sd({k:v for k,v in p.items() if k not in('extra','behind')}));bx,by,r,sx,sy=p['b'];c_,s_=cos(math.radians(r)),sin(math.radians(r))
    def T(P):
        o=[]
        for a in P: u=a[0]*sx+p['sh']*-a[1];v=a[1]*sy;o.append((bx+u*c_-v*s_,by+u*s_+v*c_)+tuple(a[2:]))
        return o
    def leg(L):
        if not L: return
        limb(I,L[0],(17,15,13),MD);x,y=L[0][-1][:2];f=place([(-12,-4),(8,-8),(34,4),(38,14),(4,18),(-14,12)],x,y,math.radians(L[1]));I.fill(f,MD);I.line(f,3.8,closed=True)
    def arm(L):
        if not L: return
        limb(I,L[0],(17,16,15,14),MD);x,y=L[0][-1][:2];a=math.radians(L[1]) if len(L)>1 else 0;h=place([(-10,-10),(4,-18),(24,-16),(30,-6),(18,6),(2,10),(-10,4)],x,y,a);I.fill(h,MD);I.line(h,3.8,closed=True)
    p['behind'] and p['behind'](I);leg(p['lf']);arm(p['la']);e=lp(EAR0,EAR1,p['ear']) if p['ear']>=0 else lp(EAR0,EARm,-p['ear']);e=[(a[0]+p['edrag']*max(0,-a[1]-96)/100.,a[1])+tuple(a[2:]) for a in e];e=T(e);I.fill(e,MD);I.line(e)
    if p['order']=='legsfront': pass
    else: leg(p['rf'])
    b=T([(a[0],a[1])+((0,) if k else ()) for a,k in zip(BD0,BDc)]);I.fill(b,MD);I.clip(b,lambda:I.fill(T([(110,-130,0),(74,-70),(66,0),(20,56),(-70,66),(-90,110,0),(130,110,0)]),MDS));I.line(b,closed=True);I.ticks([(*q[:2],a) for q,a in zip(T([(50,-40),(62,-6),(20,38),(-26,52),(10,-78)]),(.5,.9,1.,1.4,.2))],13,3.,MDT)
    if p['order']=='legsfront': leg(p['rf'])
    gx,gy=-32+p['g'][0],-18+p['g'][1];gs=p['gs'];T0=T
    if p['upright']:
        q0=T0([(0,0)])[0][:2];T=lambda P:[(q0[0]+a[0]*gs_[0],q0[1]+a[1]*gs_[1])+tuple(a[2:]) for a in P];gs_=p['upright'];gx,gy=p['g']
    O=lambda a,b_,dx=0,dy=0:T([(gx+dx+a*gs*cos(t),gy+dy+b_*gs*sin(t)) for t in np.linspace(0,2*pi,18,endpoint=False)]);E=O(44,50);E2=O(44,50,11,2);I.fill(E2,'#9A6A2B');I.line(E2,3.8,closed=True);I.fill(E,'#D8A446');I.clip(E,lambda:I.fill(T([(gx+52*gs,gy-52*gs),(gx+30*gs,gy+8*gs),(gx-8*gs,gy+42*gs),(gx-48*gs,gy+44*gs),(gx+2,gy+68*gs,0),(gx+72*gs,gy+38*gs,0)]),'#BB8334'));I.line(E,4.,closed=True);I.line(T([(gx+31*gs*cos(t),gy+36*gs*sin(t)) for t in np.linspace(.6,5.4,16)]),2.6,(.3,.3),'#9A6A2B')
    for x,o,sg in((gx-17*gs,p['l'],1),(gx+15*gs,p['r'],-1)):
        if o<.12: I.line(T([(x-9,gy-4),(x,gy-9),(x+10,gy-4)]),6.,(.5,.5))
        elif o<0.: pass
        elif p['slant']:
            sl=p['slant']*sg*4;h=T([(x-10,gy-7*o-sl,0),(x+10,gy-7*o+sl,0),(x+8,gy+4+9*o),(x,gy+7+12*o),(x-8,gy+4+9*o)]);I.fill(h,INK);I.line(T([(x-15,gy-7*o-sl*1.5),(x+15,gy-7*o+sl*1.5)]),4.6,(.6,.6))
        else: h=T([(x-8,gy-4),(x-2,gy-4-17*o),(x+7,gy-6),(x+6,gy+4+10*o),(x,gy+6+12*o),(x-7,gy+2+6*o)]);I.fill(h,INK)
    arm(p['ra']);p['extra'] and p['extra'](I);ZOOM[0]=z;c.restore()
# ------------------------------------------------------------------ the biscuit
def cookie(I,x,y,w=206.,h=148.,r=0.,sq=1.,bite=False,thick=0.,back=False,turn=1.,big=1.):
    """sq: how much of its face one sees, 1 all .. 0 edge on (it is squeezed across its short side). thick: how thick the edge is then"""
    c=I.c;c.save();c.translate(x,y);c.rotate(math.degrees(r));turn=max(.09,abs(turn));c.scale(turn*big,big);sq=max(.02,abs(sq))
    p,R=bisc(I,0,0,w,h,0.)
    if not bite: p=skia.Path();E=[]
    if not bite:
        nx,ny=9,7
        for i in range(nx): E+=[(-w/2+w*i/nx,-h/2,0),(-w/2+w*(i+.5)/nx,-h/2-9)]
        for i in range(ny): E+=[(w/2,-h/2+h*i/ny,0),(w/2+9,-h/2+h*(i+.5)/ny)]
        for i in range(nx): E+=[(w/2-w*i/nx,h/2,0),(w/2-w*(i+.5)/nx,h/2+9)]
        for i in range(ny): E+=[(-w/2,h/2-h*i/ny,0),(-w/2-9,h/2-h*(i+.5)/ny)]
        p=path(spl(E,True))
    M=skia.Matrix();M.setScale(1.,sq);q=skia.Path();p.transform(M,q)
    if thick: 
        e=skia.Path(q);e.offset(0,thick);U=skia.Op(q,e,skia.kUnion_PathOp);g=skia.Path();g.addRect(skia.Rect(-w/2-4,min(0,thick),w/2+4,max(0,thick)));U=skia.Op(U,g,skia.kUnion_PathOp);c.drawPath(U,skia.Paint(AntiAlias=True,Color=col('#A97838')));Q=opath(U);I.line(np.vstack([Q,Q[:1]]),4.,(1,1),raw=True)
    c.drawPath(q,skia.Paint(AntiAlias=True,Color=col('#DDAE6C' if not back else '#D2A05E')));c.save();c.clipPath(q,doAntiAlias=True);I.fill([(-140,h*.24*sq,0),(0,h*.30*sq),(140,h*.20*sq,0),(140,140,0),(-140,140,0)],'#C48F50');c.restore();Q=opath(q);I.line(np.vstack([Q,Q[:1]]),4.,(1,1),raw=True)
    if sq>.16:
        for a in(-66,-33,0,33,66):
            for b in(-42,-8,28):
                if bite and a<0 and b<-10: continue
                c.drawOval(skia.Rect.MakeXYWH(a-4,b*sq-3.4*max(.4,sq),8.,6.8*max(.4,sq)),skia.Paint(AntiAlias=True,Color=col('#8E5F2F')))
    c.restore()
# ------------------------------------------------------------------ too fast to see
def dry(c,P,w,cols,n=9,seed=1,a=.9,fade=(.1,.5),gap=.35):
    """a dry brush along P: hairs that stop and begin again. No blur"""
    Q,L=even(spl([tuple(q) for q in P]),6.);T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None]+1e-6;N=np.c_[-T[:,1],T[:,0]];R=np.random.RandomState(seed);n_=len(Q)
    for i in range(n):
        o=(i+.5)/n*2-1;o+=R.randn()*.05;col_=cols[min(len(cols)-1,int((o+1)/2*len(cols)))] if len(cols)>1 else cols[0];k=int(R.uniform(0,fade[0])*n_);end=int(n_*(1-R.uniform(0,fade[1])))
        while k<end:
            m=int(R.uniform(.12,.5)*n_);j=min(end,k+m)
            if j-k>4: ww=w/n*R.uniform(.7,1.5);Z=Q[k:j]+N[k:j]*(o*w/2);t=np.linspace(0,1,j-k);hw=ww/2*np.clip(np.minimum(t*6,(1-t)*3.5),0,1)*(1+.25*np.sin(t*40+i));c.drawPath(path(np.vstack([Z+N[k:j]*hw[:,None],(Z-N[k:j]*hw[:,None])[::-1]])),skia.Paint(AntiAlias=True,Color=col(col_,a)))
            k=j+int(R.uniform(.0,gap)*n_*.5)+2
def dust(I,x,y,s=1.,seed=1,c_='#E6DBC4',sh='#C9B99C',a=1.):
    """a small cloud, drawn: scallops, open at the bottom"""
    R=np.random.RandomState(seed);n=7;P=[]
    for i in range(n): t=pi+pi*i/(n-1);r=1+.18*R.randn();P.append((x+s*52*cos(t)*r,y+s*34*sin(t)*r-6*s))
    E=[]
    for p,q in zip(P,P[1:]): m=((p[0]+q[0])/2,(p[1]+q[1])/2);d=(m[0]-x,m[1]-y);l=math.hypot(*d)+1e-6;E+=[(*p,0),(m[0]+d[0]/l*15*s,m[1]+d[1]/l*15*s)]
    E.append((*P[-1],0));I.fill(E+[(x+30*s,y+4*s),(x-30*s,y+4*s)],c_,a=a);I.line(E,3.2,(.3,.3),'#5E463A')
def paper(bg,f,cam=None):
    """f(c) drawn over bg; cam=(k,cx,cy)"""
    if cam:
        k,cx,cy=cam[:3];ZOOM[0]=k
        if k!=1 or (cx,cy)!=(960,540): bg=cv2.warpAffine(bg,np.float32([[k,0,960-cx*k],[0,k,540-cy*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        g=lambda c:(c.translate(960-cx*k,540-cy*k),c.scale(k,k),f(c));o=over(bg,g);ZOOM[0]=1.;return o
    ZOOM[0]=1.;return over(bg,f)
def sheet(L,out,cols=4,w=640,h=640,s=.9,bg=(214,226,230),y0=600,sil=False):
    rows=(len(L)+cols-1)//cols;S=skia.Surface(w*cols,h*rows);c=S.getCanvas();c.clear(0)
    for i,f in enumerate(L): c.save();c.clipRect(skia.Rect.MakeXYWH(w*(i%cols),h*(i//cols),w,h));c.translate(w*(i%cols)+w/2,h*(i//cols)+y0*h/640);c.scale(s,s);ZOOM[0]=1.;f(c);c.restore()
    a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3:].astype(np.float32)/255;o=(a[...,:3]*(0 if sil else 1)*al+np.array(bg)*(1-al)).astype(np.uint8);cv2.imwrite(out,o,[1,90])
