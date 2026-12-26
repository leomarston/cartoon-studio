"""body.py: all of him, on his feet and off them. Every pose has its own sack, put there by hand. Middle of the floor under him is (0,0), up is minus.
python3 body.py -> /tmp/body.jpg, the sheet, and the same in black"""
from crumb import *
PL=[True]                                                     # no plaster yet, before the fight
B_=dict( # the sack: from the neck at the back, down, round, up to the neck in front
 stand=[(-46,-476,0),(-92,-404),(-122,-310),(-116,-212),(-76,-146),(0,-126),(78,-138),(126,-188),(130,-270),(100,-350),(62,-430),(44,-476,0)],
 proud=[(-70,-486,0),(-104,-420),(-112,-326),(-96,-222),(-62,-148),(6,-122),(88,-140),(146,-204),(156,-292),(118,-374),(58,-446),(26,-486,0)],
 crouch=[(-20,-372,0),(-86,-340),(-136,-268),(-140,-180),(-92,-118),(0,-100),(86,-112),(132,-158),(140,-222),(126,-288),(92,-344),(68,-378,0)],
 reach=[(-30,-500,0),(-64,-424),(-86,-320),(-82,-218),(-54,-146),(6,-126),(66,-138),(98,-196),(94,-290),(76,-380),(60,-450),(52,-504,0)],
 banana=[(-214,-414,0),(-206,-330),(-164,-246),(-92,-184),(-10,-158),(60,-176),(92,-226),(76,-286),(16,-328),(-52,-368),(-108,-420),(-132,-470,0)],
 air=[(-176,-292,0),(-100,-250),(-6,-238),(88,-250),(156,-290),(174,-346),(148,-398),(80,-436),(0,-446),(-76,-430),(-134,-404),(-178,-384,0)],
 slam=[(-214,-4,0),(-110,4),(0,4),(120,2),(196,-20),(216,-56),(170,-88),(70,-104),(-40,-102),(-130,-92),(-186,-80),(-216,-68,0)],
 lie=[(-176,-6,0),(-84,2),(24,2),(112,-4),(162,-40),(172,-104),(134,-164),(52,-194),(-40,-184),(-112,-150),(-154,-118),(-180,-94,0)],
 liebreath=[(-176,-6,0),(-84,2),(24,2),(114,-4),(168,-42),(180,-112),(142,-180),(56,-214),(-38,-200),(-112,-158),(-154,-120),(-180,-94,0)])
HN=dict( # hands: the wrist is (0,0), the fingers point to the right
 splay=[(-14,-6),(10,-26),(20,-52,0),(32,-54),(34,-38),(28,-22),(60,-34),(86,-34,0),(88,-22),(66,-14),(94,-10,0),(94,2),(66,6),(84,16,0),(76,26),(46,22),(14,24),(-10,16)],
 tray=[(-14,-12),(8,-18),(34,-16),(62,-14),(86,-8,0),(86,4),(60,4),(78,12,0),(72,22),(44,16),(58,28,0),(48,36),(24,28),(12,42,0),(0,38),(-2,26),(-10,20),(-16,6)],
 fist=[(-14,-12),(6,-24),(28,-26),(44,-16),(48,0),(42,16),(24,24),(4,22),(-14,12)],
 point=[(-14,-12),(8,-24),(30,-26),(46,-18),(88,-17,0),(95,-6),(88,4,0),(48,6),(50,16),(42,25),(20,27),(2,23),(-14,12)],
 grab=[(-14,-10),(8,-24),(26,-46,0),(38,-44),(38,-28),(56,-30,0),(64,-20),(54,-6),(66,0,0),(62,12),(44,14),(40,26,0),(28,30),(14,20),(-12,14)])
FT=[(-24,-10),(18,-16),(60,0),(104,28),(104,44),(52,50),(-14,46),(-30,20)]
P0=dict(b='stand',b2=None,u=1.,neck=(0,-470),rot=0.,sq=(1.,1.),h={},hv=0,la=((-6,-440),(-60,-330),(-96,-240),'splay',100.),ra=((10,-436),(-10,-330),(40,-250),'splay',70.),lf=((34,-140),(40,-80),(42,-48),0.),rf=((-34,-140),(-34,-80),(-36,-48),0.),tick=1,shift=(0,0),flat=1.)
def place(P,x,y,a=0.,s=1.,fl=1): c_,s_=cos(a),sin(a);return [(x+(p[0]*c_-p[1]*fl*s_)*s,y+(p[0]*s_+p[1]*fl*c_)*s)+tuple(p[2:]) for p in P]
def hand(I,kind,x,y,a,c_=G,fl=1,v=(0,0)):
    P=smear(place(HN[kind],x,y,math.radians(a),1.,fl),x,y,v);I.fill(P,c_);I.line(P)
    if kind=='fist' and math.hypot(*v)<40: [I.line(place([(26,-14+k*11),(44,-12+k*10)],x,y,math.radians(a),1.,fl),2.8,(.2,.5)) for k in(0,1,2)]
