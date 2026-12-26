"""wer3.py: who's in "Peel". A boy with an album, his dog, and somebody who collects everything. python3 wer3.py -> /tmp/wer3.jpg"""
from kleb import *
JA,JAD,JAL='#FF6A3D','#B8362E','#FFA06E';AE,AED='#FFF1DC','#CFB8B0';SKI,SKID='#E9A878','#B26E52';HAA,HAAD='#3B2A6E','#241748';MU_,MUD='#35C9E8','#1A7FA8';HOS,HOSD='#2C2F6E','#1B1C48';SO1,SO2='#FFF1DC','#FF4F8B';SC,SCD='#FFD93B','#D08A26'
P0=dict(sp=((0.,-128.),(2.,-160.),(4.,-204.),(6.,-230.)),sr=(30.,30.,36.,15.),hd=(12.,-292.),ti=0.,ya=.55,no=0.,hs=1.,al=((-52.,-176.),(-46.,-128.)),ar=((58.,-176.),(54.,-126.)),pl='faust',pr='faust',wl=1.6,wr=1.5,gl=1.,gr=1.,bl=1,br=-1,ll=((-20.,-76.),(-24.,-20.)),lr=((26.,-76.),(28.,-20.)),fl=0.,fr=0.,sl=1.,sr_=1.,sw=((0.,0.),)*4,lid=(.05,.05),px=.4,py=0.,pu=1.,an=.15,br_=0.,mu='zu',J=1.,vl=0,vr=1,flip=1,haar=0.,sq=1.,rak=-1.,fau=-1.,fed=-1.,sch=-1.,flg=-1.,fz=0.,fh=1.,hinten=0.)
def schuh(x,y,a,s=1.,fl=1):
    m=lambda P:move(blob([(p[0]*s,p[1]*s*fl)+tuple(p[2:]) for p in P]),x,y,a);return m([(-26,-24),(-32,6),(-28,20,0),(56,20,0),(66,6),(52,-10),(22,-20),(12,-32)]),m([(-34,10,0),(68,10,0),(66,26,0),(-32,26,0)])
