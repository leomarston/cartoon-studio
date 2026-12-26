"""affe.py: the one who ordered. He's as big as eleven floors, he's got a paper hat on, and everybody has run away. python3 affe.py -> /tmp/affe.jpg"""
from raum3 import *
FE_,FED,FEL='#5268C4','#2F3C86','#7F95E6';GE,GED,GEL='#C99A8A','#8E5E64','#E6BCA6';HUT,HUTW='#F0643C','#FFF3DC'
A0=dict(lid=(.2,.2),px=0.,py=0.,pu=1.,an=.0,br=0.,mu='zu',J=1.,ti=0.,ya=0.,hut=1.,ht=-.16,traene=0.,wange=0.,nas=0.)
def fell(P,z=16.,a=22.,seed=1):
    """an outline of fur: points between points"""
    R=random.Random(seed);Q_=spline(P+[P[0]],14.);o=[];n=len(Q_);step=max(3,int(a/14*2.2));C=Q_.mean(0)
    for i in range(0,n-1,step): p=Q_[i];d=(p-C)/(np.linalg.norm(p-C)+1e-6);o.append((p[0],p[1],0));m=Q_[min(n-1,i+step//2)];d=(m-C)/(np.linalg.norm(m-C)+1e-6);z_=z*R.uniform(.6,1.2);o.append((m[0]+d[0]*z_,m[1]+d[1]*z_+z_*.4,0))
    return poly(o)
def hut_(c,x,y,s=1.,a=0.,rand=MO):
    G=Pn(c,4.6/s**.5 if s<1 else 4.6,rand,(5.,4.));c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.group([(poly([(-54,0),(54,0),(6,-150)]),HUT)],[(poly([(-70,10),(-50,10),(4,-150),(-20,-150)]),mixc(HUT,DUNK,.3))]+[(poly([(-60+k*4,-k*46-6),(60,-k*46-24),(60,-k*46-42),(-60+k*4,-k*46-24)]),HUTW) for k in range(4)]);G.group([(blob([(6+24*cos(k*pi/5)*(1 if k%2 else .7),-152+24*sin(k*pi/5)*(1 if k%2 else .7)) for k in range(10)]),'#F8C43A')],lw=4.);c.restore()
def affe_kopf(c,x,y,s=1.,q=None,t=0,rand=MO,r=(6.,5.)):
    """his face. about 420 wide"""
    q={**A0,**(q or {})};G=Pn(c,5.4/max(.5,s**.4),rand,r);c.save();c.translate(x,y);c.rotate(math.degrees(q['ti']));c.scale(s,s);X=q['ya']*34;b=2*sin(t*.13)
    for sg in(-1,1): G.group([(ell(sg*196-X*.6,-10,44,56),GE)],[(ell(sg*200-X*.6,-4,24,34),GED)])
    K_=[(-70,-226),(0,-246),(70,-226),(150,-170),(190,-70),(196,40),(170,140),(100,190),(0,200),(-100,190),(-170,140),(-196,40),(-190,-70),(-150,-170)];G.group([(fell(K_,17.,30.),FE_)],[(blob([(-300,-300,0),(-70+X,-300,0),(-110+X,-100),(-120+X,60),(-60+X,260,0),(-300,260,0)]),FED),(tube([(60,-206),(120,-160),(158,-90)],[7,10,4]),FEL)])
    # face: a mask of skin
    G.group([(blob([(-128+X,-60),(-120+X,-118),(-56+X,-132),(X,-104,0),(56+X,-132),(120+X,-118),(128+X,-60),(112+X,-4),(140+X,60),(128+X,126),(60+X,164+b),(-60+X,164+b),(-128+X,126),(-140+X,60),(-112+X,-4)]),GE)],[(blob([(-200,-200,0),(-46+X,-200,0),(-76+X,-40),(-70+X,60),(-30+X,220,0),(-200,220,0)]),GED,.8),(ell(-86+X*1.2,36,26,16),'#E8737A',q['wange']),(ell(96+X*1.2,36,26,16),'#E8737A',q['wange'])])
    for i,sg in enumerate((-1,1)):
        u=X*1.2+sg*56;v=-52;l=q['lid'][i];an=q['an'];c.save();c.translate(u,v);c.scale(sg,1);E=blob([(-32,4),(-26,-24),(0,-34),(28,-24),(36,2),(24,24),(-2,30),(-26,22)])
        if l>.92: G.line([(-32,-2),(0,14),(36,-4)] if q['mu']!='selig' else [(-32,10),(0,-12),(36,8)],8.,TK)
        else:
            G.fill(move(E,0,0,0,1.12),GED);G.fill(E,'#FFFDF4')
            def in_():
                p=q['pu'];a,b_=sg*q['px']*14,q['py']*12;G.fill(ell(a,b_,19*p,21*p),'#B8622A');G.fill(ell(a,b_+6,14*p,12*p),'#E8A24A');G.fill(ell(a,b_,10.5*p,12.5*p),TK);G.fill(ell(a-sg*6,b_-8,6.4,6.8),'#FFFFFF');p>1.15 and G.fill(ell(a+sg*8,b_+9,3.6,3.6),'#FFFFFF');yy=-36+l*68;l>-.6 and G.fill(poly([(-80,-120),(80,-120),(80,yy-an*34),(-80,yy+an*34)]),mixc(GE,GED,.55))
            G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(TK),Style=skia.Paint.kStroke_Style,StrokeWidth=4.4))
        G.group([(blob([(-46,-34-q['br']+an*36,0),(-10,-58-q['br']+an*14),(44,-50-q['br']-an*24),(60,-30-q['br']-an*26,0),(30,-30-q['br']-an*14),(-14,-34-q['br']+an*18)]),FE_)],[(blob([(-50,-30-q['br']+an*36,0),(0,-40-q['br']+an*12),(64,-26-q['br']-an*24,0),(20,-20-q['br'])]),FED)],lw=4.4);c.restore()
        if q['traene'] and i==0: h=q['traene'];G.group([(move(blob([(0,-24,0),(14,4),(0,18),(-14,4)]),u-26,v+30+h*90,0,1.2),'#BFF0FF')],lw=3.6)
    # nose
    n=q['nas'];G.group([(blob([(-44+X*1.4,34),(-30+X*1.4,8-4*n),(X*1.4,2),(30+X*1.4,8-4*n),(44+X*1.4,34),(20+X*1.4,46),(-20+X*1.4,46)]),mixc(GE,GED,.4))],[(ell(-20+X*1.4,32,11+3*n,8+4*n),'#4A2A3A'),(ell(20+X*1.4,32,11+3*n,8+4*n),'#4A2A3A')],lw=4.4)
    mx,my=X*1.3,98;m=q['mu'];J=q['J']
    if m=='zu': G.line([(mx-66,my+4),(mx-20,my+12),(mx+24,my+12),(mx+70,my+2)],7.)
    elif m=='traurig': G.line([(mx-56,my+20),(mx-16,my+4),(mx+20,my+4),(mx+58,my+20)],7.)
    elif m=='gerade': G.line([(mx-50,my+8),(mx+52,my+7)],7.,sm=False)
    elif m=='schief': G.line([(mx-60,my+14),(mx-10,my+12),(mx+66,my-10)],7.)
    elif m=='zaehne': w=4*sin(t*2.4);G.group([(blob([(mx-84,my-16+w,0),(mx-40,my-22-w),(mx,my-16+w),(mx+40,my-22-w),(mx+84,my-16+w,0),(mx+70,my+34),(mx-70,my+34)]),'#FFFDF4')],[(tube([(mx-90,my+8+w),(mx-45,my+2-w),(mx,my+8+w),(mx+45,my+2-w),(mx+90,my+8+w)],[2.4]*5,False),TK)]+[(R4(mx+u,my-40,4.4,90),TK) for u in(-46,-14,18,48)],lw=5.,rand=False)
    elif m=='smile': G.line([(mx-76,my-8),(mx-30,my+22),(mx+34,my+22),(mx+80,my-10)],7.4);[G.line([(mx+sg*78,my-20),(mx+sg*86,my-2)],5.) for sg in(-1,1)]
    elif m=='o': G.group([(ell(mx,my+12,24*J,28*J),'#4A1530')],lw=4.6,rand=False)
    elif m=='puste': G.group([(blob([(mx-26,my+2),(mx,my-12),(mx+26,my+2),(mx+18,my+26),(mx-18,my+26)]),mixc(GE,GED,.35))],[(ell(mx,my+8,11,11),'#4A1530')],lw=4.6)
    elif m=='kau':                                               # the jaw goes round, and there's one cheek full
        w=sin(t*1.05);e=cos(t*1.05);dx=16*w;dy=12*e;sg=1 if sin(t*.30)>0 else -1;k=.75+.25*w;px=mx+sg*96;py=my+2+dy;G.fill(ell(px,py,46*k,42*k),GEL,.9);G.fill(ell(px-10,py+14,34*k,26*k),GE);G.line([polar((px,py),(0. if sg>0 else pi)+a*sg,46*k) for a in np.linspace(-1.25,1.25,9)],6.4)
        G.line([(mx-62+dx,my+2+dy+6*w),(mx-22+dx,my+16+dy),(mx+22+dx,my+16+dy),(mx+62+dx,my+2+dy-6*w)],7.4);G.line([(mx-30+dx*1.3,my+50+dy*1.6),(mx+dx*1.3,my+56+dy*1.6),(mx+30+dx*1.3,my+50+dy*1.6)],4.6,GED)
    elif m in('bruell','selig','kau'):
        h=(120 if m=='bruell' else 56 if m=='selig' else 24+10*sin(t*1.2))*J;w=96 if m=='bruell' else 80;P=blob([(mx-w,my-26,0),(mx-w*.5,my-38),(mx,my-30),(mx+w*.5,my-38),(mx+w,my-26,0),(mx+w*.86,my+h*.5),(mx+w*.4,my+h),(mx-w*.4,my+h),(mx-w*.86,my+h*.5)]);G.group([(P,'#4A1530')],[(ell(mx,my+h+4,w*.62,h*.42),'#E8606E'),(R4(mx-110,my-50,220,30 if m!='bruell' else 34),'#FFFFFF')]+([(poly([(mx+sg*62-13,my-20),(mx+sg*62+13,my-20),(mx+sg*62,my+18)]),'#FFFFFF') for sg in(-1,1)]+[(poly([(mx+sg*50-13,my+h),(mx+sg*50+13,my+h),(mx+sg*50,my+h-34)]),'#FFFFFF') for sg in(-1,1)] if m=='bruell' else []),lw=5.,rand=False)
    if q['hut']: G.line([(-150,-150),(-196,40),(-120,176)],3.4,'#F4F1EA',(1,1),.0);hut_(c,34-X*.5,-222,1.25*q['hut'],q['ht'],rand)
    c.restore()
