"""eisen.py: who's in "Knight shift". A suit of armour with nobody in it but two eyes, two eyebrows and a moustache. And something flat that only wants to clean. python3 eisen.py -> /tmp/eisen.jpg
Poses are put down point by point, as in ../samt"""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H_,'../samt'))
from wer import *
from wer import _n
ST,STD,STL='#9DB1CF','#5B6C96','#DCE9FA';KE,KED='#4A5578','#2C3352';GO,GOD='#E9B949','#A8722E';BL,BLD='#3F63C4','#273F86';FEU,FEUD='#E8443F','#9C2136';BART,BARTD='#D9D3E6','#928CB4';DU='#0D0B1E';AG='#FFD84A'
R0=dict(sp=((0.,-188.),(2.,-226.),(6.,-296.),(8.,-352.)),sr=(30.,34.,56.,18.),hd=(12.,-392.),ti=0.,ya=.5,no=0.,hs=1.,
 al=((-74.,-250.),(-62.,-178.)),ar=((84.,-250.),(78.,-176.)),pl='faust',pr='faust',wl=1.6,wr=1.5,gl=1.,gr=1.,bl=1,br=-1,
 ll=((-24.,-104.),(-34.,-54.),(-34.,-14.)),lr=((36.,-104.),(34.,-54.),(38.,-14.)),fl=0.,fr=0.,sl=1.,sr_=1.,
 sw=((-40.,-86.),(-96.,-94.),(-142.,-60.),(-160.,-8.)),lid=(.1,.1),px=.4,py=0.,pu=.5,br_=0.,an=.25,mu=0.,vi=0.,rot=0.,sq=1.,vl=0,vr=1,flip=1,rock=0.,schwert=None,teile='lrLRtk',glanz=0.,kopf='helm',ka=-1.2)
# teile: which of him are still there. l r: arms, L R: legs, t: the middle, k: the head. handschuh: 0 the right glove is gone
def schuh(x,y,a,s=1.,fl=1):
    P=[(-20,-20),(-24,2),(-18,14,0),(48,14,0),(74,6,0),(44,-10),(18,-22)];return move(blob([(p[0]*s,p[1]*s*fl)+tuple(p[2:]) for p in P]),x,y,a)
def handschuh(G,w,a,kind,s=1.,b=1,near=True,lw=4.6):
    cl,cd=(ST,STD) if near else (mixc(ST,STD,.5),STD);cu=polar(w,a+pi,16*s);n=(-sin(a),cos(a));G.group([(z,cl) for z in handp(w,a,kind,1.12*s,b)],[(ell(w[0]-4*s,w[1]+15*s,22*s,11*s),cd)],lw=lw*.9);T=[(cu[0]+n[0]*25*s-cos(a)*18*s,cu[1]+n[1]*25*s-sin(a)*18*s),(w[0]+n[0]*14*s+cos(a)*4*s,w[1]+n[1]*14*s+sin(a)*4*s),(w[0]-n[0]*14*s+cos(a)*4*s,w[1]-n[1]*14*s+sin(a)*4*s),(cu[0]-n[0]*25*s-cos(a)*18*s,cu[1]-n[1]*25*s-sin(a)*18*s)];sg=1 if n[1]>=0 else -1;G.group([(poly(T),cl)],[(poly([(cu[0]-cos(a)*30*s,cu[1]-sin(a)*30*s),(w[0]+cos(a)*10*s,w[1]+sin(a)*10*s),(w[0]+n[0]*sg*40*s,w[1]+n[1]*sg*40*s),(cu[0]+n[0]*sg*60*s-cos(a)*30*s,cu[1]+n[1]*sg*60*s-sin(a)*30*s)]),cd),(tube([T[0],T[3]],[5*s,5*s],False),GO)],lw=lw*.9)
