"""Episode 2, "The Cord": the board. One drawing for each beat, nothing moves yet.
python3 cord.py 3 7 12 -> pic/03.png ...   python3 cord.py all -> all of them and all.jpg"""
import sys,os;sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ep1'),os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','chase2')]
from dawn import *
import chase as CH,cv2,human as HU,morning as MO
from chase import mon,HD,crumbck
from morning import dayend
from night import _LT as _LT_
import fluff2 as _f
from vrumm2 import GU,GUL,GUD,EN,END,LA,RU,RUL
G_=962.;DAY=lambda:None
# ---------------------------------------------------------------- the three of them
def fl(c,x,y,s=1.15,flip=1,w=4.8,ck=True,sh=True,far=None,**k):
    """Fluff as he is since yesterday: one ear sewn on again with yellow thread, a button made of biscuit"""
    b=dict(earN=(-.30,.45,1.),earF=(.62,.55,.97),btn=0,thread=.4,hide='',sx=1.);b.update(k);up=b.get('up',0.);sh and shadow(c,x-6*flip,y+2,128*s,14*s,'#1A1017',.45*(1-min(.6,up/300.)))
    fluff(c,x,y,s,w,flip,seed=2,**b);sy=b.get('sy',1.)
    if not b.get('rot') and b.get('turn') is None and 'e' not in b['hide']:
        c.save();c.translate(x,0);c.scale(flip,1);c.translate(-x,0);sewn_(c,x,y-up*s,s,w,sy,b['earF'][0]);c.restore()
    if ck and b.get('turn') is None and not b.get('rot'): cookiebtn(c,x-34*s*flip,y-(104+up)*s*sy,20*s,.05,w*.9,0.,.25)
def sewn_(c,x,y,s,w,sy,a):
    c.save();c.translate(x,y);c.scale(s,s);P=Pen(c,w/s,None,2);bx,by=33.,-196.*sy;an=a-pi/2;ex,ey=bx+cos(an)*20,by+sin(an)*20;nx,ny=-sin(an),cos(an)
    for i in range(5):
        u=-20+10*i;q=3 if i%2 else -3;p0=(ex+nx*u-cos(an)*8,ey+ny*u-sin(an)*8);p1=(ex+nx*(u+q)+cos(an)*9,ey+ny*(u+q)+sin(an)*9);P.stroke(np.array([p0,p1]),4.6+w/s*.9,False);P.stroke(np.array([p0,p1]),4.2,False,col='#D9AE57')
    c.restore()
def mo(c,x,y,s=1.24,flip=1,w=4.6,sh=True,**k): up=k.get('up',0.);sh and shadow(c,x+3,y+1,46*s,7,'#1A1017',.45);mote(c,x,y,s,w,flip,seed=2,**k)
def room(cam,house=None): fr=Frame('#000000');fr.world(cam);(house or HD).back(fr.c,cam);return fr,fr.c
def rend(fr,cam,a=.5): HD.air(fr.c,cam,20,.6);fr.end();vignette(fr.c,WARM,a);return fr.arr()
EMPTY=dict(pup=0.,lid=(0,0),lida=(0,0),look=(0,0),low=0.,snarl=0.)                       # when the cord is tight: lamps, nothing in them
TIGHT=[(-430,-440),(-900,-520),(-1500,-620),(-2600,-800)]
def croc(c,x,y=G_,s=1.18,flip=1,w=4.9,taut=False,**k):
    t=k.pop('t',20);k.setdefault('hd','34')
    if taut: k={'tail':TIGHT,'pole':-.22,**EMPTY,**k}
    return mon(c,x,y,s,flip,t,w=w,**k)
def cable(c,L,w=11.): X=cr(L,False);P=Pen(c,4.8);P.stroke(X,w+8,False);P.stroke(X,w,False,col='#4B4757')
def ticks(c,x,y,r0,r1,a0,a1,n=5,w=6.,col='#FFF4DC'): [dash(c,x+r0*cos(a),y+r0*sin(a),x+r1*cos(a),y+r1*sin(a),w,col,.95) for a in np.linspace(a0,a1,n)]
def bitsin(c,A,B,n=16,seed=1,sp=90):
    """lint on its way: from A into B"""
    for i in range(n): u=hs(i,seed);x=A[0]+(B[0]-A[0])*u+sp*(hs(i,seed+1)-.5)*(1-u);y=A[1]+(B[1]-A[1])*u**1.3+sp*.7*(hs(i,seed+2)-.5)*(1-u);lintbit(c,x,y,(9+9*hs(i,seed+3)),6*hs(i,seed+4),3.4,i)
def hall_(c,x,y,s,**k): HU.slippers(c,x,y,s,w=5.,sh='#3A2018',**k)
D=[]
def pic(f): D.append(f);return f
# ---------------------------------------------------------------- the board
@pic
def morning_():
    """1 he hangs up a new find. it hangs beside it"""
    cam=(720,560,1.55);w=lwz(cam);fr,c,PL=den(30,cam,things=ALL,cap_=False);y=FYM
    outline(c,'cap',*CAPX,0,1.10);fl(c,760,y,1.15,-1,w,look=(.8,-.9),mouth='smile',hN=(-120,-262,'fist',-.2),eN=-.6,hF=(104,-40,'rest',0.),earN=(-.75,.6,1.),earF=(.55,.6,1.));P=Pen(c,w);cork_(c,760+128*1.15,y-306*1.15,-.2,1.05,w)
    x,yy=1010,452;P.shape(ellp(x,yy-8,7,7,8),'#A9A59A');mo(c,x+4,yy+96,1.24,-1,w,sh=False,tuft=(.02,.0,1.35),look=(-.7,.4),eye=(.1,.1),hN=(-34,-14),hF=(36,-14),fN=(-13,6),fF=(17,5))
    fr.end();vignette(c,WARM,.5);return fr.arr()