def affe_hand(c,x,y,s=1.,kind='kante',a=0.,rand=MO,fl=1):
    """kante: four fingers over an edge. spitz: finger and thumb, very careful. teller: flat, up. (x,y): the edge / where they meet / the middle of the palm"""
    G=Pn(c,5.,rand,(5.*fl,4.));c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s*fl,s)
    if kind=='kante':
        for i,u in enumerate((-132,-46,42,124)): L=(-30,-52,-50,-34)[i];G.group([(tube([(u*.9,-96),(u,L),(u*1.02,26),(u*1.02,92+(6 if i in(1,2) else -8))],[38,40,37,31]),GE)],[(tube([(u*.9-16,-90),(u-16,L),(u*1.02-15,26),(u*1.02-12,88)],[24,26,24,20]),GED),(ell(u*1.02+4,84+(6 if i in(1,2) else -8),18,20),GEL)]);G.line([(u-24,-18),(u,-10),(u+24,-18)],4.,GED)
        G.group([(fell([(-230,-120),(-190,-230),(0,-270),(190,-230),(220,-120),(120,-84),(0,-96),(-130,-84)],18.,30.,3),FE_)],[(blob([(-300,-300,0),(-60,-300,0),(-90,-60,0),(-300,-60,0)]),FED)])
    elif kind=='spitz':
        G.group([(tube([(150,-250),(60,-150),(14,-60),(0,-6)],[52,46,38,24]),GE)],[(tube([(130,-240),(40,-144),(-4,-56),(-12,-6)],[36,30,22,12]),GED)]);[G.group([(tube([(240+i*30,-240+i*20),(190+i*44,-120+i*34),(230+i*40,-40+i*40),(280+i*30,-60+i*50)],[46,44,38,30]),GE)],[(tube([(230+i*30,-216+i*20),(182+i*44,-104+i*34),(228+i*40,-22+i*40)],[30,28,20]),GED)]) for i in(1,0)]
        G.group([(tube([(260,-60),(150,70),(60,60),(4,10)],[58,50,40,26]),GE)],[(tube([(250,-30),(146,92),(56,78),(4,20)],[36,30,22,12]),GED)]);G.group([(fell([(150,-330),(300,-420),(520,-360),(560,-120),(440,60),(300,60),(250,-80),(190,-230)],20.,34.,5),FE_)],[(blob([(100,0,0),(300,-60),(620,-140,0),(620,200,0),(100,200,0)]),FED)])
    elif kind=='teller':
        [G.group([(tube([(-60+i*6,30+i*8),(-170,16+i*10),(-262+abs(i-1.5)*14,-6+i*14),(-306+abs(i-1.5)*18,-30+i*16)],[44,42,36,28]),GE)],[(tube([(-60,44+i*8),(-170,34+i*10),(-262+abs(i-1.5)*14,12+i*14)],[30,26,20]),GED)]) for i in range(4)];G.group([(blob([(-130,-10),(0,-36),(150,-20),(210,40),(150,104),(0,120),(-110,84)]),GE)],[(blob([(-200,60,0),(0,64),(260,40,0),(260,200,0),(-200,200,0)]),GED),(ell(20,20,86,24),GEL,.7)]);G.group([(tube([(150,20),(130,-60),(70,-110),(20,-104)],[46,42,34,24]),GE)],[(tube([(160,30),(146,-50),(84,-96)],[24,20,14]),GED)]);G.group([(fell([(170,-60),(360,-90),(600,-60),(620,130),(400,170),(180,120)],20.,34.,7),FE_)],[(blob([(100,70,0),(400,70),(700,60,0),(700,260,0),(100,260,0)]),FED)])
    c.restore()