def foot(I,x,y,a,c_=G,fl=1):
    P=place(FT,x,y,math.radians(a),1.,1)
    if fl<0: P=[(2*x-p[0],p[1])+tuple(p[2:]) for p in P]
    I.fill(P,c_);sl=place([(-40,30),(50,36),(120,30),(120,70,0),(-40,70,0)],x,y,math.radians(a));sl=[(2*x-p[0],p[1])+tuple(p[2:]) for p in sl] if fl<0 else sl;I.clip(P,lambda:I.fill(sl,GL if c_==G else G));I.line(P[1:]+[P[0]])
    for t in(68,86): k=place([(t,12),(t-6,26)],x,y,math.radians(a));k=[(2*x-p[0],p[1]) for p in k] if fl<0 else k;I.line(k,3.)
def swing(P,r,a,L):
    """bends an ear: the root stays, the tip goes furthest"""
    o=[]
    for p in P: dx,dy=p[0]-r[0],p[1]-r[1];u=min(1.4,math.hypot(dx,dy)/L);t=a*u**1.35;o.append((r[0]+dx*cos(t)-dy*sin(t),r[1]+dx*sin(t)+dy*cos(t))+tuple(p[2:]))
    return o
def smear(P,x,y,v,R=46.,k=.85):
    """what is fast gets long: the points at the back stay behind"""
    s=math.hypot(*v)
    if s<34: return P
    ux,uy=v[0]/s,v[1]/s;g=min(1.,(s-34)/50)*k
    return [(p[0]-v[0]*g*w,p[1]-v[1]*g*w)+tuple(p[2:]) for p in P for w in[min(1.,max(0.,-((p[0]-x)*ux+(p[1]-y)*uy)/R+.35))]]
