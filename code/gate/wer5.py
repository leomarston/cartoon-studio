"""wer5.py: who's on duty at the crossing. One is mostly neck, the other is mostly mouth. python3 wer5.py -> /tmp/wer5.jpg
Thin line, flat colour, one hard shadow. The mouths are numbers, not names: so one can get from any of them into any other"""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(H_,'../samt'),os.path.join(H_,'../xl')]
from wer import *
from wer import _n
TI='#1E1A22'
WO,WOD='#EBDDBE','#C4AE8C';FR,FRD='#6E4230','#4A2A24';UN,UND='#3C5670','#26394F';KN,KND='#E3B04A','#B07A2C';HO5,HO5D='#2A3040','#1B1F2C';HU5='#4A3A38';MA,MAD='#7E2E36','#54202C';ZU,ZUD='#D9828A','#B25C68';ZA='#F6EFD8'
KR,KRD,KRB='#8AA65C','#5F7C44','#DBD6A6';WE5,WE5D='#B9553C','#863A30'
def P5(c,lw=3.4): return Pic(c,lw,ink=TI)
def auge5(G,x,y,rx,ry,q,i,lid_cl,lw,flip=1):
    """a white, a dot, a straight lid. lo: how far it's come down, lu: how far up from below"""
    c=G.c;ae=q.get('ae','');lo=q['lo'][i];lu=q['lu'][i];E=ell(x,y,rx,ry)
    if ae=='froh' or (ae=='zwinker' and i==1): G.group([(E,lid_cl)],lw=lw*.8);G.line([(x-rx*.8,y+ry*.3),(x,y-ry*.35),(x+rx*.8,y+ry*.3)],lw*1.5);return
    if ae=='press': G.group([(E,lid_cl)],lw=lw*.8);s=1 if i==0 else -1;G.line([(x-rx*.8*s,y-ry*.5),(x+rx*.6*s,y),(x-rx*.8*s,y+ry*.5)],lw*1.5,sm=False);return
    if lo>.93: G.group([(E,lid_cl)],lw=lw*.8);G.line([(x-rx*.95,y+ry*.15),(x,y+ry*.55),(x+rx*.95,y+ry*.15)],lw*1.4);return
    G.group([(E,'#FBF8EC')],lw=lw*.8)
    def in_():
        p=q['pu'];u,v=x+q['px']*rx*.52,y+q['py']*ry*.5
        if ae=='leer': G.fill(ell(u,v,rx*.10,rx*.10),TI)
        elif ae=='drehen': G.line([polar((x,y),k*.7+q['t_']*.5,1.+k*rx*.05) for k in range(18)],lw*.8)
        else: G.fill(ell(u,v,rx*.30*p,rx*.34*p),TI)
        BB=rx*2+20;an=q['an'];yy=y-ry+lo*2*ry;lo>-.02 and (G.fill(poly([(x-BB,y-ry*3),(x+BB,y-ry*3),(x+BB,yy-an*rx*.7*flip*(1 if i else -1)),(x-BB,yy+an*rx*.7*flip*(1 if i else -1))]),lid_cl),G.line([(x-BB,yy+an*rx*.7*flip*(1 if i else -1)),(x+BB,yy-an*rx*.7*flip*(1 if i else -1))],lw,sm=False,taper=(1,1)));yy=y+ry-lu*2*ry
        if lu>.02: E2=blob([(x-rx*1.6,yy+ry*.5),(x,yy-ry*.18),(x+rx*1.6,yy+ry*.5),(x+rx*1.6,y+ry*3,0),(x-rx*1.6,y+ry*3,0)]);G.group([(E2,lid_cl)],lw=lw*.7)
    G.clip(E,in_)
    if q['ri']>.05: G.line([(x-rx*.8,y+ry*1.12),(x+rx*.1,y+ry*(1.24+.1*q['ri'])),(x+rx*.85,y+ry*1.06)],lw*.7*q['ri'],TI,a=.75)
    if q['na']>.05: G.fill(blob([(x+rx*.5,y+ry*.9),(x+rx*.95,y+ry*(1.1+.5*q['na'])),(x+rx*.6,y+ry*(1.5+.7*q['na'])),(x+rx*.25,y+ry*(1.1+.5*q['na']))]),'#BFE3EE',min(1.,q['na']*1.5))