def affe_ruecken(c,x,y,s=1.,t=0,arme=0.,hut=1,rand=MO,atem=1.,kopf=0.):
    """from behind, sitting. a hill with a hat on. (x,y): where he sits"""
    G=Pn(c,5.4,rand,(7.,5.));c.save();c.translate(x,y);c.scale(s,s);b=6*sin(t*.10)*atem
    for sg in(-1,1): u=arme;A=[(sg*250,-360-b),(sg*(360+40*u),-250-150*u),(sg*(350+90*u),-60-420*u)];G.group([(fell([(sg*200,-430-b),(sg*330,-400-b-60*u),(sg*(430+60*u),-260-200*u),(sg*(420+120*u),-40-480*u),(sg*(330+90*u),-20-470*u),(sg*(290+40*u),-200-120*u),(sg*220,-260)],17.,30.,9+sg),FE_)],[(blob([(-700,0,0),(-700,-900,0),(-330 if sg<0 else 200,-900,0),(-360 if sg<0 else 250,0,0)]),FED)])
    G.group([(fell([(-260,0),(-330,-150),(-310,-330-b),(-200,-450-b),(0,-490-b),(200,-450-b),(310,-330-b),(330,-150),(260,0),(0,24)],18.,32.,2),FE_)],[(blob([(-500,40,0),(-500,-600,0),(-90,-600,0),(-160,-300),(-150,40,0)]),FED),(tube([(0,-430-b),(6,-260),(0,-60)],[3,5,3]),FED),(tube([(200,-420-b),(270,-320-b),(292,-200)],[7,11,5]),FEL)]);hx=kopf*60
    for sg in(-1,1): G.group([(ell(hx+sg*168,-560-b,34,44),GE)],[(ell(hx+sg*170,-556-b,18,26),GED)])
    G.group([(fell([(hx-160,-470-b),(hx-176,-570-b),(hx-140,-680-b),(hx-60,-740-b),(hx+60,-740-b),(hx+140,-680-b),(hx+176,-570-b),(hx+160,-470-b),(hx,-440-b)],17.,30.,4),FE_)],[(blob([(hx-300,-400,0),(hx-300,-900,0),(hx-60,-900,0),(hx-100,-600),(hx-80,-400,0)]),FED)]);hut and hut_(c,hx+20,-722-b,1.15,.10,rand);c.restore()