def head(c,I,q,T):
    """the head from the sheet (crumb.py), wherever the neck is"""
    th=T.a;w2=q.get('sw2',0.);Z=lambda P:T(swing(P,(704,284),w2,170.) if w2 else P);e2=Z([(676,282,0),(672,204),(692,146),(734,112),(770,116),(782,146,0),(764,158,0),(774,172,0),(760,226),(734,286,0)]);I.fill(e2,GS);I.fill(Z([(692,280,0),(692,214),(706,166),(738,140),(752,162),(744,216),(724,280,0)]),'#A98F8C');I.line(e2)
    a,b=EL[q['ear']]
    if q['ear2']: a2,b2=EL[q['ear2']];a,b=lp(a,a2,q['eu']),lp(b,b2,q['eu'])
    if q.get('earP'): a,b=q['earP']
    if q.get('sw'): a,b=swing(a,(606,330),q['sw'],270.),swing(b,(606,330),q['sw'],270.)
    a,b=T(a),T(b);I.fill(a,G);I.fill(b,'#B79D98');I.line(a[1:-1]+T([(618,276)]),ends=(.8,.6));j=q.get('jaw',0.)
    hh=T([(578,330),(604,284),(664,258),(730,262),(778,294),(796,346,0),(846,362),(896,390),(920,430),(904,474),(856,512+j),(808,548+j*1.15),(738,574+j*.7),(652,578),(590,556),(562,512),(566,482,0),(528,478,0),(556,454,0),(530,430,0),(562,414,0),(564,368)]);mz=T([(800,352,0),(846,362),(896,390),(920,430),(904,474),(856,512+j),(808,548+j*1.15),(748,580+j*.7),(712,556),(704,508),(730,456),(770,424),(792,392)])
    I.fill(hh,G);I.clip(hh,lambda:(I.fill(T([(540,300,0),(580,340),(580,440),(600,520),(660,566),(740,560+j*.6),(760,640+j,0),(500,640,0)]),GS),I.fill(mz,GL)))
    I.line(T([(578,342),(604,284),(664,258),(730,262),(778,294),(796,346,0)]),ends=(.5,.9));I.line(T([(796,346),(846,362),(880,378)]),ends=(.9,.5));I.line(T([(918,424),(916,452)])+hh[9:21]+T([(563,384)]),ends=(.6,.4));I.ticks([(*p[:2],1.1+th) for p in T([(604,500),(628,532),(600,462),(640,486)])],14,3.,GT)
    if q.get('plaster',PL[0]): ps=T([(588,392,0),(640,378,0),(646,402,0),(594,416,0)]);I.fill(ps,'#DDB892');I.line(ps,2.8,closed=True)
    def eye(x,y,a_,b_,lid,sl,px,py):
        E=T([(x+a_*cos(t),y+b_*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)]);I.fill(E,'#F4F0E3');rx,ry=a_-8.5,b_-8.5;r_=math.hypot((px-x)/rx,(py-y)/ry)
        if r_>1: px,py=x+(px-x)/r_,y+(py-y)/r_
        if lid>=.95: I.fill(E,GS);I.line(E,3.2,closed=True);I.line(T([(x-a_*.96,y+b_*.16),(x-a_*.4,y+b_*.50),(x+a_*.3,y+b_*.52),(x+a_*.95,y+b_*.14)]),5.4,(.5,.5));return
        pp=T([(px,py)])[0];c.drawCircle(float(pp[0]),float(pp[1]),q.get('pr',6.6),skia.Paint(AntiAlias=True,Color=col(INK)))
        if lid>-1: L=T([(x-a_*1.3,y-b_*1.3,0),(x+a_*1.3,y-b_*1.3,0),(x+a_*1.3,y+lid*b_+sl,0),(x-a_*1.3,y+lid*b_-sl,0)]);I.clip(E,lambda:(I.fill(L,GS),I.line(T([(x-a_*1.2,y+lid*b_-sl),(x+a_*1.2,y+lid*b_+sl)]),4.6,(1,1),wob=0)))
        I.line(E,4.,closed=True)
    k=q.get('pop',1.);l1,l2=q['lid'];eye(794,376-(k-1)*30,28*k,36*k,l2,3,812+q['px']*.62,388+q['py']*.8);eye(722,384-(k-1)*30,44*k,46*k,l1,-4,754+q['px'],398+q['py'])
    if k<1.05: I.line(T([(690,436),(716,444),(744,438)]),3.,(.2,.2))
    b1,b2=q['brow'];I.line(T([(676,322+b1*.6),(700,304+b1),(742,310+b1*1.2)]),8.,(.4,.25));I.line(T([(782,328+b2),(806,330+b2),(822,340+b2*.8)]),7.,(.3,.3));ns=T([(872,382),(896,368),(930,378),(940,402),(922,422),(892,414)]);I.fill(ns,'#3B3038');I.line(ns,4.,closed=True);mk=q['mouth']
    tooth=lambda y=0:(lambda t_:(I.fill(t_,'#F4F0E3'),I.line(t_,3.,closed=True)))(T([(822,498+y,0),(846,486+y,0),(850,506+y,0),(828,516+y,0)]))
    if mk=='flat': I.line(T([(752,512),(790,512),(836,494),(872,472)]),4.4,(.5,.4));I.line(T([(746,500),(750,514),(746,526)]),3.4,(.2,.2));tooth(2)
    if mk=='smug': I.line(T([(740,496),(768,516),(810,512),(850,490),(872,464)]),4.4,(.3,.4));I.line(T([(730,498),(742,494),(746,484)]),3.4,(.2,.2))
    if mk=='ajar': o=T([(776,508),(812,500),(856,478),(864,494),(840,520),(806,532),(782,524)]);I.fill(o,'#4A2430');I.line(o,3.8,closed=True);tooth()
    if mk=='yell':
        o=T([(742,500),(790,502),(840,482),(872,462),(880,484),(862,500+j*.8),(818,526+j*1.0),(772,530+j*.75),(744,520)]);I.fill(o,'#4A2430');I.clip(o,lambda:I.fill(T([(740,548+j*.7),(790,508+j*.72),(850,496+j*.66),(900,560+j,0),(740,600+j,0)]),'#C26A72'));I.line(o,4.,closed=True);tooth()
    if mk=='grit': o=T([(744,502),(800,504),(850,484),(876,464),(882,486),(852,512),(804,530),(752,526)]);I.fill(o,'#F4F0E3');I.line(o,3.8,closed=True);I.line(T([(748,515),(804,517),(850,498),(880,476)]),2.8);[I.line(T([(x,y-12),(x+2,y+12)]),2.6,(.6,.6)) for x,y in((776,516),(806,516),(834,506),(860,492))]
    if mk=='talk':                                               # vis=(how open, how wide -1..1, teeth 0..1, tongue 0..1)
        o_,wd,te,to=q['vis'];rd=max(0.,-wd);wi=max(0.,wd);ax,ay=754+48*rd-10*wi,503+2*rd-6*wi;fx,fy=874+8*rd+3*wi,466-2*rd-5*wi;J=o_*50*(1-.18*rd)
        if o_<.09: I.line(T([(ax,ay),(ax+38,ay+4),(832,495),(fx,fy+6)]),4.8,(.4,.4));rd<.3 and I.line(T([(ax-6,ay-11),(ax-3,ay+2),(ax-8,ay+12)]),3.2,(.2,.2))
        else:
            O=T([(ax,ay),(ax+40,ay+1-3*rd),(836,484-4*rd),(fx,fy),(fx+4,fy+10+J*.30),(fx-14,fy+24+J*.72),(826,506+J*1.02),(790,514+J*.92),(ax+4,ay+12+J*.42)]);
            if rd>.5: ex,ey,ra_,rb_=846,489+J*.26,30-8*rd+10*o_,9+o_*25;O=T([(ex+ra_*cos(t)*(1. if cos(t)<0 else .92)-.18*rb_*sin(t),ey+rb_*sin(t)-.42*ra_*cos(t)) for t in np.linspace(0,2*pi,14,endpoint=False)])
            I.fill(O,'#4A2430')
            def in_():
                if o_>.28 or to: I.fill(T([(ax,560+J*.6),(780,512+J*(.70-.4*to)),(832,498+J*(.66-.4*to)),(fx-6,494+J*(.62-.3*to)),(900,560+J,0),(ax,590+J,0)]),'#C26A72')
                if te>.05: I.fill(T([(ax-6,ay-12,0),(836,474,0),(fx+8,fy-10,0),(fx+8,fy+6+10*te),(836,490+12*te),(ax,ay+6+10*te)]),'#F4F0E3')
                if te>.6: I.fill(T([(ax-6,ay+16+J,0),(800,516+J*.80),(850,498+J*.66),(fx+8,fy+16+J*.5),(fx+20,560+J,0),(ax,580+J,0)]),'#F4F0E3')
            I.clip(O,in_);I.line(O,4.,closed=True)
            if rd<.55 and te<.5: tooth()
    if mk=='wob': I.line(T([(756,520),(778,508),(800,518),(822,504),(844,508),(868,484)]),4.4,(.4,.4))
    if q.get('feather'): feath(I,lambda P:T(swing(P,(700,262),w2*1.3,190.)))
    if q.get('cap',True):
        cp=T([(626,274,0),(634,218),(652,206),(736,190),(752,198),(774,246,0),(758,250),(752,262,0),(734,254),(726,268,0),(708,260),(700,274,0),(682,266),(674,280,0),(656,272),(646,284,0)]);cap(I,cp,T)