def braue(G,x,y,w,an,i,dick,cl,h=0.): s=1 if i else -1;G.group([(tube([(x-w,y+an*w*.55*s*-1*-1),(x+w,y-an*w*.55*s)],[dick,dick*.8],False),cl)],lw=.6)
# ------------------------------------------------------------------ the tall one
L0=dict(sp=((0.,-168.),(-4.,-216.),(2.,-276.),(12.,-316.)),sr=(30.,30.,30.,15.),hd=(44.,-458.),nb=26.,ti=0.,ya=.5,hs=1.,al=((-62.,-250.),(-46.,-178.)),ar=((66.,-252.),(62.,-178.)),pl='faust',pr='faust',wl=1.6,wr=1.5,gl=1.,gr=1.,ll=((-24.,-86.),(-26.,-8.)),lr=((26.,-86.),(28.,-8.)),fl=0.,fr=0.,sw=((0.,0.),)*4,vl=0,vr=1,sq=1.,flip=1,
 lo=(.42,.42),lu=(0.,0.),px=.3,py=.1,pu=1.,an=0.,br_=0.,ri=.8,na=0.,ae='',J=0.,cu=0.,li=0.,za=0.,zu=0.,js=0.,rü=0.,ohr=0.,mz=1.,muetze=1.,backe=0.,schuett=0.)
