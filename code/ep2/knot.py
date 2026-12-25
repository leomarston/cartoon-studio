"""Episode 2, "The Cord". Scenes R and S, the lamp and the knot (beats 20 to 22). By B. Acted, not cycled. python3 knot.py r1:0-40 ... -> /tmp/acts_r1.jpg
No pain in here. It is an effort, like not laughing in school"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from homeward import *
THINGS=('comb','key','stamp','domino')
def bagshape(P,push=1.,col='#8F3B3F'):
    """the bag behind the lamps. It has eaten a comb, and one can see that"""
    X=P.shape([(520,1100,0),(440,560),(560,220),(660,70),(700,-20),(760,30),(800,-44),(860,20),(910,-50),(960,16),(1010,-40),(1070,30),(1200,60),(1300,40),(1330,150),(1460,220),(1560,540),(1480,1100,0)],col);P.fill([(1060,1140,0),(1230,700),(1210,160),(1420,260),(1560,700),(1520,1140,0)],'#6C2A31',.8,X);[P.line([(a,90),(a+14,300),(a+4,520)],8.,(.2,.3),'#6C2A31') for a in(700,800,910,1010)];P.stroke(X,None,True)
def lampset(c,a,b,j=0.,oa=1.,ob=1.,la=0.,lb=0.):
    lampbg(c);c.save();c.translate(j,j*.4);bagshape(Pen(c,12.,None,2));lampfoot(c);lamps(c,[(610,470,300,oa,la,[a] if a else None),(1330,500,232,ob,lb,[b] if b else None)])
def inglass(c,x,y,r,f,al=150):
    k=r/300.;c.save();c.clipPath(topath(np.array(ell(x,y,r*.96,r*.96,n=40),float)),doAntiAlias=True);c.saveLayerAlpha(None,al);c.translate(x,y);c.scale(k,k);f();c.restore();c.restore()
def r1(v):
    """v 0..52. The lamp. Empty. In the glass, bent and small, the two of them in front of a wall with nothing on it. One presses a button on the other one's face. Pats it. It falls off. He presses it on again"""
    fr=Frame('#4E6270');c=fr.c;lampset(c,None,None,hum(v,3.))
    def two():
        P=Pen(c,6.);c.save();c.translate(20,200);[Pen(c,4.).stroke(cr(L,True,6),4.,True,col='#8A6A3A') for L in([(-190,-330),(-90,-336),(-86,-300),(-188,-292)],[(-40,-340),(-10,-344),(6,-318),(-20,-300),(-44,-314)],[(50,-330),(96,-326),(92,-280),(46,-284)],[(126,-300),(160,-296),(156,-236),(122,-240)])]
        off=20<=v<34;on=v>=34;pr=v<10 or 34<=v<40;pat=v in(14,15);bx,by=step(v,[(0,(96.,-74.)),(20,(100.,-60.)),(22,(110.,-30.)),(24,(126.,6.)),(26,(134.,-8.)),(28,(140.,8.)),(32,(120.,-34.)),(34,(96.,-74.))])
        mo(c,96,14,1.7,-1,5.,sh=False,button=not off,eye=(1.,1.) if v not in(8,9,36,37) else (.05,.05),look=(-.6,-.5),tuft=(.1,.4,1.15) if not off else (-.2,.0,1.3),sy=.94 if pr else 1.)
        if off: P.shape(ell(bx,by,30,30 if v<24 else 10,n=16),'#D0A24A')
        fl(c,-70,14,1.12,1,5.,sh=False,turn=.8,look=(.9,.35),mouth='grit' if pr else 'flat' if not off else 'o',m=.6,eye=(1.,1.) if not off else (1.2,1.2),earN=(-.5,.5,1.),earF=(.4,.5,1.),lean=.14 if pr else .05,hF=(134,-70,'point',.1) if pr else (130,-92 if not pat else -80,'flat',.1) if v<20 else (150,-10,'open',.2) if v<32 else (134,-60,'fist',.1),over='F',hN=(-96,-34,'rest',.2));c.restore()
    for x,y,r in((610,470,300),(1330,500,232)): inglass(c,x,y,r,two,165)
    c.restore();vignette(c,WARM,.55);return fr.arr()