@pic
def knock():
    """2 three knocks. one lamp"""
    cam=(-690,600,1.55);w=lwz(cam);fr,c=gappic(0,cam,(1,0),(.9,.75),(.12,0));x=-905;mo(c,x,G_-90,1.6,-1,w,hF=(44,-62),hN=(-26,-20),look=(.7,-.5),tuft=(.1,.5,1.1));ticks(c,x-86,G_-196,18,48,-2.6,-1.0,4,5)
    fl(c,-600,G_-30,1.15,-1,w,look=(.9,-.35),mouth='smile',hN=(-96,-36,'rest',.2));return dayend(fr,cam,20)
@pic
def slide():
    """3 their game: in at the front"""
    cam=(1180,620,1.12);w=lwz(cam);fr,c=room(cam);croc(c,770,hx=250,hy=-150,hr=.10,jaw=1.0,look=(.7,.2),lid=(.20,.20),lida=(-.1,-.1),bag=.9,wheel=1.,roll=.3,pole=.1)
    for i in range(6): dash(c,1500-20*i,640+46*i,1210,730+16*i,5,'#FFF4DC',.8)
    fl(c,1700,850,1.12,-1,w,sh=False,rot=-.5,mouth='laugh',look=(.6,.1),eye=(1.1,1.1),hN=(-150,-150,'open',-.6),hF=(120,-190,'open',.5),eN=-.5,eF=.5,fN=(-50,30,.4),fF=(60,24,-.4),earN=(.55,.7,1.05),earF=(.95,.7,1.05));shadow(c,1690,G_+4,110,12,'#1A1017',.35)
    mo(c,1395,830,1.24,-1,w,sh=False,rot=-.9,eye=(.1,.1),hN=(-44,-60),hF=(46,-60),tuft=(.9,.7,1.1));return rend(fr,cam)
@pic
def slide2():
    """4 out of the bag, hats on"""
    cam=(520,520,1.12);w=lwz(cam);fr,c=room(cam);croc(c,900,hx=190,hy=-190,hr=-.12,jaw=.3,look=(-.9,-.5),lid=(.14,.14),lida=(-.2,-.2),bag=1.25,pole=-.1,bagsway=-.2)
    [puff(c,700-60*i,420-40*i,46-8*i,.3,i,4.) for i in range(3)];fl(c,430,600,1.08,-1,w,sh=False,rot=-.35,mouth='laugh',eye=(.05,.05),hN=(-140,-210,'open',-.4),hF=(130,-216,'open',.4),eN=-.5,eF=.5,fN=(-60,10,.3),fF=(66,6,-.3),earN=(-.8,.5,1.05),earF=(.9,.5,1.05))
    mo(c,190,300,1.5,-1,w,sh=False,rot=-.3,eye=(.1,.1),hN=(-36,-72),hF=(38,-72),tuft=(.5,.7,1.2));shadow(c,430,G_+2,120,12,'#1A1017',.35);return rend(fr,cam)
@pic
def catches():
    """5 the cord catches on the door. for half a second his lamps are empty. it has seen that"""
    cam=(250,560,.90);w=lwz(cam);fr,c=room(cam);X=470
    croc(c,X,taut=True,hx=150,hy=-185,hr=-.05,jaw=.12,bag=.9,tail=[(-430,-440),(-700,-428),(-960,-416),(-1180,-404),(-1236,-380),(-1262,-240),(-1290,40),(-1700,60)]);d=dk(690);ticks(c,X-1220*1.18*.84,G_-400*1.18*.84,20,64,2.2,4.4,5,7) if 0 else ticks(c,X-1222*1.18,G_-400*1.18,22,74,3.4,5.2,5,8)
    mo(c,1010,G_+10,1.5,-1,w,look=(.5,-.9),eye=(1.3,1.3),tuft=(-.1,.0,1.25),hN=(-14,-24),hF=(18,-24));fl(c,1190,G_,1.12,-1,w,mouth='laugh',eye=(.05,.05),hN=(-40,-60,'flat',.4),hF=(84,-70,'fist',.2),bend=-.12,look=(.2,.2));return rend(fr,cam)
@pic
def slippers_():
    """6 slippers. nobody has ever moved"""
    cam=(1050,650,1.0);w=lwz(cam);fr,c=room(cam);croc(c,760,hx=78.,hy=-66.,hr=.0,jaw=.0,lamp=0,lid=(0,0),lida=(0,0),bag=.32,look=(0,0));CH.lint(c,1390,G_+6,1.1,w,1.,False);mo(c,1590,G_+6,1.24,1,w,heap=1.);hall_(c,300,MO.SY,MO.SS,step=.42)
    return rend(fr,cam)
@pic
def handle():
    """7 the hand takes the handle"""
    cam=(420,330,1.9);w=lwz(cam);fr,c=room(cam);croc(c,760,hx=78.,hy=-66.,jaw=.0,lamp=0,lid=(0,0),lida=(0,0),bag=.32,tail=None)
    HU.handdown(c,532,352,1.05,.9,1.,w=w*1.2,ring=1.,tilt=.30);return rend(fr,cam)
@pic
def taut():
    """8 and now it is a line"""
    return cord_(1)
def cord_(k):
    cam=(60,610,.92);w=lwz(cam);fr,c=room(cam);X=440
    if not k: croc(c,X,hx=78.,hy=-66.,jaw=.0,lamp=0,lid=(0,0),lida=(0,0),bag=.32,w=w,tail=[(-440,-430),(-560,-200),(-640,-40),(-800,20),(-880,-14),(-790,-40),(-740,0),(-900,24),(-1010,-30),(-1130,-150),(-1330,-180)])
    else:
        croc(c,X,taut=True,hx=120,hy=-200,hr=-.10,jaw=.10,bag=1.35,pole=-.35,lean=-.06,tail=[(-430,-440),(-700,-385),(-1000,-318),(-1330,-250)]);[dash(c,x,y,x+190,y+24*0+42,6,'#FFF4DC',.85) for x,y in((-700,520),(-420,470),(-560,690))]
        ticks(c,-120,518,28,84,-2.4,-.7,5,8);[puff(c,X-250+190*i,G_-4,30,.35,i,3.6) for i in range(3)]
    return rend(fr,cam)