def lamakopf(G,q,t,lw):
    c=G.c;c.save();c.translate(*map(float,q['hd'][:2]));c.rotate(math.degrees(q['ti']));c.scale(q['hs'],q['hs']);J=max(0.,q['J']);mz=q['mz'];q=dict(q,t_=t);o=q['ohr'];w=3*sin(t*.16)
    ru=-.30*min(1.3,J)                                              # the upper half goes back when it opens
    # ears like bananas
    for sg,x0 in((-1,-34),(1,8)): a=(-.20 if sg<0 else .12)+o*sg*.9+.03*sin(t*.2+sg);T=lambda P:[(*add((x0,-86),rot(p[:2],a)),*p[2:]) for p in P];G.group([(blob(T([(-12,6,0),(-20,-34),(-10,-78),(10,-96,0),(18,-62),(14,-20),(12,6,0)])),WO if sg>0 else WOD)],[(blob(T([(-2,2,0),(-8,-34),(0,-70),(8,-80,0),(8,-40),(6,2,0)])),'#D79A8A' if sg>0 else '#A87468')],lw=lw)
    # below: the jaw. it goes down, and sideways
    c.save();c.translate(6,2);c.rotate(math.degrees(J*.92));c.translate(q['js']*10,q['js']*3+J*6);l=1+.10*J
    jaw=blob([(-30,-20,0),(20,-6),(60*l,-2),(92*l,-4+q['li']*-2),(108*l+q['li']*10,2),(104*l+q['li']*8,20),(80*l,28),(40,30),(-4,30),(-34,10,0)])
    G.group([(jaw,WO)],[(blob([(-40,14,0),(40,16),(120,14,0),(120,60,0),(-40,60,0)]),WOD)],lw=lw);c.restore()
    # the back of the head
    G.group([(blob([(-40,26,0),(-52,-20),(-46,-70),(-20,-96),(18,-96),(44,-78,0),(54,-40),(34,-8),(10,14),(-2,32,0)]),WO)],[(blob([(-80,40,0),(-70,-90,0),(-34,-90,0),(-30,-30),(-14,10),(-6,40,0)]),WOD)],lw=lw)
    hin=lambda p:add((6,2),rot(add(p,(q['js']*10,q['js']*3+J*6)),J*.92))
    vor=lambda p:add((10,-18),rot(add(p,(-10,18)),ru))
    if J>.04:
        # what's between
        A=[vor((8,-6)),vor((60,-4)),vor((112*mz,-8))];B=[hin((100*l,0)),hin((56*l,0)),hin((4,-4))];M_=blob([(*A[0],0),A[1],(*A[2],0),(*lin2(A[2],B[0],.5),),(*B[0],0),B[1],(*B[2],0)]);G.group([(M_,MA)],[(blob([(*add(A[0],(-30,-10)),0),add(A[0],(26,10)),add(B[2],(30,-6)),(*add(B[2],(-30,10)),0)]),MAD)],lw=lw)
        def in_():
            z=q['zu'];Z=[hin((14,8)),hin((40,-10-14*min(1,J))),hin((78*l+z*30,-12-10*min(1,J))),hin((92*l+z*44,4+z*16)),hin((70,18)),hin((20,20))];G.group([(blob(Z),ZU)],[(blob([hin((14,16)),hin((60,4)),hin((100,6)),hin((90,40)),hin((10,40))]),ZUD)],lw=lw*.8)
        G.clip(M_,in_) if q['zu']<.1 else in_()
        # two at the bottom. he's proud of them
        for i in(0,1): a,b=hin((80*l+i*13,2)),hin((92*l+i*13,2));u=rot((0,-18),J*.92);G.group([(poly([a,b,add(b,u),add(a,u)]),ZA)],lw=lw*.8)
    # above: a nose that goes on and on
    c.save();c.translate(10,-18);c.rotate(math.degrees(ru));c.translate(-10,18);k=q['backe'];U=blob([(20,-74,0),(46,-66),(86*mz,-60),(114*mz,-48),(124*mz,-26),(118*mz,-6+q['li']*2),(96*mz,2),(56,4+10*k),(16,6+6*k),(6,-20)]);G.group([(U,WO)],[(blob([(-10,-20,0),(40,-18),(130*mz,-16,0),(130*mz,30,0),(-10,30,0)]),WOD) if J<.04 else (blob([(90,-100,0),(91,-100,0),(91,-101,0)]),WOD)],lw=lw);G.fill(blob([(100*mz,-44),(112*mz,-40),(108*mz,-34),(98*mz,-38)]),TI)
    if J<=.04:                                                      # shut. but there's shut and shut
        cu,js=q['cu'],q['js'];L=[(26-js*4,-6-14*cu),(50,2+6*cu),(80*mz+js*8,2+2*cu),(112*mz,-4-3*abs(cu)+q['li']*3)]
        if q['za']>.05:
            h=15*q['za'];Q_=spline(L,6.);G.group([(poly([tuple(p-np.array([0,h*.6])) for p in Q_]+[tuple(p+np.array([0,h*.8])) for p in Q_[::-1]]),ZA)],lw=lw*.9);[G.line([tuple(Q_[i]-np.array([0,h*.6])),tuple(Q_[i]+np.array([0,h*.8]))],lw*.7,sm=False) for i in range(3,len(Q_)-1,3)];G.line([tuple(p+np.array([0,h*.1])) for p in Q_],lw*.7)
        else: G.line(L,lw*1.15,taper=(.7,.3));cu>.3 and G.line([(L[0][0]-6,L[0][1]-8),(L[0][0]-9,L[0][1]+2),(L[0][0]-3,L[0][1]+10)],lw*.8);cu<-.3 and G.line([(L[0][0]-8,L[0][1]+4),(L[0][0]-2,L[0][1]+12)],lw*.8)
        if q['zu']>.1: z=q['zu'];G.group([(blob([(70,2,0),(66,20+20*z),(82,30+24*z),(98,20+20*z),(96,0,0)]),ZU)],lw=lw*.8)
        q['li']>.2 and G.line([(92*mz,12+4*q['li']),(108*mz,10+4*q['li']),(118*mz,2)],lw*.9)
    c.restore()
    # eyes. always a bit too late
    for i,(x,rx,ry) in enumerate(((46,15,18),(12,18,21))): j=1-i;auge5(G,x+q['ya']*4,-58-(2 if i==0 else 0),rx,ry,q,j,WOD if j else WO,lw,1);braue(G,x+q['ya']*4,-86-q['br_'],rx*.86,q['an']*1.2,j,4.6,FRD)
    # and hair in front of them
    s=q['schuett'];G.group([(blob([(-46,-60,0),(-56,-86),(-34,-112),(6,-120),(42,-108),(62,-84,0),(48,-88+4*s),(40,-74+w-14*s,0),(26,-90),(14,-72+w-14*s,0),(0,-90),(-14,-68+w-10*s,0),(-26,-84),(-34,-56,0)]),FR)],[(blob([(-80,-40,0),(-80,-130,0),(-30,-130,0),(-34,-90),(-30,-40,0)]),FRD)],lw=lw)
    if q['muetze']>.1: c.save();c.translate(2,-112);c.rotate(-7+q['muetze']*0);G.group([(blob([(-34,4,0),(-36,-26),(-28,-34,0),(30,-34,0),(36,-24),(34,4,0)]),UN)],[(poly([(-50,10),(-50,-50),(-14,-50),(-18,10)]),UND),(R4(-50,-8,120,12),KN)],lw=lw);G.group([(blob([(8,2,0),(54,0),(66,10,0),(36,12),(6,10,0)]),HO5)],lw=lw);c.restore()
    c.restore()
