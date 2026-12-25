"""Episode 2, "The Cord". Beats 14 to 19: everything that hangs on the wall, and the one that hangs there too. python3 wall.py w1:0-36 ... -> /tmp/acts_w1.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from pull import *
from nail import MOUT,chalkline,NX,NY,farden,denout,pinhead,ellpth
from looks_a import denp,armup,moteback,faceclose
from places import SIL,outline,thing
from cord import den,FYM,ALL,maw,lampden,beam
from mote import button
BEAM='#F6CE55'
def dent_(P,x,y,r): P.fill(ellp(x,y,r,r*.96,18),FUD);[P.line([(x+r*.16*cos(a),y+r*.16*sin(a)),(x+r*.55*cos(a+.12),y+r*.55*sin(a+.12)),(x+r*.96*cos(a),y+r*.96*sin(a))],P.w*.7,(.05,.5)) for a in(.3,1.35,2.5,3.6,4.6,5.6)]
def nearwall(c,lit=.40,floor=850,lamp=0.):
    """the wall as near as a nose, stripes of day, and from the right the lamps"""
    c.drawColor(C('#4A3440'));[c.drawRect(skia.Rect(-60+i*380,-10,130+i*380,1090),fillp('#412D39')) for i in range(6)];[c.drawPath(topath(np.array([(700+i*560,-20),(880+i*560,-20),(400+i*560,1100),(150+i*560,1100)])),fillp('#C98A55',lit)) for i in range(-1,4)]
    if floor: c.drawRect(skia.Rect(-10,floor,1930,1090),fillp('#2F212B'));c.drawRect(skia.Rect(-10,floor-4,1930,floor+6),fillp(INK))
    if lamp: c.drawPath(topath(np.array([(1960,120),(-60,-60),(-60,1160),(1960,1000)])),fillp(BEAM,lamp))
def lintrope(c,A,B,v,sag=0.,n=None,s=1.,off=0.):
    """the trail he has left himself"""
    d=math.hypot(B[0]-A[0],B[1]-A[1]);n=n or int(d/(46*s))
    for i in range(n): u=((i+off)/n)%1.;lintbit(c,A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u+sag*sin(u*pi)+(.2+.8*min(1.,abs(sag)/30.))*16*s*sin(i*1.9),(13+9*hs(i,2))*s,5*hs(i,3),4.*s,i)
def tassels(c,x0,x1,y0,yt,n,wind=0.,gone=(),v=0,cols=('#6E2A2E','#5C2226'),w=6.):
    """the fringe, near, against the light"""
    P=Pen(c,w,None,3);d=(x1-x0)/n
    for i in range(n):
        if i in gone: continue
        x=x0+d*(i+.5);sw=wind+7*sin(i*2.1+v*.5);P.shape([(x-d*.52,y0,0),(x+d*.52,y0,0),(x+d*.46+sw*.4,y0+(yt-y0)*.6),(x+sw,yt+18*sin(i*1.7),0),(x-d*.46+sw*.4,y0+(yt-y0)*.6)],cols[i%2])
# ---------------------------------------------------------------- 14: something else to eat
def w1(v):
    """v 0..38. The front door from inside, down at the heels. The trail goes out there, and the other end of it is him. It gets pulled. He puts his foot on it"""
    fr=Frame('#5C4146');c=fr.c;c.drawRect(skia.Rect(-10,-10,1930,380),fillp('#2A1A24'));c.drawRect(skia.Rect(-10,374,1930,384),fillp(INK))
    for i in range(-3,9): x=960+(i-2)*330;c.drawPath(topath(np.array([(x,384),(x+150,384),(960+(x+150-960)*2.3,1090),(960+(x-960)*2.3,1090)])),fillp('#543A40'))
    c.drawPath(topath(np.array([(1000,-10),(1930,-10),(1930,384),(1000,384)])),fillp('#E3AE66'));[c.drawPath(topath(np.array([(1040+i*170,384),(1110+i*170,384),(300+i*330,1090),(120+i*330,1090)])),fillp('#C98A55',.62)) for i in range(5)]
    q=step(v,[(0,0.),(28,.0),(30,.16),(32,.34)]);q and c.drawPath(topath(np.array([(1500,300),(1930,330),(1930,1090),(-10,1090),(-10,700)])),fillp(BEAM,q))
    tassels(c,980,1960,-40,350,7,26 if v>=8 else 4,v=v//2)
    hx=step(v,[(0,760.),(8,764.),(10,800.),(12,806.),(14,870.),(16,876.),(18,960.),(20,972.)]);tight=v>=6;A=(hx+150,872);B=(2000,470);off=step(v,[(0,0.),(8,.0),(10,.6),(12,.7),(14,1.8),(16,2.),(18,3.4),(20,3.6)]);cut=v>=22
    if not cut: lintrope(c,A,B,v,0. if tight else 90.,16,1.7,off);Pen(c,6.).stroke(cr([(hx+60,850),(hx+120,846 if tight else 880),A],False),9.,False,(.1,.3),col=FUD)
    elif v<30: k=step(v,[(22,0.),(24,320.),(26,760.),(28,1300.)]);lintrope(c,(1330+k*.9,770-k*.42),(2000+k*.4,470-k*.3),v,-46.,9,1.6);v<26 and hits(c,1290,800,40,130,(-.9,-.3,.4),12)
    g=.0 if not tight else .6 if v<20 else 1. if v<24 else .2;c.drawPath(topath(ellp(hx-90,906,420,30,24)),fillp('#1E0F14',.5));foot_(c,hx,896,2.9,11.,g)
    v>=10 and v<22 and [Pen(c,6.).stroke(np.array([(hx-420-120*i,900+14*i),(hx-250-60*i,898+12*i)],float),7.,False,(.1,.6),col='#2B1B22') for i in range(3)]
    # the other foot: from above
    y2=step(v,[(0,-900.),(18,-420.),(20,300.),(22,968.),(24,940.),(26,950.)]);sq=1.12 if v in(22,23) else 1.;x2=1370.
    if v>=18: v>=22 and c.drawPath(topath(ellp(x2-60,976,400,34,24)),fillp('#1E0F14',.5));c.save();c.translate(x2,y2);c.scale(sq,2-sq);foot_(c,0,0,3.05,11.,0. if v<22 else .9 if v<28 else .1);c.restore()
    by=0. if v<22 else (26.,8.,0.)[min(2,(v-22)//2)];bx=hx-60;P=Pen(c,11.,None,2);X=P.shape([(bx-420,-200,0),(bx-400,20+by),(bx-250,130+by),(bx-120,176+by),(bx+60,212+by),(bx+260,214+by),(bx+520,206+by),(bx+760,160+by),(bx+900,60+by),(bx+930,-200,0)],FU);P.clip(X,lambda:P.fill([(bx-420,60+by),(bx-60,140+by),(bx+400,140+by),(bx+920,30+by),(bx+920,300),(bx-420,300)],FUD));P.stroke(X,None,True);[P.line([(bx-200+i*170,150+by-14*(i%2)),(bx-184+i*170,196+by-14*(i%2)),(bx-150+i*170,214+by-14*(i%2))],9.,(.1,.5)) for i in range(6)]
    if 22<=v<30: [puffy(c,x2-80+g_*(360+22*(v-22)),950,40,(v-22)/8.,i,w=8.) for i,g_ in enumerate((-1,1))]
    pull_(c,(2300,300),v,7 if v>=8 else 0,5,.8,(-60,1980,300,1060),8.);vignette(c,WARM,.7);return fr.arr()
CAMW=Cam((-20,760,120),(0,150,-560),1050,5)
def w2(v):
    """v 0..46. Out of the wall, from between the things. The thimble? The key? Behind him it gets yellow. He takes the comb. He'd have liked to keep it"""
    fr,c=denp(CAMW);X,Z=60,-640;l=step(v,[(0,0.),(12,.12),(14,.24),(26,.32),(36,.40)]);l and c.drawPath(topath(np.array([(1930,-20),(1930,620),(-20,1100),(-20,240)])),fillp(BEAM,l));v<42 and blot(c,CAMW,X+30,Z,150,110,'#120A12',.5)
    b=step(v,[(0,dict(look=(-.7,-.8),mouth='grit',hN=(-70,-96,'fist',.4),hF=(70,-96,'fist',-.4),earN=(-1.1,.6,1.),earF=(.7,.6,1.))),(6,dict(look=(.0,-1.),mouth='grit',hN=(-70,-96,'fist',.4),hF=(70,-96,'fist',-.4),earN=(-1.1,.6,1.),earF=(.7,.6,1.))),(12,dict(look=(.9,.5),turn=.5,mouth='flat',hN=(-90,-60,'open',.4),hF=(80,-60,'open',-.4),earN=(-1.5,.2,1.1),earF=(-.9,.2,1.1),eye=(1.25,1.25),pup=.7)),(18,dict(look=(.6,-1.),mouth='grit',hN=(-90,-40,'rest',.2),hF=(62,-84,'rest',0.),earN=(-1.2,.4,1.),earF=(.9,.4,1.))),
        (26,dict(look=(.35,-.35),mouth='flat',browa=(-.35,.35),brow=(.1,.1),hN=(-60,-120,'rest',.2),hF=(62,-84,'rest',0.),earN=(-.9,.9,1.),earF=(.9,.9,1.))),(32,dict(eye=(.05,.05),mouth='flat',browa=(-.35,.35),brow=(.1,.1),nod=.3,hN=(-60,-120,'rest',.2),hF=(62,-84,'rest',0.),earN=(-1.,1.1,1.),earF=(1.,1.1,1.)))])
    if v<40:
        with stand(c,CAMW,X,Z,k=.62): fluff(c,0,0,1.55,5.,-1,seed=2,**{**dict(btn=0,bisc=20,sew=1,turn=0.,eye=(1.1,1.1),nod=.42,stance=0.,sy=.92,sx=1.04,fN=(-40,0,0.),fF=(40,0,0.),hide='N' if v>=14 else ''),**b})
    elif v<44: [dash(c,700+240*i+140*(v-40),560+60*i,1160+240*i+140*(v-40),500+60*i,14,FU if i%2 else '#FFF1D0',.8) for i in range(4)]
    # the comb, and the hand that comes for it
    cx,cy,ca,ck=step(v,[(0,(1500.,110.,.20,4.4)),(20,(1496.,116.,.20,4.4)),(22,(1470.,190.,.30,4.2)),(24,(1360.,330.,.42,3.5)),(26,(1190.,400.,.30,2.7)),(32,(1090.,420.,.55,2.6)),(38,(1160.,430.,.2,2.6)),(40,(1700.,420.,-.4,2.4)),(42,(2500.,380.,-.8,2.2))]);sh=CAMW.p(X-110,165,Z)
    thing(c,'comb',cx,cy,ca,ck,6.)
    if 14<=v<40: q=step(v,[(14,(1330.,520.)),(16,(1420.,360.)),(18,(1500.,220.)),(20,(1480.,190.)),(22,(1440.,270.)),(24,(1340.,400.)),(26,(1200.,450.)),(32,(1130.,480.)),(38,(1180.,490.))]);armup(c,sh,q,1.35,7.,'open' if v<20 else 'fist',-.15)
    for k,x,y,a,s in(('thimble',300,170,.1,4.8),('key',760,20,.12,4.0)): thing(c,k,x,y,a+(.03*(-1)**(v//2) if v>=12 else 0),s,6.)
    vignette(c,WARM,.7);return fr.arr()
def w3(v):
    """v 0..34. Outside, on the floor. It flies away from us, and it's too long for him. For eight drawings he has teeth like a comb. Krrk"""
    cam3=Cam((1200,20,-1500),(-1100,560,-1330),900,0);fr,c=low3(cam3)
    op=step(v,[(0,1.04),(8,1.16),(10,.10),(12,.0),(22,.06),(24,.62),(26,-.12),(28,1.12),(30,1.04)]);sl=0.;kk=step(v,[(0,0),(10,12),(12,-5),(14,0),(22,-8),(24,10),(26,0)])
    c.save();c.translate(0,kk);faceM(c,960,560,2.05*(1.05 if v in(10,11) else 1.),v,op=op,wob=4.)
    if 10<=v<24:                                                 # crosswise: his mouth is a comb
        Y=236.;w_=step(v,[(10,1.12),(12,.97),(14,1.)]);P=Pen(c,11.);j=(5,-5)[(v//2)%2] if v>=18 else 0;P.shape([(-60+960-610*w_,Y-70+j,0),(960+610*w_,Y-70+j,0),(960+640*w_,Y-30+j),(960+610*w_,Y+4+j,0),(960-610*w_,Y+4+j,0),(960-640*w_,Y-30+j)],'#B5613F')
        for i in range(17):
            if i not in(5,12): x=960+(-560+i*70)*w_;P.shape([(x-23,Y+4+j,0),(x+23,Y+4+j,0),(x+14,Y+150+j,0),(x-14,Y+150+j,0)],'#B5613F',8.)
        P.line([(960-560*w_,Y-46+j),(960+380*w_,Y-46+j)],8.,(.1,.3),'#D9895F')
    elif 24<=v<28: v<26 and thing(c,'comb',960,420,1.5,2.0,8.)
    c.restore();24<=v<26 and hits(c,960,420,330,520,(-2.7,.4,2.7),14)
    if v<10: x,y,a,k=step(v,[(0,(1900.,1060.,.4,7.5)),(2,(1610.,900.,2.0,5.4)),(4,(1330.,760.,3.7,3.9)),(6,(1130.,600.,5.2,2.9)),(8,(1000.,470.,6.1,2.3))]);thing(c,'comb',x,y,a,k,7.);v>=2 and [dash(c,x+(130+70*i),y+(70+50*i),x+(330+120*i),y+(170+90*i),12-2*i,'#FFF1D8',.7) for i in range(3)]
    pull_(c,(960,650),v,16 if not 10<=v<26 else 0,21,1.,(-160,2080,-140,1240),9.);vignette(c,WARM,.75);return fr.arr()
def small(c,kind,x,y,s,v,T,hand_):
    """one place on the wall. T: when it's empty"""
    outline(c,kind,x,y,.04,s);v<T and thing(c,kind,x,y,.04,s,7.)
def reach(c,A,B,kind,rot=0.,s=1.7,mir=1): armup(c,A,B,s,8.,kind,rot)
def w5(v):
    """v 0..68. The key. The tooth, and the thimble, both hands. The small one helps: a domino, twice as large as itself. The stamp doesn't want to go"""
    fr=Frame('#4A3440');c=fr.c
    if v<10:
        nearwall(c,floor=0,lamp=.10);small(c,'key',960,520,6.4,v,4,0);p=step(v,[(0,(1500.,1300.)),(2,(1010.,640.)),(4,(1040.,600.)),(6,(1700.,900.)),(8,None)]);3<v<6 and thing(c,'key',1010,560,.35,6.2,8.);6<=v<8 and thing(c,'key',1660,820,1.0,5.6,8.);p and reach(c,(1700,1400),p,'open' if v<4 else 'fist',-.3,2.1);4<=v<8 and hits(c,960,520,430,520,(-2.6,-2.1,-1.,-.5,2.6),12)
    elif v<20:
        u=v-10;nearwall(c,floor=0,lamp=.14);small(c,'tooth',560,470,6.0,u,4,0);small(c,'thimble',1380,480,6.0,u,4,0);a,b=step(u,[(0,((300.,1300.),(1640.,1300.))),(2,((560.,600.),(1380.,620.))),(4,((560.,620.),(1380.,640.))),(6,((860.,1000.),(1080.,1000.))),(8,((900.,1500.),(1020.,1500.)))])
        if 4<=u<8: d=(0,300)[u>=6];thing(c,'tooth',a[0],a[1]-90,-.3,5.6,8.);thing(c,'thimble',b[0],b[1]-90,.3,5.6,8.)
        reach(c,(820,1500),a,'open' if u<4 else 'fist',.3,2.0);reach(c,(1120,1500),b,'open' if u<4 else 'fist',-.3,2.0)
    elif v<42:                                                   # it has understood: things from the wall help
        u=v-20;nearwall(c,floor=850,lamp=.16);X=step(u,[(0,560.),(2,700.),(4,860.),(6,940.),(8,960.)]);q=(u//2)%2 if u<8 else 0;up=(0,8)[q];tk=u>=14
        c.drawPath(ellpth(X,1030,230,30),fillp('#120A12',.5));b=dict(eye=(1.1,1.1),look=(.5,-1.),hN=(-46,-104),hF=(48,-104),lean=.10*(1-2*q) if u<8 else 0.,sy=.92 if not tk else 1.08,tuft=(.9,1.0,.9) if not tk else (0.,0.,1.4),fN=(-24*q-6,-8*q),fF=(20-16*q,-8*(1-q)));mo(c,X,1026,4.6,1,8.,sh=False,up=up,**b)
        if not tk: thing(c,'domino',X+10,1026-4.6*(up+112),1.57+.06*(1-2*q)*(u<8),4.6,8.)
        else: y=step(u,[(14,300.),(16,60.),(18,-260.)]);thing(c,'domino',X+30,y,1.2,4.6,8.)
        if u>=8: p=step(u,[(8,(1250.,-120.)),(10,(1130.,200.)),(12,(1080.,380.)),(14,(1080.,260.)),(16,(1100.,40.)),(18,(1120.,-300.))]);reach(c,(1500,-420),p,'open' if u<12 else 'fist',2.6,2.2)
    else:                                                        # stamps
        u=v-42;nearwall(c,floor=0,lamp=.18);w=6.;R=(120,-170);L_=(-120,-170)
        b=step(u,[(0,dict(look=(.8,-.3),mouth='grit',hF=(150,-190,'open',.4),hN=(-90,-60,'fist',.2),lean=.10)),(2,dict(look=(.8,.3),mouth='grit',hF=(150,-90,'open',1.0),hN=(-90,-60,'fist',.2),lean=.14)),(4,dict(look=(.8,-.3),mouth='grit',hF=(150,-190,'open',.4),hN=(-90,-60,'fist',.2),lean=.10)),(6,dict(look=(.2,.2),mouth='flat',hF=(40,-150,'flat',.2),hN=(-30,-150,'flat',.2),over='F')),
            (8,dict(look=(-.8,-.3),mouth='grit',hN=(-160,-190,'open',-.4),hF=(90,-60,'fist',.2),lean=-.10)),(10,dict(look=(-.8,.3),mouth='grit',hN=(-160,-90,'open',-1.),hF=(90,-60,'fist',.2),lean=-.14)),(12,dict(look=(-.8,-.3),mouth='grit',hN=(-160,-190,'open',-.4),hF=(90,-60,'fist',.2),lean=-.10)),(14,dict(look=(0.,.0),mouth='flat',eye=(.05,.05),hN=(-26,-196,'flat',.2),hF=(90,-60,'fist',.2),over='N',nod=-.1)),(16,dict(look=(.05,.5),mouth='flat',eye=(1.1,1.1),pup=.8,hN=(-90,-60,'rest',.2),hF=(90,-60,'rest',.2))),(20,dict(look=(.05,.5),mouth='o',m=1.,eye=(.05,.05),sy=1.06,nod=-.12,hN=(-90,-60,'rest',.2),hF=(90,-60,'rest',.2)))])
        fl(c,900,1250,3.4,1,7.,sh=False,**{**dict(turn=.25,eye=(1.1,1.1),earN=(-.6,.5,1.),earF=(.6,.5,1.)),**b})
        if u<16: H=b['hF'] if u<8 else b['hN'];sx,sy_,sa=900+3.4*H[0]*1.02+(66 if u<6 else 0 if u<8 else -66 if u<14 else 40),1250+3.4*H[1]-70,(.2,.9,-.2)[(u//2)%3]
        elif u<20: sx,sy_,sa=930,700,.05+.05*((u//2)%2)
        else: z=u-20;sx,sy_,sa=930+190*z,700-70*z,.4*z
        thing(c,'stamp',sx,sy_,sa,2.7,7.);u>=20 and [puffy(c,1010+110*i+90*(u-20),700-30*i-40*(u-20),46+10*i,(u-20)/8.,i,w=7.) for i in range(3)]
    pull_(c,(2300,500),v,9,31,.8,(-60,1980,-40,1100),9.);vignette(c,WARM,.7);return fr.arr()
def hose(x,B):
    """where the hose is thicker, and what's just coming through"""
    t=b=0.
    for k,X in B:
        u=x-X
        if k=='comb' and abs(u)<360: t+=70*min(1.,(360-abs(u))/40.);b+=70*min(1.,(360-abs(u))/40.)+(70 if (u+360)%104<52 else 0)
        if k=='key': t+=130*math.exp(-((u+200)/105.)**4)+(26 if -100<u<300 else 0);b+=130*math.exp(-((u+200)/105.)**4)+(26 if -100<u<300 else 0)+(80 if 150<u<200 or 240<u<290 else 0)
        if k=='domino' and abs(u)<120: t+=150;b+=150
        if k=='tooth': t+=100*math.exp(-(u/90.)**4);b+=110*(math.exp(-((u-50)/30.)**2)+math.exp(-((u+50)/30.)**2))
    return t,b
def w4(v):
    """v 0..38. His neck, near. What a neck looks like when it swallows a comb. A key. A tooth. A domino. It knows no manners"""
    fr=Frame('#5F7180');c=fr.c;[c.drawRect(skia.Rect(i*300-90,-10,i*300+60,800),fillp('#6A7D8C')) for i in range(8)];c.drawPath(topath(np.array([(1300,-10),(1720,-10),(1300,800),(880,800)])),fillp('#E9CB8C',.5));c.drawRect(skia.Rect(-10,800,1930,1090),fillp('#A06A44'));c.drawRect(skia.Rect(-10,794,1930,806),fillp(INK));c.drawPath(topath(ellp(960,960,1200,50,30)),fillp('#3A1D14',.4))
    s=(v//2)*2*128.;B=[(k,X-s) for k,X in(('comb',2100.),('key',2980.),('tooth',3560.),('domino',3960.))];h=hum(v,4.)
    xs=np.arange(-60,1990,13);T=[];U=[]
    for x in xs: t,b=hose(x,B);y=560+50*sin(x*.0021+.6)+h;T.append((x,y-150-t));U.append((x,y+150+b))
    P=Pen(c,11.,None,2);X_=np.array(T+U[::-1]);p=topath(X_);c.drawPath(p,fillp('#4B4757'));c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(topath(np.array([(x,y+70) for x,y in T]+U[::-1])),fillp('#3B3746'));c.drawPath(topath(np.array([(x,y+22) for x,y in T]+[(x,y+44) for x,y in T][::-1])),fillp('#77728A',.9))
    for x in range(-40,1980,92): i=min(len(xs)-1,max(0,int((x+60)/13)));a,b=T[i],U[i];Pen(c,8.).stroke(cr([(a[0]+18,a[1]),(a[0]-10,(a[1]+b[1])/2),(b[0]+18,b[1])],False),8.,False,(.05,.05),col='#23202C')
    c.restore();[P.stroke(np.array(L),11.,False,(0,0)) for L in(T,U)]
    for k,X in B: abs(X-960)<700 and [dash(c,X+sg*0+260+60*i,360-30*i,X+420+60*i,330-30*i,9,'#FFF1D8',.6) for i in range(2) for sg in(1,)]
    vignette(c,WARM,.6);return fr.arr()
def w6(v):
    """v 0..46. The bag from behind, and far off, small, the sofa. One can see what he has eaten. It isn't enough. He rolls on"""
    fr=Frame('#5F7180');c=fr.c;dx=step(v,[(0,0.),(32,0.),(34,-34.),(36,-46.),(40,-84.),(42,-96.)]);k=1.+.0*v
    [c.drawRect(skia.Rect(i*210-60,-10,i*210+40,420),fillp('#6A7D8C')) for i in range(10)];c.drawRect(skia.Rect(-10,400,1930,1090),fillp('#A06A44'));[c.drawPath(topath(np.array([(1500+(i-4)*70,440),(1500+(i-4)*70+5,440),(1500+(i-4)*520+16,1100),(1500+(i-4)*520,1100)])),fillp('#6B4028')) for i in range(-3,9)];c.drawPath(topath(np.array([(1180,440),(1480,440),(1300,1100),(500,1100)])),fillp('#DDA45C',.55))
    P=Pen(c,6.);P.shape([(1240,-20,0),(1960,-20,0),(1960,330,0),(1240,330,0)],'#8C2F36');c.drawRect(skia.Rect(1240,330,1940,440),fillp('#1E1118'));tassels(c,1240,1960,326,404,14,-10-6*((v//2)%2),w=4.,cols=('#B5743A','#A5652F'));P.line([(1240,440),(1960,440)],5.,(0,0))
    X=1330+dx*-1.2;c.save();c.translate(X,470);c.scale(.62,.62);hd=Pen(c,8.);c.drawPath(topath(ellp(0,10,250,26,20)),fillp('#3A1D14',.45));hd.shape([(-230,0,0),(-240,-110),(-150,-210),(0,-236),(150,-210),(240,-110),(230,0,0)],EN);[hd.shape(ell(sg*88,-270,74,74,n=18),'#7B7486') for sg in(-1,1)];hd.shape([(-250,-4,0),(250,-4,0),(262,30,0),(-262,30,0)],RU);c.restore()
    P2=Pen(c,12.,None,1);P2.tube([(X,400),(X-60,560),(980+dx,760),(700+dx,860)],(90,130,210,300),'#4B4757',ends=(False,False));[Pen(c,7.).stroke(cr(L,False),7.,False,col='#23202C') for L in([(X-60,470),(X-30,500),(X+30,480)],[(X-130,560),(X-60,610),(X+0,580)],[(1010+dx,640),(1080+dx,740),(1110+dx,820)],[(860+dx,680),(940+dx,800),(960+dx,930)])]
    wob=step(v,[(0,0.),(4,18.),(6,-8.),(8,0.),(14,18.),(16,-8.),(18,0.),(22,14.),(24,0.),(28,18.),(30,-6.),(32,0.)])
    c.save();c.translate(560+dx,1120);c.rotate(hum(v,.5)+wob*.12);c.scale(1+wob*.0012,1-wob*.0010);Q=Pen(c,14.,None,2);B=[(-90,-1240,0),(60,-1240,0),(120,-1080),(330,-860),(470,-520),(450,-160),(300,60),(-340,60),(-520,-160),(-520,-520),(-370,-860),(-150,-1080)];S=Q.shape(B,'#8F3B3F');light2(c,S,'#6C2A31','#B8615A',.5,.5,(40,-34),(-18,16));Q.stroke(S,None,True);Q.line([(-30,-1200),(-70,-800),(-60,-300),(-40,40)],9.,(.1,.1),'#5A2229')
    for kind,x,y,a,s,T in(('comb',150,-640,-.35,3.2,4),('key',-290,-560,.5,2.9,14),('tooth',230,-330,.3,3.1,22),('domino',-250,-190,-.25,2.6,28)):      # it presses from inside
        if v<T: continue
        z=step(v-T,[(0,1.12),(2,.95),(4,1.)]);Y=cr(R_(SIL[kind],a,x,y,s*z),True,6);c.drawPath(topath(Y+np.array([10,12])),fillp('#5A2229',.8));c.drawPath(topath(Y),fillp('#A84A48'));c.save();c.clipPath(topath(Y),doAntiAlias=True);c.drawPath(topath(Y+np.array([-14,-16])),fillp('#C8706A',.55));c.drawPath(topath(Y+np.array([12,14])),fillp('#A84A48'));c.restore();Q.stroke(Y,8.,True,col='#4A1A22')
        if kind=='comb': [Q.line([tuple(q) for q in R_([(-84+i*13.4,0),(-84+i*13.4,24)],a,x,y,s*z)],6.,(.1,.1),'#5A2229') for i in range(1,13,2)]
        if v-T<4: hits(c,x,y,210,290,(-2.7,-2.,-1.2,-.4,.4,2.7),11)
    c.restore();vignette(c,WARM,.6);return fr.arr()
# ---------------------------------------------------------------- 15: the wall afterwards
def moteline(c,wd=5.): s=1.24;chalkline(c,[(NX+a*s,NY+112*s*1.02+b*s) for a,b in MOUT],1.,wd);pinhead(c,NX,NY)
def w7(v):
    """v 0..92. He doesn't take his eyes off the door. The hand looks for the next thing. Domino? Gone. Tooth? Gone. Stamp? There. Something soft. He's got it over his head already"""
    cam=(1040,560,1.42);fr,c,w=farden(cam,());moteline(c);y=FYM;X=1330.;s=1.45
    c.drawPath(topath(np.array([(1940,150),(200,330),(200,1000),(1940,1000)])),fillp(BEAM,.20))
    q=lambda x_,y_:((x_-X)/s,(y_-y-40)/s);H=step(v,[(0,(1244.,352.,'open')),(4,(1236.,330.,'flat')),(6,(1244.,356.,'open')),(8,(1238.,334.,'flat')),(12,(1096.,336.,'open')),(14,(1090.,312.,'flat')),(16,(1096.,338.,'open')),(20,(968.,330.,'open')),(22,(960.,300.,'flat')),(24,(968.,330.,'open')),(28,(1010.,520.,'open')),(32,(1096.,690.,'open')),(34,(NX-6,752.,'flat')),(36,(NX-6,738.,'flat')),(40,(NX-2,742.,'fist')),(44,(1210.,470.,'fist')),(46,(1160.,392.,'fist')),(70,(1130.,520.,'fist')),(72,(NX-10,700.,'fist')),(74,(NX-10,716.,'open')),(76,None)])
    lift=44<=v<74;mb=dict(eye=(1.1,1.1),look=(.7,-.6),tuft=(.2,.5,1.1))
    if not lift:
        mb=step(v,[(0,mb),(20,dict(eye=(1.1,1.1),look=(-.6,-1.),tuft=(-.2,.5,1.1))),(28,dict(eye=(1.2,1.2),look=(0.,-1.),tuft=(-.1,.1,1.25))),(34,dict(eye=(.05,.05),tuft=(1.3,1.1,1.),sy=.82,sx=1.10)),(36,dict(eye=(1.1,1.1),look=(.3,-1.),tuft=(1.1,1.0,1.),sy=.90,sx=1.06)),(40,dict(eye=(1.3,1.3),look=(.3,-1.),tuft=(.1,.0,1.35),sy=1.06)),(74,dict(eye=(1.1,1.1),look=(.7,-.8),tuft=(.4,.8,1.),sy=.88,sx=1.08)),(78,dict(eye=(1.1,1.1),look=(.7,-.8),tuft=(.1,.4,1.1)))]);mo(c,NX-10,y-16,1.3,1,w,**mb)
    b=step(v,[(0,dict(look=(.9,-.1),mouth='grit',lean=-.06)),(20,dict(look=(.9,-.1),mouth='grit',lean=-.12)),(44,dict(look=(.95,-.1),mouth='grit',lean=-.18,browa=(.3,-.3),hF=(150,-180,'point',-.2),fF=(70,-30,-.4))),(50,dict(look=(.5,-.5),mouth='flat',lean=-.18,hF=(130,-150,'rest',-.2),fF=(70,-10,-.2))),(54,dict(look=(-.7,-.95),mouth='flat',lean=-.12,eye=(1.1,1.1),hF=(110,-60,'rest',0.))),(58,dict(look=(-.7,-.95),mouth='o',m=.3,lean=-.10,eye=(1.35,1.35),pup=.6,hF=(110,-60,'rest',0.),earN=(-.1,.0,1.15),earF=(.3,.0,1.12))),(66,dict(look=(-.7,-.9),mouth='flat',lean=-.06,eye=(1.2,1.2),pup=.7,hF=(110,-60,'rest',0.),earN=(-1.1,.9,1.),earF=(.9,.9,1.))),(72,dict(look=(-.8,.3),mouth='flat',lean=-.14,eye=(1.1,1.1),hF=(100,-50,'rest',0.),earN=(-1.1,.9,1.),earF=(.9,.9,1.))),(76,dict(look=(-.8,.3),mouth='flat',lean=.10,eye=(1.1,1.1),hN=(40,-60,'fist',.2),hF=(80,-60,'fist',.2),earN=(-1.2,1.,1.),earF=(1.,1.,1.),browa=(-.35,.35),brow=(.1,.1)))])
    if H: hx,hy=q(H[0],H[1]);b['hN']=(hx,hy,H[2],-.2 if v<44 else .2)
    fl(c,X,y+40,s,1,w,**{**dict(turn=1.,eye=(1.15,1.15),earN=(-.5,.2,1.05),earF=(.2,.2,1.05),hF=(110,-60,'rest',0.),over='N' if lift else ''),**b})
    if lift:                                                     # by the tuft, like everything before
        sw=step(v,[(44,.5),(46,-.25),(50,.10),(54,.0),(70,.10),(72,0.)]);hx,hy=H[0],H[1];c.save();c.translate(hx,hy+6);c.rotate(math.degrees(sw));mo(c,0,150,1.3,1,w,sh=False,**step(v,[(44,dict(eye=(1.35,1.35),look=(0.,.9),tuft=(0.,0.,1.5),hN=(-34,-60),hF=(36,-60),sy=1.12,sx=.93)),(50,dict(eye=(1.35,1.35),look=(0.,.6),tuft=(0.,0.,1.5),hN=(-24,-12),hF=(26,-12),sy=1.12,sx=.93)),(56,dict(eye=(1.2,1.2),look=(.8,.4),tuft=(0.,0.,1.5),hN=(-24,-12),hF=(26,-12),sy=1.12,sx=.93)),(72,dict(eye=(1.1,1.1),look=(.8,.0),tuft=(.1,.1,1.2),hN=(-24,-12),hF=(26,-12)))]));hand(Pen(c,w),0,0,-1.4,'fist',1,1.5);c.restore()
    if v in(4,5,8,9,14,15,22,23): hits(c,H[0],H[1],44,74,(-2.4,-1.5,-.6,2.6),6)
    pull_(c,(2300,600),v,7,41,.7,(300,1800,150,980),6.);return denout(fr,.6)
def w7b(v):
    """v 0..36. From up there, very near: what he has got in his hand looks at him"""
    from angles import fluff_top
    cam=Cam((-60,640,-330),(20,130,-690),1150,-4);fr,c=denp(cam,bed=False);c.drawPath(topath(np.array([(1930,-20),(1930,500),(-20,1100),(-20,300)])),fillp(BEAM,.30));X,Z=20,-690;blot(c,cam,X+30,Z,170,120,'#120A12',.5);q=(v//2)%2
    b=step(v,[(0,dict(look=(.9,.35),mouth='grit',browa=(.3,-.3),earN=(-1.2,.2,1.05),earF=(1.0,.2,1.05))),(4,dict(look=(.95,-.2),mouth='flat',earN=(-1.2,.2,1.05),earF=(1.0,.2,1.05))),(8,dict(look=(.98,-.30),mouth='flat',earN=(-1.2,.2,1.05),earF=(1.0,.2,1.05))),(12,dict(look=(.98,-.30),mouth='o',m=.4,eye=(1.35,1.35),pup=.55,earN=(-.7,.0,1.15),earF=(.7,.0,1.15),sy=.97)),(26,dict(look=(.98,-.30),mouth='o',m=.2,eye=(1.25,1.25),pup=.65,browa=(-.4,.4),brow=(.1,.1),earN=(-1.5,1.,1.),earF=(1.5,1.,1.)))])
    with stand(c,cam,X,Z,k=.62): fluff(c,0,0,1.55,5.,1,seed=2,**{**dict(btn=0,bisc=20,sew=1,turn=.12,eye=(1.1,1.1),nod=.42,stance=0.,sy=.92,sx=1.04,fN=(-40,0,0.),fF=(40,0,0.),hN=(-100,-50,'rest',.2),hide='F'),**b})
    sh=cam.p(X-96,170,Z);sw=step(v,[(0,.22),(2,-.12),(4,.06),(8,0.),(12,.04),(30,.0)]);hx,hy=1450.,96.
    armup(c,sh,(hx,hy),1.7,8.,'fist',-.4);c.save();c.translate(hx,hy+30);c.rotate(math.degrees(sw));S=4.7;mo(c,0,118*S,S,1,8.,sh=False,**step(v,[(0,dict(eye=(1.35,1.35),look=(-.6,.9),tuft=(0.,0.,1.45),hN=(-24,-12),hF=(26,-12),sy=1.10,sx=.94,fN=(-16,8),fF=(16,8))),(14,dict(eye=(1.35,1.35),look=(-.7,.6),tuft=(0.,0.,1.45),hN=(-24,-12),hF=(26,-12),sy=1.10,sx=.94,fN=(-16,8),fF=(16,8))),(20,dict(eye=(.05,.05),tuft=(0.,0.,1.45),hN=(-24,-12),hF=(26,-12),sy=1.10,sx=.94,fN=(-16,8),fF=(16,8))),(22,dict(eye=(1.2,1.2),look=(-.7,.6),tuft=(0.,0.,1.45),hN=(-24,-12),hF=(26,-12),sy=1.10,sx=.94,fN=(-16,8),fF=(16,8)))]));hand(Pen(c,8.),0,-20,-1.4,'fist',1,4.4);c.restore()
    pull_(c,(2300,700),v,6,45,.8,(-60,1980,-40,1100),9.);vignette(c,WARM,.7);return fr.arr()
def w7c(v): return w7(66+v)
def w8(v):
    """v 0..46. The two lamps have got the whole wall to themselves. Nothing. Nothing. Nothing. And there: one that still has somebody"""
    fr=Frame('#1E131B');c=fr.c;c.save();c.translate(960,540);c.rotate(-5);c.scale(1.16,1.16);c.translate(-900,-520)
    from places import under
    under(c,30,things=(),lit=.55);outline(c,'cap',*(700,470),0,1.10);moteline(c,6.);c.drawRect(skia.Rect(-100,-100,2100,1200),fillp('#160C14',.42))
    x,y,r=step(v,[(0,(470.,310.,150.)),(6,(490.,310.,150.)),(8,(730.,306.,150.)),(14,(740.,306.,150.)),(16,(960.,310.,150.)),(20,(1090.,316.,130.)),(24,(1236.,330.,130.)),(28,(1150.,420.,150.)),(30,(NX+4,NY+70,164.))])
    c.save();p=skia.Path();[p.addOval(skia.Rect(x+dx-r*q,y+dy-r*q,x+dx+r*q,y+dy+r*q)) for dx,dy,q in((-r*.55,0,1.),(r*.62,8,.82))];c.clipPath(p,doAntiAlias=True);under(c,30,things=(),lit=1.);outline(c,'cap',700,470,0,1.10);moteline(c,6.5);c.drawRect(skia.Rect(-100,-100,2100,1200),fillp(BEAM,.30));c.restore()
    lk=v>=30;CH.fback(c,760,1010,1.5,6.,0,cook=False,capp=True,still=step(v,[(0,-.2),(24,-.1),(30,1.0),(34,.8)]),arms=lambda sg:((sg*92,-30),sg*.3,'rest'))
    if v<34: moteback(c,1040,1020,1.7,6.,**step(v,[(0,dict(tuft=(-.4,.4,1.1))),(8,dict(tuft=(-.2,.4,1.1))),(20,dict(tuft=(.1,.4,1.1))),(30,dict(tuft=(.1,.1,1.35),sy=1.05))]))
    else: mo(c,1040,1020,1.7,-1,6.,eye=(1.2,1.2),look=(.8,-.7),tuft=(.1,.2,1.2))
    c.restore();vignette(c,WARM,.75);return fr.arr()
# ---------------------------------------------------------------- 16, 17: the front door
def w9(v):
    """v 0..48. Flup. The front door goes, one tassel after the other. Behind it there's him. There's no other door"""
    from chase import fback
    fr=Frame('#E3AE66');c=fr.c;c.drawRect(skia.Rect(-10,-10,1930,1090),fillp('#7D8E99'));c.drawRect(skia.Rect(-10,700,1930,1090),fillp('#C98A55'));T=(6,10,13,16,18,20,21,22,23,24,25,26);O=(6,3,8,5,9,1,7,2,4,10,0,11);g=v>=26
    ms=step(v,[(0,1.9),(26,2.0),(30,2.18),(32,2.10),(38,2.34),(40,2.26)]);op=step(v,[(0,.30),(6,.62),(8,.34),(10,.62),(12,.34),(14,.70),(18,.80),(26,.95),(30,1.14),(32,1.06),(38,1.2),(40,1.12)]);my=690+(6*(-1)**(v//2) if v>=6 else 0);faceM(c,960,my,ms,v,op=op,wob=5.);M=(960,my+60)
    gone=[o for t,o in zip(T,O) if v>=t]
    for t,o in zip(T,O):
        if t<=v<t+6: z=(v-t)/6.;x0=80+160*o;x=x0+(M[0]-x0)*z;y=300+(M[1]-300)*z;c.save();c.translate(x,y);c.rotate(200*z*(1 if o%2 else -1));k=1-.75*z;c.scale(k,k);Pen(c,8.).shape([(-70,-260,0),(70,-260,0),(60,100),(0,330,0),(-60,100)],('#6E2A2E','#5C2226')[o%2]);c.restore()
    tassels(c,0,1920,60,880,12,0.,gone,v//2,w=9.);P=Pen(c,10.)
    # our side: the floor, the slats, dark
    lift=step(v,[(0,0.),(30,-26.),(32,-10.),(38,-46.),(40,-26.)]);P.shape([(-40,-60,0),(1960,-60,0),(1960,96+lift,0),(-40,96+lift,0)],'#5A2829');P.shape([(-40,-60,0),(1960,-60,0),(1960,30+lift,0),(-40,30+lift,0)],'#3B2029')
    P.shape([(-40,930,0),(1960,930,0),(1960,1140,0),(-40,1140,0)],'#5C4146');[P.line([(960+(i-6)*170,934),(960+(i-6)*330,1100)],6.,(0,0),'#2B1B22') for i in range(13)];c.drawPath(topath(np.array([(300,934),(1620,934),(1900,1100),(20,1100)])),fillp(BEAM,.10+.18*g))
    st=step(v,[(0,.0),(6,-1.0),(8,-.6),(20,-1.1),(26,-.8),(30,-1.3)])+(.12 if (v//2)%2 and v>=20 else 0);X=step(v,[(0,820.),(26,800.),(28,740.),(30,752.)]);hold=v>=28
    fback(c,X,1064,1.75,7.,0,cook=False,capp=True,still=st,arms=lambda sg:((sg*150,-96),sg*.7,'open') if (hold or v>=6) else ((sg*92,-30),sg*.3,'rest'));mx=step(v,[(0,1130.),(26,1120.),(28,560.),(30,520.)]) if False else step(v,[(0,1130.),(26,1140.),(30,1090.)]);moteback(c,mx,1064,2.1,7.,tuft=(-.2+.1*((v//2)%2),.2,1.3) if v>=6 else (.1,.4,1.1),hN=(-34,-24),hF=(36,-24),lean=.08 if v>=6 else 0.)
    pull_(c,M,v,12 if v<26 else 20,51,1.,(-160,2080,-100,1200),9.);vignette(c,WARM,.75);return fr.arr()
def w10(v):
    """v 0..30. One last thing on the floor. They're in it, upside down and very small. It doesn't want to stay either"""
    fr=Frame('#5C4146');c=fr.c;c.drawRect(skia.Rect(-10,-10,1930,420),fillp('#543A40'));[c.drawRect(skia.Rect(-10,y,1930,y+7),fillp('#2B1B22')) for y in(150,415,760)];c.drawPath(topath(np.array([(700,-10),(1100,-10),(700,1090),(100,1090)],float)),fillp('#C98A55',.62));c.drawPath(topath(np.array([(1930,40),(-10,420),(-10,1090),(1930,1090)],float)),fillp(BEAM,.22))
    x=step(v,[(0,820.),(8,812.),(10,830.),(12,818.),(14,850.),(16,930.),(18,1090.),(20,1380.),(22,1830.),(24,2500.)]);r=270.;y=620.;th=(x-820)/r;P=Pen(c,11.,None,1)
    if x<2300:
        c.drawPath(topath(ellp(x-70,y+r*.96,r*1.05,44,30)),fillp('#1E0F14',.55));X=P.pts(ell(x,y,r,r,n=26));p=topath(X);c.drawPath(p,fillp('#3F6F70'));c.save();c.clipPath(p,doAntiAlias=True)
        c.drawRect(skia.Rect(x-r,y-r,x+r,y-30),fillp('#5C7F6E'));c.drawRect(skia.Rect(x-r,y-30,x+r,y+r),fillp('#345A60'));c.drawPath(topath(np.array([(x+r,y-r),(x-60,y-30),(x+40,y+r),(x+r,y+r)])),fillp(BEAM,.35))
        c.save();c.translate(x,y);c.rotate(math.degrees(th));[c.drawPath(topath(cr([(20*k-60,-220),(60+40*k,-60),(-30+50*k,80),(30+30*k,230),(76+30*k,220),(24+50*k,70),(112+40*k,-70),(20*k-14,-225)],True)),fillp(col,.80)) for k,col in((-1,'#B8483C'),(1,'#D9A63E'))];c.restore()
        c.save();c.translate(x-40,y-44);c.scale(1,-1);k=.95;fl(c,-40,0,k*.72,1,5.,sh=False,turn=.8,look=(.9,-.1),mouth='flat',eye=(1.25,1.25),pup=.7,earN=(-.6,.3,1.),earF=(.3,.3,1.));mo(c,110,0,.95,1,5.,sh=False,eye=(1.2,1.2),look=(.9,-.1),tuft=(.3,.2,1.2));c.restore()
        c.drawPath(topath(ellp(x-100,y-150,46,30,16)),fillp('#FFFFFF',.8));c.restore();P.stroke(X,None,True)
    if v>=14: [dash(c,x-r-60-110*i,y+130-120*i,x-r-260-170*i,y+136-122*i,11,'#FFF1D8',.6) for i in range(3) if x<2600]
    if 24<=v<28: c.save();c.restore();hits(c,1920,560,60,190,(2.5,pi,3.8),16)
    vignette(c,WARM,.65);return fr.arr()
def w11(v):
    """v 0..48. Out of his mouth. What he'd have next. Two heels leave four lines on the floor, and the lines get longer"""
    cam=(745,735,1.62);w=lwz(cam);fr,c,PL=den(30,cam,things=(),cap_=False);outline(c,'cap',700,470,0,1.10);moteline(c);c.drawPath(topath(np.array([(260,FYM+100),(1200,FYM+100),(1000,FYM-560),(460,FYM-560)])),fillp(BEAM,.30))
    k,y=step(v,[(0,(.62,-96.)),(6,(.66,-88.)),(8,(.80,-56.)),(10,(.78,-60.)),(18,(.98,-14.)),(20,(.95,-20.)),(28,(1.24,50.)),(30,(1.19,40.)),(38,(1.50,118.)),(40,(1.44,104.))]);q=(v//2)%2;y+=FYM;X=700.
    for g in(-52,-30,30,52): c.drawPath(topath(np.array([(X+g*.62-3,FYM-94),(X+g*.62+3,FYM-94),(X+g*k*1.12+9*k,y+4),(X+g*k*1.12-9*k,y+4)])),fillp('#2B1B22',.85))
    j=6*(1-2*q)*.35
    fl(c,X+j,y,1.2*k,1,w*1.1,turn=0.,look=(0.,-.35),mouth='grit' if v<38 else 'scream',m=.8,eye=(1.3,1.3),pup=.6,browa=(-.35,.35),brow=(.2,.2),hN=(-120,-40+6*q,'open',.5),eN=-.3,hF=(168,-150,'fist',.1),eF=.3,earN=(-2.4+.12*q,.5,1.1),earF=(2.4-.12*q,.5,1.1),fN=(-46,8,-.3),fF=(46,8,.3),sy=.90,sx=1.08)
    a=.5+.10*(1-2*q);hx,hy=X+168*1.2*k+j,y-150*1.2*k;c.save();c.translate(hx,hy);c.rotate(math.degrees(a));mo(c,60*k,64*k,1.75*k,1,w*1.1,sh=False,rot=1.2,eye=(1.35,1.35),look=(0.,-.4),tuft=(-1.4,-.5,1.3),hN=(-40,-60),hF=(-10,-90),fN=(-22,8),fF=(22,2));c.restore()
    for i in range(5 if v>=8 else 0): u=((v+i*2)%8)/8.;puffy(c,X+(-90+45*i)*k,y+(10+70*u)*k,30*k,u,i)
    fr.end();maw(c,step(v,[(0,.60),(8,.72),(10,.66),(18,.80),(20,.72),(28,.90),(30,.80),(38,1.0),(40,.90)]));pull_(c,(960,1500),v,14,61,.9,(200,1720,60,300),9.);vignette(c,WARM,.6);return fr.arr()
# ---------------------------------------------------------------- 18: what else hangs on the wall
def noface(c,x,y,s,w,**k): mo(c,x,y,s,1,w,sh=False,button=False,**k);dent_(Pen(c,w),x+3*s,y-41*s,20*s)
def w12(v):
    """v 0..70. Everything with a line round it has gone. There is one line left, and who is in that? It looks down at itself. Then it stands as straight as on the first day, and takes hold"""
    v+=16;fr=Frame('#4A3440');c=fr.c;nearwall(c,lamp=.20);S=4.3;x,y=1260.,800.;chalkline(c,[(x+a*S,y+b*S) for a,b in MOUT],1.,10.);c.drawPath(circle(x,y-127*S,20,20),fillp(INK));c.drawPath(circle(x,y-127*S,15,15),fillp('#D9553F'))
    q=(v//2)%2;W=.25+.10*q;X=700.;Y=1046.;s=5.4;c.drawPath(ellpth(X,1052,250,34),fillp('#120A12',.5));T=62
    b=step(v,[(0,dict(look=(-.95,-.7),tuft=(W,.5,1.1))),(8,dict(look=(-.6,-.95),tuft=(W,.5,1.1))),(14,dict(look=(-.1,-1.),tuft=(W,.5,1.1))),(20,dict(look=(.45,-.9),tuft=(W,.5,1.1))),(26,dict(look=(.85,-.25),tuft=(W-.1,.3,1.2),eye=(1.25,1.25))),(36,dict(look=(0.,.95),tuft=(W+.3,.8,1.),nod=.1,hN=(-14,-30),hF=(20,-30))),(44,dict(look=(.95,.05),tuft=(W,.4,1.1),eye=(1.15,1.15))),(50,dict(tuft=(.0,.9,.9),sy=.84,sx=1.10,look=(.95,0.),eye=(.05,.05))),(52,dict(tuft=(0.,0.,1.4),sy=1.10,sx=.95,look=(.95,0.),eye=(1.1,1.1),hN=(-20,-17,),hF=(23,-17))),(58,dict(tuft=(.0,.05,1.3),sy=1.03,look=(.6,.3),eye=(1.1,1.1),hN=(-24,-44),hF=(28,-44)))])
    b=dict(b);b.pop('nod',0)
    if v<T: mo(c,X,Y,s,1,8.,sh=False,**{**dict(eye=(1.1,1.1),hN=(-24,-16),hF=(26,-16)),**b})
    else:
        u=v-T;H=step(u,[(0,(700.,800.,.0)),(2,(730.,790.,.7)),(4,(790.,770.,1.57)),(6,(860.,740.,1.57)),(8,(960.,700.,1.6)),(10,(1000.,690.,1.57))]);hx=(H[0]-X)/s;hy=(H[1]-Y)/s;noface(c,X,Y,s,8.,tuft=(.15+.08*q,.3,1.2) if u>=4 else (0.,0.,1.5),sy=1.02,hN=(hx-14,hy+8),hF=(hx-2,hy+12),lean=.06 if u>=6 else 0.);button(Pen(c,8.),H[0],H[1],20.6*s*.92,H[2]+.06*(1-2*q)*(u>=8))
        for g in(-1,1): hand(Pen(c,8.),H[0]+g*84-6,H[1]+92,g*-.2-1.2,'fist',g,2.7)
        2<=u<6 and hits(c,X+16,Y-41*s,130,190,(-2.6,-1.9,-1.2,-.5,2.6),11)
    pull_(c,(2300,600),v,11,71,.8,(-60,1980,-40,1000),9.);vignette(c,WARM,.65);return fr.arr()
def w13(v):
    """v 0..30. Two holes in a piece of brass. It has nothing else. It holds out what it has"""
    fr=Frame('#3A2832');c=fr.c;c.drawPath(topath(np.array([(1930,-20),(500,-20),(100,1100),(1930,1100)])),fillp('#6E5240'));c.drawPath(topath(np.array([(1930,-20),(1150,-20),(900,1100),(1930,1100)])),fillp(BEAM,.50));q=(v//2)%2
    dx=step(v,[(0,0.),(12,26.),(14,40.),(16,6.),(24,20.)]);P=Pen(c,13.,None,1);a=step(v,[(0,-.1),(12,.05),(14,.14),(16,-.06)])+.025*(1-2*q);x,y=960+dx,470.
    P.tube([(420,1300),(560,980),(740,760)],(210,230,220),FU,ends=(False,False));P.shape([(600,820),(640,700),(790,640),(980,650),(1150,640),(1200,700),(1120,770),(980,800),(860,900),(690,920)],FU)
    button(P,x,y,250,a);Pen(c,8.).stroke(cr([(x-66,y+16),(x+10,y-30-20*q),(x+66,y+10),(x+230,y-60+36*q),(x+420,y-20-50*q),(x+560,y+30*q-30)],False),11.,False,(.05,.5),col='#E9D7A6')
    P.shape([(x-236,y+150),(x-206,y+40),(x-150,y+22),(x-120,y+80),(x-128,y+210),(x-180,y+330),(x-260,y+300)],FU);[P.line([(x-190+i*8,y+76+i*4),(x-160+i*6,y+84)],8.,(.2,.3)) for i in(0,)]
    pull_(c,(2400,420),v,15,81,1.,(-60,1980,-40,1100),12.);vignette(c,WARM,.6);return fr.arr()
def w14(v):
    """v 0..44. Now he sees what he has taught it"""
    fr=Frame('#000000');c=fr.c;o=step(v,[(0,1.05),(8,1.10),(18,.05),(20,1.),(30,.72)]);lk=step(v,[(0,(.75,.55)),(6,(.45,.60)),(12,(.0,.10)),(20,(-.05,.05)),(30,(.45,.45))]);br=step(v,[(0,.0),(6,.05),(12,.12),(20,.16),(30,-.16)])
    faceclose(c,0,(o,o),lk,900,step(v,[(0,560),(12,566),(18,580),(20,560)]),1.16,brow=br,pup=step(v,[(0,1.),(12,.72),(30,1.1)]));c.drawPath(topath(np.array([(1930,-20),(1250,-20),(1060,1100),(1930,1100)])),fillp(BEAM,.36))
    q=(v//2)%2;[Pen(c,9.).stroke(cr([(60+i*210,150+90*hs(i,9)+(700 if i%2 else 0)),(150+i*210,140+90*hs(i,9)+14*q+(700 if i%2 else 0)),(230+i*210,170+90*hs(i,9)-10*q+(700 if i%2 else 0))],False),9.,False,(.1,.5),col=FUD) for i in range(9)]
    pull_(c,(2400,500),v,10,91,1.,(-60,1980,-40,1100),11.);vignette(c,WARM,.65);return fr.arr()
# ---------------------------------------------------------------- 19: no
def w15(v):
    """v 0..88. A hand round a small hand. Back. On again, with the thumb, a quarter turn. No. No. No"""
    cam=(1230,FYM-150,2.25);fr,c,w=lampden(cam,2230,hx=215,hy=-205+hum(v,3.),jaw=.80+.03*((v//2)%2),bm=(1990,420,1600,.26));X=1070.;XM=1310.;y=FYM;P=Pen(c,w);q=(v//2)%2;sm=1.75;bx0,by0=XM+3*sm,y-41*sm
    B=step(v,[(0,(1424.,FYM-104,1.57)),(12,(1418.,FYM-100,1.57)),(14,(1384.,FYM-94,1.5)),(16,(1340.,FYM-80,1.4)),(18,(bx0,by0,1.4)),(24,(bx0,by0,1.4)),(26,(bx0,by0,.9)),(28,(bx0,by0,.3)),(30,None)]);ff=v>=30
    if ff: mo(c,XM,y,sm,1,w,**step(v,[(30,dict(eye=(.05,.05),tuft=(.9,.9,1.),sy=.92,sx=1.05)),(36,dict(eye=(1.1,.05),look=(-.8,-.7),tuft=(.5,.6,1.05))),(40,dict(eye=(1.15,1.15),look=(-.8,-.7),tuft=(.3,.4,1.1))),(58,dict(eye=(1.15,1.15),look=(.8,-.2),tuft=(.3,.4,1.1))),(64,dict(eye=(1.15,1.15),look=(-.8,-.7),tuft=(.2,.4,1.1))),(74,dict(eye=(.05,.05),look=(-.8,-.7),tuft=(1.2,1.0,1.),sy=.94))]))
    else:
        hx,hy=(B[0]-XM)/sm,(B[1]-y)/sm;pr=18<=v;noface(c,XM,y,sm,w,tuft=(.3+.08*q,.4,1.15) if not pr else (1.,.8,1.),sy=1. if not pr else step(v,[(18,.80),(20,.88),(24,.86)]),sx=1. if not pr else 1.08,hN=(hx-12,hy+8) if v<18 else (-26,-16),hF=(hx-4,hy+12) if v<18 else (28,-16),lean=.06 if v<14 else 0.);button(P,B[0],B[1]+(0 if not pr else 8),20.6*sm*.95,B[2])
    HF=step(v,[(0,(-1,)),(4,(1180.,FYM-190,'open',.3)),(6,(1330.,FYM-170,'open',.5)),(8,(1398.,FYM-112,'flat',.5)),(10,(1400.,FYM-106,'fist',.3)),(14,(1368.,FYM-98,'fist',.3)),(16,(1326.,FYM-86,'fist',.3)),(18,(1296.,FYM-78,'flat',.1)),(24,(1300.,FYM-80,'flat',.1)),(26,(1298.,FYM-76,'fist',.5)),(28,(1296.,FYM-74,'fist',.0)),(32,(1230.,FYM-90,'open',.2)),(36,(-1,)),(72,(1296.,FYM-170,'open',.5)),(74,(1304.,FYM-138,'flat',.3)),(78,(1304.,FYM-132,'flat',.3))])
    b=step(v,[(0,dict(look=(.85,.35),mouth='o',m=.3,eye=(1.2,1.2),browa=(-.4,.4),brow=(.1,.1),earN=(-.75,1.,1.),earF=(.75,1.,1.))),(4,dict(look=(.85,.35),mouth='flat',eye=(.95,.95),lean=.10,browa=(-.45,.45),brow=(.12,.12),earN=(-.8,.6,1.),earF=(.4,.6,1.))),(18,dict(look=(.85,.45),mouth='flat',eye=(.8,.8),lean=.12,browa=(-.45,.45),brow=(.12,.12),earN=(-.8,.6,1.),earF=(.4,.6,1.))),(36,dict(look=(.85,.35),mouth='flat',eye=(1.,1.),lean=.04,earN=(-.6,.7,1.),earF=(.5,.7,1.))),
        (44,dict(turn=.55,look=(.6,.3),mouth='flat',eye=(.05,.05),earN=(-1.3,-.3,1.05),earF=(-.6,-.3,1.05))),(47,dict(turn=1.,look=(.85,.35),mouth='flat',eye=(.05,.05),earN=(.4,.3,1.05),earF=(1.1,.3,1.05))),(50,dict(turn=.55,look=(.6,.3),mouth='flat',eye=(.05,.05),earN=(-1.3,-.3,1.05),earF=(-.6,-.3,1.05))),(53,dict(turn=1.,look=(.85,.35),mouth='flat',eye=(1.,1.),earN=(-.6,.7,1.),earF=(.5,.7,1.))),(64,dict(look=(.85,.35),mouth='smile',m=.3,eye=(1.,1.),lean=.05,browa=(-.35,.35),earN=(-.6,.7,1.),earF=(.5,.7,1.)))])
    if len(HF)>1: b['hF']=((HF[0]-X)/1.25,(HF[1]-y)/1.25,HF[2],HF[3]);b['over']='F'
    fl(c,X,y,1.25,1,w,**{**dict(turn=1.,hN=(-60,-34,'rest',.2),hF=(96,-40,'rest',.1),eF=.3),**b})
    if 18<=v<22: hits(c,bx0,by0,52,80,(-2.4,-1.6,-.8,2.6,.5),6)
    if 26<=v<30: P.line([(bx0+58*cos(a),by0+58*sin(a)) for a in np.linspace(-2.2,-.6,8)],5.,(.1,.6),'#FFF1D0')
    fr.end();pull_(c,(2300,520),v,8,101,.8,(-60,1980,-40,1000),8.);vignette(c,WARM,.7);return fr.arr()
def w16(v):
    """v 0..48. He stands with his back to it. It comes one step nearer. He doesn't turn round for that"""
    fr=Frame('#7D8E99');c=fr.c;c.drawRect(skia.Rect(-10,640,1930,1090),fillp('#C98A55'));s=step(v,[(0,2.35),(14,2.60),(16,2.50),(28,2.85),(30,2.72)]);op=step(v,[(0,1.05),(14,1.22),(16,1.12),(28,1.32),(30,1.22)]);k=step(v,[(0,0),(14,16),(16,-6),(18,0),(28,18),(30,-6),(32,0)]);faceM(c,960,600+k+(s-2.35)*120,s,v,op=op,wob=5.)
    P=Pen(c,10.);P.shape([(-40,-60,0),(1960,-60,0),(1960,56+k*.6,0),(-40,56+k*.6,0)],'#5A2829');q=(v//2)%2
    P.shape([(-40,936,0),(1960,936,0),(1960,1140,0),(-40,1140,0)],'#5C4146');[P.line([(960+(i-6)*170,940),(960+(i-6)*330,1100)],6.,(0,0),'#2B1B22') for i in range(13)];c.drawPath(topath(np.array([(380,940),(1540,940),(1800,1100),(120,1100)])),fillp(BEAM,.28))
    e=.06*(1-2*q);X=880.;Y=1040+k*.5;fl(c,X,Y,1.55,1,7.,**{**dict(turn=.8,look=(.8,.4),mouth='flat',eye=(1.,1.),hN=(-60,-34,'rest',.2),hF=(118,-72,'flat',.3),over='F',eF=.3,earN=(-.35+e,-.6,1.12),earF=(.25+e,-.6,1.12),browa=(-.3,.3)),**step(v,[(0,{}),(14,dict(eye=(.05,.05),earN=(-.1+e,-.3,1.2),earF=(.1+e,-.3,1.2))),(18,{}),(28,dict(eye=(.05,.05),earN=(-.1+e,-.3,1.2),earF=(.1+e,-.3,1.2))),(32,dict(mouth='smile',m=.3))])})
    mo(c,1100,Y+4,2.1,-1,7.,**step(v,[(0,dict(eye=(1.2,1.2),look=(.7,-.7),tuft=(.2+e,-.3,1.25))),(14,dict(eye=(.05,.05),tuft=(.05+e,-.2,1.35),sy=.94)),(18,dict(eye=(1.2,1.2),look=(-.7,-.8),tuft=(.2+e,-.3,1.25))),(24,dict(eye=(1.2,1.2),look=(.7,-.7),tuft=(.2+e,-.3,1.25))),(28,dict(eye=(.05,.05),tuft=(.05+e,-.2,1.35),sy=.94)),(32,dict(eye=(1.1,1.1),look=(.7,-.7),tuft=(.2+e,-.3,1.25),lean=.10))]))
    pull_(c,(960,560),v,18,111,1.,(-160,2080,900,1300),9.);vignette(c,WARM,.75);return fr.arr()
SHOTS=[('w1',38),('w2',46),('w3',34),('w5',68),('w4',38),('w6',46),('w7',54),('w7b',36),('w7c',26),('w8',46),('w9',48),('w10',30),('w11',48),('w12',70),('w13',30),('w14',44),('w15',88),('w16',48)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