@pic
def nobody():
    """9 nobody is in there now"""
    cam=(1035,540,2.05);w=lwz(cam);fr,c=room(cam);croc(c,760,taut=True,s=1.3,hx=170,hy=-250,hr=.02,jaw=.05,bag=1.35,w=5.4);c.save();c.restore();return rend(fr,cam,.75)
@pic
def cleaning():
    """10 room by room"""
    cam=(1780,690,1.08);w=lwz(cam);fr,c=room(cam);croc(c,1130,taut=True,s=2.25,w=6.4,hx=205,hy=-100,hr=.04,jaw=1.05,bag=1.25,lean=.04,wheel=2.)
    bitsin(c,(2440,960),(1720,800),26,3,240);[coin(c,1950+120*i,930-60*(i%2),24,.4*i,.6) for i in range(3)];[dash(c,2420-60*i,690+70*i,2160-60*i,700+60*i,7,'#FFF4DC',.8) for i in range(4)]
    b=runp(6);b.update(mouth='grit',eye=(1.2,1.2),look=(-.5,.1),hF=(120,-150,'open',.5),hN=(-130,-140,'open',-.5),lean=.22,earN=(-1.2,.2,1.),earF=(-.7,.2,1.));fl(c,2300,G_+20,1.3,1,w,**b);mo(c,2500,G_+26,1.5,1,w,lean=.35,tuft=(-1.1,.2,1.3),hN=(-34,-54),hF=(38,-58),eye=(1.3,1.3),fN=(-28,-8),fF=(30,-6),up=12);return rend(fr,cam)
@pic
def blink():
    """11 the slippers take one step back, the cord sags. for as long as that he is himself, and sees it in front of his teeth"""
    cam=(880,640,1.16);w=lwz(cam);fr,c=room(cam);hall_(c,-20,MO.SY,MO.SS,step=0.);croc(c,820,s=1.3,w=5.2,hx=215,hy=-120,hr=.06,jaw=.10,look=(.85,.85),pup=.75,lid=(.04,.04),lida=(-.35,-.35),lips=('clench',1.),bag=1.1,snarl=0.,tail=[(-420,-330),(-440,-70),(-530,4),(-640,-20),(-760,-150),(-960,-470)])
    mo(c,1570,G_-6,1.5,-1,w,look=(.6,-.6),eye=(1.35,1.35),tuft=(-.75,-.2,1.25),hN=(-14,-28),hF=(18,-28),lean=-.12);return rend(fr,cam,.6)
@pic
def again():
    """12 and tight again. gone"""
    cam=(1330,560,1.22);w=lwz(cam);fr,c=room(cam);croc(c,790,taut=True,s=1.5,w=5.4,hx=170,hy=-240,hr=.10,jaw=.85,bag=1.35);ticks(c,430,330,24,80,-2.8,-.9,5,8)
    fl(c,1800,G_,1.15,-1,w,look=(.75,-.6),mouth='o',m=.6,eye=(1.25,1.25),hN=(-150,-90,'open',-.2),eN=-.3,hF=(140,-96,'open',.2),eF=.3,earN=(-1.05,.3,1.),earF=(.95,.3,1.),stance=0.,sx=1.04,sy=.96);mo(c,1985,G_+4,1.24,-1,w,look=(.6,-.7),eye=(1.3,1.3),tuft=(.7,.6,1.),hN=(-10,-26),hF=(14,-26),lean=.12);return rend(fr,cam,.6)
def hoodtop(c,HX,HY,k,w=7.):
    """him from the ceiling"""
    P=Pen(c,w,None,1);T=lambda L:[(HX+q[0]*k,HY+q[1]*k,*q[2:]) for q in L];H=[(-250,-96),(-210,-168),(-60,-206),(130,-196),(270,-140),(338,-50),(338,50),(270,140),(130,196),(-60,206),(-210,168),(-250,96)]
    c.save();c.translate(-54,70);c.drawPath(topath(cr(T(H),True,8)),fillp('#3A1D14',.45));c.restore();P.tube(T([(-900,-40),(-620,30),(-430,18),(-280,0)]),(118*k,118*k,116*k,116*k),RU)
    [P.line(T([(-800+i*52,-80),(-784+i*52,0),(-802+i*52,74)]),5.,(.15,.15),RUL) for i in range(9)]
    for i in range(9): a=-1.05+i*2.1/8;q0=(334*cos(a)*.86+66,206*sin(a)*1.02);q=lambda u,v:(q0[0]+cos(a)*u-sin(a)*v,q0[1]+sin(a)*u+cos(a)*v);P.shape(T([(*q(-30,-19),0),(*q(-30,19),0),(*q(38,0),0)]),'#EBDDBE',5.)
    P.shape(T([(u*1.035+4,v*1.03) for u,v in H]),GUD,6.);X=P.shape(T(H),EN);P.clip(X,lambda:P.fill(T([(-300,120),(-60,150),(150,140),(290,70),(400,40),(400,300),(-300,300)]),END))
    for sg in(-1,1): R_=84 if sg<0 else 74;P.shape(T(ellp(60,sg*88,R_,R_-2,20)),GU);P.shape(T(ellp(60,sg*88,R_-13,R_-15,20)),EN);P.shape(T([(60+(R_-13)*cos(a),sg*88+(R_-15)*sin(a)) for a in np.linspace(-1.05,1.05,10)]),LA,5.)
    [P.line(T(L),6.,(.2,.4)) for L in([(188,-80),(214,-40),(216,4)],[(226,-66),(248,-30),(250,10)],[(-150,-120),(-100,-134),(-50,-128)],[(-160,110),(-108,126),(-54,122)])]