def kind(c,q,t=0,rand=None,r=(0,0),lw=4.6,vor=None,hinter=None):
    q={**P0,**q};G=Kl(c,lw);c.save();c.scale(1/max(.3,q['sq'])**.5,q['sq']);H,B,C,N=q['sp'];R=q['sr'];ac=atan2(C[1]-B[1],C[0]-B[0])+pi/2;ah=atan2(B[1]-H[1],B[0]-H[0])+pi/2;out=dict(q);fp=q['flip'];nf=lambda p,a,x,y=0:add(p,rot((x*fp,y),a));X=q['ya']*16
    def bein(k,near):
        K,Z=q[k][:2];f=q['f'+k[1]];s=q['sl' if k=='ll' else 'sr_'];h=nf(H,ah,15 if near else -14,4);cl,cd=(HOS,HOSD) if near else (mixc(HOS,HOSD,.6),HOSD);m=lin2(K,Z,.30);G.group([(tube([K,Z],[13*s**.6,12*s**.8]),SO1)],[(tube([add(K,(-9,2)),add(Z,(-9,2))],[8,7]),AED)]+[(tube([polar(lin2(K,Z,u),atan2(Z[1]-K[1],Z[0]-K[0])+pi/2,40),polar(lin2(K,Z,u),atan2(Z[1]-K[1],Z[0]-K[0])-pi/2,40)],[4.4,4.4],False),SO2) for u in(.42,.66)])
        G.group([(tube([h,K,m],[26,21,18]),cl)],[(tube([add(h,(-10,6)),add(K,(-9,6)),add(m,(-8,3))],[17,13,10]),cd)],root=[(h[0],h[1],25)] if near else None);fx=1 if cos(f)>=0 else -1;b,so=schuh(Z[0],Z[1],f,s*1.02,fx);G.group([(b,MU_ if near else mixc(MU_,MUD,.6))],[(move(R4(-40*s,(2 if fx>0 else -26)*s,140*s,28*s),Z[0],Z[1],f),MUD)]);G.group([(so,AE if near else AED)],lw=lw*.75);G.line([polar(polar(Z,f,18*s),f-pi/2*fx,14*s),polar(polar(Z,f,34*s),f-pi/2*fx,6*s)],5.,AE,(1,1),sm=False)
        if q['fed']>=0: o=polar(Z,f+pi/2*fx,30*s);c.save();c.translate(*o);c.rotate(math.degrees(f)+(0 if fx>0 else 180));feder(G,t,q['fed'],q['fh']);c.restore()
    def arm(k,near):
        E,W=q[k][:2];s=q['gl' if k=='al' else 'gr'];wi=q['wl' if k=='al' else 'wr'];kd=q['pl' if k=='al' else 'pr'];b=q['bl' if k=='al' else 'br'];o=nf(C,ac,30 if k=='ar' else -28,-12);cl,cd=(AE,AED) if near else (mixc(AE,AED,.6),AED);sk=SKI if near else mixc(SKI,SKID,.5);m=lin2(E,W,.76)
        faus=q['fau']>=0 and k=='ar';faus or G.group([(z,sk) for z in handp(W,wi,kd,1.06*s,b)],[(ell(W[0]-5*s,W[1]+13*s,18*s,10*s),SKID)],lw=lw*.9);aa=atan2(W[1]-E[1],W[0]-E[0]);G.group([(tube([o,E,m],[23,21,18*s**.6]),cl)],[(tube([add(o,(-9,9)),add(E,(-8,9)),add(m,(-6,8))],[15,13,10]),cd)],root=[(o[0],o[1],23)] if near else None);G.group([(tube([polar(m,aa+pi/2,15*s**.6),polar(m,aa-pi/2,15*s**.6)],[8,8],False),JA)],[(tube([polar(m,aa+pi/2,30),polar(m,aa-pi/2,30)],[2,2],False),AE)],lw=lw*.85)
        if faus: c.save();c.translate(*W);c.rotate(math.degrees(wi));c.scale(s,s*(1 if cos(wi)>=0 else -1));faust(G,t,q['fau']);c.restore()
        if q['sch']>=0 and k=='al': c.save();c.translate(*W);c.scale(s,s);schild(G,t,q['sch']);c.restore()
        out['w'+k[1]]=W
    hinter and hinter(G,q,out)
    ru=nf(C,ac,-34,6)
    if q['flg']>=0: [(c.save(),c.translate(*nf(C,ac,-22,-4)),c.rotate(math.degrees(ac)),fluegel(G,t,q['flg'],sg,q['fz']),c.restore()) for sg in(1,-1)]
    if q['rak']>=0: c.save();c.translate(*nf(C,ac,-52,14));c.rotate(math.degrees(ac));rakete(G,t,q['rak']);c.restore()
    # the album's always on his back
    c.save();c.translate(*ru);c.rotate(math.degrees(ac)-6);G.group([(rrect(-44,-46,58,94,10),'#2F7BD8')],[(R4(-60,14,90,60),'#1D4F9A'),(R4(-26,-60,8,120),'#7FB6FF')]);c.restore()
    not q['vl'] and arm('al',False);not q['vr'] and arm('ar',False);bein('ll',False);bein('lr',True)
    # a jacket that's two sizes too big
    J_=[nf(N,ac,-15,2),nf(C,ac,-38,-14),nf(C,ac,-42,10),nf(H,ah,-37,-14),nf(H,ah,-35,8),nf(H,ah,35,8),nf(H,ah,37,-14),nf(C,ac,44,10),nf(C,ac,38,-14),nf(N,ac,15,2)];G.group([(blob([(*J_[0],0),J_[1],J_[2],J_[3],(*J_[4],0),(*J_[5],0),J_[6],J_[7],J_[8],(*J_[9],0)]),JA)],[(blob([(*nf(C,ac,-90,-70),0),(*nf(C,ac,-14+X*.5,-70),0),nf(C,ac,-22+X*.5,0),(*nf(H,ah,-12+X*.4,34),0),(*nf(H,ah,-90,34),0)]),JAD),(tube([nf(C,ac,X*1.1,-40),nf(C,ac,X*1.2,0),nf(H,ah,X*1.1,18)],[5,5,5],False),AE),(tube([nf(H,ah,-60,3),nf(H,ah,60,3)],[8,8],False),AE)])
    # patches
    z=nf(C,ac,20+X*.6,8);G.group([(blob([(*polar(z,i*2*pi/10-pi/2+ac,(13 if i%2==0 else 6)),0) for i in range(10)]),SC)],lw=2.8);z=nf(H,ah,-18+X*.4,-18);G.group([(ell(z[0],z[1],9,9),LI_)],lw=2.8)
    kopf_k(G,q,t,lw);q['vl'] and arm('al',True);q['vr'] and arm('ar',True);vor and vor(G,q,out);c.restore();return out