def affe_sprung(c,x,y,s=1.,t=0,u=.5,rand=MO,reiter=None):
    """from the side, over the roofs. u: 0 he takes off .. 1 he lands. (x,y): his middle. reiter: draws who sits on his shoulder"""
    G=Pn(c,5.4,rand,(6.,5.));c.save();c.translate(x,y);c.rotate(-16+34*u);c.scale(s,s);k=sin(pi*u)
    def glied(P,R_,cl,cd,ha=None): G.group([(tube(P,R_),cl)],[(tube([add(p,(-10,18)) for p in P],[a*.66 for a in R_]),cd)])
    glied([(120,-20),(210+60*k,70-60*k),(300+90*k,110-130*k)],[58,50,40],mixc(FE_,FED,.6),FED);glied([(300+90*k,110-130*k),(350+90*k,116-140*k)],[34,26],mixc(GE,GED,.6),GED);glied([(-110,60),(-190-50*k,110),(-250-120*k,150-40*k)],[70,58,42],mixc(FE_,FED,.6),FED);glied([(-250-120*k,150-40*k),(-310-120*k,170-40*k)],[34,24],mixc(GE,GED,.6),GED)
    G.group([(fell([(-190,40),(-170,-60),(-60,-140),(80,-170),(190,-120),(210,-10),(140,80),(0,110),(-120,120)],18.,32.,6),FE_)],[(blob([(-300,60,0),(-80,50),(80,40),(300,0,0),(300,240,0),(-300,240,0)]),FED),(tube([(-120,-90),(0,-136),(110,-146)],[7,11,5]),FEL)])
    G.group([(fell([(120,-150),(130,-240),(200,-300),(290,-290),(340,-220),(320,-140),(250,-96),(170,-104)],15.,26.,5),FE_)],[(blob([(60,-120,0),(180,-150),(360,-130,0),(360,0,0),(60,0,0)]),FED)]);G.group([(blob([(270,-250),(330,-256),(362,-210),(384,-170),(360,-124),(300,-116),(262,-150),(280,-200)]),GE)],[(blob([(250,-150,0),(320,-146),(400,-150,0),(400,-80,0),(250,-80,0)]),GED)]);G.group([(ell(318,-222,13,15),'#FFFDF4')],lw=3.4,rand=False);G.fill(ell(323,-221,6.4,8),TK);G.line([(318,-150),(346,-138),(374,-154)],5.);G.group([(blob([(280,-252,0),(310,-272),(350,-256,0),(316,-250)]),FED)],lw=3.6);G.group([(ell(196,-196,22,28),GE)],lw=4.);hut_(c,214,-292,.95,-.12,rand)
    glied([(-70,80),(-60-70*k,180-10*k),(-130-150*k,230-60*k)],[78,64,46],FE_,FED);glied([(-130-150*k,230-60*k),(-180-160*k,262-60*k)],[38,28],GE,GED);glied([(80,20),(150+70*k,130-60*k),(230+130*k,190-150*k)],[66,56,44],FE_,FED);glied([(230+130*k,190-150*k),(284+136*k,200-164*k)],[38,28],GE,GED);reiter and (c.save(),c.translate(40,-140),c.rotate(16-34*u),reiter(),c.restore());c.restore()