@pic
def trailhome():
    """13 from the ceiling: he eats along the trail of lint, and the trail leads to their front door"""
    from angles import fluff_top
    fr=Frame('#9A6440');c=fr.c;c.save();c.translate(960,540);c.rotate(-5);c.scale(1.06,1.06);c.translate(-960,-540)
    for i in range(-3,9): y=i*176-60;c.drawRect(skia.Rect(-300,y,2300,y+176),fillp(('#A66E45','#9A6440','#AD754B')[i%3]));Pen(c,4.).stroke(np.array([(-300,y),(2300,y)],float),4.,False,col='#5E3826');[c.drawRect(skia.Rect(x-2,y,x+2,y+176),fillp('#5E3826')) for x in(240+531*(i%3),1180+97*(i%4))]
    [c.drawPath(topath(np.array([(a,-300),(a+330,-300),(a+30,1400),(a-300,1400)])),fillp('#E9B46A',.75)) for a in(420,980)]
    P=Pen(c,7.);[P.shape([(1560,-120+i*92,0),(1560,-28+i*92,0),(1486+12*(i%2),-74+i*92,0)],('#C9893F','#B77835')[i%2],5.) for i in range(-2,16) if i not in(6,)];P.shape([(1556,-400,0),(2300,-400,0),(2300,1500,0),(1556,1500,0)],'#A5383F');P.line([(1640,-400),(1650,540),(1640,1500)],6.,(0,0));P.fill([(1470,440),(1556,440),(1556,530),(1470,530)],'#2A1512',.0) if 0 else None
    for i in range(24): u=i/23.;lintbit(c,760+760*u,610-120*u+34*sin(i*1.9),12+8*hs(i,2),5*hs(i,3),4.,i)
    [dash(c,980+40*i,470+80*i,800+20*i,520+50*i,8,'#FFF4DC',.8) for i in range(4)]
    hoodtop(c,380,600,1.25);fluff_top(c,1150,640,5.6,72,80,.6,-pi/2+.5,s=1.15);fuzz_=0;from above import fuzz;fuzz(Pen(c,5.),1290,530,40,36,9,5,(1,4,6),FU,.3)
    c.restore();vignette(c,WARM,.6);return fr.arr()
@pic
def plan():
    """14 give him something else to eat: his own things"""
    cam=(1260,640,1.18);w=lwz(cam);fr,c=room(cam);croc(c,690,taut=True,hx=240,hy=-150,hr=.02,jaw=1.,bag=1.35,pole=.2);thing(c,'comb',1290,700,-.5,1.0,w);thing(c,'stamp',1420,560,.5,.9,w);thing(c,'key',1190,800,.3,.8,w)
    for q in((1390,670,1330,690),(1540,520,1480,545),(1290,790,1250,797)): dash(c,q[0]+70,q[1]-20,q[2]+30,q[3],7,'#FFF4DC',.9)
    fl(c,1690,G_,1.15,-1,w,look=(.8,.0),mouth='grit',hN=(-130,-210,'open',-.7),eN=-.5,hF=(96,-150,'fist',.6),eF=.6,bend=-.12,lean=-.12,earN=(.3,.6,1.),earF=(.85,.6,1.),fN=(-60,0,0.),fF=(70,-3,0.));mo(c,1880,G_+4,1.24,-1,w,hN=(-20,-74),hF=(22,-74),look=(.6,-.2));thing(c,'domino',1884,G_-128,.2,.62,w);return rend(fr,cam)
@pic
def emptywall():
    """15 the wall afterwards. one marble left"""
    cam=(740,610,1.30);w=lwz(cam);fr,c,PL=den(30,cam,things=(),cap_=False);y=FYM;outline(c,'cap',*CAPX,0,1.10);X=690
    fl(c,X,y,1.15,-1,w,look=(-.2,-1.),mouth='flat',browa=(-.35,.35),brow=(.1,.1),hN=(-96,-36,'open',.3),hF=(112,-36,'open',-.3),earN=(-.95,1.0,1.),earF=(.85,1.0,1.));thing(c,'marble',930,y-34,.3,1.05,w);mo(c,1040,y,1.24,-1,w,look=(.6,-.8),tuft=(.8,1.2,1.));fr.end();vignette(c,WARM,.6);return fr.arr()
def dent(P,x,y,r):
    P.fill(ellp(x,y,r,r*.96,18),FUD);[P.line([(x+r*.16*cos(a),y+r*.16*sin(a)),(x+r*.55*cos(a+.12),y+r*.55*sin(a+.12)),(x+r*.96*cos(a),y+r*.96*sin(a))],P.w*.7,(.05,.5)) for a in(.3,1.35,2.5,3.6,4.6,5.6)]
def lampden(cam,x=1960,s=1.55,bm=None,**k):
    """under the sofa, and two empty lamps look in through the front door"""
    fr,c,PL=den(30,cam,things=(),cap_=False);w=lwz(cam);bm and beam(c,*bm);croc(c,x,FYM+30,s=s,flip=-1,taut=True,w=5.4,sh=False,**{**dict(hx=250,hy=-150,hr=.0,jaw=.45,tail=[(-420,-420),(-640,-700),(-500,-1500),(20,-2600)]),**k});return fr,c,w
def beam(c,x,y,L,a=.30):
    for dy,h in((0,1.),): c.drawPath(topath(np.array([(x,y-60),(x-L,y+90),(x-L,y+560),(x,y+70)])),fillp('#F6CE55',a))