def feath(I,T):
    f=T([(696,268,0),(676,200),(640,120),(616,60),(622,30,0),(656,52),(690,110),(712,180),(712,264,0)]);I.fill(f,'#CFCAD0');I.clip(f,lambda:(I.fill(T([(600,20,0),(680,20,0),(690,96),(630,104),(600,90,0)]),'#4A4652')));I.line(f,closed=True);I.line(T([(704,280),(692,190),(640,70)]),3.4,(.6,.3))
def cap(I,cp,T):
    I.fill(cp,'#A8483A');I.clip(cp,lambda:(I.fill(T([(626,220,0),(640,200,0),(752,186,0),(760,204),(700,218),(640,230)]),'#C8654E'),I.fill(T([(620,230,0),(650,226,0),(664,300,0),(610,300,0)]),'#86352D')));I.line(cp,4.1,closed=True);[I.line(T([(a_,b_),(a_+5,b_+26)]),2.8,(.3,.2)) for a_,b_ in((668,232),(696,228),(724,222))];I.line(T([(642,222),(700,216),(752,202)]),3.,(.4,.4))
class TT:
    def __init__(s,x,y,a,sx=1.,sy=1.): s.x,s.y,s.a,s.sx,s.sy=x,y,math.radians(a),sx,sy
    def __call__(s,P): r=[];c_,s_=cos(s.a),sin(s.a);[r.append((s.x+(p[0]-680)*s.sx*c_-(p[1]-560)*s.sy*s_,s.y+(p[0]-680)*s.sx*s_+(p[1]-560)*s.sy*c_)+tuple(p[2:])) for p in P];return r