def kopf_k(G,q,t=0,lw=4.6):
    c=G.c;c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));c.scale(q['hs'],q['hs']);y_,n_=q['ya'],q['no'];X,Y=y_*18,n_*12;d=1 if y_>=0 else -1;h=q['haar']
    # hair that won't stay under anything
    W=lambda P:[(p[0]-h*(14+abs(p[1])*.1)-X*.3,p[1])+tuple(p[2:]) for p in P];G.group([(blob(W([(-46,-30),(-70,-20,0),(-60,-4),(-82,10,0),(-62,18),(-72,40,0),(-42,36),(-20,44),(20,44),(44,36),(72,38,0),(62,16),(80,4,0),(60,-6),(66,-26,0),(44,-32)])),HAA)],[(blob(W([(-110,-60,0),(-34,-60,0),(-50,10),(-30,70,0),(-110,70,0)])),HAAD)])
    if q['hinten']:
        w=5*sin(t*.4);G.group([(blob([(-56,-30),(-74,-10,0),(-62,6),(-80,24,0),(-58,30),(-52,58,0),(-30,46),(-8,64,0),(10,48),(36,62,0),(42,40),(66,44,0),(60,20),(82,10,0),(62,-4),(58,-30)]),HAA)],[(blob([(-120,-60,0),(-30,-60,0),(-40,10),(-10,80,0),(-120,80,0)]),HAAD)]);G.group([(ell(-4+w,-118,21,20),AE)],[(ell(-12+w,-110,18,16),AED)]);G.group([(blob([(-56,-24),(-60,-64),(-34,-98),(0,-106),(34,-98),(60,-64),(56,-24),(0,-14)]),SC)],[(blob([(-100,-120,0),(-20,-120,0),(-32,-60),(-26,0,0),(-100,0,0)]),SCD)]+[(tube([(u*.4,-106),(u,-62),(u*1.05,-14)],[1.8]*3),SCD) for u in(-36,-12,12,36)]);G.group([(blob([(-60,-40,0),(-62,-16,0),(0,-4),(62,-16,0),(60,-40,0),(0,-28)]),SC)],[(blob([(-100,-30,0),(0,-14),(100,-30,0),(100,10,0),(-100,10,0)]),SCD)]);c.restore();return
    F=blob([(-50+X*.15,-30),(-54+X*.1,4),(-44+X*.4,34),(-16+X*.8,52),(10+X*.9,53),(42+X*.4,34),(54+X*.1,4),(50+X*.15,-30),(0,-46)]);G.group([(F,SKI)],[(blob([(-100,-70,0),(-28+X*.5,-70,0),(-36+X*.6,-4),(-20+X*.8,24),(-10+X*.9,80,0),(-100,80,0)]),SKID),(ell(X*1.2-32,24+Y,10,7),'#F0605A',.5),(ell(X*1.2+34,24+Y,10,7),'#F0605A',.5)])
    k=1-.5*max(0,y_);G.group([(ell(-d*52-X*.5,8,10,14),SKI)],[(ell(-d*54-X*.5,10,6,9),SKID)],lw=lw*.8) if abs(y_)>.15 else None
    for sg in(-1,1): [G.fill(ell(X*1.25+sg*(26+k_*7),16+Y+(k_%2)*5,2.,2.),SKID) for k_ in range(3)]
    for i,sg in enumerate((-1,1)):
        k=1-.2*max(0,sg*y_);x,y=X*1.25+sg*23*(1-.08*abs(y_)),-3+Y;l=q['lid'][i];an=q['an'];c.save();c.translate(x,y);c.scale(sg*k,1)
        if l>.92: G.line([(-15,1),(1,8),(18,0)] if q['mu']!='selig' else [(-15,7),(1,-5),(18,6)],lw*1.2,TK)
        else:
            E=blob([(-17,2),(-14,-17),(1,-25),(16,-18),(20,1),(14,16),(-1,20),(-14,14)]);G.fill(E,'#FFFFFF')
            def in_():
                u,v=sg*q['px']*8,q['py']*8-1;p=q['pu'];G.fill(ell(u,v,9*p,12.6*p),TK);G.fill(ell(u-sg*3.4,v-5.4,3.8,4.4),'#FFFFFF');yy=-26+l*46
                if l>-.6: G.fill(poly([(-40,-70),(40,-70),(40,yy-an*16),(-40,yy+an*16)]),mixc(SKI,SKID,.55))
            G.clip(E,in_);yy=-26+max(-.05,l)*46;G.line([(-18,max(-15,yy+3)+an*8),(1,yy-1),(20,max(-16,yy+2)-an*8)],lw*1.15,TK,(.7,.8))
        c.restore();yb=y-33-q['br_'];c.save();c.translate(x,yb);c.scale(sg*k,1);G.fill(blob([(-18,7+an*16,0),(-2,-5+an*4),(21,-3-an*13,0),(4,6)]),HAAD);c.restore()
    G.line([(X*1.6+1,10+Y),(X*1.8+7,17+Y),(X*1.6-2,19+Y)],lw*.85,SKID,(.4,.8),sm=False);mx,my=X*1.35,33+Y*.8;m=q['mu'];J=q['J']
    if m=='zu': G.line([(mx-9,my),(mx+1,my+3),(mx+11,my-1)],lw*.9)
    elif m=='schief': G.line([(mx-11,my+2),(mx+3,my+3),(mx+17,my-6)],lw)
    elif m=='smile': G.line([(mx-16,my-4),(mx,my+6),(mx+18,my-5)],lw)
    elif m=='gerade': G.line([(mx-11,my+2),(mx+12,my+1)],lw*.95,sm=False)
    elif m=='traurig': G.line([(mx-12,my+6),(mx,my),(mx+13,my+5)],lw*.95)
    elif m=='o': G.group([(ell(mx+1,my+3,7*J,9*J),'#6A1838')],lw=lw*.7,rand=False)
    elif m=='zaehne': G.group([(blob([(mx-19,my-7,0),(mx,my-5),(mx+21,my-9,0),(mx+15,my+9),(mx-12,my+10)]),'#FFFFFF')],[(tube([(mx-24,my+1),(mx+24,my)],[1.5,1.5]),TK)],lw=lw*.7,rand=False)
    elif m in('schrei','grins','selig'): h_=(25 if m=='schrei' else 14)*J;G.group([(blob([(mx-19,my-8,0),(mx,my-5),(mx+21,my-10,0),(mx+15,my+h_*.6),(mx+1,my+h_),(mx-13,my+h_*.6)]),'#6A1838')],[(ell(mx+2,my+h_+2,13,8*J),'#FF6A8A'),(R4(mx-30,my-18,60,12),'#FFFFFF')],lw=lw*.75,rand=False)
    # a hat with a bobble
    c.save();c.translate(0,-6);w=5*sin(t*.4)-h*8;G.group([(ell(X*.2-4+w,-112,21,20),AE)],[(ell(X*.2-12+w,-104,18,16),AED)]);G.group([(blob([(-54+X*.1,-26),(-58,-60),(-34,-92),(0,-100),(34,-92),(58,-60),(54+X*.1,-26),(0,-34)]),SC)],[(blob([(-100,-120,0),(-20+X*.5,-120,0),(-32+X*.5,-60),(-26+X*.5,-10,0),(-100,-10,0)]),SCD)]+[(tube([(X*.2+u*.4,-104),(X*.6+u,-62),(X*.7+u*1.05,-24)],[1.8]*3),SCD) for u in(-36,-12,12,36)])
    G.group([(blob([(-58+X*.3,-42,0),(-60+X*.3,-20,0),(X*1.1,-14),(60+X*.3,-20,0),(58+X*.3,-42,0),(X*1.1,-36)]),SC)],[(blob([(-100,-34,0),(X*1.1,-22),(100,-34,0),(100,0,0),(-100,0,0)]),SCD)]);c.restore();c.restore()