def heli(c,x,y,s=1.,t=0,fl=1,licht=None,rand=MO):
    """licht: where its light goes"""
    if licht: d=atan2(licht[1]-y,licht[0]-x);G=Pic(c);p0=(x+20*s*fl,y+30*s);n=(-sin(d),cos(d));w=130*s;G.fill(poly([(p0[0]-n[0]*8*s,p0[1]-n[1]*8*s),(licht[0]-n[0]*w,licht[1]-n[1]*w),(licht[0]+n[0]*w,licht[1]+n[1]*w),(p0[0]+n[0]*8*s,p0[1]+n[1]*8*s)]),'#FFF6D0',.26)
    c.save();c.translate(x,y+5*sin(t*.3));c.rotate(6*fl);c.scale(s*fl,s);G=Pn(c,4.6,rand,(4.*fl,3.));G.group([(tube([(-40,-10),(-190,-26)],[15,6]),'#5A6280'),(poly([(-176,-20),(-212,-76),(-186,-76),(-160,-20)]),'#5A6280')]);G.group([(blob([(-60,20),(-56,-30),(0,-50),(60,-40),(96,0),(80,34),(0,44)]),'#6F7CA6')],[(blob([(-100,10,0),(110,20,0),(110,60,0),(-100,60,0)]),'#454E78'),(blob([(30,-60,0),(110,-40,0),(120,6,0),(36,2,0)]),'#BFE6F2')]);[G.group([(tube([(u,40),(u-4,62)],[4,4],False),'#454E78')],lw=3.) for u in(-30,44)];G.group([(tube([(-60,64),(76,64)],[4,4],False),'#454E78')],lw=3.2);G.group([(R4(-5,-70,10,24),'#454E78')],lw=3.);w=170*(.55+.45*abs(cos(t*2.1)));Pic(c).fill(ell(0,-72,w,7),'#DCE4FF',.75);Pic(c).fill(ell(-204,-60,24*(.4+.6*abs(sin(t*2.7))),24),'#DCE4FF',.5);c.restore()
