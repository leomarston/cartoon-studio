"""Episode 1, "The Button", 6:20 to 7:00: a head start, which nobody gave them. Home. The outline fits. And the same picture as in the morning. Nine shots."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from light import *;import morning as MO
from morning import den,denend,him,bedback,bedfront,botcap,CAPX,gappic,GAPCAM,loc,walkb,ALL,U_,star4,brass,HM,WARM,dayend as dayend_
from places import outline,thing as pthing
from apart import homecookie,trail,cork_,SH_X,CKX,REST
from props_b import cookiebtn,crumbles
def asleft(c,w=LW,hole=False):
    """the room as he left it last night"""
    homecookie(c,hole=hole);trail(c,22,SH_X+80,1740);trail(c,14,SH_X-190,SH_X+200,9);cork_(c,*REST[0],w);pthing(c,'thimble',*REST[1],w);pthing(c,'marble',SH_X-232,FY-34 if 'FY' in globals() else FYM-34,-6.3,1.0,w)
from set2 import vignette
FYM=MO.FY;NI_LINE='#14121C'
# first light: what is bright goes peach, what is dark goes violet, and the two of them keep their own colours
DM=np.array([[1.02,.03,.03,2],[.02,.97,.01,1],[.0,.01,.99,0]],np.float32)
def _cv(*p): return np.clip(np.interp(np.arange(256),[a for a,_ in p],[b for _,b in p]),0,255).astype(np.uint8)
DL=np.dstack([_cv((0,24),(60,72),(130,140),(165,188),(200,250),(255,255)),_cv((0,10),(60,56),(130,136),(190,208),(255,242)),_cv((0,30),(60,76),(130,142),(190,180),(255,204))]).reshape(1,256,3)
def dw(f,k=1.): g=cv2.LUT(cv2.transform(f,DM),DL);return cv2.addWeighted(g,k,f,1-k,0) if k<1 else g
_things=things;import escape as ES
def things(c,*a,**k): from curl import KNO;ES.KNI[0]=KNO;_things(c,*a,**k);ES.KNI[0]=1770.
def mbig(c,t,x=560,y=960,s=1.62,**k): shadow(c,x+50,y+2,300,20,'#4A4460',.5);return big(c,x,y,s,t,**{**PARK,'lamp':1.,'pup':1.,**k})
# ------------------------------------------------------------------ 1: hrrm
def d1(t):
    if t<24: from looks import d1_nest;return d1_nest(t)
    if t>=84: from looks import d1_tail;return d1_tail(t-84)
    return d1_(t-24)
def d1_(t,z0=24.):
    """that's how they slept. Then the back end goes home, behind his own head, before he wakes up properly. By B: 0-24"""
    import curl as CU;v=KF(t,[(0,1.),(5,1.),(17,.37,'io')]);dx=KF(t,[(17,400.),(26,0.,'out')]);on=KF(t,[(0,1.),(6,1.),(12,0.,'io')]);cl=1-ez('io',(t-3)/8.)
    cam=KF(t+(z0-24.),[(-24,(1262,700,1.20)),(0,(1240,696,1.16)),(5,(1230,696,1.155)),(24,(998,689,1.05),'io'),(100,(985,680,1.10))]);fr,c=nbegin(cam,1.);w=4.8;r=KF(t,[(18,0.),(28,1.,'io'),(200,1.)]);ha=max(math.exp(-((t-40)/2.2)**2),math.exp(-((t-50)/2.6)**2))
    with nlayer(c):
        things(c,False);t<17 and (CU.nest(c,1-ez('io',(t-6)/14.)),CU.back(c,w,t,v,0.,0.,1 if t>5 else 0),CU.tailend(c,w,cl,0.,v,-1,False));lk=KF(t,[(0,(.1,.6)),(8,(.75,.25),'io'),(16,(.75,.25)),(22,(.1,-.7),'io'),(34,(.1,-.7)),(58,(.75,.45),'io'),(200,(.75,.45))]);ld=KF(t,[(0,.97),(4,.97),(9,.40,'io'),(20,.35),(26,.5),(38,.12,'io'),(56,.12),(62,.0),(200,.0)])
        bw=KF(t,[(57,0.),(63,1.12,'io'),(67,1.,'io'),(200,1.)]);wg_=sin(t*1.05)*bw;from looks import snap
        an=snap(t,[(0,0.),(35,.55),(37,1.),(40,0.),(46,1.),(50,0.)],.06);ko=max([0]+[(.7,1.15,.8,.45,.2)[t-T] for T in(40,50) if 0<=t-T<5])               # it breathes in. Once small, once large. Hrrm
        kh=dict(hx=78+70*r+10*ha-10*bw,hy=-66-130*r+16*ha+(112+5*abs(wg_))*bw,hr=.02-.10*r+.08*ha-.10*bw,jaw=.02+.34*ha+.26*bw,lid=(ld,ld),lida=(.05,.05),snarl=0.,low=.16*bw,look=lk,pole=.06*ha-.26*bw+.14*wg_,bag=.32+.25*r-.2*ha+.10*bw,bagsway=.22*wg_,lean=.05*bw)
        if t<17: shadow(c,890,964,430,20,'#4A4460',.5);c.save();c.translate(560,960);c.scale(1.62,1.62);CU.HD_.HEADS['34'](Pen(c,6.4/1.62,None,1),{**CU.VB,**PARK,'lamp':1.,'pup':1.,**kh},kh['hx'],kh['hy'],kh['hr']);c.restore();__import__('light').dusttop(c,kh)
        else:
            if 34<=t<56: kh.update(hx=kh['hx']-34*an+40*ko,hy=kh['hy']-46*an+26*ko,hr=kh['hr']-.16*an+.10*ko,jaw=.0 if an>.3 else kh['jaw']+.34*ko,lid=(.62,.62) if an>.3 else (1.,1.) if ko>.4 else kh['lid'],bag=kh['bag']+.45*an-.35*ko,look=(.1,-.8) if an>.3 else kh['look'])
            kh['hx']-=dx/1.62;mbig(c,t,x=560+dx,**kh)
            if t<42:                                             # the print of the hand is still there. Then it coughs
                import light;ddx,ddy,rr=((0,0,0.),(34,-86,.16))[t>=40];c.save();c.translate(dx+ddx,ddy);c.rotate(0);light.dusttop(c,{**kh,'hr':kh['hr']+rr});c.restore()
            if 41<=t<54: [puff(c,560+1.62*(kh['hx']-60+70*i)+dx+(10+5*i)*(t-41),960+1.62*(kh['hy']-150)-60-(16-3*(i%2))*(t-41)+1.1*(t-41)**2,50+12*(i%3),(t-41)/13.,i,4.,col='#F3EFF9',sh='#CFC5DC') for i in range(5)]
            pass
            t<27 and [puff(c,560+dx-250-60*i,952,44+8*i,((t*1.3+i*2.4)%9)/9.,i+t//7,4.,col='#E4DEEA',sh=SNC) for i in range(3)]
        [puff(c,560+1.62*400+(60+210*k/3.)*min(1.,(t-T)/3.)+26*(t-T),960-1.62*(150-26*(k%2))-14*(k-1)*(t-T)*.4,(46+16*(k%3))*(1. if T<45 else 1.45),(t-T)/13.,k,4.,col='#F1ECF6',sh=SNC) for T in(40,50) for k in range(3 if T<45 else 5) if 0<=t-T<13]
        X,s=LX,1.12;sq=.05*math.exp(-abs(t-41)*.4)+.06*math.exp(-abs(t-51)*.4);X-=22*on;bw_=ko if 40<=t else 0.;X+=26*bw_;hero(c,X,G,s,w,1,(EA+.25*ha+.5*bw_,EB,EL),look=(-.9,-.35),eye=(.05,.05) if bw_>.3 else (bl(t,78)*KF(t,[(0,.0),(7,.0),(13,1.,'io')]),)*2,lean=-.10*on+.20*bw_,mouth='smile' if t<36 else 'grit' if bw_>.3 else 'flat' if t<66 else 'o',m=.4,earF=(.05-.25*ha,.2,1.05),hN=(-98-56*on,-36-92*on,'open' if on>.5 else 'rest',.2-.9*on),hF=(122,-34,'rest',-.1),eN=.8,eF=-.8,sy=1-sq)
        t>=52 and (snowcap(c,X+6,G-212*s,1.25,-.06),snowcap(c,X-96,G-118*s,.62,-.5));t>=42 and t<52 and snowcap(c,X+10,G-212*s,.7,.05)
        q=dict(eye=(bl(t,20,80)*KF(t,[(0,.0),(9,.0),(14,1.,'io')]),)*2,lean=.24*on,look=(-.85,-.55),tuft=(.1+.6*ha,.4,1.05),hN=(-28,-22),hF=(30,-22),sy=1-sq*1.5)
        if t>=76: a=KF(t,[(76,0.),(80,1.,'io'),(200,1.)]);q.update(hF=(30-6*a,-22-22*a),sy=1+.05*max(0,sin((t-80)*.55))*(t>=80),jaw=0) if 0 else None
        t<14 and CU.tailend(c,w,cl,0.,v,-1);shadow(c,MXL+4+50*on,G+8,50,8,'#4A4460',.5);mote(c,MXL+50*on,G+8,1.2,w,-1,seed=2,**q)
    return dw(nend(fr,cam,t,1.,44))
# ------------------------------------------------------------------ 2: one, two
SHUT=[(16,23),(38,45),(60,999)]
def d2(t):
    if t<28: from looks import d2_under;return d2_under(t)
    cam=(930,560,1.28) if t<32 else (640,560,1.20);fr,c=nbegin(cam,1.);from looks import snap;CT=(38,49,60);sh=t>=33;nod=max([0]+[(.6,1.,.8,.3)[t-a] for a in CT if 0<=t-a<4]);lk=KF(t,[(0,(.75,.45)),(26,(.75,.45)),(30,(.98,-.10),'io'),(48,(.98,-.10)),(52,(.7,.5),'io'),(200,(.7,.5))])
    with nlayer(c):
        things(c,False);gr=KF(t,[(62,0.),(68,1.,'io'),(200,1.)]);tn_=snap(t,[(0,0.),(32,1.)],.10);HD_=dict(hx=148,hy=-196,hr=.02,jaw=.10) if tn_<.5 else dict(hd='back',hx=96-14*(tn_-1)+16*nod,hy=-250+54*nod,hr=-.02-.05*nod,nd=-.2+.5*nod,nk=1.2,jaw=.06)
        mbig(c,t,**HD_,lid=(1.,1.) if sh else (.10,.10),lida=(0,0) if sh else (-.10,-.10),low=.10,look=lk,snarl=.0,bag=.55+.06*nod,bagsway=.10*nod)
        for i,a in enumerate(CT):                                # one. two. three
            if 0<=t-a<8: [dash(c,330-40*cos(v)-(60+9*(t-a))*cos(v),600+(70+9*(t-a))*sin(v),330-(150+16*(t-a))*cos(v),600+(120+16*(t-a))*sin(v),8,'#F6E3B0',1-(t-a)/9.) for v in np.linspace(-.7,.7,i+1 if i else 1)]
    return dw(nend(fr,cam,t,1.,30))
# ------------------------------------------------------------------ 3: ah!
def d3(t):
    if 18<=t<44: from looks_b import d3_above;return d3_above(t-18)      # he there, the other one there
    if t>=44: from looks import d3_dash;return d3_dash(t-44)     # straight through us
    cam=KF(t,[(0,(1390,836,2.0)),(66,(1400,830,2.1))]);w=LW*.92;fr,c=nbegin(cam,1.);X=LX;s=1.12;GO=52
    with nlayer(c):
        things(c,False)
        if t<GO:
            u=KF(t,[(20,0.),(28,1.,'io'),(200,1.)]);b=dict(mouth='flat' if t<14 else 'o' if t<20 else 'smile',m=.45,look=KF(t,[(0,(-.85,.55)),(12,(-.85,.55)),(17,(.1,-.1),'io'),(22,(.9,.05),'io'),(30,(.9,.05)),(34,(-.85,.6),'io'),(44,(-.85,.6)),(48,(.9,0.),'io'),(200,(.9,0.))]),eye=(1.18,1.18) if 14<=t<22 else (bl(t,6),)*2,earF=KF(t,[(12,(.16,.35,1.)),(16,(.02,-.05,1.14),'out'),(24,(-.30,.2,1.05),'io'),(200,(-.30,.2,1.05))]),hN=(-98,-36,'rest',.2),hF=(122,-34,'rest',-.1),eN=.8,eF=-.8)
            if u>0: b.update(lean=.20*u,bend=.22*u,hN=(-98+138*u,-36-6*u,'rest',.2-.1*u),hF=(122+26*u,-34-6*u,'rest',-.1),fN=(-26-54*u,-2-16*u,.55*u),fF=(44-20*u,-1,.0),sy=1-.10*u+.02*sin(t*1.45)*u)
            if 34<=t<46: v=KF(t,[(34,0.),(38,1.,'io'),(42,1.),(46,0.,'io')]);b.update(hN=(40-198*v,-42-8*v,'open' if v>.3 else 'rest',.1+2.8*v))                               # not that way round
            shadow(c,X-10,G+2,130*s,14,'#4A4460',.5);hero(c,X,G,s,w,1,(EA+.10*sin(t*.8)*u,EB,EL),**b)
            v=KF(t,[(24,0.),(31,1.,'io'),(200,1.)]);fl=-1 if t<40 else 1;q=dict(eye=(bl(t,9),)*2,look=(-.8,-.2) if t<24 else (.9,-.05),tuft=(.1+.3*v,.4,1.1),hN=(-28,-22),hF=(30,-22))
            if t<20: q.update(look=(.6,-.8))
            if v>0: q.update(lean=.45*v,hN=(-6*v-28*(1-v),-2-20*(1-v)),hF=(34,-2-20*(1-v)),fN=(-13-16*v,-6*v),sy=1-.12*v)
            if 38<=t<42: q.update(sx=.45,up=8*sin((t-38)/4.*pi))
            shadow(c,MXL+4,G+8,50,8,'#4A4460',.5);mote(c,MXL,G+8,1.2,w,fl,seed=2,**q)
        else:
            e=t-GO;[puff(c,X-20+60*i+16*e*(i%2),G-20-6*i,90-14*i,e/16.,i,4.5,col='#F1ECF4',sh='#CFC6DA') for i in range(4) if e<16];[puff(c,MXL+50*i,G-6,46,e/13.,i+4,4.,col='#F1ECF4',sh='#CFC6DA') for i in range(2) if e<13]
            for i in range(6): yy=G-40-34*i;dash(c,X-60+170*e+40*hs(i,1),yy,X+260+240*e,yy,9,'#F6F2FA',max(0,.8-.09*e))
    return dw(nend(fr,cam,t,1.,26))
# ------------------------------------------------------------------ 4: it doesn't give anybody a head start
def d4(t):
    if t<38: from looks import d4_front;return d4_front(t)
    cam=(934,552,1.40);k_=shk(t,5 if t>=44 else 0);cam=(cam[0]+k_[0],cam[1]+k_[1],cam[2]);fr,c=nbegin(cam,1.)
    a,b=1.,1.;lk=(.7,.5);pp=1.
    if 12<=t<30: b=KF(t,[(12,1.),(15,.40,'out'),(26,.40),(28,1.,'in')]);lk=KF(t,[(12,(.95,.0)),(18,(.95,.0)),(21,(.05,.15),'io'),(30,(.05,.15))])          # one lamp looks where they've got to. Then it sees us
    if t>=38: a=b=KF(t,[(38,1.),(40,.0,'out'),(200,.0)]);lk=(.95,.05);pp=.8
    go=KF(t,[(46,0.),(58,1.,'in')]);an=KF(t,[(40,0.),(46,1.,'io'),(200,1.)])
    with nlayer(c): things(c,False);mbig(c,t,x=560-60*an+1500*go,hx=148-40*an+110*go,hy=-196-20*an+60*go,hr=.02-.10*an+.10*go,jaw=.18+.45*an,lid=(a,b),lida=(0,0),look=lk,pup=pp,snarl=0.,bag=.55+.6*an,pole=-.25*an+.7*go,lean=-.08*an+.20*go,wheel=t*.9*(t>=44),roll=t*.07)
    t>=47 and [puff(c,520+60*i+500*go,940,70,((t-47)-i)/12.,i,5.,col='#F1ECF4',sh='#CFC6DA') for i in range(4) if 0<=t-47-i<12]
    return dw(nend(fr,cam,t,1.,30))
# ------------------------------------------------------------------ 5: and all three of them enjoy it
def runp(t,**k):
    a=t*1.35;fl=lambda q:(74*cos(q)+6,-8-38*max(0,sin(q)),-.55*sin(q+.6)-.05);return {**dict(bend=.22,lean=.14+.03*sin(2*a),mouth='laugh',m=.9+.1*sin(t),eye=(1.05,1.05),look=(-.92,-.05) if (t//18)%2==0 else (.8,.05),fN=fl(a),fF=fl(a+pi),hN=(-128,-116+16*sin(a),'open',.0),hF=(150,-120-16*sin(a),'open',.0),eN=-.6,eF=.6,earF=(-.95+.12*sin(t*1.46),-.3,1.1),up=10*abs(sin(a))),**k}
def rider(c,x,y,s,w,t,up,ea,eb,el,at_,**q):
    """it sits on the second ear, as on a pony"""
    S=[];X,Y,an=104.,-40.,ea-pi/2;st=152*el/8.
    for i in range(5): X+=cos(an)*st;Y+=sin(an)*st;an+=eb*(.25+1.7*i/8.)/8*1.35
    mote(c,x+(X-8)*s,y-up*s+(Y-6)*s,s*1.02,w,1,seed=2,**q)
def d5(t):
    if 13<=t<37: from looks import d5_front;return d5_front(t-13)
    B=1900+44.*t;V=B-KF(t,[(0,1900.),(24,1330.,'io'),(60,1190.,'io'),(90,1260.,'io'),(120,1120.)]);hop_=max(0,sin((t-58)/13.*pi))*190 if 58<=t<71 else 0
    k_=shk(t,3);cam=(B-430+k_[0],640+k_[1],KF(t,[(0,.92),(60,.98,'io'),(120,.96)]));fr=Frame('#000000');fr.world(cam);c=fr.c;NH.back(c,cam);mxw=V+690;edge=lambda o:topath(np.array([(mxw+o+60*(y-900)/300.+26*sin(y*.035+t*.8)+16*sin(y*.09-t*1.3),y) for y in range(-700,1500,14)]+[(99999,1500),(99999,-700)],float))
    c.save();c.clipPath(edge(0),doAntiAlias=True);snowfloor(c,cam,1.);c.restore();Pen(c,3.6).stroke(np.array([(mxw+60*(y-900)/300.+26*sin(y*.035+t*.8)+16*sin(y*.09-t*1.3),y) for y in range(650,1130,14)]),3.6,False,col=NI_LINE)                                # behind it the floor is clean
    with nlayer(c):
        c.save();c.clipPath(edge(10),doAntiAlias=True);ES.PEN[0]=False;things(c,False);ES.PEN[0]=True;c.restore()                          # whatever still lies there, it takes along
        a=t*1.35;w=4.8;up=10*abs(sin(a))+hop_;ea,eb=EA-.25+.28*sin(t*1.47),EB+.4*sin(t*1.48+1);s=1.12;b=runp(t);b['up']=up
        if hop_: b.update(fN=(-90,-20,.5),fF=(96,-24,-.4),look=(.7,.5))
        for i in range(5): u=((t*.11+hs(i,1))%1);xx=mxw+60+320*(1-u);yy=G-10-120*hs(i,2)*u;flk=9+8*hs(i,3);dash(c,xx+70,yy,xx,yy-10*u,6,'#F6F2FA',.7)
        for i in range(12): u=((t*.085+hs(i,5))%1);q0=(mxw+330+260*hs(i,6),G+20*hs(i,7));q1=(V+700,G-130);xx=q0[0]+(q1[0]-q0[0])*u;yy=q0[1]+(q1[1]-q0[1])*u**1.6;puff(c,xx,yy,26*(1-.6*u),.2,i,3.4,col='#F1ECF4',sh='#CFC6DA')
        j=.55+.18*sin(t*.55);mbig(c,t,x=V,hx=235+16*sin(t*.55),hy=-128-18*abs(sin(t*.55)),hr=.02+.05*sin(t*1.1),jaw=j,lid=(.0,.0),lida=(0,0),low=.16,look=(.85,.0),snarl=0.,bag=.95+.16*sin(t*1.1),bagsway=.2,pole=.55+.10*sin(t*1.1),lean=.20,wheel=t*.9,roll=t*.09)
        shadow(c,B-6,G+2,150*(1-hop_/400.),16,'#4A4460',.5);hero(c,B,G,s,w,1,(ea,eb,EL),**b);rider(c,B,G,s,w,t,up,ea,eb,EL,None,eye=(.08,.08) if (t//14)%2 else (1.15,1.15),look=(.6,-.1),hN=(-34,-88+6*sin(a)),hF=(38,-92-6*sin(a)),tuft=(-.8+.2*sin(t*1.44),-.4,1.2),fN=(-18,2),fF=(22,2),lean=-.08)
        for i in range(3):
            e=int(t/4)*4-i*4;u=(t-e)/12.
            if 0<=u<1: puff(c,1900+44*e-130,G-4,44,u,e,4.,col='#F1ECF4',sh='#CFC6DA')
    c.save();c.clipPath(edge(-40),doAntiAlias=True);snownear(c,cam,1.);c.restore();lintfall(c,cam,t,30);nair(c,cam,t);fr.end();nvig(c,.6);return dw(fr.arr())
# ------------------------------------------------------------------ 6: under the sofa. It could go round. It doesn't
SOFA=3150.
def d6(t):
    if 15<=t<26: from looks import d6_hit;return d6_hit(t-15)     # from under there: the sofa is lower than it is
    if 26<=t<56: from looks import d6_two;return d6_two(t-26)
    cam=KF(t,[(0,(2960,650,.98)),(16,(3100,650,1.0),'io'),(70,(3080,650,1.04))]);k_=shk(t,16*math.exp(-abs(t-17)*.4) if t>=17 else 0);cam=(cam[0]+k_[0],cam[1]+k_[1],cam[2]);fr=Frame('#000000');fr.world(cam);c=fr.c;w=4.8
    HX=SOFA+520.;fx=cam[0]+(SOFA-cam[0])*dk(716)                                       # where the sofa stands in this picture
    NH.back(c,cam);bmp=max(0,1-abs(t-18)/5.)
    def sofafront(): c.save();c.clipRect(skia.Rect(fx-60,-2000,fx+1700,716-34*dk(716)));NH.thing(c,cam,'sofa',SOFA,716,1.05,None or NIGHT);c.restore()
    with nlayer(c):
        if t<16:                                                 # they are nearly through already
            u=t/15.;X=KF(t,[(0,2820.),(15,HX-90,'lin')]);y=G-KF(t,[(4,0.),(15,196.,'io')]);sc=1.12*(1-.34*ez('io',(t-4)/11.));b=runp(t);sl=ez('io',(t-5)/8.);b.update(sy=1-.42*sl,sx=1+.2*sl,bend=.22*(1-sl),earF=(-1.4,-.1,1.05),up=10*(1-sl),look=(.85,0.))
            shadow(c,X,y+2,130,12,'#4A4460',.4);hero(c,X,y,sc,w,1,(EA+.4,EB,EL),**b);rider(c,X,y,sc,w,t,b['up'],EA+.4,EB,EL,None,eye=(.08,.08),hN=(-34,-70),hF=(38,-72),tuft=(-1.,-.4,1.1),fN=(-18,2),fF=(22,2))
    if t<16: sofafront()
    with nlayer(c):
        hx_=KF(t,[(0,1500.),(17,HX-1130.,'lin'),(20,HX-1124.),(22,HX-1290.,'out'),(26,HX-1240.,'io'),(200,HX-1240.)]);from looks import snap;GO_=[(54,0.),(58,.20),(63,.50),(68,1.02)];bk=snap(t,GO_,.06) if t>=46 else 0.;bh=snap(t-3,GO_,.03) if t>=46 else 0.;drg=(bk-bh)*900/1.62;x=hx_-900*bk;dn=KF(t,[(22,0.),(30,1.,'io'),(38,1.),(45,0.,'io')])
        ld=KF(t,[(0,.0),(17,1.,'in'),(21,1.),(24,.10,'io'),(40,.10),(47,.40,'io'),(200,.40)]);wh=t*.9*(t<17)-900*bk/60.
        SAD=t>=54;hd_=min(190.,drg)                                # it goes home. The motor goes; the head doesn't want to and is dragged along on its chin
        mbig(c,t,x=x,hx=(235-40*(t>=17)) if not SAD else 150+hd_,hy=(-128-30*bmp+36*dn) if not SAD else -58-10*(hd_>60),hr=(.02-.22*bmp+.12*dn) if not SAD else .13-.10*min(1.,hd_/120.),jaw=.5*(t<16)+.04+.16*bmp,lid=(ld,ld) if not SAD else (.56,.56),lida=(.22,-.22) if SAD else (-.10,.10) if t>=22 else (0,0),low=.16 if t<16 or t>44 else .0,look=(.85,.1) if t<22 else (.75,.55) if t<44 else (.62,.62),snarl=0.,bag=1.0-.35*SAD,bagsway=(-.006*hd_) if SAD else (.3*bmp if not 17<=t<27 else (-.5,-.9,-1.1,-.8,-.3,.35,.2,.05,0.,0.)[t-17]),pole=KF(t,[(0,.6),(17,.6),(19,2.0,'out'),(21,2.15),(25,-.20,'in'),(28,.05,'io'),(200,.05)]),sx=((.58,.52,.60,.86,1.12,1.04,.98)[t-17] if 17<=t<24 else 1.),sy=((1.26,1.32,1.22,1.06,.92,.97,1.01)[t-17] if 17<=t<24 else 1.),lean=.20*(t<17)+.0,wheel=wh,dizzy=0.)
        if 17<=t<27: [dash(c,HX-150+cos(a)*70,640+sin(a)*70,HX-150+cos(a)*(110+9*(t-17)),640+sin(a)*(110+9*(t-17)),8,'#F6F2FA') for a in(-2.6,-2.1,-1.6,-1.1)]
    lintfall(c,cam,t,14);nair(c,cam,t);fr.end();nvig(c,.6);return dw(fr.arr())
# ------------------------------------------------------------------ 7: home. One place was empty
MS=1.24;MX_,MY_=988.,718.                                     # somebody who fits
DAY=dict(lit=1.)
def d7(t):
    if t<34: from acts3 import d7_home;return d7_home(t)             # three hops, and then all of him is home
    if 54<=t<82: from looks_b import d7_float;return d7_float(t-54)      # from behind him: something goes to its place
    if 82<=t<112: from looks_a import d7_wall;return d7_wall((t-82)*1.2)
    cam=cuts(t,[(0,(1080,640,1.26),(1010,650,1.36)),(100,(930,716,2.35),(934,712,2.5))]);w=lwz(cam)*1.04;th=tuple(k for k in ALL if k not in('thimble','marble'));fr,c,PL=den(t,cam,things=th,cap_=t<36);t>=36 and outline(c,'cap',*CAPX,0,1.10);asleft(c,w);bedback(c);bedfront(c,up=.0);s=1.15
    fit=t>=84
    # the little one: on foot, nearly asleep
    if 1:
        X=KF(t,[(0,1760.),(10,1600.,'lin'),(30,900.,'lin'),(34,850.,'out'),(96,850.),(99,850.),(100,806.),(200,806.)]);b=dict(btn=0,hide='c' if t<44 else '',mouth='smile',look=(.4,-.5),eye=(bl(t,60),)*2,hN=(-98,-36,'rest',.2),hF=(118,-40,'rest',-.1),eN=.8,eF=-.8,sx=1.0,earF=(.16,.35,1.));cp=None
        if t<32: b.update(runp(t,mouth='smile'),up=8*abs(sin(t*1.35)));b['look']=(.8,0.)
        if 32<=t<56: q=loc(X,s,CAPX[0]+10,CAPX[1]+26);h=KF(t,[(32,(118,-40)),(36,q,'io'),(38,q),(43,(14,-226),'io'),(47,(12,-214)),(56,(118,-40),'io')]);b.update(hF=(h[0],h[1],'fist' if t<46 else 'flat',1.2),eF=.35,look=(.3,-.9));cp=(X-h[0]*s,FYM+h[1]*s-18) if 36<=t<44 else None
        if t>=66: b.update(look=KF(t,[(66,(.4,-.5)),(71,(-.85,-.1),'io'),(200,(-.85,-.1))]))
        if t>=86: b.update(mouth='o',m=.5,eye=(1.15,1.15),earF=(-.02,.0,1.12))
        if t>=100: b.update(mouth='o' if t<106 else 'smile',m=.3,eye=(bl(t,112),)*2,look=(-.92,.10),earF=KF(t,[(100,(-.02,.0,1.12)),(114,(.30,.6,1.),'io'),(200,(.30,.6,1.))]),lean=-.05,hN=(-88,-40,'rest',.2))
        c.save();hero_(c,X,FYM,s,w,-1,t,**b);c.restore();cp and botcap(c,*cp,.1,1.12,w)
    mx=KF(t,[(0,1800.),(14,1640.,'lin'),(52,1190.,'lin'),(66,1080.,'io'),(76,1004.,'io'),(84,MX_,'io'),(200,MX_)]);my=KF(t,[(0,FYM),(48,FYM),(76,740.,'io'),(84,MY_,'io'),(200,MY_)]);ms=KF(t,[(0,1.24),(48,1.24),(84,MS)]);a=t*.62;q=dict(eye=(1.,1.),look=(-.5,.1),tuft=(.25,.7,1.),hN=(-26,-20),hF=(28,-20),lean=.06*sin(a*.5),rot=.07*sin(a*.5));fl=-1
    if t<76: q.update(fN=(-13+10*sin(a),-6*max(0,cos(a))),fF=(17-10*sin(a),-6*max(0,-cos(a))))
    if 26<=t<46: g=sin(pi*(t-26)/20.);q.update(eye=(1.-.7*g,1.-.7*g),hF=(24-8*g,-22-24*g),sy=1+.08*g,look=(0,-.4*g))                      # a yawn without a mouth
    if t>=46: q.update(eye=(.55,.55) if (t//9)%3 else (.3,.3))
    if t>=70: fl=1;q.update(lean=-.05,rot=0.,tuft=KF(t,[(70,(.25,.7,1.)),(84,(.30,.42,1.12),'io'),(200,(.30,.42,1.12))]),fN=(-13,0),fF=(17,-1),hN=None if t>=84 else (-26,-20),hF=None if t>=84 else (28,-20))
    if t>=84: q.update(eye=(.5,.5) if t<96 else (.45,.45) if t<112 else (.08,.08),look=(0,.3),lean=0.,sy=KF(t,[(84,1.06),(88,.97,'out'),(92,1.)])+.012*sin(t*.12),puff=.0)
    shadow(c,mx+4,my+1,46,7,'#1A1017',.5) if t<80 else None;mote(c,mx,my,ms,w*.98,fl,seed=2,**q)
    if 84<=t<94:                                                 # click, only softer
        [dash(c,MX_+cos(v)*84,MY_-62+sin(v)*92,MX_+cos(v)*(98+4*(t-84)),MY_-62+sin(v)*(108+4*(t-84)),5,'#F6E3B0') for v in np.linspace(-2.9,-.2,7)]
    return denend(fr,cam,t,18)
def hero_(c,x,y,s,w,flip,t,sh=True,ea=None,**k):
    """put together wrong, in the light of home"""
    ea=ea or (EA+.03*sin(t*.13),EB,EL);sh and shadow(c,x-6*flip,y+2,118*s,14*s,'#1A1017',.5);k.setdefault('thread',t*.09);h=k.pop('hide','');h=(h+'e')
    def f(): at=fluff(c,x,y,s,w,1,seed=(t//4)%3,**{'btn':0,'sx':1.0,**k,'hide':h});bellyear(c,x,y-k.get('up',0.)*s,s,at,*ea,w=w)
    if flip>0: f()
    else: c.save();c.translate(x,0);c.scale(-1,1);c.translate(-x,0);f();c.restore()
# ------------------------------------------------------------------ 8: brown
CH='#5A3A2C'
def chip(c,x,y,r,a=0.,w=4.): P=Pen(c,w,None,4);P.shape(R_([(-1.,.45),(-.86,-.15),(-.42,-.62),(.08,-1.02,0),(.44,-.55),(.88,-.10),(1.,.45),(.55,.78),(-.5,.80)],a,x,y,r),CH);P.line(R_([(-.42,.20),(-.10,.36),(.32,.28)],a,x,y,r),w*.6,(.3,.4),'#3A231A')
def pull(t):
    """a cookie has something in it that holds better than thread. The button made of cookie is by B"""
    cam=KF(t,[(0,(1356,786,2.35)),(48,(1366,784,2.5))]);w=lwz(cam)*1.05;th=tuple(k for k in ALL if k not in('thimble','marble'));fr,c,PL=den(t,cam,things=th,cap_=False);X,Y=1300.,FYM-46;P_=29;out=t>=P_
    tg=sum(math.exp(-((t-T)/1.9)**2) for T in(12,19,26));kx=CKX-5*tg;homecookie(c,kx,None,.10-.05*tg+(.10*math.exp(-(t-P_)*.2)*sin((t-P_)*1.1) if out else 0),hole=out);trail(c,22,SH_X+80,1740);trail(c,14,SH_X-190,SH_X+200,9);cork_(c,*REST[0],w)
    ch_=(CKX-60-5*tg,FYM-126);q=dict(eye=(1.,1.),look=(.7,-.5),tuft=(.2,.6,1.05),hN=(-26,-20),hF=(28,-20))
    if t>=4 and not out: h=((ch_[0]-X)/1.24-4,(ch_[1]-Y)/1.24);k=ez('io',(t-4)/5.);q.update(hF=(28+(h[0]-28)*k,-20+(h[1]+20)*k),hN=(-26+(h[0]-8+26)*k,-20+(h[1]+12+20)*k),lean=-.16*k-.30*tg,sx=1+.08*tg,sy=1-.05*tg,eye=(1.,1.) if tg<.4 else (.08,.08),fF=(17+26*k,-1-16*k),tuft=(.2-.5*tg,.6,1.05))
    r=0.;x=X;y=Y;cp=None
    if out:                                                      # it comes out all at once
        u=min(1,(t-P_)/8.);x=X-88*ez('out',u);r=-2*pi*ez('io',u);z=math.exp(-max(0,t-P_-8)*.4);q.update(eye=(1.2,1.2) if t<44 else (bl(t,50),)*2,look=(.4,-.8),hF=(24,-84),hN=(-10,-84),tuft=(-.1+.5*z,.4,1.15),sy=1-.10*z,sx=1+.08*z)
    not out and cookiebtn(c,ch_[0]+2,ch_[1],22,.05,w) if 0 else None
    shadow(c,x+4,y+1,48,7,'#1A1017',.5)
    if abs(r)>.02 and abs(r)<6.27: c.save();c.translate(x,y-40-34*sin(min(1,(t-P_)/8.)*pi));c.rotate(-math.degrees(r));mote(c,0,40,1.24,w*.98,1,seed=2,**q);cookiebtn(c,8,-72,23,.05,w);c.restore()
    else:
        mote(c,x,y,1.24,w*.98,1,seed=2,**q);out and cookiebtn(c,x+8,y-124,23,.05+.08*sin(t*.8),w)
    if P_<=t<P_+7: [dash(c,ch_[0]+cos(v)*24,ch_[1]+sin(v)*24,ch_[0]+cos(v)*(38+5*(t-P_)),ch_[1]+sin(v)*(38+5*(t-P_)),5,'#F6E3B0') for v in np.linspace(1.2,5.2,6)]
    crumbs(c,[(P_,ch_[0]+8,ch_[1],-1.6+.5*i,-3-2*hs(i,1),2.2+1.6*hs(i,2)) for i in range(6)],t,g=.5,col='#C08B4F',floor=Y+4,life=18)
    return denend(fr,cam,t,12)
def d8(t):
    if 130<=t<158: from looks_a import d8_tongue;return d8_tongue(t-130)
    if 8<=t<36: from looks import d8_hole;return d8_hole(t-8)
    if t<48: return pull(t)
    if 64<=t<87: from looks_b import d8_cheek;return d8_cheek(t-64)      # same place, same size as on that evening
    if 87<=t<114: from looks import d8_marble;return d8_marble(t-87)
    return d8_(int(round(float(np.interp(t-48,(0,26,44,66,110,148),(36,62,84,112,182,221))))))
def d8_(t):
    HL=(-34,-104);X,s=1132.,1.15;hx,hy=X+HL[0]*s,FYM+HL[1]*s;mx=1004.;IN=62
    cam=cuts(t,[(0,(1070,770,2.0),(1070,768,2.08)),(54,(1070,770,2.0),(1070,768,2.08)),(78,(1110,760,1.95),(1110,758,2.02)),(112,(1130,770,2.5),(1130,768,2.72))]);w=lwz(cam)*1.05;th=tuple(k for k in ALL if k not in('thimble','marble'));fr,c,PL=den(t,cam,things=th,cap_=False);outline(c,'cap',*CAPX,0,1.10);asleft(c,w,True);bedback(c);bedfront(c)
    b=dict(hide='',mouth='smile',look=(-.85,.45),eye=(bl(t,8),)*2,hN=(-98,-36,'rest',.2),hF=(118,-40,'rest',-.1),eN=.8,eF=-.8,sx=1.02,sy=.95,earF=(.30,.6,1.));sm=0.;ch=None
    q=dict(eye=(1.,1.),look=(.6,-.6),tuft=(.25+.05*sin(t*.1),.6,1.),hN=(-28,-22),hF=(30,-22))
    if 10<=t<22: v=sin((t-10)*.9);q.update(hN=(-12+4*v,-24),hF=(14+4*v,-20),look=(.0,.8),eye=(.8,.8))                                       # it, too, keeps things in there
    if 22<=t<IN:
        h=KF(t,[(22,(14,-20)),(29,(58,-66),'io'),(48,(58,-66)),(56,((hx-26-mx)/1.24,(hy-FYM+4)/1.24-0),'io'),(59,((hx-34-mx)/1.24,(hy-FYM+4)/1.24)),(62,((hx-16-mx)/1.24,(hy-FYM)/1.24),'in')]);q.update(hF=(h[0],h[1]),look=(.7,-.6),sy=1+.06*ez('io',(t-48)/8.),up=6*ez('io',(t-50)/8.));ch=(mx+h[0]*1.24+14,FYM+h[1]*1.24-6-6*ez('io',(t-50)/8.))
        b.update(look=(-.85,.55) if t<40 else (-.75,.35),mouth='o' if 32<=t<48 else 'flat' if t<32 else 'smile',m=.4)
    b['turn']=1. if t<112 else None
    if t>=IN:
        u=t-IN;z=KF(u,[(0,.88),(3,1.18,'out'),(7,.95),(11,1.03),(15,1.)]) if u<15 else 1.;b.update(sy=z,sx=1.02 if u>=15 else 2-z,earF=KF(u,[(0,(.30,.6,1.)),(4,(.02,-.1,1.16),'out'),(9,(.22,.4,.98)),(15,(.16,.35,1.))]),look=(-.8,.4) if u<10 else (.1,.0) if u<20 else (-.8,.4),mouth='o' if u<6 else 'smile',eye=(1.12,1.12) if u<7 else (1.,1.));h=KF(t,[(62,((hx-16-mx)/1.24,(hy-FYM)/1.24)),(70,(30,-22),'io'),(200,(30,-22))]);q.update(hF=(h[0],h[1]))
        if t>=70: q.update(eye=(bl(t,96,140),)*2,look=(.7,-.7))
    tg_=0.;gd=0.
    if 84<=t<112:                                                # polish it, as every morning. It is not brass
        r_=(9*cos(t*1.5),6*sin(t*1.5));b.update(look=(-.8,.45),eye=(.7,.68),hN=(-92+r_[0],-98+r_[1],'fist',.3),eN=.2,mouth='smile',sy=1-.02)
    if t>=112:                                                   # it smells of something
        b.update(look=KF(t,[(112,(-.8,.45)),(150,(-.85,.35)),(170,(-.85,.35)),(178,(.05,.0),'io'),(300,(.05,.0))]),mouth='flat' if t<138 else 'smile',eye=(bl(t,124,186),)*2 if t<196 else (.05,.05),hN=KF(t,[(112,(-92,-98)),(120,(-98,-36),'io'),(300,(-98,-36))])+('rest',.2),turn=1. if t<176 else None)
        if 122<=t<138: b.update(look=(-.8,.45),lid=(.25,.25),sy=1+.012*sin(t*1.45),puff=.25*max(0,sin(t*1.46)))                              # sniffs
        tg_=KF(t,[(138,0.),(150,.55,'io'),(154,.5),(162,1.,'io'),(172,1.),(178,.25,'io'),(192,.22),(196,0.,'in')])
        gd=KF(t,[(152,0.),(158,1.,'back'),(176,1.),(186,0.,'io')])                                                                         # not that one!
        q.update(look=(.7,-.75),eye=(1.25,1.25) if 146<=t<164 else (.08,.08) if 164<=t<176 or t>=200 else (bl(t,190),)*2)
        if gd>0: h=((hx-16-mx)/1.24,(hy-FYM+2)/1.24);j_=2.2*sin(t*1.47)*(164<=t<174);q.update(hF=(30+(h[0]-30)*gd+j_,-22+(h[1]+22)*gd),hN=(-28+(h[0]-10+28)*gd+j_,-22+(h[1]+14+22)*gd),up=10*gd,sy=1+.10*gd,lean=.14*gd,rot=.02*j_)
        if t>=196: b.update(bend=.05,sy=1+.02*sin(t*.8),mouth='laugh',m=.45)
    hero_(c,X,FYM,s,w,1,t,**b)
    if t>=IN: cookiebtn(c,hx,hy,22*s,.05+.05*sin(t*1.5)*(90<=t<112),w,0.,KF(t,[(84,1.),(112,.25)]));t>=88 and crumbles(c,hx,hy,22*s,min(1,(t-88)/18.),max(0,t-96),floor=FYM-6,w=w*.8)
    if tg_>0:                                                    # a tongue goes for a walk
        A=(X+16*s,FYM-80*s);B_=(hx+15*s,hy-1*s);n=8;L=[];P=Pen(c,w)
        for i in range(n): u=i/(n-1.)*tg_;L.append((A[0]+(B_[0]-A[0])*u,A[1]+(B_[1]-A[1])*u+26*s*sin(u*pi)))
        if tg_>.12: P.tube(L,[17*s,18*s,18*s,17*s,16*s,15*s,14*s,11*s],TO,ends=(True,True));P.line(L[1:-1],w*.55,(.2,.4),'#A23A50')
    shadow(c,mx+4,FYM+1,48,7,'#1A1017',.5);mote(c,mx,FYM,1.24,w*.98,1,seed=2,**q);ch and cookiebtn(c,ch[0]+6,ch[1]-8,22,.05,w)
    if IN<=t<IN+10: [dash(c,X+cos(a_)*150,FYM-120+sin(a_)*150,X+cos(a_)*(176+6*(t-IN)),FYM-120+sin(a_)*(176+6*(t-IN)),6,'#F6E3B0') for a_ in np.linspace(.2,2*pi+.2,9)[:-1]]
    return denend(fr,cam,t,14)
# ------------------------------------------------------------------ 9: the same picture
ENDC=(-640,588,1.52)                                         # the picture of the morning, a little to the right: today it has to hold three
def sewn(c,x,y,s,w,sy,a):
    """the ear is back where it belongs. More or less. With his yellow thread"""
    c.save();c.translate(x,y);c.scale(-s,s);P=Pen(c,w/s,None,2);bx,by=33.,-196.*sy;an=a-pi/2;ex,ey=bx+cos(an)*20,by+sin(an)*20;nx,ny=-sin(an),cos(an)
    for i in range(5):
        u=-20+10*i;p0=(ex+nx*u-cos(an)*8,ey+ny*u-sin(an)*8);p1=(ex+nx*(u+(3 if i%2 else -3))+cos(an)*9,ey+ny*(u+(3 if i%2 else -3))+sin(an)*9);P.stroke(np.array([p0,p1]),4.6+w/s*.9,False);P.stroke(np.array([p0,p1]),4.2,False,col='#D9AE57')
    P.stroke(cr([(ex+nx*21,ey+ny*21),(ex+nx*30+4,ey+ny*30+8),(ex+nx*26+8,ey+ny*26+20)],False),2.8,False,(0,.3),col='#D9AE57');c.restore()
def d9(t):
    if t<44: from looks import d9_walk;return d9_walk(t)
    if 72<=t<104: from looks_a import d9_gap;return d9_gap(t-72)
    """the same picture as in the morning. But this time somebody brings something, and somebody takes it"""
    from vrumm2 import plug;from morning import gaplamps
    cam=GAPCAM;SU,GO,BU,WG,END=94,101,136,148,214;V=cuts(t,[(0,GAPCAM,GAPCAM),(72,(-806,640,2.42),(-812,640,2.50)),(174,ENDC,ENDC)]) if not 144<=t<174 else KF(t,[(144,(-811,640,2.476)),(162,(-722,616,2.00),'io'),(174,(-720,616,2.02))]);lw=GAPCAM[2]/V[2];on=t>=66;d=dk(690);x0=cam[0]+(-1150-cam[0])*d;gx=x0+70*d
    lk=KF(t,[(66,(.0,.0)),(70,(.75,-.15),'io'),(77,(.75,-.15)),(81,(.55,.95),'io'),(88,(.55,.95)),(91,(.8,-.1),'io'),(GO,(.8,-.1)),(GO+4,(.1,.1),'io'),(BU+4,(.1,.1)),(BU+8,(.6,.9),'io'),(158,(.6,.9)),(163,(.95,.05),'io'),(176,(.95,.05)),(182,(.6,.9),'io'),(999,(.6,.9))])
    lid=0. if t<GO+4 else KF(t,[(GO+4,.0),(GO+9,.52,'io'),(BU-1,.52),(BU,.0),(BU+7,.0),(BU+12,.34,'io'),(999,.34)])
    if t in(74,75,86,87): lid=1.
    ch_=(math.sin((t-GO-8)*.9)*.5+.5) if GO+7<=t<BU-3 else 0
    fr=Frame('#000000');fr.world(V);HM.back(fr.c,cam);c=fr.c;gaplamps(c,cam,(on,on),lk,lid=(min(1.,lid+.10*ch_),)*2,lw=lw)
    # it comes on foot, and carries it as he carried it this morning
    XE=-716.;X=KF(t,[(0,60.),(4,40.,'lin'),(44,XE,'lin'),(300,XE)]);wk=t<44;a=t*.92;Y=812.;s_=1.5;q=dict(look=(-.7,-.25),eye=(bl(t,58),)*2,tuft=(.25,.6,1.05),hN=(-30,-90),hF=(32,-90));ck=(X+0.,Y-(92+66)*s_);cs=(1.,1.);r=.10
    if wk: q.update(fN=(-13+13*sin(a),-9*max(0,cos(a))),fF=(17-13*sin(a),-9*max(0,-cos(a))),up=3*abs(sin(a)),rot=.05*sin(a),tuft=(.25+.12*sin(a),.6,1.05));ck=(ck[0]+7*sin(a),ck[1]-4.5*abs(sin(a)));r=.10+.05*sin(a)
    st=KF(t,[(46,0.),(54,1.,'io'),(GO,1.),(GO+3,0.,'out')])
    if 44<=t<GO: q.update(sy=1+.10*st,hN=(-30,-90-9*st),hF=(32,-90-9*st),eye=(1.12,1.12) if t>=66 else (bl(t,58),)*2,look=(-.7,-.35));ck=(ck[0]-10*st,ck[1]-18*st);r=.10-.10*st
    if SU<=t<GO: z=(t-SU)/float(GO-SU);j_=3*sin(t*1.46);q.update(tuft=(-.5*z,-.5,1.2),lean=.10*z,hN=(-30-10*z,-98),hF=(32-10*z,-98));ck=(ck[0]-24*z*z+j_,ck[1]+j_*.5);r-=.2*z
    if t>=GO:                                                    # gone. like a coin into a slot
        u=(t-GO)/4.
        if u<=1: cs=(max(.07,1-1.05*u),1.);ck=(XE-34+(gx-XE+34)*u**.8,Y-176*s_+10*u);r=-.1
        q.update(hN=KF(t,[(GO,(-52,-92)),(GO+6,(-46,-60),'io'),(GO+14,(-28,-24),'io'),(300,(-28,-24))]),hF=KF(t,[(GO,(6,-92)),(GO+6,(40,-60),'io'),(GO+14,(30,-24),'io'),(300,(30,-24))]),lean=.22*math.exp(-(t-GO)*.25),eye=(1.3,1.3) if t<GO+14 else (bl(t,120),)*2,look=(-.8,-.45),tuft=KF(t,[(GO,(-.6,-.4,1.25)),(GO+8,(.3,.7,1.),'back'),(300,(.25,.6,1.05))]))
    if t>=BU+3: h_=abs(sin((t-BU-3)*.42));q.update(eye=(.08,.08),up=16*h_*(t<END-14),sy=1+.05*(h_-.5),hN=(-38,-52-8*h_),hF=(42,-54-8*h_),tuft=(.2+.3*sin((t-BU)*.42),.6,1.1))
    # behind the door a tail
    if t>=WG:
        z=KF(t,[(WG,0.),(WG+7,1.,'back'),(300,1.)]);th=(t-WG-6)*.62;wa=sin(th) if t>=WG+6 else 0;px_=gx+16+74*z;py_=704-34*z;c.save();c.clipRect(skia.Rect(x0+22*d,-900,9999,1400));P=Pen(c,3.6*lw);tip=(gx+6+42*z+36*wa,716-84*z+40*abs(wa)**2);Q=[(gx-30,650),(gx-4,694),(gx+22*z,708),(gx+14+22*z+10*wa,694),tip];P.stroke(cr(Q,False),13.,False);P.stroke(cr(Q,False),7.5,False,col='#7C7889');a_=atan2(tip[1]-Q[-2][1],tip[0]-Q[-2][0]);c.save();c.translate(*tip);c.scale(.82,.82);plug(Pen(c,4.4),0,0,a_);c.restore();c.restore()
        n_=int(th/pi-.5) if th>pi/2 else -1
        if n_>=0:
            T0=(n_+.5)*pi/.62+WG+6;u=(t-T0)/9.;sx=gx+50+38*(1 if n_%2==0 else -1)
            if 0<=u<1: [puff(c,sx+12*(i-1),716,13+3*i,u,i,2.6,col='#EADBC4',sh='#C9B598') for i in range(2)]
    if t>=144:                                                   # and he? He comes after it. One can never know
        from looks import snap
        HP=[(146,-190.,-312.,96.),(154,-312.,-420.,64.)];XF=-190.;uh=0.;sqh=0.
        for T0,x0_,x1_,h_ in HP:                                 # two hops, the second one smaller. He lands like a sack, twice
            u=(t-T0)/5.
            if u>=0: XF=x0_+(x1_-x0_)*min(1.,u);uh=h_*4*max(0.,min(1.,u))*(1-max(0.,min(1.,u)));sqh=(.26,.16,-.06,0.)[min(3,t-T0-5)] if t>=T0+5 else -.10 if 0<u<1 else sqh
            elif -2<=t-T0<0: sqh=.14
        wk_=False;a=t*.70;gd_=KF(t,[(162,0.),(168,1.,'io'),(300,1.)]);wv_=KF(t,[(166,0.),(170,1.,'io'),(182,1.),(187,0.,'io'),(300,0.)]);sF=1.42
        b=dict(mouth='flat' if t<164 else 'smile',look=(-.9 if 0 else .9,-.12) if t<176 else (.55,.75),eye=(1.10,1.10) if t<164 else (bl(t,178),)*2,btn=0,hN=(-92,-40,'rest',.2),hF=(104,-40,'rest',-.1),eN=.8,eF=-.8,sy=1.-sqh,turn=1.,up=uh)
        if uh>4: b.update(fN=(-54,-16,.4),fF=(60,-12,-.3),hN=(-116,-110,'open',.2),hF=(126,-110,'open',-.1))
        if wk_: b.update(fN=(-26+34*cos(a),-3-30*max(0,sin(a)),-.4*max(0,sin(a))),fF=(40-34*cos(a),-3-30*max(0,-sin(a)),-.4*max(0,-sin(a))),up=4*abs(sin(a)))
        b.update(hF=(104+30*wv_,-40-116*wv_+8*wv_*sin(t*1.25),'open' if wv_>.4 else 'rest',-.1+.35*wv_*sin(t*1.25)),eF=-.8+1.2*wv_)
        shadow(c,XF+14,Y+2,118*sF,13,'#2A1510',.45);fluff(c,XF,Y+1,sF,3.8*lw,-1,seed=(t//4)%3,**{**b,'hide':'','sx':1.+.5*sqh,'thread':t*.09,'earN':(-.30+.04*sin(t*.13),.45,1.),'earF':(.62+.05*sin(t*.16),.55,.97)});sewn(c,XF,Y+1-b.get('up',0.)*sF,sF,3.8*lw,b['sy'],.62+.05*sin(t*.16));u_=b.get('up',0.);cookiebtn(c,XF+34*sF,Y+1-(104+u_)*sF*b['sy'],22*sF,.05,3.8*lw,0.,.25)
    back_=44<=t<72;back_ and q.update(button=False)               # it stands before the door, so we see its back
    shadow(c,X+6,Y+2,60,8,'#2A1510',.45);mote(c,X,Y,s_,3.8*lw,-1,seed=2,**q);back_ and Pen(c,3.4*lw).shape(ellp(X+4,Y-24*s_,12,10,12),LI)
    if t<=GO+4: c.save();c.translate(*ck);c.rotate(math.degrees(r));c.scale(1.21*cs[0],1.21*cs[1]);homecookie(c,0,0,0.,sh=False,hole=True);c.restore()
    if SU<=t<GO+2: [dash(c,X+150-60*((t*3+17*i)%9)/2.,Y-150-46*i,X+70-60*((t*3+17*i)%9)/2.,Y-156-46*i,3.4,'#FFF1D0',.7) for i in range(4)]
    for T in(109,116,123,130):                                   # one hears it, and one sees it
        crumbs(c,[(T+int(2*hs(i,T)),gx+18,560+40*hs(i,3),1.2+3.2*hs(i,4),-2.5-2.5*hs(i,5),2.4+2.4*hs(i,6)) for i in range(5)],t,g=.55,col='#C08B4F',floor=716+14*hs(1,T),life=26)
    if BU<=t<BU+14: [puff(c,gx+26+(t-BU)*(4+2*i),540-(t-BU)*(1+i*.7),20+8*i,(t-BU-i)/13.,i,3.,col='#EADBC4',sh='#C9B598') for i in range(3) if t-BU>=i]
    f=dayend_(fr,cam,t)
    if t>=END-26:                                                # the black closes, waits for the two of them, and shuts
        r_=KF(t,[(END-26,1520.),(END-16,496.,'out'),(END-5,480.),(END-3,512.),(END,0.,'in'),(999,0.)]);cx_,cy_=960+(gx+282-ENDC[0])*ENDC[2],540;M=np.zeros(f.shape[:2],np.uint8);r_>1 and cv2.circle(M,(int(cx_),int(cy_)),int(r_),255,-1,cv2.LINE_AA);f=(f.astype(np.uint16)*M[...,None]//255).astype(np.uint8)
    return f
def r1(t): import again;return again.r1(t)                      # by B
SHOTS=[('d1',124),('d2',78),('d3',68),('d4',58),('d5',50),('r1',43),('d6',72),('d7',132),('d8',196),('d9',222)]