def schwert_(c,w,a,s=1.,rand=MO,l=300.):
    """a: where it points"""
    G=Pn(c,4.2,rand,(3.,3.));T=lambda P:[(lambda q:(w[0]+q[0],w[1]+q[1]))(rot((p[0]*s,p[1]*s),a)) for p in P];G.group([(poly(T([(26,-13),(l-34,-11),(l,0),(l-34,11),(26,13)])),'#E6EEFC')],[(poly(T([(26,0),(l,0),(l-34,20),(26,20)])),'#94A6CC')],lw=4.);G.line(T([(40,0),(l*.62,0)]),2.6*s,'#7F90B8',(1,.2),sm=False);G.group([(tube(T([(-30,0),(22,0)]),[7*s,7*s],False),'#6A4032')],lw=3.6);G.group([(tube(T([(24,-42),(24,42)]),[7*s,7*s],False),GO)],[(tube(T([(28,-42),(28,42)]),[4*s,4*s],False),GOD)],lw=3.8);G.group([(ell(*T([(-36,0)])[0],12*s,12*s),GO)],lw=3.6)
def ritter(c,q,t=0,rand=MO,r=(5.,4.),lw=4.6,vor=None,hinter=None):
    q={**R0,**q};G=Pn(c,lw,rand,r);c.save();c.rotate(math.degrees(q['rot']));c.scale(1/max(.3,q['sq'])**.5,q['sq']);S=q['sp'];R=q['sr'];H,B,C,N=S;ac=atan2(C[1]-B[1],C[0]-B[0])+pi/2;ah=atan2(B[1]-H[1],B[0]-H[0])+pi/2;out=dict(q);fp=q['flip'];Te=q['teile'];D=lambda near:(ST,STD,STL) if near else (mixc(ST,STD,.55),mixc(STD,'#1E2648',.35),ST)
    def bein(k,near):
        if ('L' if k=='ll' else 'R') not in Te: return
        K,F,Z=q[k][:3];f=q['f'+k[1]];s=q['sl' if k=='ll' else 'sr_'];h=add(H,rot((20*fp if near else -18*fp,6),ah));cl,cd,cc=D(near);G.group([(tube([h,K],[15,13]),KE)],lw=lw);m=lin2(h,K,.12);G.group([(tube([m,lin2(h,K,.92)],[25,20],False),cl)],[(tube([add(m,(-12,4)),add(lin2(h,K,.95),(-10,4))],[16,12],False),cd)]);G.group([(tube([lin2(K,F,.2),F,lin2(F,Z,.8)],[20,19*s**.5,15*s**.6]),cl)],[(tube([add(lin2(K,F,.2),(-11,3)),add(F,(-10,3)),add(Z,(-9,0))],[13,12,10]),cd)]);fx=1 if cos(f)>=0 else -1;G.group([(schuh(Z[0],Z[1],f,s,fx),cl)],[(move(R4(-40*s,(2 if fx>0 else -22)*s,130*s,20*s),Z[0],Z[1],f),cd)]+[(tube([polar(add(Z,(0,0)),f,(10+i*17)*s),add(polar(Z,f,(14+i*17)*s),rot((0,-26*s*fx),f))],[1.6,1.6],False),DU) for i in range(3)],lw=lw*.95);G.group([(ell(K[0],K[1],21,21),cl)],[(ell(K[0]-8,K[1]+7,19,17),cd),(ell(K[0]+1,K[1]-1,7,7),GO if near else GOD)],lw=lw*.95)
    def arm(k,near):
        if k[1] not in Te: return
        E,W_=q[k][:2];s=q['gl' if k=='al' else 'gr'];wi=q['wl' if k=='al' else 'wr'];kind=q['pl' if k=='al' else 'pr'];b=q['bl' if k=='al' else 'br'];o=add(C,rot((46*fp if near else -42*fp,-10),ac));cl,cd,cc=D(near);G.group([(tube([o,E,W_],[15,13,11*s]),KE)],[(tube([add(o,(-8,6)),add(E,(-6,6)),add(W_,(-4,4))],[9,8,6]),KED)])
        m0,m1=lin2(E,W_,.18),lin2(E,W_,.78);G.group([(tube([m0,m1],[18,(20+4*(s-1))*s**.4],False),cl)],[(tube([add(m0,(-8,6)),add(m1,(-7,7))],[12,12],False),cd)],lw=lw*.95);G.group([(ell(E[0],E[1],17,17),cl)],[(ell(E[0]-6,E[1]+7,15,13),cd)],lw=lw*.9)
        u0,u1=lin2(o,E,.35),lin2(o,E,.78);G.group([(tube([u0,u1],[20,17],False),cl)],[(tube([add(u0,(-9,6)),add(u1,(-8,6))],[12,10],False),cd)],lw=lw*.9)
        if q['schwert'] is not None and q.get('hand','r')==k[1]: schwert_(c,polar(W_,wi,14*s),q['schwert'],s**.7,rand)
        nackt=q.get('nackt','')
        if k[1] in nackt: G.group([(ell(W_[0],W_[1],14*s,14*s),KED)],lw=lw*.9)
        else: handschuh(G,W_,wi,kind,s,b,near,lw)
        # the shoulder is half of him
        G.group([(ell(o[0]+2*fp,o[1]-6,41,36,ac),cl)],[(ell(o[0]-10*fp,o[1]+12,38,28,ac),cd),(tube([add(o,rot((-44,10),ac)),add(o,rot((0,30),ac)),add(o,rot((46,8),ac))],[4,4,4]),GO if near else GOD)]);out['w'+k[1]]=W_;out['s'+k[1]]=o
    hinter and hinter(G,q,out);nah='l' if q['vl'] else 'r';not q['vl'] and arm('al',False);q['vl'] and not q['vr'] and arm('ar',False)
    bein('ll',False)
    if 't' in Te:
        ro=q['rock'];nf=lambda p,a,x,y=0:add(p,rot((x*fp,y),a))
        bein('lr',True)
        # a skirt with his colours
        a_,b_=nf(H,ah,-40,-8),nf(H,ah,42,-8);G.group([(blob([(*a_,0),(*b_,0),(b_[0]+10+ro*30,b_[1]+50),(b_[0]+8+ro*52,b_[1]+84,0),(lerp(a_[0],b_[0],.5)+ro*46,a_[1]+70),(a_[0]-8+ro*48,a_[1]+88,0),(a_[0]-8+ro*24,a_[1]+48)]),BL)],[(blob([(a_[0]-30,a_[1]-10,0),(lerp(a_[0],b_[0],.36),a_[1]-10,0),(lerp(a_[0],b_[0],.30)+ro*40,a_[1]+110,0),(a_[0]-40+ro*40,a_[1]+110,0)]),BLD),(tube([(a_[0]-14+ro*46,a_[1]+84),(lerp(a_[0],b_[0],.5)+ro*46,a_[1]+66),(b_[0]+14+ro*52,b_[1]+80)],[5,5,5]),GO)])
        L=[nf(C,ac,-50,-44),nf(C,ac,-60,-4),nf(B,ah,-46,-4),nf(H,ah,-38,2),nf(H,ah,40,2),nf(B,ah,50,-4),nf(C,ac,66,0),nf(C,ac,50,-44)];br=blob([(*L[0],0),L[1],L[2],(*L[3],0),(*L[4],0),L[5],L[6],(*L[7],0)]);X=q['ya']*22
        G.group([(br,ST)],[(blob([(*nf(C,ac,-120,-80),0),(*nf(C,ac,-20+X,-80),0),nf(C,ac,-26+X,0),(*nf(H,ah,-14+X*.6,20),0),(*nf(H,ah,-120,20),0)]),STD),(tube([nf(C,ac,38+X*.4,-26),nf(C,ac,46+X*.4,4),nf(B,ah,36,0)],[5,8,3]),STL),(tube([nf(C,ac,X,-44),nf(C,ac,X*1.15,0),nf(B,ah,X*.9,0),nf(H,ah,X*.6,6)],[2.4]*4),STD),(tube([nf(B,ah,-60,8),nf(B,ah,0,15),nf(B,ah,60,8)],[2.4]*3),DU),(tube([nf(H,ah,-60,-14),nf(H,ah,0,-8),nf(H,ah,60,-14)],[2.4]*3),DU),(tube([nf(C,ac,-60,-46),nf(C,ac,60,-46)],[8,8],False),GO)])
        G.group([(tube([nf(H,ah,-41,-2),nf(H,ah,0,5),nf(H,ah,43,-2)],[8,8,8]),'#7A4A36')],lw=lw*.9);G.group([(rrect(-13,-13,26,26,5,0),GO)],lw=3.4) if 0 else G.group([(ell(*nf(H,ah,X*.5,5),13,12),GO)],[(ell(*nf(H,ah,X*.5-4,9),11,9),GOD)],lw=3.6)
        G.group([(tube([nf(N,ac,-26,6),nf(N,ac,0,11),nf(N,ac,28,6)],[13,13,13]),ST)],[(tube([nf(N,ac,-30,14),nf(N,ac,0,19),nf(N,ac,30,14)],[8,8,8]),STD)],lw=lw*.95)
    else: bein('lr',True)
    if 'k' in Te: (helm if q['kopf']=='helm' else skopf)(G,q,t,lw)
    q['vl'] and arm('al',True);q['vr'] and arm('ar',True);vor and vor(G,q,out);c.restore();return out