def Pip(K,**k): return Fig(K,fn=kind,base=P0,schlepp=0.,**k)
# ------------------------------------------------------------------ the dog
HU,HUD='#FFF6EA','#D2BFC2';FLE='#8A5A8E'
def hund(c,x,y,s=1.,t=0,q=None,fl=1):
    """round, short, always there. bei: how far its mouth's open, lauf: phase or None"""
    q={**dict(lauf=None,auf=0.,ti=0.,py=0.,px=.4,lid=.1,sitz=0,ohr=0.,kopf=(0.,0.),zu=0,an=0.),**(q or {})};G=Kl(c,4.4);c.save();c.translate(x,y);c.scale(s*fl,s);c.rotate(math.degrees(q['ti']));l=q['lauf'];b=0 if l is None else -10*abs(sin(l*2*pi))
    def bn(u,ph,near): a=0 if l is None else sin((l+ph)*2*pi);z=(u+26*a,-4-14*max(0,cos((l+ph)*2*pi)) if l is not None else -4);G.group([(tube([(u,-44+b),(u+13*a,-22+b*.5),z],[14,12,12]),HU if near else HUD)],[(tube([(u-8,-44),(z[0]-8,z[1])],[7,7]),HUD)])
    bn(-34,.5,0);bn(38,0.,0);w=.5*sin(t*1.1);G.group([(tube([(-58,-60+b),(-80,-72+b),(-84+10*w,-92+b)],[8,7,5]),HU)]);G.group([(blob([(-66,-56+b),(-50,-92+b),(0,-98+b),(48,-90+b),(62,-56+b),(44,-28+b),(0,-24+b),(-50,-28+b)]),HU)],[(blob([(-90,-40+b,0),(0,-44+b),(90,-46+b,0),(90,10,0),(-90,10,0)]),HUD),(ell(-24,-84+b,30,22,.2),FLE)]);bn(-44,0.,1);bn(28,.5,1)
    hx,hy=58+q['kopf'][0],-104+b+q['kopf'][1];G.group([(tube([(hx-40,hy+34),(hx+18,hy+42)],[8,8],False),PI)],[(ell(hx+6,hy+44,7,7),SC)],lw=3.8)
    G.group([(blob([(hx-46,hy-10),(hx-34,hy-42),(hx+4,hy-50),(hx+40,hy-36),(hx+52,hy+2),(hx+44,hy+32),(hx+6,hy+42),(hx-36,hy+30)]),HU)],[(blob([(hx-90,hy-60,0),(hx-22,hy-60,0),(hx-26,hy+60,0),(hx-90,hy+60,0)]),HUD),(ell(hx+22,hy-16,22,24),FLE)])
    for sg in(-1,1): o=q['ohr'];G.group([(blob([(hx+sg*20-4,hy-42,0),(hx+sg*(46+8*o),hy-58-20*o),(hx+sg*(56+10*o),hy-24-30*o,0),(hx+sg*38,hy-26)]),FLE if sg>0 else HUD)],lw=4.)
    if q['auf']>.05: a=q['auf'];G.group([(blob([(hx-6,hy+16,0),(hx+24,hy+10),(hx+54,hy+14,0),(hx+48,hy+20+30*a),(hx+20,hy+26+34*a),(hx-2,hy+20+26*a)]),'#6A1838')],[(ell(hx+24,hy+30+34*a,20,14),'#FF6A8A')]+[(poly([(hx+u,hy+10),(hx+u+10,hy+10),(hx+u+5,hy+26)]),'#FFFFFF') for u in(2,38)],lw=3.8)
    G.group([(blob([(hx-6,hy+12),(hx+4,hy-2),(hx+26,hy-6),(hx+50,hy-2),(hx+58,hy+12),(hx+44,hy+24),(hx+26,hy+18),(hx+8,hy+24)]),HU)],lw=3.8);G.group([(blob([(hx+14,hy-10),(hx+28,hy-15),(hx+42,hy-9),(hx+30,hy+3)]),TK)],lw=2.)
    for u in(-4,42):
        if q['zu']: G.line([(hx+u-9,hy-16),(hx+u,hy-10),(hx+u+9,hy-16)],4.4,TK);continue
        G.group([(ell(hx+u,hy-19,11.5,13),'#FFFFFF')],lw=3.2);G.fill(ell(hx+u+q['px']*5,hy-18+q['py']*5,5.6,7),TK);G.fill(ell(hx+u+q['px']*5+2,hy-21+q['py']*5,2,2),'#FFFFFF');q['an'] and G.line([(hx+u-12,hy-36+(10 if u>10 else 0)*q['an']),(hx+u+12,hy-36+(10 if u<10 else 0)*q['an'])],5.,TK,(1,1))
    c.restore()
