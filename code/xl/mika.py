"""mika.py: who's in "Extra large". She delivers. Headphones on, gum in, and the box stays level, whatever the rest of her does. python3 mika.py -> /tmp/mika.jpg
Poses are put down point by point, as in ../samt and ../ritter"""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H_,'../samt'))
from wer import *
from wer import _n
SK,SKD,SKL='#C07A4C','#824A38','#DB9A66';HR,HRD,HRL='#43285E','#271539','#74509A';CAP,CAPD='#F8C43A','#C2802A';JA,JAD,JAL='#F0643C','#A83A3C','#FF9468';HO_,HOD_='#2F4A74','#1C2D50';SH,SHD='#F4F1EA','#ABA6C2';KO,KOD='#39C2B4','#1F7D82';IN='#2A2440'
M0=dict(sp=((0.,-206.),(2.,-250.),(4.,-306.),(6.,-342.)),sr=(29.,25.,34.,13.),hd=(12.,-398.),ti=0.,ya=.5,no=0.,hs=1.,
 al=((-54.,-268.),(-44.,-204.)),ar=((60.,-268.),(54.,-204.)),pl='ruhe',pr='ruhe',wl=1.6,wr=1.5,gl=1.,gr=1.,bl=1,br=-1,
 ll=((-20.,-112.),(-28.,-62.),(-26.,-18.)),lr=((30.,-112.),(26.,-62.),(32.,-18.)),fl=0.,fr=0.,sl=1.,sr_=1.,
 sw=((0.,0.),(0.,0.),(0.,0.),(0.,0.)),lid=(.12,.12),un=0.,px=.4,py=0.,pu=1.,br_=0.,an=.1,mu='zu',J=1.,blase=0.,haar=0.,hy=0.,kopfh=1.,sq=1.,vl=0,vr=1,flip=1,hinter=0)
def dreh(q,a,o=(0.,-210.)):
    """the same pose, turned round o. the box doesn't turn with it, that's why it's done here and not with the canvas"""
    q={**M0,**q};z=dict(q)
    for k in('sp','al','ar','ll','lr'): z[k]=tuple(rot(p,a,o) for p in q[k])
    z['hd']=rot(q['hd'],a,o);z['ti']=q['ti']+a
    for k in('wl','wr','fl','fr'): z[k]=q[k]+a
    return z
def turnschuh(x,y,a,s=1.,fl=1):
    m=lambda P:move(blob([(p[0]*s,p[1]*s*fl)+tuple(p[2:]) for p in P]),x,y,a);return m([(-24,-22),(-28,4),(-24,18,0),(52,18,0),(60,6),(46,-8),(20,-18),(10,-30)]),m([(-30,10,0),(62,10,0),(62,22,0),(-30,22,0)]),m([(-6,-24,0),(16,-24,0),(34,-8,0),(18,-2,0)])