def maw(c,j=.8):
    """the look out of his mouth (the frame is B's, from the chase)"""
    top=64-58*j+18;rl=1004+58*j;P=Pen(c,9.);G='#3A1424'
    P.shape([(-80,1200,0),(-80,rl-60),(300,rl-128),(960,rl-152),(1620,rl-128),(2000,rl-60),(2000,1200,0)],'#A5323F',9.)
    for i in range(13): X=-60+i*166;hh=1-((X-960)/1250.)**2;P.stroke(cr([(X-46,1130),(X-16,rl-60-44*hh),(X+30,rl-148*hh-4)],False),13.,False,(.0,.5),col='#E9D7A6')
    for i in range(9): X=20+i*235;e=((X-960)/960.)**2;h=128*(.75+.35*hs(i,3))+60*e;yb=1100+40*j;P.shape([(X-62,yb+60,0),(X-50,yb-h*.7),(X,yb-h-34,0),(X+50,yb-h*.7),(X+62,yb+60,0)],'#EBDDBE',9.)
    for i in range(9): X=-10+i*245;e=((X-960)/960.)**2;h=(236+44*(i%2))*(1.+.25*e)*(1.25-.45*j);y0=top-30+150*e;P.shape([(X-84,y0-60,0),(X+84,y0-60,0),(X+58,y0+h*.62),(X+4,y0+h,0),(X-56,y0+h*.62)],'#EBDDBE',9.);P.line([(X-34,y0+h*.12),(X-26,y0+h*.44)],6.,(.3,.5),'#C2AE86')
    P.shape([(-80,-120,0),(2000,-120,0),(2000,top+190),(1660,top+60),(1300,top+12),(960,top),(620,top+12),(260,top+60),(-80,top+190)],G,10.);[P.shape([(960+sg*1040,-100,0),(960+sg*1040,1200,0),(960+sg*(905+30*j),1200),(960+sg*(868+36*j),820),(960+sg*(860+40*j),560),(960+sg*(872+40*j),280),(960+sg*930,-100)],G,9.) for sg in(-1,1)]
@pic
def looksin():
    """16 there is no way out. he is the front door"""
    cam=(1010,610,1.16);fr,c,w=lampden(cam,1800,hx=215,hy=-205,jaw=.95,bm=(1500,380,1500,.26));fl(c,700,FYM,1.15,1,w,look=(.8,-.4),mouth='grit',eye=(1.2,1.2),hN=(-130,-60,'open',-.2),hF=(120,-100,'open',.2),eF=.3,earN=(-1.15,.3,1.),earF=(-.75,.4,1.),lean=-.16);mo(c,540,FYM,1.24,1,w,look=(.7,-.4),eye=(1.3,1.3),tuft=(-.8,.4,1.2),hN=(-10,-26),hF=(14,-26));thing(c,'marble',430,FYM-34,.3,1.05,w);fr.end();vignette(c,WARM,.7);return fr.arr()
@pic
def frominside():
    """17 what he would eat next"""
    cam=(745,735,1.62);w=lwz(cam);fr,c,PL=den(30,cam,things=(),cap_=False);X=660;c.drawPath(topath(np.array([(300,FYM+60),(1100,FYM+60),(980,FYM-520),(420,FYM-520)])),fillp('#F6CE55',.30))
    fl(c,X,FYM,1.15,1,w,turn=0.,look=(0.,-.35),mouth='grit',eye=(1.3,1.3),pup=.6,browa=(-.35,.35),brow=(.2,.2),hN=(-150,-86,'open',-.1),eN=-.3,hF=(150,-86,'open',.1),eF=.3,earN=(-1.25,1.0,1.),earF=(1.25,1.0,1.),stance=0.,ck=False);mo(c,X+250,FYM,1.6,-1,w,look=(-.2,-.5),eye=(1.35,1.35),tuft=(.8,1.2,1.),hN=(-12,-28),hF=(16,-28));fr.end();maw(c,.75);vignette(c,WARM,.6);return fr.arr()
@pic
def offers():
    """18 it takes off its button. he knows what that means"""
    cam=(1290,FYM-150,2.25);fr,c,w=lampden(cam,2250,hx=215,hy=-205,jaw=.75,bm=(1990,420,1600,.26));X=1180;B=(1330,FYM-96)
    c.save();mo(c,1470,FYM,1.75,-1,w,button=False,heap=.25,tuft=(.95,1.2,1.),hF=(62,-46),hN=(48,-34));c.restore();P=Pen(c,w);dent(P,1470-10,FYM-39*1.75,34);button(P,1470-76*1.75,FYM-52*1.75,36,.1,(.45,.45),(.3,-.3),(.6,-.3));
    fl(c,X-70,FYM,1.25,1,w,look=(.85,.45),mouth='o',m=.4,eye=(1.2,1.2),browa=(-.4,.4),brow=(.1,.1),hN=(-60,-34,'rest',.2),hF=(96,-40,'rest',.1),eF=-.4,earN=(-.75,1.,1.),earF=(.75,1.,1.));fr.end();vignette(c,WARM,.7);return fr.arr()
@pic
def back_on():
    """19 no. he puts it on again"""
    cam=(1300,FYM-150,2.25);fr,c,w=lampden(cam,2250,hx=215,hy=-205,jaw=.75,bm=(1990,420,1600,.26));X=1140;mo(c,1375,FYM,1.75,-1,w,look=(.6,-.6),eye=(1.15,1.15),tuft=(.35,.8,1.05),hN=(-24,-14),hF=(26,-14));fl(c,X,FYM,1.25,1,w,look=(.85,.35),mouth='flat',eye=(.8,.8),browa=(-.45,.45),brow=(.12,.12),hN=(-60,-34,'rest',.2),hF=((1375-20-X)/1.25,-86,'flat',.15),eF=.3,over='F',lean=.08,earN=(-.6,.7,1.),earF=(.5,.7,1.));fr.end();vignette(c,WARM,.7);return fr.arr()