def lama(c,q,t=0,rand=None,r=(0,0),lw=3.4,vor=None,hinter=None):
    q={**L0,**q};lw=q.get('lw',lw);G=P5(c,lw);c.save();c.scale(1/max(.3,q['sq'])**.5,q['sq']);H,B,C,N=q['sp'];ac=atan2(C[1]-B[1],C[0]-B[0])+pi/2;ah=atan2(B[1]-H[1],B[0]-H[0])+pi/2;nf=lambda p,a,x,y=0:add(p,rot((x,y),a));out=dict(q);hinter and hinter(G,q,out)
    def bein(k,near): K,Z=q[k][:2];h=nf(H,ah,16 if near else -16,4);cl,cd=(HO5,HO5D) if near else (HO5D,HO5D);f=q['f'+k[1]];fx=1 if cos(f)>=0 else -1;G.group([(tube([h,K,lin2(K,Z,.86)],[19,15,14]),cl)],[(tube([add(h,(-9,2)),add(K,(-8,2)),add(Z,(-8,0))],[9,7,7]),cd)],lw=lw);G.group([(move(blob([(-13,-18*fx,0),(-17,8*fx,0),(30,8*fx,0),(34,0),(22,-8*fx),(12,-18*fx,0)]),Z[0],Z[1],f),HU5 if near else '#33282A')],lw=lw)
    def arm(k,near):
        E,W=q[k][:2];o=nf(C,ac,34 if k=='ar' else -32,-22);cl,cd=(UN,UND) if near else (UND,'#1C2C3E');m=lin2(E,W,.8);s=q['gl' if k=='al' else 'gr'];wi=q['wl' if k=='al' else 'wr'];kd=q['pl' if k=='al' else 'pr'];G.group([(z,WO if near else WOD) for z in handp(W,wi,kd,.92*s,1 if k=='al' else -1)],lw=lw);G.group([(tube([o,E,m],[16,14,14]),cl)],[(tube([add(o,(-7,6)),add(E,(-6,6)),add(m,(-5,5))],[8,7,7]),cd)],lw=lw,root=[(o[0],o[1],14)] if near else None);aa=atan2(W[1]-E[1],W[0]-E[0]);G.group([(tube([polar(m,aa+pi/2,16),polar(m,aa-pi/2,16)],[5,5],False),KN)],lw=lw*.8);out['w'+k[1]]=W
    not q['vl'] and arm('al',False);not q['vr'] and arm('ar',False);bein('ll',False);bein('lr',True)
    # neck. most of him
    a,b=np.array(N,float),np.array(q['hd'][:2],float);m=(a+b)/2;d=b-a;l=hypot(*d)+1e-6;n_=np.array([-d[1],d[0]])/l;P=[tuple(a),tuple(m+n_*q['nb']),tuple(b+np.array([-6,10]))];Q_=spline(P,8.);n=len(Q_);G.group([(tube(Q_,list(np.linspace(29,24,n)),False),WO)],[(tube(Q_+np.array([-15.,4.]),list(np.linspace(18,14,n)),False),WOD)],lw=lw);[G.line([tuple(Q_[int(n*u)]+np.array([6.,0.])),tuple(Q_[int(n*u)]+np.array([14.,6.])),tuple(Q_[int(n*u)]+np.array([20.,2.]))],lw*.7) for u in(.35,.6) if n>8]
    J=blob([(*nf(N,ac,-24,4),0),nf(C,ac,-46,-22),nf(C,ac,-42,20),nf(B,ah,-38,0),(*nf(H,ah,-46,22),0),(*nf(H,ah,48,22),0),nf(B,ah,42,0),nf(C,ac,46,18),nf(C,ac,48,-22),(*nf(N,ac,26,4),0)]);G.group([(J,UN)],[(blob([(*nf(C,ac,-90,-70),0),(*nf(C,ac,-22,-70),0),nf(C,ac,-16,0),nf(B,ah,-14,0),(*nf(H,ah,-20,40),0),(*nf(H,ah,-90,40),0)]),UND)],lw=lw);G.line([nf(N,ac,14,8),nf(C,ac,20,0),nf(B,ah,18,0),nf(H,ah,16,20)],lw*.9,taper=(1,.6));[G.group([(ell(*lin2(nf(C,ac,30,-14),nf(H,ah,28,-4),u),4.4,4.4),KN)],lw=lw*.7) for u in(.05,.5,.95)]
    G.group([(poly([nf(N,ac,-26,-4),nf(N,ac,28,-4),nf(N,ac,32,12),nf(N,ac,14,20),nf(N,ac,-30,12)]),'#F2ECDA')],lw=lw);lamakopf(G,q,t,lw);q['vl'] and arm('al',True);q['vr'] and arm('ar',True);vor and vor(G,q,out);c.restore();return out