def r2(v):
    """v 0..72. One coin drops in. It doesn't spin, it rolls round the rim, slower and slower, and falls over in the middle. The hum hasn't stopped. He looks at the other lamp. Empty. He blinks at it. Oh, there"""
    fr=Frame('#4E6270');c=fr.c;b=None;R=.70;ob=1.;oa=1.
    ang=step(v,[(0,None),(2,-1.6),(4,-.7),(6,.2),(8,1.1),(10,2.0),(12,2.8),(14,3.5),(16,4.1),(19,4.6),(22,5.0)])
    if v<2: a=None
    elif v<26: q=R if v<20 else .52;a=(q*cos(ang),q*sin(ang),.42+.1*(v>16),.85)
    else: a=step(v,[(26,(.05,.10,1.,.5)),(28,(.0,.06,1.,.95)),(30,(.0,.05,1.,.84)),(36,(.0,.05,1.,.84)),(38,(.52,.05,1.,.8)),(66,(.50,.10,1.,.8)),(68,(.0,.10,1.,.8))])
    if 46<=v<48 or 52<=v<54: oa=.05
    if v>=58: b=step(v,[(58,(.0,-1.1,1.,1.)),(60,(.0,.55,1.,.95)),(62,(-.30,.22,.3,.8)),(64,(-.36,.10,1.,.84)),(68,(.0,.10,1.,.84))])
    lampset(c,a,b,hum(v,3.),oa,ob);c.restore()
    if 26<=v<30: hits(c,610,470,330,400,(-2.4,-1.9,-1.2,-.7),14)
    if 60<=v<63: hits(c,1330,500,262,330,(-2.4,-1.9,-1.2,-.7),13)
    vignette(c,WARM,.55);return fr.arr()
def r3(v):
    """v 0..64. From below, both lamps. He looks past the two of them: the wall. All the small outlines. Comb. Key. Stamp. Then he looks down along himself"""
    cam3=Cam((900,20,-1500),(-1100,620,-1330),940,-3);fr,c=low3(cam3);x,y,s=560.,1000.,1.32;q=hum(v,3.)
    lk=step(v,[(0,(.2,.7)),(8,(.95,-.55)),(18,(.95,-.15)),(28,(.95,.25)),(38,(.6,.4)),(42,(-.2,.95)),(54,(-.75,.9)),(58,(.0,.6))]);o=step(v,[(0,1.),(38,.8),(42,.72),(56,.55)])
    c.save();c.translate(x+q,y);c.scale(1.,1.);face(c,0,0,s,-.2,((o,lk,.75),(o*.96,lk,.75)),puff=.45,squash=1.02,rr=(1.12,.96),rivet=.35);c.restore()
    # what he sees: we stand in the den, and the wall is beside us. Nothing hangs there any more
    P=Pen(c,9.);X0=1110.;c.save();c.clipPath(topath(np.array([(X0,-10),(1930,-10),(1930,1090),(X0+120,1090)],float)),doAntiAlias=True);c.drawColor(C(U_.wall));[c.drawPath(topath(np.array([(X0-200+i*150,-10),(X0-120+i*150,-10),(X0-20+i*150,1090),(X0-100+i*150,1090)],float)),fillp(U_.wall2)) for i in range(9)];[c.drawPath(topath(np.array([(X0+260+i*330,-10),(X0+340+i*330,-10),(X0-140+i*330,1090),(X0-260+i*330,1090)],float)),fillp('#CC7644',.30)) for i in range(4)]
    LK=(('comb',1500,140,.08,2.9,8),('key',1300,390,-.10,2.3,18),('stamp',1730,400,.05,2.3,28),('tooth',1390,680,.05,2.3,99),('domino',1600,700,-.06,2.0,99),('marble',1820,720,0.,1.9,99))
    for k,wx,wy,a,sc,T in LK:
        L_=SIL.get(k)
        if L_ is None: continue
        pts=np.array([(p_[0],p_[1]) for p_ in (L_ if not isinstance(L_[0][0],(list,tuple)) else L_[0])],float)*sc;ca,sa=cos(a),sin(a);X=cr([(wx+p_[0]*ca-p_[1]*sa,wy+p_[0]*sa+p_[1]*ca) for p_ in pts],True,5);nxt=[q_[5] for q_ in LK if T<q_[5]<99];now=T<=v<(nxt[0] if nxt else 40);c.drawPath(topath(X),fillp('#1A1018',.42));Pen(c,9.).stroke(X,12. if now else 7.,True,col='#FFF4E2' if now else '#A8939E',a=1. if now else .8)
        if now and v<T+5: cx_,cy_=X.mean(0);hits(c,cx_,cy_,170,215,np.linspace(.3,2*pi+.3,9)[:-1],9)
    c.restore();P.stroke(np.array([(X0,-10.),(X0+120,1090.)]),16.,False);P.stroke(np.array([(X0+4,-10.),(X0+124,1090.)]),8.,False,col='#8E4A3C')
    vignette(c,WARM,.65);return fr.arr()
