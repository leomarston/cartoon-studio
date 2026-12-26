"""ort6.py: the same crossing at noon, and everything one gets past if one can't let go. python3 ort6.py -> /tmp/ort6.jpg
A tongue, a fly, a top. And the mountain from all sides: it's rounder than one thought"""
import ort5,weit5
from weit5 import *
TA=('#7FB7C6','#9CCBCC','#C3DDC6','#E6E6C0','#F5E2AC');TB,TBD,TBL='#9A9CB2','#777A98','#B9BAC4';TS,TSD='#FBF6E6','#C6CCDD';WI,WID,WIL='#B9BC66','#94A052','#D8CB74';HO6,HO6D,HO6L='#C2926A','#97694E','#DDB98A';SCH6='#5C4A5E';FL6='#D9C8A2';DU6='#171622'
ort5.BE,ort5.BED,ort5.BEL,ort5.SN,ort5.SND=TB,TBD,TBL,TS,TSD;weit5.LI5='#D5E6DA'
def tag6(c,t,hz=820,wo=1,v=0.,cl=TA):
    G=Pic(c);G.fill(R4(-900,-900,3800,2400),cl[0]);[pinsel(c,-900,hz*k,2900,1500,cl[i+1],i+3) for i,k in enumerate((.20,.42,.64,.84))]
    if wo: [wolke(c,((x+t*v*k+400)%2900)-500,y,w,h,'#FBF3DC',.95,s) for x,y,w,h,s,k in((180,120,330,54,2,1.),(980,70,250,40,5,.7),(1500,210,420,60,8,1.2),(2300,130,300,50,3,.9))]