# ------------------------------------------------------------------ he takes it all
MAN,MAND,MANL='#2B2350','#170F33','#4E4090';TAN,TAND,TANL='#E2A95A','#A8703A','#F6D08C';MET,METD='#DDE6F6','#8C9AC2';KIE,KIED='#D8334A','#8E1838'
R0=dict(sp=((0.,-330.),(4.,-400.),(24.,-500.),(50.,-566.)),sr=(40.,38.,56.,20.),hd=(96.,-640.),ti=0.,ya=.6,hs=1.,al=((-60.,-400.),(-30.,-270.)),ar=((120.,-400.),(150.,-280.)),wl=1.4,wr=1.3,gl=1.,gr=1.,pl='greif',pr='greif',ll=((-40.,-180.),(-60.,-20.)),lr=((40.,-180.),(54.,-20.)),fl=0.,fr=0.,sl=1.,sr_=1.,sw=((0.,0.),)*4,lid=(.25,.25),px=.3,py=.2,pu=1.,an=.6,J=0.,rr=70.,vl=0,vr=1,sq=1.,flip=1,fau=-1.,sch=-1.,flg=-1.,rak=-1.,fz=0.,eck=.5,dreh=0.,mu='zu')
def klauen(G,w,a,s=1.,auf=1.,sg=1):
    """scrapers. three, and a thumb"""
    G.group([(ell(w[0],w[1],25*s,22*s,a),MAN)],[(ell(w[0]-6*s,w[1]+8*s,22*s,14*s),MAND)]);
    for i in(-1,0,1): b=a+i*.36*auf;p=polar(w,b,18*s);e=polar(p,b,54*s);k=polar(e,b+.12*i,34*s);n=(-sin(b)*9*s,cos(b)*9*s);G.group([(tube([p,e],[8*s,8*s]),MANL)],lw=3.6);G.group([(poly([add(e,(n[0]*1.5,n[1]*1.5)),add(k,(n[0]*1.9,n[1]*1.9)),add(k,(-n[0]*1.9,-n[1]*1.9)),add(e,(-n[0]*1.5,-n[1]*1.5))]),MET)],[(poly([add(k,(n[0]*2.2,n[1]*2.2)),add(k,(-n[0]*2.2,-n[1]*2.2)),add(lin2(e,k,.6),(-n[0]*2.,-n[1]*2.)),add(lin2(e,k,.6),(n[0]*2.,n[1]*2.))]),METD)],lw=3.6)
    b=a+1.5*sg;p=polar(w,b,14*s);G.group([(tube([p,polar(p,b-.5*sg,34*s)],[8*s,7*s]),MANL)],lw=3.6)