def push_(c,x,y,s,v,k=0):
    """two legs that push, cut off by the picture"""
    HU.slippers(c,x,y,s,w=5.,sh='#3A2018',step=((v%24)/24.+.02)%1. or 1e-3)
def s1(v):
    """v 0..40. Far, all of him. He is being pushed. He brakes with his chin. The boards come up like a carpet"""
    cam3=Cam((640,190,-2450),(1500,330,-900),1050,5);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));t2=v//2;X=560+13*t2;q=hum(v,4.);Y=930.;P=Pen(c,8.)
    push_(c,X-520,Y+34,1.35,v)
    # the boards in front of his chin: folded
    k=step(v,[(0,.0),(8,.3),(14,.6),(22,.85),(32,1.1)]);bx=X+800
    mon(c,X,Y+20,1.75,1,0,w=6.5,**{**EMPTY,'tail':LINE,'hd':'34','hx':215+6*q*.3,'hy':-86,'hr':.30+.03*k,'jaw':.02,'bag':1.35,'pole':-.4,'lean':-.10,'look':(.1,-.9),'pup':.7,'lid':(.1,.1),'lida':(.2,-.2),'sy':.92,'sx':1.07,'lips':('clench',1.)})
    for i in range(3,-1,-1):
        x=bx+i*92*(.7+.3*k);h=(330-58*i)*k
        if h>6: P.shape([(x-34,Y+60,0),(x+20,Y+40-h,0),(x+74,Y+34-h*1.08,0),(x+118,Y+64,0)],('#A06A44','#935E3B','#B57A4E','#8A5638')[i]);P.line([(x+24,Y+40-h*.8),(x+20,Y+30)],5.,(.1,.2),'#6B4028')
    [puffy(c,bx-40+30*i,Y+36,54-8*i,((v+i*3)%9)/9.,i,w=6.) for i in range(3)];[dash(c,bx-120-90*i,Y+50+8*i,bx-260-90*i,Y+52+8*i,10,'#FFF1D0',.8) for i in range(3)]
    vignette(c,WARM,.6);return fr.arr()
def den3(v,lift=0.):
    """under the sofa edge: the wall with holes, and the two"""
    pass
def s2(v):
    """v 0..52. From the two of them, low: the mouth, open, two steps away. It turns away from him. There stands the other one. It turns up: the sofa takes off and sits down again. There is one place left where nobody is"""
    cam3=Cam((1180,60,-1560),(-1100,430,-1330),1000,0);fr,c=low3(cam3);T=v
    ph=0 if v<10 else 1 if v<22 else 2 if v<40 else 3;x,y,s=960.,896.,1.28;tilt=step(v,[(0,0.),(10,-9.),(12,-15.),(14,-13.),(22,10.),(24,16.),(26,14.),(34,2.),(36,-2.),(40,0.)]);dx=step(v,[(0,0.),(10,-120.),(12,-250.),(14,-230.),(22,120.),(24,260.),(26,240.),(34,0.)]);dy=step(v,[(0,0.),(34,-40.),(36,-90.),(38,-80.),(40,-20.),(42,0.)])
    lk=step(v,[(0,(0.,.5)),(8,(.9,.6)),(14,(-.9,.8)),(20,(.9,.8)),(26,(.8,.8)),(30,(0.,.0)),(34,(0.,-.95)),(40,(0.,-.9)),(44,(0.,.1))]);op=step(v,[(0,.62),(40,.5),(44,.30)]);q=hum(v,4.)
    c.drawPath(topath(ellp(x+dx,y+76,430,44,30)),fillp('#3A1D14',.5));face(c,x+dx+q,y+30+dy,s,op,((1.,lk,.55),(1.,lk,.55)),squash=1.,tilt=tilt,rr=(1.06,.98))
    M=(x+dx+q-tilt*6,y+dy-150);pull_(c,M,v,16,101,1.,(-160,2080,-140,1240),8.)
    # the sofa above us: up, and down again
    sl=step(v,[(0,0.),(34,-20.),(36,-120.),(38,-190.),(40,-60.),(42,30.),(44,-8.),(46,0.)]);P=Pen(c,9.);bent=v in range(34,40);P.shape([(-40,-60,0),(1960,-60,0),(1960,70+sl,0),(-40,70+sl,0)],'#A33B3C');[P.shape([(-20+i*92,60+sl,0),(50+i*92,60+sl,0),(16+i*92+(M[0]-(16+i*92))*(.22 if bent else .10*(1-abs(M[0]-(16+i*92))/2000.)),(170 if not bent else 230)+sl,0)],('#C98A4A','#B87A3E')[i%2]) for i in range(22)]
    # the two, from behind, left and right, holding on to what is there
    for sg,(X,S) in((-1,(330.,1.9)),(1,(1590.,3.2))):
        lean_=(dx/260.)*(-sg);near=(sg<0 and ph==1) or (sg>0 and ph==2);c.drawPath(topath(ellp(X,1050,200 if sg<0 else 130,20,24)),fillp('#3A1D14',.45))
        if sg<0: CH.fback(c,X-(60 if near else 0),1044,S,8.,0,cook=False,capp=True,still=-.4 if near else .2,arms=lambda g:((g*(140 if near else 98),-150 if near else -34),g*.3,'open' if near else 'rest'))
        else: moteback(c,X+(70 if near else 0),1048,S,7.5,tuft=(-.8,.2,1.2) if near else (-.2,.4,1.15),lean=.0 if not near else .18,hN=(-30,-20) if not near else (-48,-60),hF=(32,-20) if not near else (50,-60))
    if v in(42,43,44): [hits(c,xx,76,20,70,(.6,1.2,1.9,2.5),12) for xx in(300,960,1620)]
    vignette(c,WARM,.65);return fr.arr()