def La(K,**k): return Fig(K,fn=lama,base=L0,schlepp=0.,**k)
# ------------------------------------------------------------------ the low one
T0=dict(sp=((0.,-16.),(0.,-40.),(0.,-66.),(0.,-96.)),sr=(30.,30.,30.,15.),hd=(0.,-104.),ti=0.,ro=0.,ya=.2,al=((-152.,-74.),(-140.,-20.)),ar=((152.,-74.),(140.,-20.)),pl='flach',pr='flach',wl=1.6,wr=1.6,gl=1.,gr=1.,ll=((-120.,-40.),(-104.,-6.)),lr=((120.,-40.),(104.,-6.)),fl=0.,fr=0.,sw=((0.,0.),)*4,vl=1,vr=1,sq=1.,flip=1,
 lo=(.38,.38),lu=(0.,0.),px=.2,py=0.,pu=1.,an=0.,br_=0.,ri=.7,na=0.,ae='',M=0.,mb=1.,ms=0.,mu=(0.,0.,0.,0.,0.),za=0.,zu=0.,backe=0.,muetze=1.)
def kroete(c,q,t=0,rand=None,r=(0,0),lw=3.4,vor=None,hinter=None):
    q={**T0,**q,'t_':t};lw=q.get('lw',lw);G=P5(c,lw);c.save();c.rotate(math.degrees(q['ro']));c.scale(1/max(.3,q['sq'])**.5,q['sq']);X,Y=q['hd'];out=dict(q);hinter and hinter(G,q,out);bk=q['backe'];M=max(0.,q['M']);gross=q['mb']>=.9 and M>.03;T=q['ya']*26
    def bein(k,sg): K,Z=q[k][:2];h=(X+sg*84,Y+62);G.group([(tube([h,K,Z],[30,26,14]),KR)],[(tube([add(h,(-8,14)),add(K,(-6,14)),add(Z,(-4,8))],[18,15,8]),KRD)],lw=lw);G.group([(blob([(Z[0]-sg*22,Z[1]-8,0),(Z[0]-sg*24,Z[1]+7,0),(Z[0]+sg*18,Z[1]+7),(Z[0]+sg*52,Z[1]+7,0),(Z[0]+sg*38,Z[1]-2),(Z[0]+sg*46,Z[1]-12,0),(Z[0]+sg*20,Z[1]-10)]),KR)],[(R4(Z[0]-70,Z[1]+1,140,20),KRD)],lw=lw)
    def arm(k,sg): E,W=q[k][:2];o=(X+sg*112,Y+26);G.group([(z,KR) for z in handp(W,q['wl' if k=='al' else 'wr'],q['pl' if k=='al' else 'pr'],.86*q['gl' if k=='al' else 'gr'],-sg)],lw=lw);G.group([(tube([o,E,lin2(E,W,.9)],[15,12,11]),KR)],[(tube([add(o,(-4,7)),add(E,(-4,6)),add(W,(-4,5))],[8,6,5]),KRD)],lw=lw,root=[(o[0],o[1],14)]);aa=atan2(W[1]-E[1],W[0]-E[0]);p=lin2(E,W,.72);G.group([(tube([polar(p,aa+pi/2,13),polar(p,aa-pi/2,13)],[6,6],False),'#F2ECDA')],lw=lw*.8);out['w'+k[1]]=W
    bein('ll',-1);bein('lr',1);not q['vl'] and arm('al',-1);not q['vr'] and arm('ar',1)
    # below the line
    S=blob([(X-126-10*bk,Y+2),(X-138-8*bk,Y+46),(X-112,Y+86),(X-70,Y+96,0),(X+70,Y+96,0),(X+112,Y+86),(X+138+8*bk,Y+46),(X+126+10*bk,Y+2),(X+60,Y+8),(X-60,Y+8)]);G.group([(S,KRB)],[(blob([(X-170,Y+20,0),(X-104,Y+20,0),(X-92,Y+60),(X-60,Y+110,0),(X-170,Y+110,0)]),'#B7AF7C'),(blob([(X-170,Y-20,0),(X-116,Y-20,0),(X-120,Y+20),(X-96,Y+70),(X-90,Y+110,0),(X-170,Y+110,0)]),KR),(blob([(X+170,Y-20,0),(X+118,Y-20,0),(X+122,Y+20),(X+98,Y+70),(X+92,Y+110,0),(X+170,Y+110,0)]),KR)],lw=lw)
    # a waistcoat. it doesn't close
    for sg in(-1,1): G.group([(blob([(X+sg*122,Y+26,0),(X+sg*134,Y+52),(X+sg*110,Y+88),(X+sg*72,Y+97,0),(X+sg*(36-T*.3*sg),Y+97,0),(X+sg*(58-T*.3*sg),Y+58),(X+sg*(84-T*.2*sg),Y+30,0)]),WE5)],[(blob([(X-180,Y+20,0),(X-104,Y+20,0),(X-92,Y+110,0),(X-180,Y+110,0)]),WE5D)],lw=lw);G.group([(ell(X+sg*(56-T*.3*sg),Y+76,4.6,4.6),KN)],lw=lw*.7)
    G.line([(X-20+T,Y+20),(X-6+T,Y+44),(X+4+T,Y+50)],lw*.8);G.group([(ell(X+8+T,Y+58,9,9),KN)],[(ell(X+5+T,Y+62,8,7),KND)],lw=lw*.8)
    h=M*196 if gross else 0;c.save();ku=(X-20,Y+6);tl=q['ti']+(-.10*M if gross else 0);LT=lambda p:add(add(ku,rot((p[0]-ku[0],p[1]-ku[1]),tl)),(0,-h))
    if gross:                                                       # a suitcase
        w=1+.10*M;A=[LT((X+u*w,Y+4+v)) for u,v in((-124,0),(-70,10),(0,13),(70,10),(124,0))];Bp=[(X+u*w,Y+4+v) for u,v in((124,0),(70,16),(0,22),(-70,16),(-124,0))];sl=(lin2(Bp[-1],A[0],.5),lin2(A[-1],Bp[0],.5));Mp=blob([(*A[0],0),A[1],A[2],A[3],(*A[4],0),add(sl[1],(16*M+6,0)),(*Bp[0],0),Bp[1],Bp[2],Bp[3],(*Bp[4],0),add(sl[0],(-16*M-6,0))]);G.group([(Mp,MA)],[(blob([(*add(A[0],(-40,-20)),0),(*add(A[4],(40,-20)),0),(*add(A[4],(30,h*.30+8)),),add(A[2],(0,h*.44+10)),(*add(A[0],(-30,h*.30+8)),)]),MAD)],lw=lw)
        def in_():
            z=q['zu'];y=Y-4;G.group([(blob([(X-96,Y+40,0),(X-92,y-24*M),(X-40,y-54*M),(X+10,y-40*M),(X+60,y-56*M),(X+98,y-22*M),(X+100,Y+40,0)]),ZU)],[(blob([(X-120,y+4,0),(X-40,y-18*M),(X+10,y-6),(X+70,y-18*M),(X+130,y+4,0),(X+130,Y+60,0),(X-120,Y+60,0)]),ZUD)],lw=lw*.8);G.line([(X+8,y-34*M),(X+12,y-10*M),(X+8,Y+8)],lw*.8)
            u=LT((X+6,Y+10));M>.35 and G.group([(blob([add(u,(-14,-4)),add(u,(-8,26*M)),add(u,(6,40*M)),add(u,(16,24*M)),add(u,(18,-4))]),ZU)],lw=lw*.8)
        G.clip(Mp,in_)
    # above the line
    c.translate(0,-h);c.translate(*ku);c.rotate(math.degrees(tl));c.translate(-ku[0],-ku[1]);mu=q['mu'];w=(1+.10*M) if gross else 1.;R=[(X+u*w,Y+4+(m if not gross else m*.3)+(v if gross else 0)) for (u,v),m in zip(((-126-10*bk,0),(-62,8),(0,10),(62,8),(126+10*bk,0)),mu)]
    D=blob([(R[0][0],R[0][1],0),(X-128*w-8*bk,Y-30),(X-104*w,Y-66),(X-66,Y-84,0),(X-20,Y-78),(X+20,Y-78),(X+66,Y-84,0),(X+104*w,Y-66),(X+128*w+8*bk,Y-30),(R[4][0],R[4][1],0),R[3],R[2],R[1]]);G.group([(D,KR)],[(blob([(X-190,Y+60,0),(X-190,Y-110,0),(X-90,Y-110,0),(X-104,Y-50),(X-84,Y+60,0)]),KRD)],lw=lw)
    for a,b,s_ in((-96,-30,7),(-82,-44,4.5),(100,-36,6),(90,-20,4),(-104,-14,4)): G.group([(ell(X+a+T*.3,Y+b,s_,s_*.8),mixc(KR,KRB,.4))],lw=lw*.6)
    [G.fill(ell(X+T+sg*9,Y-40,3.,2.2),TI) for sg in(-1,1)]
    if not gross:
        L=[(p[0],p[1]) for p in R]
        if q['za']>.05: h_=22*q['za'];Q_=spline(L[1:4] if q['za']<.8 else [lin2(L[0],L[1],.4)]+L[1:4]+[lin2(L[4],L[3],.4)],7.);G.group([(poly([tuple(p-np.array([0,h_*.5])) for p in Q_]+[tuple(p+np.array([0,h_*.6])) for p in Q_[::-1]]),ZA)],lw=lw);[G.line([tuple(Q_[i]-np.array([0,h_*.5])),tuple(Q_[i]+np.array([0,h_*.6]))],lw*.7,sm=False) for i in range(4,len(Q_)-2,4)];G.line([tuple(p) for p in Q_],lw*.7)
        elif M>.03: rx,ry=112*q['mb'],70*M;p=(X+q['ms']*60+T*.6,Y+8+ry*.25);E=blob([(p[0]-rx,p[1]),(p[0]-rx*.6,p[1]-ry*.8),(p[0]+rx*.5,p[1]-ry*.86),(p[0]+rx,p[1]+ry*.1),(p[0]+rx*.6,p[1]+ry*.94),(p[0]-rx*.5,p[1]+ry)]);G.group([(E,MA)],[(ell(p[0]+4,p[1]+ry*.8,rx*.7,ry*.5),ZU)],lw=lw);G.line([L[0],lin2(L[0],L[1],.7)],lw*.9,taper=(1,.2));G.line([L[4],lin2(L[4],L[3],.7)],lw*.9,taper=(1,.2))
        else: G.line(L,lw*1.25,taper=(.8,.8));[G.line([(L[i][0]+sg*2,L[i][1]-9),(L[i][0]+sg*8,L[i][1]-1),(L[i][0]+sg*2,L[i][1]+9)],lw*.9) for i,sg in((0,-1),(4,1)) if abs(mu[i])>8]
        if q['zu']>.1: z=q['zu'];x=X+30+T;G.group([(blob([(x-26,Y+10,0),(x-28,Y+40+30*z),(x,Y+56+40*z),(x+26,Y+40+30*z),(x+26,Y+10,0)]),ZU)],[(blob([(x-40,Y+36+30*z,0),(x,Y+44+30*z),(x+40,Y+36+30*z,0),(x+40,Y+120+40*z,0),(x-40,Y+120+40*z,0)]),ZUD)],lw=lw);G.line([(x,Y+14),(x,Y+34+24*z)],lw*.7)
    # eyes on top
    for i,sg in enumerate((-1,1)): x=X+sg*60+T*.5;y=Y-90;G.group([(blob([(x-44,y+16,0),(x-42,y-18),(x-18,y-42),(x+20,y-42),(x+43,y-16),(x+44,y+16,0)]),KR)],[(blob([(x-70,y+20,0),(x-70,y-60,0),(x-22,y-60,0),(x-28,y-20),(x-20,y+20,0)]),KRD)],lw=lw);auge5(G,x+T*.24,y-6,30,29,q,i,mixc(KR,KRD,.35),lw,1);braue(G,x+T*.24,y-50-q['br_'],20,q['an']*1.2,i,5.4,'#3E5230')
    if q['muetze']>.1: c.save();c.translate(X+T*.5,Y-86);G.group([(blob([(-26,4,0),(-28,-20),(-20,-28,0),(22,-28,0),(28,-18),(26,4,0)]),UN)],[(poly([(-40,10),(-40,-50),(-10,-50),(-14,10)]),UND),(R4(-40,-8,90,9),KN)],lw=lw);G.group([(blob([(-28,2,0),(0,-3),(28,2,0),(24,13),(0,16),(-24,13)]),HO5)],lw=lw);c.restore()
    c.restore();q['vl'] and arm('al',-1);q['vr'] and arm('ar',1);out['oben']=(X,Y-h-130);vor and vor(G,q,out);c.restore();return out