@pic
def no():
    """20 no. what he sees through the empty lamp: somebody small says no"""
    fr=Frame('#26303A');c=fr.c;P=Pen(c,9.,None,2);cx,cy,R=960.,560.,470.;P.shape(ellp(cx,cy,R*1.13,R*1.13,30),'#5C5A66');P.fill([(cx+cos(a)*R*1.09,cy+sin(a)*R*1.09) for a in np.linspace(.2,2.5,14)]+[(cx+cos(a)*R*.98,cy+sin(a)*R*.98) for a in np.linspace(2.5,.2,14)],'#45434F');X=P.shape(ellp(cx,cy,R,R,30),'#F2C93A')
    def ins():
        P.fill([(cx-R*1.1,cy+R*.38),(cx,cy+R*.52),(cx+R*1.1,cy+R*.30),(cx+R*1.1,cy+R*1.1),(cx-R*1.1,cy+R*1.1)],'#D9AE3E');c.save();c.translate(cx,cy+R*.62);p=skia.Paint(Alphaf=.92);p.setColorFilter(skia.ColorFilters.Matrix([.55,.30,.05,0,.10,.42,.34,.04,0,.05,.18,.16,.06,0,.0,0,0,0,1,0]));c.saveLayer(None,p)
        fl(c,-100,0,1.45,1,6.,look=(.85,.3),mouth='smile',m=.6,sh=False,hN=(-40,-26,'rest',.2),hF=(116,-92,'flat',.2),eF=.3,browa=(-.3,.3),brow=(.1,.1));mo(c,150,0,1.9,-1,6.,sh=False,look=(.6,-.6),eye=(1.2,1.2),tuft=(.1,.4,1.2),hN=(-30,-20),hF=(32,-20));c.restore();c.restore()
        for a0,a1 in((-2.62,-2.32),(-2.24,-1.98)): c.drawPath(topath(np.array([(cx+cos(a)*R*r,cy+sin(a)*R*r) for r,A in((.94,np.linspace(a0,a1,7)),(.62,np.linspace(a1-.05,a0+.05,7))) for a in A])),fillp('#FFF6DC',.55))
    P.clip(X,ins);vignette(c,WARM,.7);return fr.arr()
@pic
def wakes():
    """21 and somebody is in there again"""
    cam=(1330,262,3.1);fr,c,w=lampden(cam,1800,hx=215,hy=-205,jaw=.75,pup=.42,look=(.55,.55),lid=(.03,.03),lida=(-.35,-.35),lamp=1.);fr.end();vignette(c,WARM,.6);return fr.arr()
@pic
def holds():
    """22 he says it too. he bites his own hose, and gets rounder and rounder"""
    cam=(960,560,1.30);w=lwz(cam);fr,c=room(cam);croc(c,820,s=1.25,w=5.2,hx=150,hy=-190,hr=.0,jaw=.04,look=(.2,-.2),pup=.55,lid=(.02,.02),lida=(-.45,-.45),lips=('puff',1.),bag=2.0,sx=1.22,sy=1.16,pole=-.12,tail=TIGHT)
    ticks(c,540,420,250,320,2.5,4.4,7,8);[Pen(c,4.).line([(1230+34*i,330+8*i),(1246+34*i,300+8*i),(1238+34*i,272+8*i)],5.,(.2,.3),'#FFF4DC') for i in range(3)];hall_(c,120,MO.SY,MO.SS,step=0.);return rend(fr,cam,.6)
@pic
def knocks_bag():
    """23 a knock on the bag. is it full?"""
    cam=(420,560,1.35);w=lwz(cam);fr,c=room(cam);croc(c,760,s=1.25,taut=True,pup=.5,look=(-.9,-.5),lips=('puff',1.),hx=150,hy=-190,jaw=.04,bag=2.0,sx=1.22,sy=1.16,pole=-.12,tail=TIGHT);HU.handdown(c,395,560,1.05,.95,1.,w=w*1.2,ring=1.,tilt=.2);ticks(c,392,566,40,92,2.0,3.9,5,7);return rend(fr,cam)
@pic
def letsgo():
    """24 the slippers go. the cord falls. it is over"""
    cam=(330,600,.98);w=lwz(cam);fr,c=room(cam);hall_(c,-420,MO.SY,MO.SS,step=.62);croc(c,840,s=1.2,hx=165,hy=-110,hr=.10,jaw=.05,look=(-.2,.7),pup=.9,lid=(.24,.24),lida=(-.45,-.45),lips=('puff',.5),bag=1.7,sx=1.12,sy=1.08,pole=.1,tail=[(-420,-380),(-470,-60),(-560,6),(-700,20),(-790,-20),(-690,-52),(-640,-6),(-820,30),(-1000,-20),(-1240,-40)])
    [puff(c,230-150*i,G_+12,34,.35,i,3.6) for i in range(3)];return rend(fr,cam)
@pic
def perfect():
    """25 a perfect room. and two very small friends who aren't sure which one he is"""
    cam=(1330,600,.92);w=lwz(cam);fr,c=room(cam);croc(c,620,hx=170,hy=-60,hr=.16,jaw=.02,look=(.75,.55),lid=(.30,.30),lida=(-.5,-.5),lips=('sag',1.),bag=1.5,tail=[(-420,-420),(-560,-160),(-700,-30),(-1100,-16)])
    [Pen(c,3.).line([(x-14,y),(x,y-3),(x+14,y)],3.,(.0,.0),'#FFF4DC') for x,y in ()];0
    fl(c,2030,G_,1.12,-1,w,look=(.85,.0),mouth='flat',eye=(1.1,1.1),hN=(-60,-60,'flat',-.5),hF=(100,-34,'rest',0.),earN=(-.1,.1,1.),earF=(.35,.1,1.),lean=.10);mo(c,2190,G_+4,1.24,-1,w,look=(.6,-.2),eye=(1.25,1.25),hN=(-20,-30),hF=(26,-20));return rend(fr,cam)