def s3(v):
    """v 0..44. Near. He looks at his own neck. He looks at us. He looks at his own neck. Oh no"""
    cam=(1010,520,1.62);w=lwz(cam)*1.1;fr,c=room(cam);q=hum(v,2.)
    lk=step(v,[(0,(.8,.1)),(6,(-.95,.75)),(14,(.55,.0)),(22,(-.95,.75)),(30,(.45,-.05))]);hr=step(v,[(0,.05),(6,-.06),(14,.04),(22,-.10),(30,.0)]);o=step(v,[(0,(.1,.1)),(6,(.0,.0)),(14,(.3,.3)),(18,(.95,.95)),(20,(.3,.3)),(22,(0.,0.)),(30,(.45,.45))])
    croc(c,720+q,s=1.55,w=w,t=v,tail=LINE,pole=-.22,hx=205,hy=-190,hr=hr,jaw=step(v,[(0,.35),(6,.30),(30,.05)]),bag=1.3,look=lk,lid=o,lida=(.18,-.18) if v>=30 else (0.,0.),pup=step(v,[(0,.7),(22,.5),(30,.8)]),lips=('clench',1.) if v>=34 else None) if False else croc(c,720+q,s=1.55,w=w,t=v,tail=LINE,pole=-.22,hx=205,hy=-190,hr=hr,jaw=step(v,[(0,.35),(6,.30),(30,.05)]),bag=1.3,look=lk,lid=o,lida=(.18,-.18) if v>=30 else (0.,0.),pup=step(v,[(0,.7),(22,.5),(30,.8)]))
    if v>=30: x=1010;z=((v-30)%14)/14.;drop(c,1240,470+110*z*z,1.6*(1-.3*z))
    pull_=None;return rend(fr,cam,.6)
def ringtop(c,u,k=1.,bite=False,v=0,x=960.,y=560.,wd=150.):
    """from the ceiling: motor, neck, hood. u 0..1: how far the neck has gone round. 1 = closed"""
    R=300.*k;a0=pi*.86;a1=a0+(2*pi-.62)*u+.02;n=26;A=np.linspace(a0,a1,n);cx,cy=x,y
    pts=[(cx+R*cos(a),cy+R*.86*sin(a)) for a in A] if u>.04 else [(cx-R+i*8,cy+60) for i in range(n)]
    if u<1.: 
        # what isn't in the circle yet is still straight
        L=(1-u)*760*k;tx,ty=-sin(a1),cos(a1)*.86;pts+= [(pts[-1][0]+tx*L*q,pts[-1][1]+ty*L*q) for q in np.linspace(.1,1.,8)]
    N=cr(pts,False,4);W_=[wd*k]*len(pts);P=Pen(c,7.);c.drawPath(shift(topath(ribbon_xy(N,wd*k)),24,34),fillp('#3A1D14',.35));P.tube(pts,W_,RU,ends=(True,False));m=len(N)
    for i in range(6,m-4,7): p,d=N[i],N[i+1]-N[i-1];d=d/(np.hypot(*d)+1e-9);n_=np.array([-d[1],d[0]])*wd*k*.44;P.stroke(cr([tuple(p-n_),tuple(p+d*wd*k*.12),tuple(p+n_)],False),6.,False,(.1,.1),col='#575064')
    return pts[0],pts[-1],math.atan2(pts[-1][1]-pts[-4][1],pts[-1][0]-pts[-4][0])