# ------------------------------------------------------------------ small things
def fliege(c,x,y,s=1.,t=0,fl=1,ae='',lo=(.45,.45),px=0.,py=0.,hand=0.,face=1,a=0.,cu=.5,lw=3.):
    """she's got all the time in the world. fl: she's flying"""
    c.save();c.translate(x,y);c.scale(s*face,s);c.rotate(math.degrees(a));G=P5(c,lw/s**.75);z=(int(t)//1)%2
    def fluegel(sg,k):
        if fl: T=lambda p:rot(p,(-.55 if z else .25)*sg);G.group([(blob([T(p)[:2] if len(p)<3 else (*T(p[:2]),0) for p in((0,0,0),(sg*24-12,-46),(sg*46-10,-62),(sg*58-10,-40),(sg*34,-8))]),'#E9F0EC')],lw=lw*.6/s**.75)
        else: G.group([(blob([(-4,-10,0),(-40-8*k,-26-10*k),(-74-6*k,-14-12*k),(-66,4-6*k),(-24,2)]),'#E9F0EC')],[(tube([(-8,-8),(-60,-12-8*k)],[1.2,1.2]),'#9FB0B4')],lw=lw*.7/s**.75)
    fluegel(-1,1)
    for i,(u,v) in enumerate(((-22,24),(-4,28),(12,26))): k=0 if fl else 3*sin(t*.4+i)*(i==0);G.line([(u,10),(u-8+k,18),(u-6-(6 if fl else 0),v+(2 if fl else 0))],lw*1.2/s**.75,sm=False)
    G.group([(blob([(-44,2),(-38,-14),(-10,-20),(8,-14),(12,6),(-8,16),(-34,14)]),'#5A5478')],[(blob([(-60,4,0),(-20,8),(14,2,0),(14,30,0),(-60,30,0)]),'#403B5C'),(tube([(-30,-20),(-26,18)],[2.4,2.4]),'#403B5C'),(tube([(-18,-22),(-14,18)],[2.4,2.4]),'#403B5C')])
    G.group([(ell(20,-6,22,20),'#6E6890')],[(blob([(-10,4,0),(20,6),(50,0,0),(50,40,0),(-10,40,0)]),'#4E4970')])
    q=dict(L0,lo=lo,lu=(0.,0.),px=px,py=py,ae=ae,ri=0.,na=0.,pu=1.2,an=.3,t_=t);auge5(G,33,-16,11,13,q,1,'#B5564A',lw/s**.75);auge5(G,14,-18,14,16,q,0,'#B5564A',lw/s**.75)
    G.line([(16,5),(26,9+3*cu),(37,4-3*cu)],lw*1.1/s**.75)
    if hand: h=4*sin(t*1.3);[G.line([(20,12),(34,20+h*sg),(44,10+h*sg)],lw*1.4/s**.75,sm=False) for sg in(-1,1)]
    fluegel(1,0);c.restore()
def flugbahn(c,P,t,n=26,cl=TI):
    """where she's just been. dashed"""
    G=Pic(c)
    for i in range(0,n,4): a,b=P(t-i),P(t-i-2);G.line([a,b],3.4*(1-i/n)+.6,cl,(1,1),.75*(1-i/n),sm=False)
def top6(c,x,y,s=1.,t=0,dreh=0.,schnur=0.,a=0.,lw=3.4):
    """a top. it looks like something. schnur: how much of the string's round it"""
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(math.degrees(a));G=P5(c,lw/s**.8);K=[(-8,0,0),(-52,-52),(-70,-92),(-58,-116),(-20,-130),(20,-130),(58,-116),(70,-92),(52,-52),(8,0,0)];G.group([(blob([(-9,-128,0),(-7,-168),(-15,-178),(0,-190),(15,-178),(7,-168),(9,-128,0)]),TS)],[(R4(-20,-200,18,80),TSD)])
    G.group([(blob(K),TB)],[(blob([(-90,-140,0),(-90,-108,0),(-34,-98,0),(-14,-110,0),(8,-94,0),(30,-108,0),(90,-104,0),(90,-140,0)]),TS)]+([(blob([(-90,-90,0),(-90,10,0),(0,10,0),(-34,-60),(-40,-90,0)]),TBD)] if dreh<=0 else [(poly([(-90,-84+v),(90,-84+v),(90,-76+v),(-90,-76+v)]),k) for v,k in((0,TBL),(22,TBD),(44,TBL))]))
    if schnur>0:
        n=int(5*schnur+.99);[G.group([(tube([(-(64-i*9)-2,-84+i*13),(0,-78+i*13),((64-i*9)+2,-86+i*13)],[4.6,4.6]),'#E58E92')],lw=lw*.7) for i in range(n)]
    if dreh>0: [G.line([polar((0,-90),g+t*1.1,96+8*(i%2))[:1]+(-90+.30*sin(g+t*1.1)*96,) for g in(i*pi*2/3,i*pi*2/3+.35,i*pi*2/3+.7)],3.,TI,(.2,1),.6) for i in range(3)]
    c.restore()
def zunge(c,P,w0=30.,w1=22.,klecks=0.,a=0.,lw=3.4,sm_=True,mitte=1,z=1.):
    """what it's all about. P: from the mouth to where it's stuck"""
    G=P5(c,lw);Q_=spline(P,8.) if sm_ and len(P)>2 else np.array(P,float) if len(P)>2 else np.linspace(P[0],P[1],24);n=len(Q_);W=np.interp(np.linspace(0,1,n),[0,.12,.6,1],[w0,lerp(w0,w1,.7),w1,w1*1.05]);K=[(tube(Q_,list(W),False),ZU)]
    if klecks>0: e=tuple(Q_[-1]);k=klecks;K.append((blob([add(e,rot(p,a)) for p in((8*k,-60*k),(22*k,-34*k),(16*k,-10*k),(24*k,16*k),(14*k,52*k),(-6*k,62*k),(-26*k,30*k),(-46*k,4*k),(-28*k,-30*k),(-8*k,-58*k))]),ZU))
    d=np.gradient(Q_,axis=0);nn=np.stack([-d[:,1],d[:,0]],1)/(np.hypot(d[:,0],d[:,1])[:,None]+1e-6);nn=nn*np.where(nn[:,1:]>=0,1,-1);G.group(K,[(tube(Q_+nn*(W[:,None]*.62),list(W*.52),False),ZUD)]);mitte and n>6 and G.line([tuple(p) for p in Q_[int(n*.04):int(n*.94):max(1,n//40)]],lw*.7,ZUD,(1,.4),.9)
def lampe6(c,x,y,s=1.,an=1.,a=0.,lw=3.4):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(math.degrees(a));G=P5(c,lw/s**.8);G.group([(poly([(-10,-60),(10,-60),(10,-20),(-10,-20)]),'#59635F')]);G.group([(blob([(-22,24,0),(-18,48),(0,58),(18,48),(22,24,0)]),'#FBE3A0' if an else '#C9CDBE')]);G.group([(blob([(-46,28,0),(-30,-14),(0,-26),(30,-14),(46,28,0)]),'#4F6A72')],[(R4(-60,-40,42,80),'#37505A')]);c.restore()
def schaf(c,x,y,s=1.,t=0,a=0.,ae='',lo=(.3,.3),M=0.,bein=0.,face=1,lw=3.4,px=.4):
    c.save();c.translate(x,y);c.scale(s*face,s);c.rotate(math.degrees(a));G=P5(c,lw/s**.8);[G.group([(tube([(u,-30),(u+14*sin(bein+i*1.7)*(1 if bein else 0),-14),(u+26*sin(bein+i*1.7)*(1 if bein else 0),2)],[8,7,6]),'#4A4250')]) for i,u in enumerate((-46,-22,20,42))]
    R=[polar((0,-68),k*pi/6,1.) for k in range(12)];P=[]
    for k in range(12): g=k*pi/6+.2;P+=[(78*cos(g),-68+48*sin(g)),(66*cos(g+.26),-68+39*sin(g+.26),0)]
    G.group([(blob(P),'#F8F1DC')],[(blob([(-120,-60,0),(-40,-44),(40,-40),(120,-54,0),(120,20,0),(-120,20,0)]),'#D3C8B0')]);G.group([(blob([(46,-104),(74,-118),(104,-104),(116,-78),(104,-60),(76,-62),(52,-80)]),'#5E5466')],[(blob([(40,-70,0),(76,-76),(130,-72,0),(130,-40,0),(40,-40,0)]),'#463E50')]);G.group([(blob([(50,-112,0),(26,-100),(20,-84),(44,-90,0)]),'#5E5466')]);G.group([(blob([(38,-112),(52,-136),(76,-134),(86,-116),(66,-108)]),'#F8F1DC')])
    q=dict(L0,lo=lo,lu=(0.,0.),px=px,py=0.,ae=ae,ri=0.,na=0.,pu=1.,an=0.,t_=t);auge5(G,92,-98,10,11,q,1,'#463E50',lw/s**.8);auge5(G,72,-98,12,13,q,0,'#463E50',lw/s**.8)
    M>.05 and G.group([(ell(100,-68+4*M,10,3+10*M),MA)],lw=lw*.8/s**.8);c.restore()
def boot(c,x,y,s=1.,t=0,a=0.,lw=3.4):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);G=P5(c,lw/s**.8);G.group([(R4(-6,-330,12,300),HO6D)]);G.group([(blob([(14,-320,0),(120+8*sin(t*.2),-170),(150,-66,0),(14,-60,0)]),TS)],[(blob([(0,-330,0),(50,-240),(44,-40,0),(0,-40,0)]),TSD),(poly([(0,-150),(200,-150),(200,-118),(0,-118)]),'#D9695A')]);G.group([(blob([(-14,-300,0),(-86,-160),(-104,-66,0),(-14,-60,0)]),'#F1DFA8')]);G.group([(blob([(-150,-44,0),(170,-44,0),(130,14),(100,26,0),(-104,26,0),(-134,10)]),'#C9604C')],[(R4(-170,-4,360,50),'#93403A'),(R4(-170,-46,360,12),WS)]);c.restore()
def zaun(c,x,y,n=3,s=1.,a=0.,lw=3.4):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);G=P5(c,lw/s**.8);[G.group([(R4(-20,v,n*110+10,16),HO6L)]) for v in(-84,-46)];[G.group([(poly([(i*110,0),(i*110,-106),(i*110+12,-122),(i*110+24,-106),(i*110+24,0)]),HO6)],[(R4(i*110-4,-130,12,140),HO6D)]) for i in range(n+1)];c.restore()
def bogen(c,x,y,s=1.,a=0.,lw=3.4,h=430.,w=300.,oben=1):
    """one arch of a bridge"""
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);G=P5(c,lw/s**.8);i=[(w*.34*cos(g),-h*.62+w*.34*sin(g)) for g in np.linspace(0,-pi,9)];G.group([(poly([(-w/2-1,0),(-w/2-1,-h),(w/2+1,-h),(w/2+1,0),(w*.34,0)]+i+[(-w*.34,0)]),'#D2B496')],[(poly([(-w/2-9,20),(-w/2-9,-h-9),(-w*.43,-h-9),(-w*.43,20)]),'#A98A78'),(poly([(w*.34,20),(w*.34,-h*.62),(w*.39,-h*.62),(w*.39,20)]),'#A98A78')]);oben and G.group([(R4(-w/2-1,-h-26,w+2,30),'#BFA088')]);[G.line([(u,-h+v),(u+34,-h+v)],2.2/s**.8,TI,(1,1),.5,sm=False) for u,v in((-60,34),(40,50),(-130,80),(100,90))];c.restore()
def brett6(c,x,y,a=0.,s=1.,lw=3.4,L=330.):
    """a door, seen from the side. x,y: the middle of its top"""
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);G=P5(c,lw/s**.8);G.group([(blob([(-L*.5,0,0),(L*.5,0,0),(L*.5+10,10),(L*.5,24,0),(-L*.5,24,0),(-L*.5-10,12)]),HO6)],[(R4(-L,13,2*L,20),HO6D)]);[G.group([(R4(u,-5,40,9),'#59635F')]) for u in(-L*.40,L*.24)];G.line([(L*.36,0),(L*.38,-18),(L*.45,-18),(L*.47,0)],7./s**.8,'#59635F');c.restore()
# ------------------------------------------------------------------ him, from the side, in the air
F0=dict(L=330.,st=1.,op=1.,lo=(.05,.05),px=.6,py=0.,ae='',an=0.,wi=0.,na=0.,pu=1.,cap=1.,ha='hin',bk=0.,br_=0.)
def flug(c,x,y,t,s=1.,a=0.,lw=3.4,fuss=None,z_=None,**k):
    """x,y: the mouth, open to the right. behind it there's him. fuss: where somebody holds on to his feet (world)"""
    q={**F0,**k};c.save();c.translate(x,y);c.scale(s,s);c.rotate(math.degrees(a));G=P5(c,lw/s**.8);L=q['L'];st=q['st'];y_=1/st**.4;w=q['wi'];W=lambda u,v:(u*st*L/330.,v*y_+w*8*sin(t*.9+u*.012));fz=(-L*st*1.32,10+10*sin(t*.5)) if fuss is None else rot(((fuss[0]-x)/s,(fuss[1]-y)/s),-a)
    def bein(v,cl,cd): h=W(-292,v);k=add(lin2(h,fz,.5),(0,v*.5));G.group([(tube([h,k,add(fz,(0,v*.35))],[24,15,11]),cl)],[(tube([add(h,(0,12)),add(k,(0,8)),add(fz,(0,v*.35+6))],[13,8,6]),cd)]);f=add(fz,(0,v*.35));G.group([(blob([add(f,p) for p in((12,-10),(-8,-16),(-40,-24,0),(-30,-8),(-48,0,0),(-30,8),(-40,24,0),(-8,14),(12,10))]),cl)])
    def arm(near):
        cl=KR if near else KRD;o=W(-118,34 if near else -8);d=18 if near else -22
        if q['ha']=='hin': e,h=add(o,(-70,46+d+6*sin(t*.8))),add(o,(-170,40+d+14*sin(t*.8+near)));wi=pi
        elif q['ha']=='zu': e,h=add(o,(70,70+d)),(74+(20 if near else 60),18+d*.4);wi=-.5          # he's trying to get it off
        elif q['ha']=='rudern': g=t*.9+near*pi;e,h=add(o,(30*cos(g),40+20*sin(g))),add(o,(100*cos(g),40+84*sin(g)));wi=g
        else: e,h=add(o,(-10,70+d)),add(o,(30,110+d));wi=.6
        G.group([(p,cl) for p in handp(h,wi,'offen' if q['ha']!='zu' else 'griff',.8,1)]);G.group([(tube([o,e,lin2(e,h,.92)],[15,12,10]),cl)],[(tube([add(o,(0,8)),add(e,(0,7)),add(h,(0,6))],[8,6,5]),KRD)],root=[(o[0],o[1],14)] if near else None);p=lin2(e,h,.7);g=atan2(h[1]-e[1],h[0]-e[0])+pi/2;G.group([(tube([polar(p,g,13),polar(p,g,-13)],[6,6],False),'#F2ECDA')],lw=lw*.8/s**.8)
    bein(-26,KRD,'#4A6438');arm(0);op=q['op'];o1,o2=-48*op-8,56*op+8;bk=q['bk']
    B=blob([(*W(34,o1),0),W(-6,-66*(.7+.3*op)-6*bk),W(-120,-84-14*bk),W(-220,-70),W(-300,-34),W(-330,0),W(-300,40),W(-210,76+8*bk),W(-110,84+16*bk),W(-20,70+4*bk),(*W(22,o2),0),W(-30,18),(*W(-92-10*op,4),0),W(-30,-8)])
    G.group([(blob([(*W(34,o1),0),W(-20,-14),(*W(-96,4),0),W(-20,24),(*W(22,o2),0),W(20,4)]),MAD)])
    G.group([(B,KR)],[(blob([(*W(40,o2+30),0),(*W(30,o2-14),0),W(-60,24),W(-120,34),W(-230,44),(*W(-340,20),0),(*W(-340,130),0),(*W(40,140),0)]),KRB),(blob([(*W(40,130),0),W(-40,62),W(-130,66),W(-230,58),(*W(-350,20),0),(*W(-350,130),0)]),'#B7AF7C')])
    G.group([(blob([(*W(-150,-82-10*bk),0),W(-168,-20),(*W(-160,40),0),(*W(-176,80),0),W(-230,78),(*W(-288,48),0),W(-300,0),(*W(-280,-48),0),W(-220,-72)]),WE5)],[(blob([(*W(-140,30),0),W(-230,22),(*W(-320,10),0),(*W(-320,110),0),(*W(-140,110),0)]),WE5D)]);G.group([(blob([(*W(-282,-44),0),W(-330,-66+10*sin(t*1.1)),(*W(-366,-50+16*sin(t*1.1+.6)),0),W(-332,-30),(*W(-292,-14),0)]),WE5D)])
    for u,v,r in((-60,-62,6),(-90,-44,4),(-36,-52,4)): G.group([(ell(*W(u,v),r,r*.8),mixc(KR,KRB,.4))],lw=lw*.6/s**.8)
    q2=dict(L0,lo=q['lo'],lu=(0.,0.),px=q['px'],py=q['py'],ae=q['ae'],ri=.4,na=0.,pu=q['pu'],an=q['an'],t_=t)
    for i,(u,v,r) in enumerate(((-70,-104,26),(-116,-98,31))):
        p=W(u,v-8*bk);G.group([(blob([(p[0]-r-14,p[1]+r+8,0),(p[0]-r-12,p[1]-r*.5),(p[0]-r*.4,p[1]-r-11),(p[0]+r*.6,p[1]-r-9),(p[0]+r+12,p[1]-r*.2),(p[0]+r+12,p[1]+r+8,0)]),KR if i else KRD)]);auge5(G,p[0]+4,p[1],r,r*.96,q2,1-i,mixc(KR,KRD,.35),lw/s**.8);braue(G,p[0]+4,p[1]-r-13-q['br_'],19,q['an']*1.2,1-i,5.,'#3E5230')
    if q['cap']: p=W(-176,-112+5*sin(t*1.3));c.save();c.translate(*p);c.rotate(-34+5*sin(t*1.3+1));G.group([(blob([(-26,4,0),(-28,-20),(-20,-28,0),(22,-28,0),(28,-18),(26,4,0)]),UN)],[(poly([(-40,10),(-40,-50),(-10,-50),(-14,10)]),UND),(R4(-40,-8,90,9),KN)]);G.group([(blob([(2,2,0),(40,0),(52,8,0),(26,12),(0,10,0)]),HO5)]);c.restore()
    if q['na']>0: [G.group([(ell(*add(W(-150,-112),(-60*u,-20*sin(u*5+i))),8*(1-u*.5),5*(1-u*.5)),'#BFE3EE')],lw=2./s**.8) for i in range(3) for u in(((t*.09+i*.33)%1.)*3,)]
    bein(26,KR,KRD);arm(1);c.restore();return dict(fuss=(x+s*rot(fz,a)[0],y+s*rot(fz,a)[1]))
# ------------------------------------------------------------------ the mountain, all the way round
def bprof(h):
    """how wide it is, h above the ground"""
    return float(np.interp(h,[0,150,300,430,540,630,700],[800,650,505,400,320,190,30]))
def berg6(c,x,y,s,t,phi=0.,v=0.,ti=0.,lo=(1.,1.),px=0.,py=0.,ae='',lw=3.4,cap=1.,wi=(),an=0.,M=0.,sch=0.,br=0.):
    """phi: which side one sees. 0: the face, pi: the back. v: how fast (then it's stripes). wi: how high the windings of the tongue go"""
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(ti);G=P5(c,lw/s**.7);X=lambda th,h:bprof(h)*.93*sin(th+phi);C=lambda th:cos(th+phi)
    F=blob([(-800,20,0),(-660,-150),(-520,-280,0),(-430,-400),(-330,-520,0),(-210,-610),(-60,-690,0),(60,-690),(210,-610,0),(330,-520),(430,-400,0),(520,-290),(660,-150),(800,20,0)]);st=[]
    if v>.25: st=[(tube([(-900,-h),(0,-h+40),(900,-h)],[w,w]),k,min(1.,v)) for h,w,k in((60,16,TBL),(130,10,TBD),(210,20,TBL),(300,9,TBD),(370,15,TBL),(440,8,TBD))]
    G.group([(F,TB)],[(blob([(-900,60,0),(-740,-200,0),(-330,-540,0),(-260,-420),(-330,-260),(-280,-120),(-380,60,0)]),TBD),(blob([(250,-560,0),(330,-400),(290,-240),(400,-120),(370,60,0),(900,60,0),(900,-600,0)]),TBL)]+st)
    def male():
        for th,h,l in((.95,150,60),(-1.0,190,60),(1.5,260,60),(2.3,120,60),(-2.2,230,60),(-.75,360,40)):
            if C(th)>.1: u=X(th,h);G.line([(u,-h-l),(u+20*C(th),-h),(u-8,-h+l*.8)],lw*.8/s**.7)
        # behind, there's what's left of its hair
        v>.72 and G.fill(tube([(-900,-262),(0,-222),(900,-262)],[52,52]),'#738C96',.8)
        for i in range(13 if v<=.72 else 0):
            th=pi+(i-6)*.17;k=C(th)
            if k>.05: h=235+30*sin(i*1.7);u=X(th,h);r=58*k+8;[G.group([(poly([(u-r*w_,-h-j*46+44),(u,-h-j*46-46),(u+r*w_,-h-j*46+44)]),'#5E8A6A')],[(poly([(u-r*1.2,-h-j*46+60),(u,-h-j*46-50),(u-r*.12,-h-j*46+60)]),'#446A56')]) for j,w_ in enumerate((1.,.72,.44))]
        if v<.6:
            for i,sg in enumerate((-1,1)):
                th=sg*.46;k=C(th)
                if k>.12: q=dict(L0,lo=lo,lu=(0.,0.),px=px,py=py,ae=ae,an=an,ri=.9,pu=1.1,na=0.,t_=t*2.);u=X(th,352);auge5(G,u,-352,74*k,60,q,i,TBD if i==0 else TB,lw*1.1/s**.7);G.group([(blob([(u-88*k,-428-br+an*20*sg,0),(u-40*k,-456-br+an*8*sg),(u+44*k,-458-br-an*8*sg),(u+92*k,-430-br-an*20*sg,0),(u+20*k,-436-br)]),'#5A5672')])
            k=C(0)
            if k>-.35: u=X(0,300);f=60*sin(phi);G.group([(blob([(u*.9-30*abs(k)-8,-400,0),(u-52*abs(k)+f*.5-6,-280),(u-74*abs(k)+f*.6,-214),(u+f,-196),(u+72*abs(k)+f*.6,-216),(u+44*abs(k)+f*.5+6,-290),(u*.9+26*abs(k)+8,-400,0)]),TBL)],[(blob([(u-160,-420,0),(u-16*k+f*.4,-420,0),(u-10*k+f*.6,-260),(u-20*k+f,-180,0),(u-160,-180,0)]),TB)])
            if k>.1: u=X(0,80);a=78*(1+.4*M)*k;b=150*(1+.4*M);[G.group([(blob([(u-a-o*k,8,0),(u-(a+o*k)*1.03,-b*.56),(u-(a+o*k)*.64,-b*.96-o*.6),(u,-b*1.03-o),(u+(a+o*k)*.64,-b*.96-o*.6),(u+(a+o*k)*1.03,-b*.56),(u+a+o*k,8,0)]),cl)]) for o,cl in((30,'#A8A69C'),(0,DU6 if M<.1 else MA))]
        for h in wi:                                               # and what's round it
            r=bprof(h)*1.0;[G.group([(tube([(-r-30,-h-16),(-r*.6,-h+22),(0,-h+38),(r*.6,-h+22),(r+30,-h-16)],[22,25,27,25,22]),ZU)],[(tube([(-r-30,-h-3),(-r*.6,-h+36),(0,-h+52),(r*.6,-h+36),(r+30,-h-3)],[12,13,14,13,12]),ZUD)])]
    G.clip(F,male)
    if not cap: G.fill(blob([(40,-640),(120,-626),(190,-570),(150,-590),(80,-618)]),'#E3E2E4',.9)
    if cap:
        z=[]
        for i in range(12):
            th=i*pi/6
            if C(th)>-.15: z.append((330*sin(th+phi)*.98,-505-(46 if i%2 else 0)+18*C(th)))
        z.sort();dx=sch;b=2.6+phi;bx,by=(314+dx*2.4)*sin(b)/sin(2.6)*.52 if 0 else 330*sin(phi+1.25)+dx*2,-612-0*C(1.25);vorn_=cos(phi+1.25)>-.2
        bom=lambda:G.group([(ell(bx,by+10*abs(v),40,38),TS)],[(ell(bx-14,by+14,38,34),TSD)]);zip_=lambda:G.group([(tube([(20+dx,-735),(bx*.55,-752),(bx,by-6)],[52,38,16]),TS)],[(tube([(20+dx,-712),(bx*.55,-726),(bx-8,by+6)],[30,20,9]),TSD)])
        if not vorn_: zip_();bom()
        G.group([(blob([(-344,-508,0),(-300,-560),(-200,-650),(-60,-752),(40,-776),(130,-736),(230,-650),(310,-560),(344,-508,0)]+[(a,b_,0) if i%2==0 else (a,b_) for i,(a,b_) in enumerate(z[::-1])]),TS)],[(blob([(-420,-440,0),(-300,-620,0),(-100,-770,0),(-60,-660),(-190,-590),(-150,-440,0)]),TSD)])
        if vorn_: zip_();bom()
    c.restore()
# ------------------------------------------------------------------ where they get to
def boden6(c,y,cl,cd,X=0.,seed=5): pinsel(c,-900,y,2900,900,cl,seed);[pinsel(c,-900,y+d,2900,900,mixc(cl,cd,k),seed+i+1) for i,(d,k) in enumerate(((70,.35),(170,.7),(300,1.)))]
def tafel6(c,x,y,s=1.,lw=3.4):
    """a mountain, and a line that goes all the way round it"""
    c.save();c.translate(x,y);c.scale(s,s);G=P5(c,lw);G.group([(rrect(-120,-90,240,180,8),'#5E8A84')]);G.fill(rrect(-108,-78,216,156,5),'#78A39A');G.line([polar((0,34),g,1.)[:0] or (84*cos(g),34+26*sin(g)) for g in np.linspace(pi,2*pi,12)],6.,'#C9604C');G.group([(blob([(-62,40,0),(-34,-14),(-8,-56),(14,-52),(36,-10),(62,40,0)]),TB)],[(blob([(-40,-14,0),(-20,-70,0),(20,-70,0),(44,-10,0),(20,-22),(0,-10),(-16,-24)]),TS)],lw=lw*.7);G.line([(84*cos(g),34+26*sin(g)) for g in np.linspace(0,pi,12)],7.,'#C9604C');G.group([(rrect(-20,48,44,22,6),ZR)],lw=lw*.6);c.restore()
def platz(c,t,uhr=1,rad=0.,rad_=1,tuer=1,tafel_=1,schr=1.,tasse_=1,std=12.02,eule_=None,schnee=0.,berg_=1,pap=1,ba=0.,tw=0.,wi=()):
    """in front of the hut, at noon"""
    tag6(c,t,640,v=.25);berg_ and berg6(c,250,700,.46,t,lw=4.2,sch=10*sin(t*.07),wi=wi);G=P5(c,3.4);pinsel(c,-900,690,1100,600,WID,21);boden6(c,905,FL6,'#BFA982',seed=23);schnee and pinsel(c,-900,870,2900,900,TS,31,1.)
    G.group([(poly([(640,-400),(1990,-400),(1990,884),(640,884)]),HO6)],[(poly([(640,-400),(690,-400),(690,884),(640,884)]),HO6D)]);[G.line([(640,y),(1990,y+4*sin(y))],3.,TI,(1,1),.45,sm=False) for y in range(-328,880,92)];[G.line([(x,y+14),(x+70,y+17)],2.4,TI,(.2,.2),.4,sm=False) for x,y in((800,60),(1240,150),(1500,520),(900,430),(1060,330),(1180,620),(1440,700),(780,540))]
    G.fill(poly([(640,-400),(1990,-400),(1990,96),(1840,70),(1700,100),(1500,74),(1300,102),(1100,76),(900,100),(760,72),(640,96)]),SCH6,.42);G.fill(R4(640,850,1350,34),SCH6,.35)
    G.group([(R4(1050,280,250,220),HO6L)]);G.group([(R4(1072,302,206,176),'#8FC0C0')],[(poly([(1072,478),(1072,400),(1180,302),(1278,302),(1278,320)]),'#B9DAD0')]);G.line([(1175,302),(1175,478)],5.,sm=False,taper=(1,1))
    uhr5(c,860,190,78,std) if uhr else G.group([(ell(860,190,60,60),HO6D)],lw=2.4);tafel6(c,1480,180,.86) if tafel_ else G.group([(rrect(1380,105,200,150,6),HO6D)],lw=2.4)
    if tuer: w_=tw;G.group([(R4(1650,300,230,584),HO6D)]);G.group([(poly([(1668-30*w_,318),(1862,318),(1862,884),(1668-30*w_,884-10*w_)]),'#7F9A86')],[(poly([(1668-30*w_,318),(1706-30*w_,318),(1706-30*w_,884),(1668-30*w_,884)]),'#5F7C6C')]);[G.group([(R4(1700-20*w_,v,130,120),'#93AC96')],lw=lw_) for v,lw_ in((360,3.),(700,3.))];G.group([(ell(1694-30*w_,610,14,14),KN)])
    else: G.group([(R4(1650,300,230,584),HO6D)]);G.group([(R4(1672,322,186,562),DU6)]);G.group([(R4(1690,560,120,20),HO6)]);G.group([(blob([(1720,560,0),(1716,520),(1728,508,0),(1764,508,0),(1774,520),(1770,560,0)]),'#5C7A80')])
    [G.group([(R4(x,820,26,96),HO6D)]) for x in(980,1510)];G.group([(rrect(940,784,640,34,6),HO6L)],[(R4(930,804,660,20),HO6)]);G.group([(rrect(950,690,620,28,6),HO6L)],[(R4(940,706,640,20),HO6)]);[G.group([(R4(x,718,18,70),HO6D)]) for x in(1000,1500)]
    if rad_: rad5(c,790,770,rad)
    else: G.group([(blob([(764,920,0),(772,770,0),(808,770,0),(816,920,0)]),'#7C8580')],[(R4(750,760,30,170),'#59635F')])
    tasse_ and (G.group([(blob([(1523,784,0),(1519,744,0),(1569,744,0),(1565,784,0)]),'#D9695A')],[(R4(1515,740,18,50),'#A34A42')]),G.line([(1567,752),(1585,756),(1579,774),(1564,776)],5.));schranke(c,480,920,640.,schr,.9,sg=-1);eule_ and eule(c,480,920-150*.9,1.15,t,**eule_);pap and papier(c,.42)
def wiese(c,X,t):
    """to the right, and fast. X: how far they've got"""
    tag6(c,t,560,v=0.);G=P5(c,3.);[pinsel(c,-1300-(X*k)%700,y,3700,900,cl,s) for y,k,cl,s in((470,.06,'#A9B6B4',2),(540,.14,'#B3BE86',7),(620,.26,WI,11))]
    for i in range(6): x=((i*620-X*.26)%3400)-700;s=.5+.12*(i%3);G.group([(blob([(x-10,640,0),(x-7,590,0),(x+7,590,0),(x+10,640,0)]),HO6D)],lw=2.);G.group([(blob([(x-70*s,600),(x-60*s,530),(x-10*s,490),(x+54*s,520),(x+76*s,590),(x+20*s,614)]),'#7F9A56')],[(blob([(x-90*s,620,0),(x-90*s,500,0),(x-20*s,500),(x-30*s,570),(x+10*s,630,0)]),'#64804A')],lw=2.)
    pinsel(c,-1300-(X*.5)%1100,700,4200,900,WIL,14);pinsel(c,-1300-(X*.5)%1100,770,4200,900,'#C9B35E',17);[G.line([(x,760),(x+(i%3-1)*9,722-(i%4)*7)],3.,'#A98F48',(1,.2)) for i in range(60) for x in(((i*57-X*.5)%3400)-700,)]
def wasser(c,X,t):
    tag6(c,t,470,v=0.);G=P5(c,3.);[pinsel(c,-1300-(X*k)%700,y,3700,900,cl,s) for y,k,cl,s in((380,.05,'#A4AFC0',2),(436,.10,'#9DB59A',7))];G.fill(R4(-900,500,3800,1400),'#6FB3B4');G.fill(R4(-900,640,3800,1300),'#569FA6');G.fill(R4(-900,820,3800,1200),'#3F8792');[G.line([(x,y),(x+l,y+3)],3.4,'#CFE8DA',(.2,.2),.75,sm=False) for i in range(46) for y in(520+((i*i*37)%560),) for l in(40+(y-500)*.35,) for x in(((i*331-X*(.12+(y-500)/560.*.9))%3600)-800,)]
def tunnel(c,X,t):
    c.clear(col(DU6));G=Pic(c);G.fill(R4(-100,-100,2200,260),'#211F30');G.fill(R4(-100,930,2200,300),'#211F30')
    for i in range(3):
        x=((i*1150-X)%3450)-700;G.fill(poly([(x-26,150),(x+26,150),(x+330,930),(x-330,930)]),'#F2C766',.20);G.fill(poly([(x-26,150),(x+26,150),(x+150,930),(x-150,930)]),'#F2C766',.16);lampe6(c,x,120,1.2);[G.line([(x+u,210+v*90),(x+u+60,210+v*90)],3.,'#5A4A48',(1,1),.9,sm=False) for u,v in((-90,1),(30,2),(-160,4),(110,5),(-20,6))]
def schlucht(c,t,X=0.):
    """a long way down"""
    tag6(c,t,520,v=.2);G=P5(c,3.);pinsel(c,-900,420,2900,900,'#B9BACB',3);pinsel(c,-900,520,2900,900,'#A7A5BC',9);G.group([(blob([(-60,330,0),(180,316),(330,350,0),(360,520),(420,640,0),(400,820),(470,1140,0),(-500,1140,0),(-500,330,0)]),'#C98F6E')],[(blob([(150,300,0),(230,480),(200,640,0),(300,800),(260,1140,0),(-590,1140,0),(-590,300,0)]),'#A06C5A')]);G.group([(blob([(2900,300,0),(1760,322),(1600,340,0),(1560,520),(1500,620,0),(1530,820),(1440,1140,0),(2900,1140,0)]),'#C98F6E')],[(blob([(1600,320,0),(1640,520),(1580,640,0),(1620,840),(1540,1140,0),(1400,1140,0),(1400,300,0)]),'#A06C5A')]);G.fill(blob([(460,1140,0),(560,1010),(900,960),(1200,1000),(1450,1140,0)]),'#569FA6');[G.line([(700+i*150,1020+18*(i%2)),(780+i*150,1024+18*(i%2))],3.,'#CFE8DA',(.2,.2),sm=False) for i in range(5)]
def bruecke(c,fehlt=()):
    [bogen(c,390+i*285,760,1.,h=430.,w=285.) for i in range(-2,7) if i not in fehlt]
if __name__=='__main__':
    R=[]
    def r(go,pap=1): R.append(cv2.resize(np.ascontiguousarray(board(lambda c:(go(c),pap and papier(c,.42)))),(960,540),interpolation=3))
    def go(c):
        platz(c,8,pap=0);S=La([(0,dict(lo=(.3,.3)))],x=1420.,y=935.,sc=LS,face=-1);V=Kr([(0,dict(lo=(.2,.2)))],x=1090.,y=790.,sc=KS);fi(c,S,0);fi(c,V,0);fliege(c,700,300,1.6,1)
    r(go)
    def go(c): tag6(c,3);berg6(c,480,980,.8,3,lo=(.3,.4),wi=(60,130,200));berg6(c,1440,980,.8,3,pi)
    r(go)
    def go(c): wiese(c,300,3);o=flug(c,1150,560,5,1.5,-.05,na=1.,ha='zu');zunge(c,[(1160,566),(1900,500)],30,20);schaf(c,300,900,1.6,3);fliege(c,1500,500,1.8,3,fl=0);brett6(c,420,760,-.05,1.4);zaun(c,1300,1000,3,1.)
    r(go)
    def go(c): schlucht(c,3);bruecke(c)
    r(go)
    def go(c): wasser(c,3,3);boot(c,1500,640,1.2,3);boot(c,300,760,1.7,3);top6(c,800,900,2.4,3,0.,1.);top6(c,1150,900,2.4,3,1.)
    r(go)
    def go(c): tunnel(c,500,3)
    r(go,0);cv2.imwrite('/tmp/ort6.jpg',np.vstack([np.hstack(R[i:i+2]) for i in range(0,6,2)]),[1,92])