def helm(G,q,t=0,lw=4.6):
    c=G.c;c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));c.scale(q['hs'],q['hs']);y_,n_=q['ya'],q['no'];X,Y=y_*17,n_*11;d=1 if y_>=0 else -1
    # the feather. it's always a little late
    L=[(-X*.6,-58),*q['sw']];Q_=spline(L,7.);n=len(Q_);Q_=Q_+np.stack([np.zeros(n),np.linspace(0,1,n)**1.3*7*np.sin(t*.26-np.linspace(0,3.,n))],1);rr=np.interp(np.linspace(0,1,n),[0,.3,.65,.9,1],[9,24,27,17,4]);G.group([(tube(Q_,list(rr),False),FEU)],[(tube(Q_+np.array([2.,11.]),list(rr*.8),False),FEUD)]+[(tube([Q_[i],Q_[i]+np.array([-10.,24.])],[1.5,1.],False),FEUD) for i in range(6,n-2,6)]+[(tube(Q_+np.array([0.,-8.]),list(rr*.16),False),'#FF8A72')])
    # the pot
    k=blob([(-52,-20),(-50,30),(-44,44,0),(46,44,0),(52,30),(54,-20),(34,-56),(0,-70),(-34,-56)]);G.group([(k,ST)],[(blob([(-90,-90,0),(-14+X*.5,-90,0),(-26+X*.5,-20),(-20+X*.6,60,0),(-90,60,0)]),STD),(tube([(X*.7,-72),(X*1.1,-46),(X*1.2,-34)],[6,6,6]),GO),(tube([(26+X*.4,-48),(40+X*.2,-20)],[4,3]),STL)])
    mx,my=X*1.25,4+Y;vi=q['vi'];F=blob([(mx-37,my-24),(mx-39,my+16),(mx-26,my+40,0),(mx+28,my+40,0),(mx+40,my+16),(mx+38,my-24),(mx,my-34)])
    G.group([(F,DU)],lw=lw*.9,rand=False);c.drawPath(F,skia.Paint(AntiAlias=True,Color=col(GO),Style=skia.Paint.kStroke_Style,StrokeWidth=5.));c.drawPath(F,skia.Paint(AntiAlias=True,Color=col(TK),Style=skia.Paint.kStroke_Style,StrokeWidth=1.2))
    def in_():
        for i,sg in enumerate((-1,1)):
            kx=1-.2*max(0,sg*y_);x,y=mx+sg*17*(1-.1*abs(y_))+q['px']*4,my-5+q['py']*4;l=q['lid'][i];pu=q['pu'];a,b=lerp(8,13,pu)*kx,lerp(9,15,pu);an=q['an']
            ae=q.get('ae','')
            if ae=='froh': G.line([(x-13,y+6),(x-1,y-9),(x+13,y+6)],6.,AG)
            elif ae=='drehen': G.line([polar((x,y),k*.7+t*.5*sg,1.2+k*.75) for k in range(18)],3.4,AG,(.8,.8))
            elif ae=='zu': G.line([(x-12,y-7*sg),(x+12,y+7*sg)],5.,AG,(1,1),sm=False);G.line([(x-12,y+7*sg),(x+12,y-7*sg)],5.,AG,(1,1),sm=False)
            elif ae=='stern': G.fill(poly([polar((x,y),i*pi/5-pi/2+t*.04,(15 if i%2==0 else 6.5)) for i in range(10)]),AG)
            elif l>.9: G.line([(x-11,y+1),(x,y+6),(x+11,y+1)],5.,AG)
            else:
                E=ell(x,y,a,b);G.fill(ell(x,y,a*1.7,b*1.6),AG,.16)
                def au(): G.fill(R4(x-40,y-40,80,80),AG);G.fill(ell(x+q['px']*4,y+q['py']*4+1,a*.42,b*.5),DU) if pu>.25 else None;G.fill(ell(x-2,y-b*.4,3,3),'#FFFFFF');yy=y-b+l*2*b;G.fill(poly([(x-40,y-60),(x+40,y-60),(x+40,yy-sg*an*13),(x-40,yy+sg*an*13)]),DU)
                G.clip(E,au)
            if q.get('nass',0.)>.02: k_=q['nass'];G.fill(blob([(x-10,y+4),(x,y+1),(x+10,y+4),(x+7,y+4+10*k_),(x-7,y+4+10*k_)]),'#9FE4FF',.95);u_=((t*.9+i*7)%16)/16.;k_>.5 and G.fill(ell(x+sg*3,y+10+30*u_,4.5,6.5),'#9FE4FF',1-u_*.5)
            # eyebrows that belong to nobody
            yb=my-25-q['br_'];G.fill(blob([(x-sg*15,yb+3+an*13),(x-sg*4,yb-6+an*4),(x+sg*13,yb-4-an*9),(x+sg*21,yb+5-an*8,0),(x+sg*8,yb+6),(x-sg*8,yb+9+an*10)]),BART)
    G.clip(F,in_)
    # and what's under his nose, if he had one. mu: -1 it hangs .. 1 it's pleased
    m=q['mu'];w=2.5*sin(t*.4)*q.get('schnauf',0.);G.group([(blob([(mx,my+13),(mx+17,my+9-2*m),(mx+42,my+17-13*m+w),(mx+60,my+26-28*m+w,0),(mx+38,my+34-10*m+w),(mx+14,my+31),(mx,my+24,0),(mx-14,my+31),(mx-38,my+34-10*m-w),(mx-60,my+26-28*m-w,0),(mx-42,my+17-13*m-w),(mx-17,my+9-2*m)]),BART)],[(blob([(mx,my+24),(mx+20,my+26-4*m),(mx+62,my+30-26*m),(mx+40,my+50,0),(mx-40,my+50,0),(mx-62,my+30-26*m),(mx-20,my+26-4*m)]),BARTD)],lw=lw*.8,rand=False)
    # the visor. 0 up .. 1 down
    if vi>.02:
        h=lerp(-60,0,vi);V=blob([(mx-46,my-40+h*.7,0),(mx,my-50+h*.7),(mx+47,my-40+h*.7,0),(mx+50,my-6+h),(mx+16,my+52+h,0),(mx-14,my+52+h,0),(mx-49,my-6+h)]);G.group([(V,ST)],[(blob([(mx-90,my-90,0),(mx-8,my-90,0),(mx-2,my+80,0),(mx-90,my+80,0)]),STD),(tube([(mx-60,my-12+h),(mx,my-5+h),(mx+60,my-12+h)],[7,8,7]),DU)]+[(ell(mx+sg*u,my+v+h,3.4,3.4),DU) for sg in(-1,1) for u,v in((12,14),(24,10),(12,28))],lw=lw*.95)
        if vi>.7: [G.fill(poly([(mx+sg*20-9+q['px']*4,my-12-3*sg*q['an']+h),(mx+sg*20+9+q['px']*4,my-12+3*sg*q['an']+h),(mx+sg*20+8+q['px']*4,my-3+h),(mx+sg*20-8+q['px']*4,my-3+h)]),AG) for sg in(-1,1)]
    G.group([(ell(-46-X*.3 if y_>=0 else 48-X*.3,-6,9,9),GO)],[(ell(-49-X*.3 if y_>=0 else 45-X*.3,-3,8,7),GOD)],lw=3.4);c.restore()