def mika(c,q,t=0,rand=MO,r=(5.,4.),lw=4.6,vor=None,hinter=None):
    q={**M0,**q};G=Pn(c,lw,rand,r);c.save();c.scale(1/max(.3,q['sq'])**.5,q['sq']);S=q['sp'];R=q['sr'];H,B,C,N=S;ac=atan2(C[1]-B[1],C[0]-B[0])+pi/2;ah=atan2(B[1]-H[1],B[0]-H[0])+pi/2;out=dict(q);fp=q['flip'];nf=lambda p,a,x,y=0:add(p,rot((x*fp,y),a))
    def bein(k,near):
        K,F,Z=q[k][:3];f=q['f'+k[1]];s=q['sl' if k=='ll' else 'sr_'];h=nf(H,ah,14 if near else -13,6);cl,cd=(HO_,HOD_) if near else (mixc(HO_,HOD_,.6),HOD_);P=[h,K,F,lin2(F,Z,.72)];G.group([(tube(P,[29,23*(.7+.3*s),18*s**.7,14*s**.8]),cl)],[(tube([add(p,(-11,6)) for p in P],[20,15,11,8]),cd),(tube([add(p,(9,-4)) for p in P],[3.4,3.4,3.,3.]),KO if near else KOD)],root=[(h[0],h[1],28)] if near else None)
        G.group([(ell(K[0]+4,K[1],20*s**.5,22*s**.5),IN)],[(ell(K[0]+8,K[1]-5,10,9),'#5A5478')],lw=lw*.8);w0=lin2(F,Z,.68);G.group([(tube([w0,Z],[13.5*s,13*s],False),SH if near else SHD)],[(tube([add(w0,(-8,0)),add(Z,(-8,0))],[6,6],False),SHD),(tube([polar(lin2(w0,Z,.35),atan2(Z[1]-w0[1],Z[0]-w0[0])+pi/2,30),polar(lin2(w0,Z,.35),atan2(Z[1]-w0[1],Z[0]-w0[0])-pi/2,30)],[3.4,3.4],False),JA)],lw=lw*.8)
        fx=1 if cos(f)>=0 else -1;b,so,zu=turnschuh(Z[0],Z[1],f,s*1.08,fx);G.group([(b,JA if near else mixc(JA,JAD,.6))],[(move(R4(-40*s,(2 if fx>0 else -24)*s,140*s,24*s),Z[0],Z[1],f),JAD),(zu,SH)],lw=lw*.95);G.group([(so,SH if near else SHD)],lw=lw*.7)
    def arm(k,near):
        E,W_=q[k][:2];s=q['gl' if k=='al' else 'gr'];wi=q['wl' if k=='al' else 'wr'];kind=q['pl' if k=='al' else 'pr'];b=q['bl' if k=='al' else 'br'];o=nf(C,ac,30 if near else -27,-14);cl,cd=(JA,JAD) if near else (mixc(JA,JAD,.6),JAD);sk=SK if near else mixc(SK,SKD,.5);m=lin2(E,W_,.70)
        G.group([(tube([m,W_],[11*s,10.5*s],False),sk)]+[(z,sk) for z in handp(W_,wi,kind,1.02*s,b)],[(ell(W_[0]-5*s,W_[1]+14*s,18*s,11*s),SKD),(tube([lin2(m,W_,.55),polar(W_,wi,15*s)],[17*s,17*s],False),IN,.96)] if 1 else [],lw=lw*.9)
        G.group([(tube([o,E,m],[23,20*(.7+.3*s),17*s**.7]),cl)],[(tube([add(o,(-9,8)),add(E,(-8,8)),add(m,(-5,7))],[15,13,9]),cd),(tube([add(o,(9,-9)),add(E,(8,-6))],[3.6,2]),JAL)],root=[(o[0],o[1],24)] if near else None);aa=atan2(W_[1]-E[1],W_[0]-E[0]);G.group([(tube([polar(m,aa+pi/2,15*s**.7),polar(m,aa-pi/2,15*s**.7)],[6,6],False),SH if near else SHD)],lw=lw*.8);out['w'+k[1]]=W_
    hinter and hinter(G,q,out);not q['vl'] and arm('al',False);not q['vr'] and arm('ar',False);bein('ll',False);bein('lr',True)
    # a jacket that's short, a shirt that isn't
    G.group([(tube([lin2(C,N,.4),N,add(q['hd'],(0,20))],[13,12,12]),SK)],[(tube([add(N,(-6,4)),add(q['hd'],(-7,24))],[8,8]),SKD)]);X=q['ya']*16;G.group([(tube([H,lin2(H,B,.7)],[R[0]+1,R[1]]),IN)],lw=lw)
    P=[nf(C,ac,-33,-34),nf(C,ac,-40,0),nf(B,ah,-33,-4),nf(B,ah,-30,16),nf(B,ah,33,16),nf(B,ah,35,-4),nf(C,ac,42,0),nf(C,ac,33,-34)];G.group([(blob([(*P[0],0),P[1],P[2],(*P[3],0),(*P[4],0),P[5],P[6],(*P[7],0)]),JA)],[(blob([(*nf(C,ac,-90,-60),0),(*nf(C,ac,-16+X*.4,-60),0),nf(C,ac,-22+X*.4,0),(*nf(B,ah,-12+X*.4,34),0),(*nf(B,ah,-90,34),0)]),JAD),(tube([nf(C,ac,-60,-2),nf(C,ac,X*.5,5),nf(C,ac,60,-2)],[7,7,7]),SH),(tube([nf(C,ac,X*1.1,-36),nf(C,ac,X*1.2,0),nf(B,ah,X*1.1,18)],[2.2]*3),JAD),(tube([nf(B,ah,-50,12),nf(B,ah,0,17),nf(B,ah,50,12)],[6,6,6]),JAD)]);G.group([(tube([nf(C,ac,-30,-32),nf(C,ac,-2,-24),nf(C,ac,30,-32)],[11,13,11]),mixc(JA,JAD,.35))],lw=lw*.9)
    q['hinter'] or kopf_m(G,q,t,lw);q['vl'] and arm('al',True);q['vr'] and arm('ar',True);vor and vor(G,q,out);c.restore();return out