def Kr(K,**k): return Fig(K,fn=kroete,base=T0,schlepp=0.,**k)
if __name__=='__main__':
    R=[]
    def z(L,s,y=980,dx=300,x0=200):
        def go(c): c.clear(col('#6F8A8C'));Pic(c).fill(R4(0,940,1920,200),'#4E666A');[(c.save(),c.translate(x0+i*dx,y),c.scale(s,s),f(c,{**q,'lw':3.6/s**.8},12),c.restore()) for i,(f,q) in enumerate(L)]
        R.append(cv2.resize(np.ascontiguousarray(board(go)),(960,540),interpolation=3))
    z([(lama,{}),(kroete,{}),(lama,dict(J=1.25,lo=(1.,1.),ti=-.35,nb=-10.,ohr=.5,na=1.)),(kroete,dict(M=1.,lo=(1.,1.),na=.8))],1.75,960,460,240)
    AR=dict(al=((-130.,280.),(-120.,380.)),ar=((20.,280.),(10.,380.)));KO={'hd':(0.,0.),'sp':((-60.,320.),(-60.,280.),(-50.,210.),(-40.,170.)),**AR}
    z([(lama,{**q,**KO}) for q in(dict(),dict(cu=1.,lo=(.1,.1),br_=6.),dict(cu=-1.,lo=(.5,.5),an=-.6),dict(za=1.,ae='press',an=.6),dict(J=.35,lo=(-.1,-.1),pu=.6,br_=10.,ohr=-.3))],1.9,440,380,150)
    z([(lama,{**q,**KO}) for q in(dict(li=1.,lo=(.45,.1),an=.7,js=.8),dict(ae='froh',cu=.8,J=.3),dict(J=.6,zu=1.,ae='drehen'),dict(lo=(-.1,-.1),ae='leer',J=.9,ohr=-.5,br_=14.),dict(lo=(.6,.6),lu=(.35,.35),cu=.5,an=.5,px=.9))],1.9,440,380,150)
    z([(lama,{**q,**KO}) for q in(dict(J=.15,lo=(.6,.6),an=-.3,mz=.94),dict(J=.5,lo=(.8,.8),an=-.5,ti=-.15,mz=.96),dict(J=1.,lo=(1.,1.),an=-.7,ti=-.3,js=.6,ohr=.4,na=.4),dict(J=1.35,lo=(1.,1.),an=-.8,ti=-.45,js=-.6,ohr=.8,na=1.,zu=.09),dict(J=.12,lo=(.75,.75),na=1.,cu=.2,zu=.3))],1.9,560,380,150)
    z([(kroete,q) for q in(dict(mu=(-16.,6.,10.,6.,-16.),lo=(.1,.1),br_=6.),dict(mu=(18.,0.,-10.,0.,18.),an=-.6,lo=(.4,.4)),dict(za=1.,ae='press',an=.7),dict(M=.5,mb=.25,lo=(-.1,-.1),pu=.6,br_=10.),dict(mu=(6.,-8.,6.,-8.,6.),backe=1.5,lo=(-.1,-.1),ae='leer',na=.6),dict(mu=(-18.,4.,8.,0.,14.),lo=(.5,.2),lu=(.3,0.),an=.5,px=.9))],1.0,900,320,160)
    z([(kroete,q) for q in(dict(mu=(-6.,2.,4.,2.,-6.),zu=1.,ae='froh'),dict(M=.3,mb=.5,ms=.5,an=.6,lo=(.3,.3)),dict(M=.25,lo=(.7,.7),an=-.4),dict(M=.6,lo=(1.,1.),an=-.7,na=.5),dict(M=.2,mb=.12,lo=(1.,1.)),dict(M=.9,mb=.8,lo=(-.2,-.2),ae='leer',br_=16.))],1.0,900,320,160)
    cv2.imwrite('/tmp/wer5.jpg',np.vstack([np.hstack(R[i:i+2]) for i in range(0,6,2)]),[1,92])
