"""mila.py: she lights the lamps. python3 mila.py -> /tmp/mila.jpg
She looks to the right. D is a drawing: hip, chest, head, two legs, two arms, and what the coat's doing"""
from zwei import *
MA,MAD,MAF='#F2B430','#A4532E','#2B3560';HAUT,HAUTD='#C98B66','#7E4350';HAAR,HAARD='#2C5A6A','#16283F';STI,STID='#4A5C78','#20264A';HAN,HAND_='#6A4A7E','#30204A';IRIS='#F0A63A';STAB,STABD='#7C86A0','#343A62'
def stiefel(G,x,y,a,s=1.):
    """x,y: the ankle. a: how the toe's turned"""
    P=lambda L:glatt(drehen([(x+u*s,y+v*s)+tuple(r) for u,v,*r in L],a,(x,y)));G.form([(P([(-24,-34,0),(22,-36,0),(26,4),(64,18),(74,40,0),(-30,40,0),(-30,8)]),STI,STID)],dk=[(P([(-40,30),(90,30),(90,60),(-40,60)]),'#141A34')]);G.form([(P([(-30,-46,0),(28,-48,0),(28,-26,0),(-28,-24,0)]),'#5E7290',STID)])
def handschuh(G,x,y,a,art='faust',s=1.,sg=1):
    if art=='weg': return
    P=lambda L:glatt(drehen([(x+u*s,y+v*sg*s)+tuple(r) for u,v,*r in L],a,(x,y)))
    if art=='faust': G.form([(P([(-14,-20,0),(10,-26),(36,-22),(44,-4),(40,16),(18,24),(-12,20,0)]),HAN,HAND_)]);[G.strich(drehen([(x+u*s,y+v0*sg*s),(x+(u+10)*s,y+v1*sg*s)],a,(x,y)),G.lw*.7) for u,v0,v1 in((22,-10,-9),(23,3,3),(18,14,13))]
    elif art=='offen': G.form([(P([(-14,-18,0),(12,-22),(28,-16),(30,10),(12,20),(-12,18,0)]),HAN,HAND_)]+[(schlauch(drehen([(x+u0*s,y+v0*sg*s),(x+u1*s,y+v1*sg*s),(x+u2*s,y+v2*sg*s)],a,(x,y)),[8.5*s,7.6*s,6*s]),HAN,HAND_) for u0,v0,u1,v1,u2,v2 in((22,-14,40,-22,56,-26),(26,-4,46,-6,64,-6),(24,8,42,12,58,16),(4,-18,14,-34,26,-44))])
    elif art=='flach': G.form([(P([(-14,-18,0),(14,-20),(56,-14),(66,-4),(58,8),(16,18),(-12,18,0)]),HAN,HAND_),(schlauch(drehen([(x+4*s,y-14*sg*s),(x+20*s,y-32*sg*s),(x+38*s,y-36*sg*s)],a,(x,y)),[9*s,8*s,6*s]),HAN,HAND_)]);G.strich(drehen([(x+22*s,y-3*sg*s),(x+58*s,y-3*sg*s)],a,(x,y)),G.lw*.6)
    G.form([(P([(-34,-26,0),(-10,-28,0),(-8,26,0),(-32,24,0)]),'#8A66A2',HAND_)])
def laterne_(G,x,y,a,s=1.,an=1.,t=0,ohne_=0):
    """the thing on the end of the pole"""
    c=G.c;c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);g=Zt(c,G.lw/s,G.li,G.tief,G.rand,G.ink,G.nacht)
    if not ohne_:
        if an>.02: z=.94+.06*sin(t*.9);schein(c,0,-52,300*an*z,'#FF9A2E',.40*an);schein(c,0,-52,130*an*z,'#FFD77A',.7*an)
        g.form([(glatt([(-24,-14,0),(24,-14,0),(34,-84,0),(-34,-84,0)]),mix('#3A4468','#FFF3C4',an))],flach=1);an>.3 and g.form([(glatt([(0,-76,0),(13,-46),(9,-26),(0,-20),(-9,-26),(-13,-46)]),'#FFFFFF')],lw=0,flach=1);[g.strich([(u*.72,-14),(u,-84)],g.lw*1.1,spitz=(1,1)) for u in(-12,12)]
        g.form([(glatt([(-42,-82,0),(42,-82,0),(14,-112,0),(-14,-112,0)]),STAB,STABD)]);g.form([(ell(0,-120,10),STAB,STABD)])
    g.form([(glatt([(-30,-16,0),(30,-16,0),(16,8,0),(-16,8,0)]),STAB,STABD)]);c.restore()