def ribbon_xy(N,w): d=np.gradient(N,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-9;n=np.c_[-d[:,1],d[:,0]]*w*.5;return np.vstack([N+n,(N-n)[::-1]])
def hoodat(c,x,y,a,k,eyes=((0,0),),pup=.7,o=1.,w=7.,mouth=.0):
    """his hood from above, turned"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));P=Pen(c,w)
    if mouth>0: P.shape([(150*k,-200*k,0),(260*k,-214*k),((410+30*mouth)*k,-120*k),((440+40*mouth)*k,0),((410+30*mouth)*k,120*k),(260*k,214*k),(150*k,200*k)],'#2B2533');P.shape([(150*k,-160*k,0),(260*k,-176*k),(386*k,-96*k),(412*k,0),(386*k,96*k),(260*k,176*k),(150*k,160*k)],'#1E0A12')
    c.save();c.clipRect(skia.Rect(-268*k,-900*k,900*k,900*k));CD.hoodtop(c,0,0,k,w);c.restore()                                # without the neck it brings along
    for sg in(-1,1):
        r=84 if sg<0 else 74;X=P.shape(ell(60*k,sg*88*k,r*k*1.05,r*k*1.03,n=20),'#7B7486');E=P.shape(ell(60*k,sg*88*k,(r-13)*k,(r-15)*k,n=20),'#F2C73E' if o>.3 else EN)
        if o>.3 and pup: lx,ly=eyes[0];P.fill(ell(60*k+lx*26*k,sg*88*k+ly*26*k,17*k*pup/.7,23*k*pup/.7,n=12),INK)
    c.restore()
def s4(v):
    """v 0..36. From the ceiling. The hood goes round in one big circle, and the neck after it. We know that ring: one could lie down in it. Closed. Schlupp"""
    fr,c=topfloor();u=step(v,[(0,.04),(4,.12),(6,.30),(8,.50),(10,.68),(12,.84),(14,.95),(16,.93),(20,.93),(22,1.0)]);j=hum(v,3.);c.save();c.translate(j,0)
    # bag and motor, where it all starts
    P=Pen(c,7.);mx,my=960-300-150,560+80;c.drawPath(topath(ellp(mx-120+24,my+34,250,170,26)),fillp('#3A1D14',.35));Pen(c,5.).stroke(np.array([(-60,my+10),(mx-300,my)]),20.,False);Pen(c,5.).stroke(np.array([(-60,my+10),(mx-300,my)]),10.,False,col='#4B4757')
    a,b,th=ringtop(c,u,1.,v=v);P.shape([(mx-330,my-30),(mx-270,my-120),(mx-130,my-140),(mx-30,my-96),(mx+10,my),(mx-30,my+96),(mx-130,my+140),(mx-270,my+120)],'#8F3B3F');P.shape([(mx-60,my-84),(mx+70,my-92),(mx+140,my-50),(mx+146,my+40),(mx+70,my+90),(mx-60,my+84)],GU);[P.shape([(mx-40,my+g*104-15,0),(mx+60,my+g*104-15,0),(mx+60,my+g*104+15,0),(mx-40,my+g*104+15,0)],RU) for g in(-1,1)]
    hoodat(c,b[0]-cos(th)*60,b[1]-sin(th)*60,th,.72,((0.,0.),),pup=.6 if v<22 else 0,o=1. if v<22 else 0.,mouth=1. if v<22 else .2)
    if 22<=v<27: hits(c,b[0]+cos(th)*250,b[1]+sin(th)*250,60,150,np.linspace(.2,2*pi+.2,9)[:-1],13)
    c.restore();vignette(c,WARM,.6);return fr.arr()
SHOTS=[('r1',52),('r2',72),('r3',64),('s1',40),('s2',52),('s3',44),('s4',36)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
