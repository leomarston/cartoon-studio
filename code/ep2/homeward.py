"""Episode 2, "The Cord". Scene H, the map (beat 12). By B. Acted, not cycled. python3 homeward.py h1:0-44 ... -> /tmp/acts_h1.jpg
They have been leaving a line behind them all morning. It leads home"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from rooms import *
BARE='#CFC4DC'
def under3(): return Cam((1080,120,-1500),(1500,250,-700),1010,-3)
def rad_(c,cam3):
    """the radiator from below: a row of large iron legs, warm and dark"""
    P=Pen(c,9.);c.drawRect(skia.Rect(-10,-10,1930,1100),fillp('#1A1017',.38))
    for i in range(6): x=-120+i*420;P.shape([(x,-40,0),(x+300,-40,0),(x+300,200),(x+262,300),(x+150,330),(x+38,300),(x,200)],'#8E9294');P.fill([(x+190,-40,0),(x+300,-40,0),(x+300,200),(x+262,300),(x+190,322)],'#6A6E74')
    P.shape([(-40,238,0),(1960,238,0),(1960,286,0),(-40,286,0)],'#7E8286')
def tache(c,X,Y,S,b,w=6.,drop_=0.,rot=0.):
    """a bit of him, in the wrong place. It suits him"""
    t=b.get('turn',0.) or 0.;x=X+26*t*S;y=Y-101*S*b.get('sy',1.)+drop_;c.save();c.translate(x,y);c.rotate(rot);c.scale(S*(1-.14*abs(t)),S);P=Pen(c,w/S)
    P.shape([(0,-7),(14,-13),(34,-12),(50,-3),(66,-10,0),(60,8),(70,16,0),(46,15),(26,12),(10,6),(0,3),(-10,6),(-26,12),(-46,15),(-70,16,0),(-60,8),(-66,-10,0),(-50,-3),(-34,-12),(-14,-13)],FU);[P.line([(sg*16,-4),(sg*34,-2),(sg*48,5)],w/S*.8,(.2,.4)) for sg in(-1,1)];c.restore()
def h1(v):
    """v 0..60. Under the radiator. Breathe. He puts the small one in order, hair by hair. Then he looks at himself. One bit of him hangs on the pipe. He puts it on. It's the wrong place. It stays"""
    cam3=under3();fr,c=low3(cam3,things=(('pot',2620,-340,1.),));rad_(c,cam3);w=8.5;X,Y,S=760.,1010.,2.35;hv=(v//5)%2 if v<20 else 0
    b=step(v,[(0,dict(look=(.3,0.),mouth='o',m=.9,eye=(.9,.9),sy=.97+.05*hv,earN=(-1.2,.9,1.),earF=(1.1,.9,1.))),(20,dict(look=(.95,.45),turn=.7,mouth='flat',eye=(1.,1.),earN=(-.7,.6,1.),earF=(.5,.6,1.),hF=(178,-70,'open',.2),eF=.2)),(26,dict(look=(.95,.45),turn=.7,mouth='flat',eye=(1.,1.),earN=(-.7,.6,1.),earF=(.5,.6,1.),hF=(176,-98,'flat',.1),eF=.2)),
        (30,dict(look=(-.8,.75),turn=-.6,mouth='flat',eye=(1.15,1.15),pup=.7,earN=(-.9,.8,1.),earF=(.4,.6,1.))),(38,dict(look=(-.7,-.95),turn=-.5,mouth='flat',eye=(1.1,1.1),earN=(-.3,.2,1.05),earF=(.3,.2,1.05),hN=(-128,-300,'fist',-.2),eN=.0)),(43,dict(look=(-.2,.8),turn=-.2,mouth='flat',eye=(1.,1.),hN=(-22,-96,'fist',.6),eN=.5,over='N',earN=(-.9,.4,1.),earF=(.3,.3,1.05))),(47,dict(look=(0.,-.6),turn=0.,mouth='smile',eye=(1.05,1.05),earN=(-.5,.4,1.),earF=(.4,.4,1.))),(54,dict(look=(.0,.0),turn=0.,mouth='smile',eye=(1.,1.),earN=(-.5,.4,1.),earF=(.4,.4,1.)))])
    c.drawPath(topath(ellp(X+16,Y+6,250,24,24)),fillp('#120A12',.5));fl(c,X,Y,S,1,w,sh=False,**{**dict(turn=0.,stance=0.,hN=(-100,-34,'rest',.2),hF=(100,-34,'rest',-.2)),**b});
    tf=lambda x,y,a,k=1.:(c.save(),c.translate(x,y),c.rotate(a),c.scale(k,k),Pen(c,w/k).shape([(-40,22),(-52,-10,0),(-24,-22),(-16,-64,0),(6,-28),(34,-52,0),(34,-14),(60,6,0),(30,24)],FU),c.restore())
    if v<40: tf(X-300,276,170,.95)                               # it hangs on the pipe
    elif v<43: tf(X-128*S,Y-300*S,150,1.)
    elif v>=47: tache(c,X,Y,S,b,w,0.,(-9,6,0)[min(2,(v-47)//2)])                             # under the nose. So
    # the small one: everything on it stands off
    mx,my=1290.,1010.;n=0 if v<20 else 1 if v<26 else 2;c.drawPath(topath(ellp(mx,my+4,120,14,20)),fillp('#120A12',.5));st=(1.5,1.3,.8)[0]
    if n<2: P=Pen(c,7.);[P.shape([(mx+cos(a)*70,my-128+sin(a)*74,0),(mx+cos(a+.12)*(150+20*hs(i,3)),my-128+sin(a+.12)*(150+20*hs(i,4)),0),(mx+cos(a+.24)*70,my-128+sin(a+.24)*74,0)],FU) for i,a in enumerate(np.linspace(-pi*1.12,pi*.12,(12,7)[n]))]
    mo(c,mx,my,3.1,-1,7.,sh=False,eye=(.5,.5) if v<20 else (.05,.05) if v<30 else (1.,1.),look=(-.6,-.5),tuft=(0.,.0,1.35) if v<26 else (.3,.6,1.),sy=(1.+.06*hv) if v<20 else .9 if 26<=v<29 else 1.,hN=(-30,-20),hF=(32,-20))
    if 47<=v<50: [dash(c,X+g*190,Y-100*S,X+g*260,Y-104*S+20*k,9,'#FFF1D0') for g in(-1,1) for k in(-1,1)]
    vignette(c,WARM,.75);return fr.arr()
def h2(v):
    """v 0..44. His face. The hum comes nearer. Left: clean. Right: clean. There's nowhere left to be dust"""
    cam3=Cam((1300,140,-1200),(1500,260,-700),1010,2);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));c.drawRect(skia.Rect(-10,-10,1930,1100),fillp('#1A1017',.34));X,Y,S=960.,1420.,5.2;w=11.;k=step(v,[(0,0),(6,1),(14,2),(24,3),(34,4)]);j=hum(v,1.+1.2*k)
    b=[dict(look=(0.,0.),mouth='smile',m=.8,eye=(1.,1.),turn=0.),dict(look=(0.,-.2),mouth='flat',eye=(1.2,1.2),pup=.7,turn=0.,earN=(-.1,.0,1.14),earF=(.1,.0,1.14)),dict(look=(-1.,.1),mouth='flat',eye=(1.2,1.2),pup=.65,turn=-.6,earN=(-.6,.1,1.1),earF=(-.1,.1,1.1)),dict(look=(1.,.1),mouth='flat',eye=(1.2,1.2),pup=.6,turn=.6,earN=(.1,.1,1.1),earF=(.6,.1,1.1)),dict(look=(0.,.1),mouth='gulp',m=1.4,eye=(1.25,1.25),pup=.5,turn=0.,sy=.96,earN=(-.9,.8,1.),earF=(.9,.8,1.))][k]
    fl(c,X+j*.4,Y,S,1,w,sh=False,**{**dict(turn=0.,stance=0.,earN=(-.5,.4,1.),earF=(.4,.4,1.),hN=(-104,-20,'rest',.2),hF=(104,-20,'rest',-.2)),**b})
    tache(c,X+j*.4,Y,S,b,w)
    # in the whites of his eyes: how clean it is
    if k in(2,3): xx=X+(-1 if k==2 else 1)*640;q=(.3,1.,.7,.4)[min(3,(v-(14 if k==2 else 24))//2)];[dash(c,xx,520,xx+cos(g)*(170 if i%2==0 else 74)*q,520+sin(g)*(170 if i%2==0 else 74)*q,18*q,'#FFFFFF') for i,g in enumerate(np.linspace(0,2*pi,9)[:-1])]
    if v>=6: [Pen(c,6.).stroke(np.array([(1920-60*i-10*((v//2)%2),380+90*i),(1860-60*i-10*((v//2)%2),380+90*i)],float),7.,False,(.2,.2),col='#FFF1D8') for i in range(3)]
    vignette(c,WARM,.8);return fr.arr()
LINE_=[(470,560),(640,640),(820,590),(930,720),(1080,800),(1240,730),(1330,560),(1290,400),(1420,300),(1600,330),(1730,460),(1700,640),(1810,760),(1990,800)]
def h3(v):
    """v 0..60. From the ceiling. A large, bright, empty room. And right through the middle of it one single line of lint. They have left it themselves"""
    fr,c=topfloor();c.save();z=step(v,[(0,1.)]);P=Pen(c,7.)
    # the rug, the leg of the table, the edge of the sofa with its fringe
    P.shape([(980,440,0),(1560,410,0),(1590,900,0),(1010,930,0)],'#8E3D46');P.shape([(1016,474,0),(1528,446,0),(1552,868,0),(1044,896,0)],'#A35A58');[P.line([(1070+i*90,486-i*3),(1090+i*90,874-i*3)],5.,(0,0),'#8E3D46') for i in range(5)]
    c.drawPath(topath(ellp(860,680,52,44,20)),fillp('#3A1D14',.4));P.shape(ell(846,664,40,40,n=18),'#7A4E38');P.shape(ell(846,664,20,20,n=12),'#A06A4E')
    X=cr(LINE_,False,14);n=len(X);u=step(v,[(0,.0)]) if v<10 else min(1.,((v//2*2)-10)/34.);m=int(n*u)
    c.drawPath(topath(np.array([(1760,-10),(1930,-10),(1930,1090),(1800,1090)],float)),fillp('#3A1D14',.4));P.shape([(1800,-40,0),(1960,-40,0),(1960,1120,0),(1830,1120,0)],'#A33B3C');[P.shape([(1786+i*2.8,20+i*100,0),(1788+i*2.8,96+i*100,0),(1738+i*2.8,66+i*100,0)],('#C98A4A','#B87A3E')[i%2]) for i in range(11)]
    # the line. Lint, crumbs of him; and as far as our eyes have followed it, it's lit
    for i in range(0,n,3):
        x,y=X[i];lit=i<=m and v>=10;h=hs(i,3);x+=16*(h-.5);y+=16*(hs(i,4)-.5)
        if lit: c.drawPath(topath(ellp(x,y,20,20,12)),fillp('#FFF1D0',.55))
        lintbit(c,x,y,10+7*h+(3 if lit else 0),6*h,4.,i)
    if v>=10 and m<n-1: x,y=X[m];[dash(c,x+cos(a)*34,y+sin(a)*34,x+cos(a)*70,y+sin(a)*70,8,'#FFF1D0') for a in np.linspace(.3,2*pi+.3,7)[:-1]]
    # he stands at one end of it
    k=.80;hx,hy=60.+hum(v,2.),556.;R_=lambda L:[(hx+a*k,hy+b*k,*r) for a,b,*r in L];Pen(c,5.).stroke(np.array([(-60,hy+10),(hx-20,hy+4)]),20.,False);Q=Pen(c,6.);Q.shape(R_([(150,-200),(260,-214),(410,-120),(440,0),(410,120),(260,214),(150,200)]),'#2B2533');Q.shape(R_([(150,-160),(260,-176),(386,-96),(408,0),(386,96),(260,176),(150,160)]),'#1E0A12');CD.hoodtop(c,hx,hy,k,7.)
    for sg in(-1,1): r=84 if sg<0 else 74;Q.shape(ell(hx+60*k,hy+sg*88*k,r*k*1.05,r*k*1.03,n=20),'#7B7486');Q.shape(ell(hx+60*k,hy+sg*88*k,(r-13)*k,(r-15)*k,n=20),'#F2C73E')
    if v>=46: x,y=1770.,800.;q=(.4,1.,.7,.9,.5,.3,.2)[min(6,(v-46)//2)];[dash(c,x,y,x+cos(g)*(150 if i%2==0 else 66)*q,y+sin(g)*(150 if i%2==0 else 66)*q,15*q,'#FFFFFF') for i,g in enumerate(np.linspace(0,2*pi,9)[:-1])]              # behind the fringe something small glitters
    c.restore();vignette(c,WARM,.6);return fr.arr()
def h4(v):
    """v 0..24. The lamp, very near. Empty. In the glass the line. It doesn't think about it. It simply starts at the beginning"""
    fr=Frame('#4E6270');c=fr.c;j=hum(v,3.);c.save();c.translate(j,j*.4);lampbg(c);P=Pen(c,12.,None,2);X=P.shape([(560,1100,0),(500,500),(660,170),(850,70),(1000,50),(1180,90),(1380,220),(1500,540),(1440,1100,0)],'#8F3B3F');P.fill([(1040,1140,0),(1180,700),(1140,160),(1380,240),(1500,700),(1460,1140,0)],'#6C2A31',.8,X);P.stroke(X,None,True);lampfoot(c);lamps(c,[(610,470,300,1.,0.,None),(1330,500,232,1.,0.,None)])
    u=step(v,[(0,.25),(4,.5),(8,.75),(12,1.)])
    for x,y,r in((610,470,300),(1330,500,232)):
        k=r/300.;c.save();c.clipPath(topath(np.array(ell(x,y,r*.96,r*.96,n=40),float)),doAntiAlias=True);L=cr([(x-60*k,y+290*k),(x+30*k,y+210*k),(x-70*k,y+150*k),(x+70*k,y+96*k),(x+20*k,y+50*k),(x+110*k,y+20*k)],False,10);[c.drawPath(topath(ellp(q[0]+6*k*sin(i*3.),q[1],(17-.20*i)*k,(12-.15*i)*k,10)),fillp('#6B4A7E',.75)) for i,q in enumerate(L[:int(len(L)*u)]) if i%3==0];u>=1. and c.drawPath(topath(ellp(x+122*k,y+12*k,26*k,18*k,12)),fillp('#A33B3C',.8));c.restore()
    c.restore();vignette(c,WARM,.55);return fr.arr()
def h5(v):
    """v 0..34. He has seen it too. He doesn't look at the monster. He looks where the line goes"""
    cam3=under3();fr,c=low3(cam3,things=(('pot',2620,-340,1.),));rad_(c,cam3);X,Y,S=900.,1150.,3.1;w=9.
    b=step(v,[(0,dict(look=(-.9,.5),turn=-.5,mouth='o',m=.6,eye=(1.2,1.2),pup=.6,earN=(-.5,.1,1.1),earF=(.2,.1,1.1))),(8,dict(look=(0.,.85),turn=0.,mouth='o',m=.6,eye=(1.2,1.2),pup=.6,earN=(-.4,.1,1.1),earF=(.4,.1,1.1))),(14,dict(look=(.95,.25),turn=.6,mouth='o',m=.7,eye=(1.25,1.25),pup=.55,earN=(-.1,.0,1.14),earF=(.5,.0,1.14))),(20,dict(look=(.95,.0),turn=.7,mouth='scream',m=.8,eye=(1.35,1.35),pup=.42,sy=1.06,sx=.97,earN=(-.05,-.1,1.18),earF=(.15,-.1,1.18),hN=(-120,-150,'open',-.3),hF=(130,-150,'open',.3)))])
    # the line runs right under his feet
    for i in range(26): x=-40+i*80;y=1010+34*sin(i*.7)-.02*x;lintbit(c,x,y,17+9*hs(i,3),i*1.3,5.,i)
    c.drawPath(topath(ellp(X+16,Y-6,300,26,24)),fillp('#120A12',.5));fl(c,X,Y,S,1,w,sh=False,**{**dict(turn=0.,stance=0.,hN=(-100,-34,'rest',.2),hF=(100,-34,'rest',-.2)),**b})
    if v<20: tache(c,X,Y,S,b,w)
    elif v<30: u=(v-20)//2;tache(c,X+70*u,Y,S,dict(b,turn=0.),w,(-40,20,150,330,560)[u],34*u)          # and there it goes
    mo(c,1500,1060,3.3,-1,7.,sh=False,eye=(1.1,1.1),look=(-.8,.2) if v<20 else (.8,0.),tuft=(.3,.6,1.) if v<20 else (-.1,.0,1.35),hN=(-30,-20),hF=(32,-20))
    if 20<=v<24: hits(c,X,Y-250*S,150,230,(-2.5,-2.,-1.2,-.6),12)
    vignette(c,WARM,.7);return fr.arr()
def h6(v):
    """v 0..44. Far away the hood begins to eat the line, like somebody with a noodle. Near: two who look at each other. One of them is off already. Then nobody. Then a cap. Then a very long arm comes back for it"""
    cam3=Cam((1700,120,-2100),(300,240,-1000),1050,2);fr,c=low3(cam3,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25)));ad=(v//2)*24.;s=.62+.012*(v//2);fx,fy=430+ad*.35,640.+ad*.05
    for i in range(34):
        x=fx+20+i*46;y=fy+66*s+ (i*46)*.27+16*sin(i*.8);k=.5+i*.028
        if x<1990: lintbit(c,x,y-(18*(i<3)),(12+7*hs(i,3))*k*1.4,i*1.3+v*.2*(i<4),4.,i)
    c.drawPath(topath(ellp(fx,fy+70*s,330*s,34*s,26)),fillp('#3A1D14',.5));faceM(c,fx,fy+30*s,s,v,op=(-.12,.05)[(v//4)%2],wob=2.)
    if v<14:                                                     # near
        q=v<8;x=1240.;c.drawPath(topath(ellp(x+10,1066,210,20,24)),fillp('#3A1D14',.45));fl(c,x,1060,2.0,1,7.5,sh=False,turn=.6 if q else -.3,look=(.95,.5) if q else (0.,0.),mouth='flat',eye=(1.15,1.15),pup=.7,earN=(-.4,.2,1.08),earF=(.4,.2,1.08),hN=(-100,-34,'rest',.2),hF=(100,-34,'rest',-.2))
        if v<10: mo(c,1600,1066,2.5,-1,7.,sh=False,eye=(1.1,1.1),look=(.7,-.6),tuft=(.0,.2,1.25),hN=(-30,-20),hF=(32,-20))
        elif v<12: dash(c,1560,1000,2000,960,60,FU,.9)
        if v>=10: [puffy(c,1580+60*i,1050,46-10*i,(v-10)/8.,i,w=6.) for i in range(2)]
    elif v<16: [dash(c,1100+60*i,900+50*i,2000,880+50*i,52-10*i,(FU,LI,FU)[i],.9) for i in range(3)]
    if 14<=v<24: [puffy(c,1180+90*i-6*(v-14),1050,66-12*i,(v-14)/10.,i,w=6.) for i in range(3)]
    cy=step(v,[(14,770.),(16,744.),(18,740.),(26,744.),(28,790.),(30,None)])if v>=14 else None
    if cy: c.save();c.translate(1240,cy);c.rotate(step(v,[(0,0),(18,-4),(22,4),(26,0)]));c.scale(3.0,3.0);__import__('morning').botcap(c,0,0,0,1.,2.6);c.restore()
    a=step(v,[(0,None),(24,1700.),(26,1420.),(28,1280.),(32,1500.),(34,None)])
    if a:
        P=Pen(c,8.);P.tube([(2060,820),(1800,900 if v<30 else 840),(a+40,790)],(70,60,58),FU,ends=(False,False));hand(P,a,790,pi+.1,'open' if v<28 else 'fist',1,4.4,FU)
        if v>=30: c.save();c.translate(a-20,800);c.rotate(40);c.scale(3.0,3.0);__import__('morning').botcap(c,0,0,0,1.,2.6);c.restore()
    if 34<=v<36: [dash(c,1500+60*i,760+40*i,2000,740+40*i,40-8*i,(FU,'#3F86B5')[i],.9) for i in range(2)]
    vignette(c,WARM,.6);return fr.arr()
SHOTS=[('h1',60),('h2',44),('h3',60),('h4',24),('h5',34),('h6',44)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