def stab(G,A,B_,an=1.,t=0,s=1.,ohne_=0):
    """A: the foot of it, B_: where the lamp's on"""
    a=grad_(atan2(B_[1]-A[1],B_[0]-A[0]))+90;G.form([(schlauch([A,B_],7*s),STAB,STABD)]);[G.form([(schlauch([lerp2(A,B_,u),lerp2(A,B_,u+.03)],10*s),'#C9A24A','#6E4A3A')]) for u in(.02,.40,.93)];laterne_(G,*B_,a,s,an,t,ohne_)
grad_=math.degrees
def lerp2(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def auge_m(G,x,y,w,h,px,py,g,sg):
    """an almond. sg: which side"""
    o=dict(ruhig=(.30,.04),wut=(.44,.30),staun=(-.06,-.10),angst=(-.02,-.22),weich=(.24,-.14),grins=(.40,.02),zu=(1,0),froh=(1,1)).get(g,(.2,0))
    if g in('zu','froh'): k=-1 if g=='froh' else 1;G.strich([(x-w*.9,y+2),(x,y+k*h*.42),(x+w*.9,y+2)],G.lw*1.7,spitz=(.4,.4));return
    P=glatt([(x-w,y+h*.10,0),(x-w*.45,y-h*.92),(x+w*.45,y-h*.96),(x+w,y-h*.12,0),(x+w*.55,y+h*.80),(x-w*.4,y+h*.86)]);c=G.c;G.form([(P,'#FFFFFF')],lw=G.lw*.8,flach=1);c.save();c.clipPath(P,skia.ClipOp.kIntersect,True);r=h*(.60 if g not in('staun','angst') else .44);X,Y=x+px*w*.42,y+py*h*.34;G.f(ell(X,Y,r*.92,r*1.1),IRIS);G.f(ell(X,Y,r*.48,r*.62),G.ink);G.f(ell(X-r*.34,Y-r*.42,r*.24),'#FFFFFF');yy=y-h+2*h*max(0,o[0]);d=w*o[1]*1.3*sg;G.f(pfad([(x-w*1.4,y-h*2),(x+w*1.4,y-h*2),(x+w*1.4,yy-d),(x-w*1.4,yy+d)]),HAUTD);c.restore()
    G.strich([(x-w*1.04,max(y+h*.10,yy+d) if o[0]>.1 else y+h*.1),(x-w*.4,max(y-h*.92,yy+d*.4)),(x+w*.45,max(y-h*.96,yy-d*.4)),(x+w*1.05,max(y-h*.16,yy-d))],G.lw*1.9,spitz=(.5,.5))
def kopf_m(G,x,y,a=0.,g='ruhig',px=.2,py=0.,s=1.,wind=0.,t=0,kap=1,hinten=0,**_):
    """three quarters, to the right. kap: the hood's up"""
    c=G.c;c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G=Zt(c,G.lw/s,G.li,G.tief,G.rand,G.ink,G.nacht);w=wind
    if hinten:
        G.form([(glatt([(-78,64,0),(-92,-10),(-70,-86),(-14-20*w,-128,0),(48,-92),(84,-14),(74,62,0),(0,84)]),MA,MAD)],dk=[(glatt([(10,-120),(60,-80),(100,0),(90,80),(20,90),(44,0)]),MAD)]);G.strich([(-14-20*w,-124),(-2,-40),(-4,60)],G.lw*.9);c.restore();return
    if kap: G.form([(glatt([(-86,70,0),(-104,4),(-92,-66),(-60-34*w,-126-10*w,0),(6,-116),(66,-86),(82,-30),(60,40),(10,86)]),MA,MAD)],dk=[(glatt([(-60,-110),(-100,-40),(-100,60),(-60,90),(-64,0)]),MAD)] if G.li[0]>0 else [])
    G.form([(glatt([(-40,-60),(20,-76),(66,-44),(70,0),(58,40),(26,76,0),(2,80),(-34,48),(-52,0)]),HAUT,HAUTD)],dk=[(glatt([(-60,-80),(80,-90),(76,-34),(20,-26),(-10,-36),(-24,10),(-20,60),(10,90),(-60,70)]),HAUTD)] if kap else [])
    e=dict(ruhig=(18,15),wut=(19,14),staun=(20,21),angst=(20,20),weich=(19,17),grins=(18,14),zu=(18,12),froh=(18,14)).get(g,(18,15));auge_m(G,-4,2,*e,px,py,g,-1);auge_m(G,48,0,e[0]*.78,e[1],px,py,g,1)
    b=dict(ruhig=(0,0),wut=(12,-15),staun=(-17,2),angst=(-13,13),weich=(-6,6),grins=(2,-4),zu=(0,0),froh=(-9,2)).get(g,(0,0));G.strich([(-32,-22+b[0]*.6-b[1]*.5),(-8,-30+b[0]),(18,-24+b[0]-b[1]*-.5*-1)],G.lw*2.5,HAARD,(.4,.9));G.strich([(34,-24+b[0]+b[1]*-.5),(50,-28+b[0]),(68,-18+b[0]*.6-b[1]*-.4)],G.lw*2.3,HAARD,(.9,.4))
    G.strich([(33,8),(40,24),(30,28)],G.lw*.95)
    if g=='ruhig': G.strich([(12,50),(30,52),(46,48)],G.lw*1.1)
    elif g=='wut': G.form([(glatt([(6,46,0),(30,42),(54,42,0),(50,58),(28,64),(10,58)]),'#F6EEE0')],lw=G.lw*.9,flach=1);G.strich([(8,52),(30,53),(52,50)],G.lw*.7);[G.strich([(u,44),(u,60)],G.lw*.55) for u in(20,32,43)]
    elif g in('staun','angst'): G.form([(glatt([(18,42),(32,38),(44,46),(42,62),(28,68),(16,58)]),'#4A1C34')],lw=G.lw*.9,flach=1)
    elif g=='weich': G.strich([(8,46),(26,56),(50,44)],G.lw*1.1);G.strich([(20,66),(32,65)],G.lw*.7)
    elif g in('grins','froh'): G.form([(glatt([(2,44,0),(28,50),(56,38,0),(46,60),(24,66)]),'#F6EEE0')],lw=G.lw*.9,flach=1)
    z=8*sin(t*.5)*w;G.form([(glatt([(-46,-34,0),(-40,-74),(10,-92),(58,-76),(76,-34,0),(56,-46),(48,-22,0),(30,-48),(18,-18,0),(0,-46),(-14,-12,0),(-26,-42)]),HAAR,HAARD)],dk=[(glatt([(-50,-100),(90,-110),(80,-60),(20,-66),(-44,-40)]),HAARD)] if kap else [])
    if kap: P=bogen([(4,84),(-46,56),(-62,4),(-48,-62),(-4,-92),(50,-86),(80,-40)],8);G.strich([tuple(p) for p in P],G.lw*5.2,MA if G.li[0]<0 else MAD,(1,.6));G.strich([tuple(p) for p in P],G.lw*.9)
    c.restore()
D0=dict(hu=(0,-250),br=(6,-390),ko=(16,-484,0),bl=[(-30,-130),(-40,-40)],br_=[(34,-130),(44,-40)],fl=0,fr=0,al=[(-70,-320),(-60,-230)],ar=[(76,-320),(90,-236)],hl='faust',hr='faust',hal=90,har=80,wind=0.,saum=(-96,92,-168))
def mila(c,x,y,s,D={},g='ruhig',lw=3.4,fl=0,t=0,li=(-.62,-.78),rand=None,st=None,an=1.,vor=None,nacht_=0.,kap=1,ohne_=0,hinten=0,schatten_=1,**k):
    """st: (foot, lamp) of the pole, in her own coordinates; it runs through her right hand. saum: hem left, right, height"""
    D={**D0,**D};a_=t*.15                                              # nobody stands still, not even when they do
    if hinten or D['wind']<.9: D['br']=(D['br'][0]+1.5*sin(a_),D['br'][1]+3.*sin(a_));D['ko']=(D['ko'][0]+2.*sin(a_-.4),D['ko'][1]+4.5*sin(a_-.4),D['ko'][2]+1.2*sin(a_*.5))
    if g in('ruhig','weich','wut') and (t+23)%62<4: g='zu'
    c.save();c.translate(x,y);schatten_ and c.drawOval(skia.Rect.MakeLTRB(-150*s,-16*s,150*s,16*s),skia.Paint(AntiAlias=True,Color=col('#05050F',.45)))
    if fl: c.scale(-1,1);li=(-li[0],li[1])
    c.scale(s,s);G=Zt(c,lw/s,li,.30,rand,nacht=nacht_);H,B,(kx,ky,ka)=D['hu'],D['br'],D['ko'];d=np.array(B,float)-np.array(H,float);d/=hypot(*d);n=np.array([-d[1],d[0]]);w=D['wind'];S=lambda u,v:tuple(np.array(B,float)+d*u+n*v)
    def bein(q,a,vorn):
        h=(H[0]+(16 if vorn else -16),H[1]+6);G.form([(schlauch([h]+list(q),[31,27,23],(1,0)),MAF if vorn else '#1E2548','#141836')]);stiefel(G,*q[-1],a)
    def arm_(q,h,ha,vorn):
        p=S(-14,(36 if vorn else -36)*-1);r=[27,25,21] if vorn else [24,23,20];G.form([(schlauch([p]+list(q),r,(1,0)),MA if vorn else mix(MA,MAD,.55),MAD)],offen=[(p[0]-d[0]*10,p[1]-d[1]*10,30)] if vorn else None);e=q[-1];handschuh(G,e[0],e[1],ha,h,1.12,1 if vorn else -1)
    arm_(D['al'],D['hl'],D['hal'],0);bein(D['bl'],D['fl'],0);bein(D['br_'],D['fr'],1)
    a,b,h=D['saum'];z=10*sin(t*.55);q_=7*sin(a_-1.1);hem=[(H[0]+a+w*70+q_,h+w*-36+z*w,0),(H[0]+a*.5+w*50+q_*.8,h+20+w*-20),(H[0]+w*26+q_*.5,h+8-z*w,0),(H[0]+b*.5+w*10+q_*.8,h+24),(H[0]+b+q_,h+6,0)]
    if w>.3: hem=[(H[0]+a-w*130,h-w*60+z,0),(H[0]+a*.8-w*50,h+10-w*16),(H[0]+a*.3-w*70,h+26-z*.6,0),(H[0]+b*.4,h+16),(H[0]+b,h+4,0)]
    G.form([(glatt([S(16,30),S(-10,50),tuple(np.array(H)+n*-56+d*20) if 0 else S(-90,54)]+hem[::-1]+[S(-90,-56),S(-10,-52),S(18,-30)]),MA,MAD)],dk=[(pfad([S(-150,-80),S(-150,80),S(-132,80),S(-132,-80)]),'#5A3148')]);G.strich([S(6,8),S(-60,12),(H[0]+b*.2,h+6)],G.lw*.9);[G.form([(ell(*S(-u,-8),6),'#5A3148')],lw=0,flach=1) for u in(26,66,106)]
    G.form([(glatt([S(26,-44),S(4,-58),S(-16,-30),S(-22,4),S(-10,48),S(14,52),S(30,30)]),mix(MA,'#FFFFFF',.10),MAD)])
    vor and vor(G)
    if not D.get('stv'): st and stab(G,*st,an,t,1.,ohne_)
    kopf_m(G,kx,ky,ka,g,wind=w,t=t,kap=kap,hinten=hinten,**k)
    if D.get('stv'): st and stab(G,*st,an,t,1.,ohne_)
    arm_(D['ar'],D['hr'],D['har'],1);c.restore()
if __name__=='__main__':
    def f(c):
        c.drawPaint(skia.Paint(Color=col('#1A2350')));mila(c,200,1040,1.1,st=((92,-20),(92,-560)));mila(c,560,1040,1.1,dict(hu=(-10,-200),br=(50,-320),ko=(84,-404,8),bl=[(-90,-130),(-160,-40)],br_=[(80,-150),(90,-40)],fl=-10,al=[(-40,-250),(10,-190)],ar=[(120,-300),(190,-330)],har=-20,wind=1.),'wut',st=((60,-260),(420,-420)));mila(c,1080,1040,1.1,dict(wind=.6),'staun',st=((92,-20),(92,-560)),an=0.)
        G=Zt(c,3.4);[kopf_m(G,1400+(i%3)*200,180+(i//3)*230,0,g,s=1.1) for i,g in enumerate(('ruhig','wut','staun','angst','weich','grins','zu','froh'))];kopf_m(G,1400,860,0,hinten=1,s=1.1);[handschuh(G,1600+i*110,860,0,a,1.4) for i,a in enumerate(('faust','offen','flach'))]
    cv2.imwrite('/tmp/mila.jpg',bild(f)[...,::-1])