def kopf_m(G,q,t=0,lw=4.6):
    c=G.c;c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));c.scale(q['hs'],q['hs']);y_,n_=q['ya'],q['no'];X,Y=y_*18,n_*12;d=1 if y_>=0 else -1;h,hy=q['haar'],q['hy']                        # haar: how far the wind takes it back
    W=lambda P,k=1.:[(p[0]-h*k*(abs(p[1]+10)*.10+14)-X*.45,p[1]+hy*k*10)+tuple(p[2:]) for p in P]
    # a cloud of hair
    B_=W([(-50,-42),(-84,-30),(-92,0),(-100,26),(-76,46),(-56,62),(-26,54),(26,54),(54,60),(78,42),(94,18),(88,-8),(80,-34),(50,-44)],1.);G.group([(blob(B_),HR)],[(blob(W([(-120,-60,0),(-40,-60,0),(-58,0),(-40,80,0),(-120,80,0)])),HRD)]+[(tube(W([(x,y),(x+10*sg,y+9),(x+2*sg,y+20)]),[3.4,3.8,2.]),HRL) for x,y,sg in((-70,-10,1),(-78,18,1),(66,-6,-1),(74,18,-1),(-50,34,1),(56,34,-1))])
    F=blob([(-46+X*.2,-34),(-49+X*.15,2),(-40+X*.4,30),(-14+X*.8,48+Y*.4),(8+X*.9,49+Y*.4),(38+X*.4,30),(49+X*.15,2),(46+X*.2,-34),(0,-50)]);G.group([(F,SK)],[(blob([(-90,-70,0),(-26+X*.5,-70,0),(-32+X*.6,-6),(-18+X*.8,20),(-10+X*.9,70,0),(-90,70,0)]),SKD),(blob([(-90,-90,0),(90,-90,0),(90,-34,0),(X,-26),(-90,-34,0)]),SKD,.75),(ell(X*1.2-28,20+Y,9,6),'#E0624E',.45),(ell(X*1.2+30,20+Y,9,6),'#E0624E',.45)],lw=lw*.95)
    for sg in(-1,1): [G.fill(ell(X*1.25+sg*(24+k*7)*(1-.1*abs(y_)),14+Y+(k%2)*5,1.9,1.9),SKD) for k in range(3)]
    for i,sg in enumerate((-1,1)):
        k=1-.22*max(0,sg*y_);x,y=X*1.25+sg*22*(1-.1*abs(y_)),-4+Y;l=q['lid'][i];an=q['an'];c.save();c.translate(x,y);c.scale(sg*k,1)
        if l>.92: G.line([(-13,1),(1,7),(16,0)] if q['mu']!='selig' else [(-13,6),(1,-4),(16,5)],lw*1.05,TK);G.line([(14,0),(21,-5)],3.4,TK,sm=False)
        else:
            E=blob([(-14,2),(-10,-15),(3,-20),(15,-14),(18,1),(12,13),(-2,16),(-11,11)]);G.fill(E,'#FFFDF4')
            def in_():
                u,v=sg*q['px']*7,q['py']*7-1;p=q['pu'];G.fill(ell(u,v,9.4*p,12.4*p),'#7A4420');G.fill(ell(u,v+4,7*p,7*p),'#C98A3E');G.fill(ell(u,v,5.4*p,7.6*p),TK);G.fill(ell(u+sg*-3.4,v-5,3.4,3.8),'#FFFFFF');yy=-21+l*38
                if l>-.6: G.fill(poly([(-40,-60),(40,-60),(40,yy-an*14),(-40,yy+an*14)]),mixc(SK,SKD,.62))
                if q['un']>0: G.fill(R4(-40,17-q['un']*16,80,40),SKD)
            G.clip(E,in_);yy=-21+max(-.05,l)*38;G.line([(-14,max(-12,yy+2)+an*7),(2,yy-1),(17,max(-13,yy+1)-an*7),(23,yy-6-an*8)],lw*1.1,TK,(.7,.8))
        c.restore();yb=y-28-q['br_'];c.save();c.translate(x,yb);c.scale(sg*k,1);G.fill(blob([(-16,6+an*14,0),(-2,-4+an*4),(19,-3-an*12,0),(4,5)]),HRD);c.restore()
    G.line([(X*1.6+1,6+Y),(X*1.8+6,14+Y),(X*1.6-3,16+Y)],lw*.85,SKD,(.4,.8),sm=False)
    mx,my=X*1.35,28+Y*.8;m=q['mu'];J=q['J']
    if m=='zu': G.line([(mx-9,my),(mx+1,my+3),(mx+11,my-1)],lw*.9)
    elif m=='schief': G.line([(mx-10,my+2),(mx+3,my+3),(mx+16,my-6)],lw)
    elif m=='smile': G.line([(mx-14,my-4),(mx,my+5),(mx+16,my-5)],lw)
    elif m=='gerade': G.line([(mx-10,my+2),(mx+11,my+1)],lw*.95,sm=False)
    elif m=='traurig': G.line([(mx-11,my+5),(mx,my),(mx+12,my+4)],lw*.95)
    elif m=='o': G.group([(ell(mx+1,my+2,6.5*J,8.5*J),'#5A1A2E')],lw=lw*.7,rand=False)
    elif m=='zaehne': G.group([(blob([(mx-17,my-6,0),(mx,my-5),(mx+19,my-8,0),(mx+14,my+8),(mx-11,my+9)]),'#FFFFFF')],[(tube([(mx-20,my+1),(mx+20,my)],[1.4,1.4]),TK)],lw=lw*.7,rand=False)
    elif m in('schrei','grins','selig'): h_=(22 if m=='schrei' else 13)*J;G.group([(blob([(mx-17,my-7,0),(mx,my-5),(mx+19,my-9,0),(mx+14,my+h_*.6),(mx+1,my+h_),(mx-12,my+h_*.6)]),'#5A1A2E')],[(ell(mx+2,my+h_+2,12,7*J),'#E8606E'),(R4(mx-30,my-16,60,11),'#FFFFFF')],lw=lw*.75,rand=False)
    if q['blase']>0: b=q['blase']*30;G.group([(ell(mx+4+b*.5*d,my+2,b,b*.94),'#F78FC0')],[(ell(mx+4+b*.5*d-b*.3,my+2+b*.4,b*.9,b*.7),'#D85F9C',.7),(ell(mx+4+b*.5*d+b*.34,my+2-b*.36,b*.2,b*.26),'#FFFFFF')],lw=lw*.8,rand=False)
    # the cap, and curls that won't go under it
    c.save();c.translate(0,-9);G.group([(blob([(-52+X*.1,-28),(-56,-60),(-30,-88),(6,-94),(40,-82),(56,-54),(52+X*.1,-28),(X*.8,-38)]),CAP)],[(blob([(-90,-110,0),(-14+X*.5,-110,0),(-30+X*.5,-60),(-24+X*.5,-20,0),(-90,-20,0)]),CAPD),(ell(X*.4,-92,8,5),CAPD),(tube([(X*.4,-92),(X*1.1,-62),(X*1.3,-34)],[1.8]*3),CAPD),(ell(X*1.1+2,-56,13,12),SH),(poly([(X*1.1-6,-60),(X*1.1+12,-58),(X*1.1+3,-46)]),'#E8453C')])
    vx=X*1.9;G.group([(blob([(-42+X*.6,-36,0),(-34+vx*.9,-27),(vx,-22),(38+vx*.9,-27),(48+X*.6,-36,0),(X,-44)]),CAP)],[(blob([(-60,-32,0),(vx,-29),(70,-32,0),(70,-8,0),(-60,-8,0)]),CAPD)],lw=lw*.95);c.restore()
    # what she hears isn't what's going on
    if q['kopfh']:
        ab=q['kopfh'];G.group([(tube([(-60-X*.2,-8),(-62,-56),(-30,-96),(4,-104),(38,-96),(64,-56),(60-X*.2,-8)],[5.5]*7),IN)],[(tube([(-62,-62),(-30,-100),(4,-108),(38,-100)],[2,2.4,2]),'#6A6490')],lw=lw*.8)
        for sg in((-d,d) if 1 else ()):
            if sg*y_>.75: continue
            w=1-.35*max(0,sg*y_);x=sg*59-X*.55;y=0. if ab>=1 or sg!=d else -24.;G.group([(rrect(x-15*w,y-27,30*w,54,13),KO)],[(rrect(x-15*w,y-27,13*w,54,6),KOD),(ell(x+2*w,y,8*w,13),SH)],lw=lw*.9)
    c.restore()