if __name__=='__main__':
    R=[]
    def b(q): return lambda c:(c.clear(col('#3A4A9A')),affe_kopf(c,960,620,1.6,q,5))
    L=[b(dict(mu='bruell',an=.9,lid=(.15,.15),pu=.7,nas=1.)),b(dict(mu='traurig',lid=(.3,.3),an=-.5,traene=.6)),b(dict(mu='selig',lid=(1.,1.),wange=.7)),b(dict(mu='o',pu=1.35,lid=(-.2,-.2),br=16.,ya=.5))]
    L+=[lambda c:(c.clear(col('#3A4A9A')),affe_hand(c,500,500,1.1),affe_hand(c,1350,560,1.,'spitz')),lambda c:(c.clear(col('#3A4A9A')),affe_hand(c,900,560,1.4,'teller')),lambda c:(c.clear(col('#3A4A9A')),affe_ruecken(c,960,1000,1.2,3)),lambda c:(c.clear(col('#3A4A9A')),heli(c,600,300,1.4,3,1,(1200,900)),[rennt(c,300+i*260,980,1.,i*3,i,(-1)**i) for i in range(6)])]
    for f in L: R.append(cv2.resize(np.ascontiguousarray(board(f)),(480,270),interpolation=3))
    cv2.imwrite('/tmp/affe.jpg',np.vstack([np.hstack(R[:4]),np.hstack(R[4:])]),[1,92])