@pic
def presents():
    """26 one after the other he puts it all down in front of them. he can't look at them"""
    cam=(1440,690,1.18);w=lwz(cam);fr,c=room(cam);croc(c,770,hx=235,hy=-86,hr=.14,jaw=.22,look=(-.8,.75),lid=(.42,.42),lida=(-.45,-.45),bag=.9);
    for k,x,y,a,s in(('comb',1500,G_+20,.05,.95),('key',1330,G_+44,-.1,.9),('stamp',1660,G_-22,.12,.8),('domino',1800,G_+34,1.4,.62)): shadow(c,x,y+18,70*s,9,'#1A1017',.4);thing(c,k,x,y,a,s,w)
    thing(c,'tooth',1236,G_-70,.4,.9,w);fl(c,2010,G_,1.15,-1,w,look=(.85,.25),mouth='flat',browa=(-.3,.3),brow=(.1,.1),hN=(-90,-34,'rest',.2));mo(c,1900,G_+30,1.24,-1,w,look=(.7,-.3));return rend(fr,cam)
@pic
def three():
    """27 three knocks. that is the game. he doesn't dare"""
    cam=(1180,740,2.0);w=lwz(cam);fr,c=room(cam);croc(c,700,s=1.3,w=5.2,hx=215,hy=-84,hr=.10,jaw=.03,look=(.8,.55),lid=(.10,.10),lida=(-.40,-.40),lips=('sag',.6),bag=.9);mo(c,1440,G_-4,1.6,-1,w,look=(.6,-.5),hF=(46,-66),hN=(-26,-22),tuft=(.1,.6,1.1));ticks(c,1354,G_-116,16,46,-2.6,-1.0,4,5);return rend(fr,cam,.6)
@pic
def laughs():
    """28 for the first time he laughs. the dust of the whole house comes out at once"""
    cam=(1130,560,.98);w=lwz(cam);fr,c=room(cam);croc(c,900,hx=205,hy=-250,hr=-.30,jaw=1.25,look=(0,0),lid=(1.,1.),lida=(-.2,-.2),bag=1.0,pole=-.25,lean=-.08)
    [puff(c,1420+130*i+40*hs(i,1),640-90*hs(i,2)-60*i+22*i*i*.4,120+36*i,.12,i,4.6,col='#EFE6F2',sh='#CFC3DC') for i in range(5)];[puff(c,560-120*i,330-60*i,86,.15,i+9,4.6,col='#EFE6F2',sh='#CFC3DC') for i in range(3)]
    fl(c,1650,470,1.10,1,w,sh=False,rot=.5,mouth='laugh',eye=(.05,.05),hN=(-140,-200,'open',-.4),hF=(130,-206,'open',.4),eN=-.5,eF=.5,fN=(-60,10,.3),fF=(66,6,-.3));mo(c,1400,360,1.4,1,w,sh=False,rot=.6,eye=(.1,.1),hN=(-36,-72),hF=(38,-72),tuft=(-.5,.7,1.2));[lintbit(c,1000+1000*hs(i,1),120+800*hs(i,2),10+8*hs(i,3),6*hs(i,4),3.4,i) for i in range(34)];return rend(fr,cam)
def snowroom(cam):
    fr=Frame('#000000');fr.world(cam);c=fr.c;HD.back(c,cam);c.save();p=skia.Paint();p.setColorFilter(_LT_('#FFF3E2'));c.saveLayer(None,p);snowfloor(c,cam,1.);c.restore();c.restore();return fr,c
@pic
def comesback():
    """29 slippers. all of it for nothing? he scratches himself with one foot"""
    cam=(1010,560,.98);fr,c=snowroom(cam);w=lwz(cam);croc(c,560,G_-20,hx=78.,hy=-66.,jaw=.0,lamp=0,lid=(0,0),lida=(0,0),bag=.32,look=(0,0));hall_(c,1450,MO.SY-10,MO.SS,scratch=.5);CH.lint(c,1010,G_+16,1.0,w,1.,False);mo(c,1170,G_+20,1.24,1,w,heap=1.);lintfall(c,cam,20,50);return rend(fr,cam)
@pic
def finger():
    """30 slippers in the snow. slowly a finger comes down and draws something"""
    cam=(1290,650,1.22);fr,c=snowroom(cam);w=lwz(cam)
    croc(c,560,G_-20,hx=78.,hy=-66.,jaw=.0,lamp=0,lid=(0,0),lida=(0,0),bag=.32,look=(0,0));P=Pen(c,6.);Q_=lambda L,cl=False:(P.stroke(cr(L,cl),24,cl,(0,0),col='#8E83A6'),P.stroke(cr([(x,y-6) for x,y in L],cl),14,cl,(0,0),col='#B7ACCB'));Q_(ellp(1236,846,70,34,16),True);Q_(ellp(1384,850,50,25,16),True);Q_([(1070,934),(1160,906),(1300,896),(1440,908),(1574,930)]);Q_([(1070,934),(1130,1000),(1270,1026),(1420,1018),(1540,980),(1574,930)]);Q_([(1076,938),(1180,956),(1300,962),(1440,954),(1570,934)]);[Q_([(x-20,957),(x,990,),(x+20,958)]) for x in(1180,1270,1360,1450)];HU.handdown(c,1572,905,1.05,.15,1.,w=w,ring=1.,tilt=.1);return rend(fr,cam)