# ------------------------------------------------------------------ what it's all about
PK_,PKD,PKR='#F3E3C4','#B99872','#E8453C'
def dampf(c,x,y,t,k=1.,s=1.):
    """how long there still is. k: 1 just out of the oven .. 0 cold"""
    G=Pic(c)
    for i,u in enumerate((-42,0,42)):
        h=(70+16*sin(t*.2+i))*k*s
        if h<6: continue
        P=[(x+u*s+sin(j*1.1+t*.32+i*2.)*7*s*(j/3.),y-10*s-h*j/5.) for j in range(6)];G.line(P,8*s*(.5+.5*k),'#FFFFFF',(.9,.2),.85)
def karton(c,x,y,t=0,s=1.,auf=0.,k=1.,rand=MO,r=(4.,4.),von=.32,pizza=1.,hut=0,bissen=0,schief=0.):
    """(x,y): the middle of its underside. von: how much one sees of the top. schief is always 0. nearly"""
    G=Pn(c,4.6,rand,r);c.save();c.translate(x,y);c.rotate(math.degrees(schief));c.scale(s,s);w=94;h=24;T=von*92
    if auf<=0: k>0 and dampf(c,0,-h-T*.7,t,k)
    if auf>0:
        G.group([(poly([(-w,-h),(w,-h),(w-16,-h-T),(-w+16,-h-T)]),PKD)]);pizza and pizza_(c,0,-h-T*.5,.86,von,bissen);a=auf;G.group([(poly([(-w+16,-h-T),(w-16,-h-T),(w-10,-h-T-150*sin(a*1.9)),(-w+10,-h-T-150*sin(a*1.9))]),PK_)],[(R4(-w,-h-T-30,2*w,30),PKD,.5)]);k>0 and dampf(c,0,-h-T*.7,t,k)
    else: G.group([(poly([(-w,-h),(w,-h),(w-16,-h-T),(-w+16,-h-T)]),PK_)],[(ell(0,-h-T*.5,40,40*von*.95),PKR),(ell(0,-h-T*.5,31,31*von*.95),PK_),(poly([(-17,-h-T*.62),(17,-h-T*.62),(0,-h-T*.26)]),'#F2A63A')])
    G.group([(R4(-w,-h,2*w,h),PK_)],[(R4(-w,-h*.45,2*w,h),PKD),(R4(-w,-h,46,h),PKD,.7)]);c.restore()