def band(G,P,w=26.,t=0,cl=TAN):
    """tape. it's his tongue"""
    Q=spline(P,8.);G.group([(tube(Q,[w/2]*len(Q),False,(0,0)),cl)],[(tube(Q+np.array([0,w*.28]),[w*.16]*len(Q),False,(0,0)),TAND),(tube(Q-np.array([0,w*.26]),[w*.08]*len(Q),False,(0,0)),TANL)],lw=3.8)
SAMM=['#FF4F8B','#35C9E8','#FFD93B','#8EE04E','#F4F6FF','#FF7A2E','#9A6CFF']
def grossrolle(G,x,y,r,t=0,dreh=0.):
    """everything he's got, on his back. r: how much that is"""
    n=max(2,int((r-26)/11));G.group([(ell(x,y,r,r),'#F1ECF8')],[(ell(x-r*.24,y+r*.2,r,r),'#B8AECF')])
    for i in range(n): rr=26+(r-26)*(i+.6)/n;G.line([polar((x,y),a+dreh+i*.9,rr) for a in np.linspace(0,4.4,22)],7.,SAMM[i%7],(1,1),sm=False)
    G.group([(ell(x,y,22,22),KAR)],[(ell(x-5,y+4,18,18),KARD)],lw=3.8)
def roller(c,q,t=0,rand=None,r=(0,0),lw=5.,vor=None,hinter=None):
    q={**R0,**q};G=Kl(c,lw);c.save();c.scale(1/max(.3,q['sq'])**.5,q['sq']);H,B,C,N=q['sp'];R=q['sr'];ac=atan2(C[1]-B[1],C[0]-B[0])+pi/2;ah=atan2(B[1]-H[1],B[0]-H[0])+pi/2;out=dict(q);nf=lambda p,a,x,y=0:add(p,rot((x,y),a));hinter and hinter(G,q,out)
    def bein(k,near):
        K,Z=q[k][:2];f=q['f'+k[1]];s=q['sl' if k=='ll' else 'sr_'];h=nf(H,ah,20 if near else -20,0);cl=MAN if near else MAND;G.group([(tube([h,K,Z],[20,15,13]),'#5A2A6E' if near else '#3E1C52')],[(tube([add(h,(-9,5)),add(K,(-7,5)),add(Z,(-7,0))],[11,8,7]),'#3E1C52')]);fx=1 if cos(f)>=0 else -1
        G.group([(move(blob([(-30*s,-34*s*fx),(-34*s,16*s*fx,0),(88*s,16*s*fx,0),(100*s,0),(70*s,-14*s*fx),(20*s,-22*s*fx),(10*s,-40*s*fx)]),Z[0],Z[1],f),cl)],[(move(R4(-50*s,2*s if fx>0 else -26*s,180*s,24*s),Z[0],Z[1],f),MAND)]);out['z'+k[1]]=Z
        if k=='lr' and q['eck']>0: e=polar(Z,f,96*s);ecke(G,e[0]-6,e[1]+2,.55 if fx>0 else 2.6,44*q['eck'])                                                  # there. right at the bottom
    def arm(k,near):
        E,W=q[k][:2];s=q['gl' if k=='al' else 'gr'];wi=q['wl' if k=='al' else 'wr'];o=nf(C,ac,50 if k=='ar' else -46,-16);cl,cd=(MAN,MAND) if near else (mixc(MAN,MAND,.6),MAND);m=lin2(E,W,.84);fa=q['fau']>=0 and k=='ar'
        fa or klauen(G,W,wi,s,1.,1 if k=='al' else -1);G.group([(tube([o,E,m],[28,22,24*s**.5]),cl)],[(tube([add(o,(-10,12)),add(E,(-8,10)),add(m,(-7,10))],[18,13,13]),cd)]+([(tube([add(o,(10,-12)),add(E,(8,-10))],[5,3]),MANL)] if near else []),root=[(o[0],o[1],28)] if near else None);aa=atan2(W[1]-E[1],W[0]-E[0]);G.group([(tube([polar(m,aa+pi/2,22*s**.5),polar(m,aa-pi/2,22*s**.5)],[9,9],False),KIE)],[(tube([polar(m,aa+pi/2,40),polar(m,aa-pi/2,40)],[3,3],False),KIED)],lw=lw*.85)
        if fa: c.save();c.translate(*W);c.rotate(math.degrees(wi));c.scale(1.35*s,1.35*s*(1 if cos(wi)>=0 else -1));faust(G,t,q['fau']);c.restore()
        if q['sch']>=0 and k=='al': c.save();c.translate(*W);c.scale(1.2,1.2);schild(G,t,q['sch']);c.restore()
        out['w'+k[1]]=W
    if q['flg']>=0: [(c.save(),c.translate(*nf(C,ac,-20,0)),c.rotate(math.degrees(ac)),c.scale(1.5,1.5),fluegel(G,t,q['flg'],sg,q['fz']),c.restore()) for sg in(1,-1)]
    if q['rak']>=0: c.save();c.translate(*nf(C,ac,-60,0));c.rotate(math.degrees(ac));c.scale(1.4,1.4);rakete(G,t,q['rak']);c.restore()
    rp=nf(C,ac,-60-q['rr']*.62,10);grossrolle(G,rp[0],rp[1],q['rr'],t,q['dreh']);out['rp']=rp
    not q['vl'] and arm('al',False);not q['vr'] and arm('ar',False);bein('ll',False)
    # a coat with a torn hem
    hem=[nf(H,ah,-62+i*31+(8*sin(t*.2+i)),(96 if i%2==0 else 64)) for i in range(5)];P=[(*nf(N,ac,-16,0),0),nf(C,ac,-60,-16),nf(B,ah,-42,0),(*hem[0],0),(*hem[1],0),(*hem[2],0),(*hem[3],0),(*hem[4],0),nf(B,ah,44,0),nf(C,ac,66,-16),(*nf(N,ac,18,0),0)];bein('lr',True);G.group([(blob(P),MAN)],[(blob([(*nf(N,ac,-120,-40),0),(*nf(N,ac,0,-40),0),nf(C,ac,-14,0),nf(B,ah,-12,0),(*nf(H,ah,-20,130),0),(*nf(H,ah,-140,130),0)]),MAND),(tube([nf(C,ac,34,-10),nf(B,ah,26,0),nf(H,ah,40,60)],[3,5,4]),MANL)]+[(ell(*nf(lin2(B,C,u),ac,12,0),6,6),KIE) for u in(.1,.5,.9)]);G.group([(blob([(*nf(N,ac,-40,20),0),nf(N,ac,-44,-26),(*nf(N,ac,-8,-8),0),nf(N,ac,40,-24),(*nf(N,ac,44,18),0),nf(N,ac,0,34)]),KIE)],[(blob([(*nf(N,ac,-90,40),0),(*nf(N,ac,-90,-50),0),(*nf(N,ac,-10,-50),0),(*nf(N,ac,-6,40),0)]),KIED)])
    kopf_r(G,q,t,lw,out);q['vl'] and arm('al',True);q['vr'] and arm('ar',True);vor and vor(G,q,out);c.restore();return out