def full(c,p,legs=True,front=None):
    p={**P0,**p};q={**F0,'px':0.,**p['h']};I=Pen(c,4.1,p.get('seed') or sd(p));sx,sy=p['shift'];bd=B_[p['b']] if isinstance(p['b'],str) else p['b']
    if p['b2']: bd=lp(bd,B_[p['b2']],p['u'])
    S=lambda P:[(a[0]+sx,a[1]+sy)+tuple(a[2:]) for a in P];bd=S(bd);cx=np.mean([a[0] for a in bd]);cy=np.mean([a[1] for a in bd])
    def arm(A,c_,sh,near):
        Q=S(A[:3]);limb(I,Q,(52,46,40,34),c_,sh,((.2 if near else 1,.9),(.2 if near else 1,.9)));hand(I,A[3],*Q[2],A[4],c_,A[5] if len(A)>5 else 1,p.get('va',{}).get('ra' if near else 'la',(0,0)))
    def leg(L,c_,sh):
        Q=S(L[:1])+[tuple(a) for a in L[1:3]];limb(I,Q,(54,46,38),c_,sh);foot(I,*Q[2],L[3],c_,L[4] if len(L)>4 else 1)
    if 'behind' in p: p['behind'](I)
    arm(p['la'],GS,None,False)
    if legs: leg(p['lf'],GS,None)
    I.fill(bd,G);n=len(bd);inn=lambda a,k:(cx+(a[0]-cx)*k,cy+(a[1]-cy)*k)
    I.clip(bd,lambda:(I.fill([(*bd[-1][:2],0)]+[(a[0]+(a[0]-cx)*.3,a[1]+(a[1]-cy)*.3) for a in bd[-1:5:-1]]+[(*inn(bd[5],1.3),0)]+[inn(a,.30) for a in bd[6:-1]]+[(*bd[-1][:2],0)],GL),I.fill([(*inn(bd[0],1.3),0)]+[inn(a,1.35) for a in bd[1:6]]+[(*inn(bd[5],.80),0)]+[inn(a,.76) for a in bd[4:0:-1]],GS)))
    I.line(bd[:7],ends=(.3,.3));I.line(bd[6:],ends=(.3,.3))
    if legs: leg(p['rf'],G,(GS,1))
    head(c,I,q,TT(p['neck'][0]+sx,p['neck'][1]+sy,p['rot'],*p['sq']))
    arm(p['ra'],G,(GS,-1),True)
    if front: front(I)
W0=dict(b='proud',neck=(-20,-476),rot=-12,h=dict(lid=(.98,.98),mouth='smug',brow=(-10,-8),ear='arch'),la=((-30,-440),(-104,-360),(-86,-262),'fist',60.),ra=((14,-420),(176,-396),(312,-478),'tray',-10.))
def walk(i,**k):
    """eight drawings. He walks like somebody who carries something in a good restaurant"""
    i%=8;h=i%4;n=i<4;yo=[0,20,-8,-26][h];rl=[-2,3,0,-3][h]
    def lg(hx,f,a): x,y=f;return ((hx,-146),((hx+x)/2+max(12,40-abs(x-hx)*.2),(-146+yo+y)/2-4),(x,y),a)
    P=[((112,-46),-24,(-116,-62),38),((84,-48),0,(-134,-92),62),((6,-48),0,(-34,-112),34),((-58,-52),12,(74,-100),-14)][h];fr=lg(-24 if n else 30,P[0],P[1]);bk=lg(30 if n else -24,P[2],P[3]);p=dict(W0,shift=(0,yo),rot=W0['rot']+rl)
    p['rf'],p['lf']=(fr,bk) if n else (bk,fr);s=[1,.7,0,-.7][h]*(1 if n else -1);p['la']=((-30,-440),(-104+22*s,-356),(-86+64*s,-266+abs(s)*10),'fist',60.-40*s);p['h']=dict(p['h'],ear='arch',ear2='low',eu=[.30,.55,.2,-.05][h]);p.update(k);return p