# ------------------------------------------------------------------ the other one
WE,WED='#F4F1EA','#B9B6CC';AN,AND='#3C4260','#262B45';LI1='#59E6D2'
def sauger(c,x,y,t=0,s=1.,a=0.,li=LI1,px=0.,py=0.,auge=1.,froh=0,lid=0.,rand=MO,r=(4.,3.),buerste=1.,sqx=1.,ya=0.):
    """flat. (x,y): the middle of its underside. li: what its light says"""
    G=Pn(c,4.4,rand,r);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*sqx,s/sqx)
    if buerste: [G.line([(sg*70+ya*14,-6),(sg*(70+34*cos(t*1.3+i*2.1))+ya*14,-2+7*abs(sin(t*1.3+i*2.1)))],3.6,'#5A6288',(1,.3),sm=False) for sg in(-1,1) for i in range(3)]
    G.group([(tube([(-40,-6),(40,-6)],[7,7],False),AND)],lw=3.4);G.group([(blob([(-100,-28),(-96,-10),(-70,-4,0),(70,-4,0),(96,-10),(100,-28),(96,-44),(60,-56),(-60,-56),(-96,-44)]),WE)],[(R4(-120,-17,240,30),WED),(blob([(-130,-70,0),(-60,-70,0),(-74,-30),(-60,10,0),(-130,10,0)]),WED)])
    G.group([(ell(0,-50,84,15),AN)],[(ell(0,-46,84,13),AND)],lw=3.6);G.c.drawPath(ell(0,-52,46,7.5),skia.Paint(AntiAlias=True,Color=col(li),Style=skia.Paint.kStroke_Style,StrokeWidth=4.6));G.fill(ell(0,-52,20,3.4),'#6A7198')
    X=ya*34;G.group([(rrect(-46+X,-38,92,24,12),DU)],lw=3.,rand=False)
    if auge:
        for sg in(-1,1):
            u=X+sg*17+px*9;v=-26+py*4
            if froh: G.line([(u-7,v+3),(u,v-5),(u+7,v+3)],4.4,li,(1,1),sm=False)
            elif lid>.8: G.line([(u-7,v),(u+7,v)],3.6,li,(1,1),sm=False)
            else: G.fill(ell(u,v,9,11),li,.2);G.fill(rrect(u-5,v-8*(1-lid),10,16*(1-lid),4),li)
    c.restore()