def kopf_r(G,q,t=0,lw=5.,out=None):
    c=G.c;c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));s=q['hs'];c.scale(s,s);X=q['ya']*14;J=q['J']
    # the jaw. it's the thing that tears
    c.save();c.translate(-78,36);c.rotate(24*J);c.translate(78,-36);T=[(92+i*13,52-(20 if i%2 else 0)-i*1.5,0) for i in range(8)];G.group([(poly([(84,70)]+T+[(186,60),(182,74)]),MET)],[(R4(80,56,120,30),METD)],lw=3.8);G.group([(blob([(-104,0),(-112,62),(-70,112),(10,124),(110,112),(188,76,0),(186,52,0),(120,58),(84,72),(30,84),(-40,72),(-76,30)]),KIE)],[(blob([(-140,80,0),(0,96),(200,74,0),(200,160,0),(-140,160,0)]),KIED),(tube([(-88,20),(-70,64),(-20,92)],[4,6,4]),'#FF7A86')]);c.restore()
    G.group([(ell(0,0,104,104),TAN)],[(ell(-34,30,104,104),TAND)]+[(tube([polar((0,0),a,rr) for a in np.linspace(0,6.284,40)],[1.6]*40,False),TANL if rr==92 else TAND) for rr in(92,80,68)]+[(tube([polar((0,0),a,94) for a in np.linspace(-1.3,-.4,8)],[4]*8),'#FFF0C8')])
    # what looks out of the hole
    E=ell(X*.6,0,52,52);G.group([(E,'#1C1238')],[(ell(X*.6-10,10,52,52),'#0C0620')]);l=q['lid'][0];an=q['an']
    def in_():
        G.fill(ell(X*.6,0,46,46),'#FF2F62',.35);u,v=X*.6+q['px']*18,q['py']*16;p=q['pu'];G.fill(ell(u,v,27*p,27*p),'#FFE14D');G.fill(ell(u,v,17*p,17*p),'#FF7A2E');G.fill(ell(u,v,6.5*p,15*p),TK);G.fill(ell(u-7*p,v-8*p,4.6*p,4.6*p),'#FFFFFF');yy=-52+l*104;l>-.3 and G.fill(poly([(-120,-140),(120,-140),(120,yy+an*26),(-120,yy-an*26)]),TAND);l>-.3 and G.line([(-120,yy-an*26),(120,yy+an*26)],7.,TK,(1,1),sm=False)
    G.clip(E,in_);c.restore()
    hx,hy=q['hd'][:2];out is not None and out.update(maul=add((hx,hy),rot((100*s,14*s),q['ti'])))