def pizza_(c,x,y,s=1.,von=.34,weg=0):
    G=Pn(c,4.,None);c.save();c.translate(x,y);c.scale(s,s*von/.34*.36);G.group([(ell(0,0,84,84),'#D98F3E')],[(ell(0,-2,70,70),'#F6CB4E')]+[(ell(70*.62*cos(a),66*.6*sin(a),14,14),'#D8432F') for a in np.arange(.3,6.3,1.05)]+[(ell(5,3,12,12),'#D8432F')]+[(ell(40*cos(a),40*sin(a),7,5),'#4F9A4A') for a in(.9,2.4,4.4)],lw=4.)
    for i in range(weg): a0=i*pi/3-.1;G.fill(poly([(0,0),polar((0,0),a0,100),polar((0,0),a0+pi/6,110),polar((0,0),a0+pi/3,100)]),PKD)
    c.restore()
def stueck(c,x,y,s=1.,a=0.):
    G=Pn(c,4.);T=lambda P:[(lambda q:(x+q[0],y+q[1]))(rot((p[0]*s,p[1]*s),a)) for p in P];G.group([(poly(T([(-30,-34),(30,-34),(0,44)])),'#F6CB4E'),(tube(T([(-32,-36),(0,-42),(32,-36)]),[9*s]*3),'#D98F3E')],[(ell(*T([(-8,-14)])[0],8*s,8*s),'#D8432F'),(ell(*T([(9,-2)])[0],7*s,7*s),'#D8432F')],lw=4.)