def skopf(G,q,t,lw=4.6):
    """it as a head"""
    c=G.c;c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));sauger(c,0,34,t,.92,px=q['px'],py=q['py'],froh=q.get('froh',0),lid=max(0.,q['lid'][0]) if q['lid'][0]>.6 else 0.,ya=q['ya']*.6,li=q.get('li',LI1),auge=q.get('an_aus',1),rand=G.rand,buerste=q.get('buerste',1));c.restore()
def schlauch(c,P,r=11.,rand=MO,f=0.):
    """its arm: a ribbed hose"""
    Q_=spline(P,5.);G=Pn(c,4.,rand,(3.,3.));n=len(Q_);G.group([(tube(Q_,[r]*4,False),AN)],[(tube(Q_+np.array([-3.,5.]),[r*.6]*3,False),AND)]+[(tube([polar(Q_[i],atan2(*(Q_[min(n-1,i+1)]-Q_[max(0,i-1)])[::-1])+pi/2,20),polar(Q_[i],atan2(*(Q_[min(n-1,i+1)]-Q_[max(0,i-1)])[::-1])-pi/2,20)],[1.8,1.8],False),'#7480A8') for i in range(2,n-1,3)])
if __name__=='__main__':
    R=[]
    P=dict(steh=dict(),stolz=dict(ar=((110.,-300.),(96.,-380.)),wr=-1.5,schwert=-1.5,mu=.8,lid=(.3,.3),al=((-80.,-262.),(-46.,-206.)),wl=.6),wut=dict(sp=((-10.,-176.),(4.,-214.),(26.,-280.),(38.,-334.)),hd=(54.,-372.),ti=.1,ya=.8,an=.9,pu=.4,mu=-.6,ar=((60.,-330.),(-10.,-400.)),wr=-2.6,schwert=-2.7,al=((60.,-250.),(120.,-280.)),wl=-.4,pl='offen',vl=0,ll=((-60.,-110.),(-96.,-60.),(-100.,-14.)),lr=((70.,-116.),(64.,-60.),(84.,-14.)),rock=-.4,sw=((-50.,-80.),(-110.,-70.),(-160.,-20.),(-180.,40.))),schreck=dict(ya=.2,pu=1.,lid=(-.2,-.2),br_=9.,an=-.6,mu=-1.,ar=((100.,-300.),(120.,-370.)),wr=-1.,pr='offen',al=((-90.,-300.),(-110.,-370.)),wl=-2.,pl='offen'),visier=dict(vi=1.,an=.8,ya=.6),kopf=dict(teile='k',hd=(0.,-46.),ya=.2,pu=.9,mu=-.8,lid=(-.1,-.1)),nur=dict(teile='lrRtk',nackt='r'),neu=dict(kopf='sauger',mu=0.,ya=.3,froh=1,schwert=-1.3,ar=((110.,-280.),(130.,-330.)),wr=-1.2))
    for k,q in P.items():
        def go(c): c.clear(col('#6A5A9A'));G=Pic(c);G.fill(R4(0,900,1920,300),'#4A3C74');c.translate(960,900);c.scale(1.65,1.65);ritter(c,q,10)
        a=board(go)[:,300:1620];a=cv2.resize(np.ascontiguousarray(a),(480,393),interpolation=3);cv2.putText(a,k,(8,24),0,.7,(255,255,255),2);R.append(a)
    def go(c): c.clear(col('#6A5A9A'));G=Pic(c);G.fill(R4(0,900,1920,300),'#4A3C74');sauger(c,700,900,4,2.);sauger(c,1250,900,7,2.,froh=1,li='#8FE05A');schlauch(c,[(1250,790),(1250,600),(1380,560),(1420,460)],22.);handschuh(Pn(c,5.),(1420,450),-1.4,'offen',2.)
    a=board(go)[:,300:1620];R.append(cv2.resize(np.ascontiguousarray(a),(480,393),interpolation=3))
    while len(R)%4:R.append(R[0]*0)
    cv2.imwrite('/tmp/eisen.jpg',np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]),[1,92])