@pic
def bed():
    """31 from above it is a face. and the best bed there ever was"""
    fr=Frame('#E4DBEA');c=fr.c;w=5.
    for i in range(9): X=[(-60,-40+i*150+30*sin(i*1.7)),(500,-80+i*150+24*sin(i*2.3)),(1100,-30+i*150+30*sin(i*.9)),(1980,-70+i*150)];S=cr(X,False,8);c.drawPath(topath(np.vstack([S,(S+np.array([8,30]))[::-1]])),fillp('#D3C8DE',.7))
    P=Pen(c,w)
    def groove(L,closed=False,wd=74): X=cr(L,closed);P.stroke(X,wd+16,closed,(.0,.0),col='#F6F0F8');P.stroke(X,wd,closed,(.0,.0),col='#A99CBE');P.stroke(X+np.array([0,8]),wd-20,closed,(.0,.0),col='#BBAFCE')
    def eye_(x,y,rx,ry): c.drawPath(topath(cr(ellp(x,y,rx+10,ry+10,20),True)),fillp('#F6F0F8'));c.drawPath(topath(cr(ellp(x,y+4,rx,ry,20),True)),fillp('#A99CBE'));c.drawPath(topath(cr(ellp(x,y+16,rx-12,ry-14,20),True)),fillp('#BBAFCE'))
    groove([(430,560),(560,470),(800,452),(1100,470),(1360,560),(1500,690),(1470,800)],wd=54);groove([(430,560),(420,700),(520,790),(760,850),(1050,880),(1300,860),(1470,800)],wd=54);groove([(440,610),(620,712),(860,752),(1110,742),(1330,690),(1490,640)],wd=44);[groove([(x-34,y),(x,y+62,0),(x+34,y+2)],wd=26) for x,y in((640,735),(800,765),(960,772),(1120,764),(1280,726))];groove([(760,440),(764,400)],wd=40);groove([(1130,456),(1128,424)],wd=40);eye_(760,262,170,150);eye_(1130,310,122,112)
    lump_=light_lump;lump_(c,770,330,.98,w);mo(c,1126,366,1.7,1,w,heap=1.);nvig(c,.35);return fr.arr()
@pic
def both():
    """32 one lamp goes out. then the other"""
    cam=(1010,690,1.65);fr=Frame('#000000');fr.world(cam);c=fr.c;NH.back(c,cam);snowfloor(c,cam,1.);w=lwz(cam);mbig(c,20,x=600,s=1.45,hx=150,hy=-78,hr=.04,jaw=.0,look=(.8,.6),lid=(1.,.42),lida=(0,.1),bag=.5);fl(c,1290,G_-2,1.05,-1,w,eye=(.05,.05),mouth='smile',hide='',sy=.88,sx=1.08,hN=(-70,-24,'rest',.3),hF=(80,-26,'rest',-.2),earN=(-1.0,1.2,1.),earF=(1.0,1.2,1.));mo(c,1420,G_+2,1.24,-1,w,eye=(.08,.08),lean=.2,tuft=(.9,1.,1.));lintfall(c,cam,20,30);nair(c,cam,20);fr.end();nvig(c,.6);return fr.arr()
@pic
def outline_():
    """33 one more outline. a very big one. he doesn't say for whom"""
    cam=(900,500,1.12);w=lwz(cam);fr,c,PL=den(30,cam,things=ALL,cap_=False);y=FYM;P=Pen(c,3.4,None,5);T_=lambda L:[(860+q*1.30,752+r_*1.30) for q,r_,*_z in L];ln=lambda L,cl=False,wd=11.:P.stroke(cr(T_(L),cl),wd,cl,(.0,.02),col='#DCCFE6',a=.95)
    O=[(262,-74),(150,-28),(0,-40),(-100,-84),(-128,-60),(-140,-6),(-330,0),(-350,-70),(-290,-110),(-226,-112),(-262,-190),(-232,-280),(-200,-300),(-172,-250),(-160,-120),(-108,-116),(-60,-170),(-40,-214),(60,-236),(170,-214),(250,-150)];c.drawPath(topath(cr(T_(O),True)),fillp('#8A6E84',.30));ln(O[:-1]+[(236,-164)])
    ln(ellp(-2,-280,50,52,16),True);ln(ellp(98,-270,38,40,16),True);ln([(-84,-104),(20,-112),(140,-120),(246,-124)],wd=8.);[ln([(x,-110-.06*x),(x+13,-84-.06*x,0),(x+26,-112-.06*x)],wd=7.) for x in(-40,14,68,122,176)];[ln(ellp(x,2,r,r,12),True,8.) for x,r in((-290,30),(-168,16))]
    q=T_([(236,-164)])[0];fl(c,q[0]+120,y,1.15,-1,w,look=(.85,-.4),mouth='smile',m=.5,hF=(116/1.15,(q[1]-y)/1.15,'fist',.2),eF=.4,over='F',hN=(-90,-40,'rest',0.),lean=.05);mo(c,q[0]-250,y+24,1.24,1,w,look=(-.4,-.9),tuft=(-.1,.4,1.2))
    from vrumm2 import eye as veye,VB
    P=Pen(c,w,None,2);[veye(P,{**VB,'look':(-.85,-.1),'lid':(.06,.06),'lida':(-.2,-.2),'pup':1.2},x,y_,r_,i,i==1) for i,(x,y_,r_) in enumerate(((1566,430,64),(1590,300,48)))];fr.end();vignette(c,WARM,.5);return fr.arr()
def light_lump(c,x,y,s,w):
    from light import lump0 as L0;L0(c,x,y,s,w)
if __name__=='__main__':
    A=sys.argv[1:];N=range(1,len(D)+1) if A==['all'] else [int(a) for a in A]
    for n in N:
        _f.CLK[:]=[None,20,0]
        try: f=np.ascontiguousarray(D[n-1]())
        except Exception as e:
            import traceback;print(n,D[n-1].__name__,repr(e)[:200],traceback.extract_tb(e.__traceback__)[-1][:3]);continue
        cv2.imwrite(f'./pic/{n:02d}.png',cv2.cvtColor(f[...,:3],cv2.COLOR_RGB2BGR))
    import glob
    L=sorted(glob.glob('./pic/*.png'));T=[]
    for i,p in enumerate(L): f=cv2.resize(cv2.imread(p),(640,360),interpolation=cv2.INTER_AREA);cv2.putText(f,str(i+1),(12,36),0,1.1,(255,255,255),7);cv2.putText(f,str(i+1),(12,36),0,1.1,(0,0,0),2);T.append(f)
    while len(T)%5: T.append(np.zeros_like(T[0]))
    cv2.imwrite('./all.jpg',np.vstack([np.hstack(T[i:i+5]) for i in range(0,len(T),5)]),[1,88])