def Ro(K,**k): return Fig(K,fn=roller,base=R0,schlepp=0.,**k)
if __name__=='__main__':
    R_=[];L=[]
    KQ=dict(steh={},lauf=dict(sp=((-6.,-120.),(8.,-150.),(34.,-190.),(46.,-212.)),hd=(66.,-272.),ti=.08,ya=.8,al=((-26.,-180.),(-60.,-140.)),wl=2.4,ar=((86.,-170.),(100.,-216.)),wr=-1.3,ll=((-40.,-90.),(-96.,-80.)),fl=1.3,lr=((50.,-100.),(76.,-50.)),fr=-.3,haar=1.,mu='zaehne',an=.6),
     schlag=dict(sp=((-20.,-110.),(4.,-140.),(44.,-176.),(62.,-196.)),hd=(76.,-256.),ti=.1,ya=.8,al=((-30.,-170.),(-70.,-190.)),ar=((110.,-186.),(170.,-190.)),wr=0.,fau=.5,ll=((-60.,-70.),(-110.,-20.)),lr=((50.,-80.),(60.,-20.)),mu='schrei',an=.8,haar=.6),
     flug=dict(sp=((-10.,-160.),(6.,-190.),(30.,-232.),(44.,-256.)),hd=(62.,-316.),ya=.7,rak=.4,flg=.2,fz=.5,al=((-40.,-230.),(-80.,-250.)),pl='offen',wl=3.,ar=((90.,-240.),(140.,-270.)),pr='offen',wr=-.4,ll=((-40.,-110.),(-80.,-70.)),lr=((20.,-100.),(0.,-50.)),fl=.8,fr=.7,mu='grins',haar=1.),fed=dict(fed=.6,sch=.4,vl=1,al=((20.,-190.),(80.,-190.)),mu='gerade',an=.7))
    for k,q in KQ.items(): L.append((k,lambda c,q=q:(c.translate(960,860),c.scale(2.,2.),kleb(c,lambda:kind(c,q,10),7.))))
    L.append(('hund',lambda c:(c.translate(700,800),[kleb(c,lambda:hund(c,x,0,2.2,10,q_),9.) for x,q_ in((0,{}),(520,dict(auf=1.,lauf=.15,an=1.)))])))
    for k,q in dict(roller={},groll=dict(rr=170.,J=1.,fau=.3,vl=0,ar=((160.,-470.),(250.,-520.)),wr=-.3,al=((-90.,-440.),(-150.,-520.)),wl=-2.)).items(): L.append((k,lambda c,q=q:(c.translate(900,1010),c.scale(1.25,1.25),kleb(c,lambda:roller(c,q,10,vor=(lambda G,q_,o:band(G,[o['maul'],(260,-640),(380,-560),(470,-600)],28)) if q else None),8.))))
    for k,f in L:
        def go(c): c.clear(col('#6A2E9E'));f(c)
        a=cv2.resize(np.ascontiguousarray(board(go)),(480,270),interpolation=3);cv2.putText(a,k,(8,24),0,.7,(255,255,255),2);R_.append(a)
    while len(R_)%4:R_.append(R_[0]*0)
    cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+4]) for i in range(0,len(R_),4)]),[1,92])