POS=dict(
 steh=dict(h=dict(lid=(-.1,-.18))),gang=walk(0),gang2=walk(3),
 oh=dict(b='proud',neck=(-10,-480),rot=-4,h=dict(lid=(-1.2,-1.2),pop=1.12,pr=5.,px=-20,py=10,mouth='wob',brow=(-26,-24),ear='up'),la=((-30,-440),(-120,-420),(-190,-390),'splay',190.),ra=((14,-420),(176,-396),(312,-478),'tray',-10.),rf=((-24,-146),(26,-96),(20,-92),0.),lf=((30,-146),(-20,-100),(-96,-108),40.)),
 rutsch=dict(b='banana',neck=(-180,-436),rot=-34,h=dict(lid=(-1.2,-1.2),pop=1.18,pr=5.,px=0,py=0,mouth='yell',jaw=46.,brow=(-30,-28),ear='up'),la=((-170,-410),(-250,-330),(-330,-300),'splay',160.),ra=((-120,-400),(10,-440),(96,-560),'splay',-60.),rf=((40,-206),(150,-262),(250,-330),-52.),lf=((10,-178),(60,-110),(-10,-70),24.)),
 luft=dict(b='air',neck=(-176,-338),rot=-78,h=dict(lid=(-1.2,-1.2),pop=1.18,pr=5.,px=-24,py=-6,mouth='wob',brow=(-26,-24),ear='low'),la=((-120,-300),(-90,-210),(-150,-150),'splay',120.),ra=((-110,-370),(-60,-500),(-90,-590),'splay',-100.),rf=((140,-330),(240,-372),(330,-420),-70.),lf=((140,-300),(230,-280),(316,-290),-50.)),
 platsch=dict(b='slam',neck=(-206,-88),rot=-84,sq=(.74,1.14),h=dict(lid=(.98,.98),mouth='yell',jaw=26.,brow=(-14,-10),ear='low'),la=((-150,-40),(-200,-10),(-300,-20),'splay',185.),ra=((-140,-70),(-60,-40),(40,-24),'splay',10.),rf=((190,-44),(262,-120),(330,-160),-60.),lf=((190,-30),(280,-60),(372,-76),-48.)),
 liegt=dict(b='lie',neck=(-176,-122),rot=-80,h=dict(lid=(.05,.0),mouth='flat',brow=(0,0),ear='low',px=10,py=10),la=((-130,-60),(-190,-20),(-290,-24),'splay',180.),ra=((-130,-110),(-60,-170),(10,-150),'splay',30.),rf=((130,-70),(200,-130),(236,-52),0.),lf=((140,-40),(250,-44),(340,-58),-60.)),
 hoch=dict(b='reach',neck=(6,-492),rot=-22,h=dict(lid=(-1.2,-1.2),mouth='ajar',brow=(-24,-20),ear='low',px=8,py=-26),la=((-20,-440),(-150,-520),(-190,-650),'grab',-95.),ra=((30,-440),(170,-480),(240,-620),'grab',-70.),rf=((-24,-140),(-30,-90),(-30,-66),22.),lf=((30,-140),(34,-90),(36,-66),22.)),
 duck=dict(b='crouch',neck=(34,-366),rot=16,h=dict(lid=(-.2,-.3),mouth='grit',brow=(12,14),ear='low',px=14,py=12),la=((0,-340),(70,-280),(120,-200),'grab',60.),ra=((-10,-330),(20,-230),(110,-190),'grab',30.),rf=((-60,-120),(-20,-90),(-64,-48),0.),lf=((60,-110),(100,-86),(66,-48),0.)))
if __name__=='__main__':
    L=list(POS.items());cw,ch=640,620;cols=5;rows=(len(L)+cols-1)//cols
    def sheet(c,bg=True):
        for i,(n,p) in enumerate(L): c.save();c.translate(cw*(i%cols)+cw*.5,ch*(i//cols)+ch*.93);c.scale(.68,.68);full(c,p);c.restore()
    S=skia.Surface(cw*cols,ch*rows);c=S.getCanvas();c.clear(0);sheet(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3:].astype(np.float32)/255;x=a[...,:3]*al+np.array([214,226,230])*(1-al);y=255*(1-al)*np.ones(3);cv2.imwrite('/tmp/body.jpg',cv2.resize(np.vstack([x,y]).astype(np.uint8),None,fx=.62,fy=.62,interpolation=3),[1,90])