def Mi(K,**k): return Fig(K,fn=mika,base=M0,**k)
if __name__=='__main__':
    R=[]
    P=dict(steh=dict(blase=.6),trag=dict(ar=((76.,-300.),(92.,-372.)),pr='flach',wr=-1.5,lid=(.4,.4),mu='schief',al=((-64.,-272.),(-40.,-216.))),
     lauf=dict(sp=((-6.,-190.),(10.,-232.),(34.,-284.),(48.,-318.)),hd=(66.,-370.),ti=.08,ya=.8,al=((-30.,-250.),(-80.,-210.)),pl='faust',wl=2.6,ar=((90.,-290.),(130.,-340.)),pr='flach',wr=-1.4,ll=((-40.,-120.),(-100.,-110.),(-140.,-130.)),fl=1.3,lr=((56.,-150.),(70.,-90.),(100.,-46.)),fr=-.3,haar=1.,mu='gerade'),
     sprung=dict(sp=((0.,-260.),(12.,-302.),(30.,-354.),(42.,-390.)),hd=(58.,-442.),ti=.05,ya=.8,al=((-40.,-380.),(-90.,-420.)),pl='offen',wl=-2.6,ar=((90.,-370.),(120.,-430.)),pr='flach',wr=-1.5,ll=((-70.,-220.),(-130.,-190.),(-180.,-170.)),fl=.5,lr=((80.,-250.),(120.,-200.),(150.,-160.)),fr=-.2,haar=.6,hy=-1.,mu='grins'),
     rolle=dreh(dict(ll=((40.,-160.),(10.,-120.),(30.,-90.)),lr=((60.,-160.),(30.,-110.),(56.,-86.)),al=((40.,-230.),(50.,-180.)),ar=((70.,-300.),(100.,-370.)),pr='flach'),2.6),
     schreck=dict(ya=.1,lid=(-.2,-.2),pu=.6,br_=9.,an=-.5,mu='schrei',al=((-70.,-300.),(-90.,-370.)),pl='offen',wl=-1.9,ar=((80.,-300.),(100.,-370.)),pr='offen',wr=-1.2),
     nah=dict(hd=(12.,-398.),blase=1.2,lid=(.5,.5)),lach=dict(ya=.2,lid=(1.,1.),mu='selig',ti=.1))
    for k,q in P.items():
        def go(c):
            c.clear(col('#5E6FB0'));G=Pic(c);G.fill(R4(0,900,1920,300),'#48569A')
            if k=='nah': c.translate(960,560);c.scale(4.,4.);c.translate(-12,398)
            else: c.translate(960,900);c.scale(1.65,1.65)
            o=mika(c,q,10)
            if k in('trag','lauf','sprung','rolle'): w=q['ar'][1];karton(c,w[0],w[1]-22,5,.92)
        a=board(go)[:,300:1620];a=cv2.resize(np.ascontiguousarray(a),(480,393),interpolation=3);cv2.putText(a,k,(8,24),0,.7,(255,255,255),2);R.append(a)
    while len(R)%4:R.append(R[0]*0)
    cv2.imwrite('/tmp/mika.jpg',np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]),[1,92])
