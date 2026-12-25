"""Episode 1, "The Button", 1:55 to 2:45: home, but not in one piece. The things he keeps in himself fall out. Night comes, and he hangs up his cap. Seven shots."""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from morning import *;import night as NI;from night import NH,nair,nvig,NF,_LT as _LT_
NM=np.array([[.42,.10,.10,0],[.08,.44,.12,0],[.10,.14,.62,6]],np.float32)
NS=tuple(k for k in ALL if k!='thimble')
EVC='#D9743F';MOC='#9DB6DE'
def home(t,cam,things=NS,**k): fr=Frame('#000000');fr.world(cam);c=fr.c;PL=under(c,t,things=things,**k);return fr,c,PL
def homeend(fr,cam,t,n=16,a=.6,nk=0.,ev=0.):
    from places import denfront;denfront(fr.c,t,1.-nk)
    lint(fr.c,t,n,'#E0B98A' if nk<.5 else '#C9C4DC',seed=3);fr.end();vignette(fr.c,U_,a);f=fr.arr()
    if ev>0: f=cv2.addWeighted(cv2.transform(f,np.array([[1.02,.05,0,4],[.05,.86,.02,0],[.02,.05,.86,0]],np.float32)),ev,f,1-ev,0)
    return cv2.addWeighted(cv2.transform(f,NM),nk,f,1-nk,0) if nk>0 else f
from props_b import lintbit
def trail(c,n,x0,x1,seed=5):
    """what he lost on the way"""
    for i in range(n): u=(i+.5)/n;x=x0+(x1-x0)*u+30*(hs(i,seed)-.5);y=FY+4+34*(hs(i,seed+1)-.35);r=7+7*hs(i,seed+2);lintbit(c,x,y,r*1.15,3.*(hs(i,seed+3)-.5),min(3.,.8+r*.14),i+seed)
def drop_(t,t0,x,y0,y1,d=9.,bounce=22.):
    """falls, bounces once, lies. returns x,y,turn"""
    u=(t-t0)/d
    if u<1: return x,y0+(y1-y0)*u*u,u*1.2
    v=(t-t0-d)/8.
    return (x-14*min(1,v),y1-bounce*4*v*(1-v) if v<1 else y1,1.2+.5*min(1,v))
LOOSE=dict(btn=0,hide='',sx=1.02,sy=.97,earN=(-.62,1.0,1.),earF=(.46,.95,.98))
CKX=1436.
from poses import P as PO,blend
from special import special,D as DR_,mix as dmix,fingers
def homecookie(c,x=CKX,y=None,a=.10,bite=0,sh=True,hole=False):
    """the cookie stands at the wall from now on. hole: a round piece is missing, just the size of a button"""
    from fx2 import cookie
    y=FY-176 if y is None else y;sh and shadow(c,x+16,y+80,86,11,'#1A1017',.5)
    if not hole: cookie(c,x,y,82,a,bite,w=4.2);return
    nx,ny=x-58,y+48;H=topath(np.array([(nx+(27+1.6*sin(i*2.3))*cos(v),ny+(27+1.6*sin(i*3.1))*sin(v)) for i,v in enumerate(np.linspace(0,2*pi,22)[:-1])]));c.save();c.clipPath(H,skia.ClipOp.kDifference,True);cookie(c,x,y,82,a,bite,w=4.2);c.restore()
    c.save();c.clipPath(topath(np.array([(x+83*cos(v),y+83*sin(v)) for v in np.linspace(0,2*pi,40)])),doAntiAlias=True);c.drawPath(H,strokep(INK,5.));c.restore()
def tl(M):
    """another clock: M=(new frame, old frame)"""
    a,b=[q for q,_ in M],[r for _,r in M]
    def deco(f): return lambda t:f(int(round(float(np.interp(t,a,b)))))
    return deco
def a1(t):
    if 52<=t<72: from looks_b import a1_floor;return a1_floor(t-52)      # we lie where he lands
    from acts import a1;return a1(t)                          # step, stand, step, and then it sits him down
@tl(((0,0),(62,92),(84,118)))
def a1old(t):
    """home"""
    cam=KF(t,[(0,(1220,690,1.46)),(92,(1060,690,1.52)),(124,(1050,690,1.54))]);fr,c,PL=home(t,cam,sl=-90.,lc='#D08048',fc=('#DE9A55','#BC7444'));outline(c,'cap',*CAPX,0,1.10);bedback(c);bedfront(c,up=.1);w=lwz(cam)*1.04
    X=KF(t,[(0,1760.),(14,1660.,'lin'),(92,1130.,'lin'),(200,1130.)]);g=t<92;b=dict(LOOSE,mouth='flat',look=(.5,.5),eye=(.72,.7),hN=(-86,-30,'rest',.2),hF=(112,-32,'rest',-.1),eN=.8,eF=-.8)
    if g: k=walkb(t,.42,24,8);b.update(k);b['sy']=.97-.03*abs(cos(t*.42));b['earN']=(-.62+.06*sin(t*.42),1.0,1.)
    if t>=92: b.update(look=KF(t,[(92,(.5,.5)),(98,(-.55,.55),'io'),(200,(-.55,.55))]),sy=.95,eye=(bl(t,108),)*2 if t>=100 else (.8,.8))
    trail(c,max(0,int((1720-X)/62.)),1740,X+70)
    if t<24: kx=X-206;homecookie(c,kx,FY-86-90*ez('io',(t-14)/10.),kx/82.);t<20 and b.update(hF=(150,-92,'flat',.1),eF=-.3)       # he rolls it in front of him, as one rolls a hoop
    else: homecookie(c)
    if t<92:                                                     # every step is one too many
        ph=t*.42;kk=.5-.5*cos(ph);e=dmix(DR_['trudgeA'],DR_['trudgeB'],kk);f1_,f2_=(DR_['trudgeA'],DR_['trudgeB']) if (ph%(4*pi))<2*pi else ({**DR_['trudgeA'],'lN':DR_['trudgeB']['lN']},DR_['trudgeB']);e['rot']=.025*sin(ph);o=bl(t,40,74);e['ey']=[(*v[:5],v[5]*o,*v[6:]) for v in e['ey']]
        if t<20: e['aF']=[(62,-92),(104,-96),(142,-98)];e['hF']=('flat',.1,1,1.)
        shadow(c,X+8,FY+3,128,14,'#1A1017',.5);special(c,X,FY+1,e,1.15,w,-1)
    else: him(c,X,FY,1.15,w,-1,t,**b)
    flakes(c,[(8+i*15,1700-i*92,FY-120-30*hs(i,2),.3-.6*hs(i,1),9+3*hs(i,4)) for i in range(6)],t,life=52)
    if t<16: k=math.exp(-((t-7)/6.)**2)
    return homeend(fr,cam,t,14)
SH_X=1130.
REST=((SH_X+205,FY-20,1.55,1.05),(SH_X+101,FY-24,4.45,1.0))      # where cork and thimble stay lying
@tl(((0,0),(20,26),(30,38),(34,48),(42,58),(46,68),(54,80),(58,90),(96,140),(106,152),(112,157)))
def a2(t):
    if t<44: from looks_a import a2_tie;return a2_tie(t*37/43.)
    if 44<=t<80: from looks_a import a2_back;return a2_back((t-44)*.72)
    """a dam, and he has only two hands"""
    cam=cuts(t,[(0,(1150,800,3.0),(1150,798,3.1)),(44,(1130,770,2.15),(1130,768,2.3))]);fr,c,PL=home(t,cam,sl=-110.,lc='#D08048',fc=('#DE9A55','#BC7444'));w=lwz(cam)*1.04;X=SH_X;s_=1.15;b=dict(LOOSE,mouth='flat',look=(-.75,.5),eye=(1.,1.),hN=(-86,-34,'rest',.2),hF=(112,-36,'rest',-.1),eN=.8,eF=-.8,thread=t*.07);kn=None
    st=(-34,-104)
    if t<44:                                                     # he ties the two threads. They don't want to
        h=KF(t,[(0,(112,-36)),(4,(50,-40),'io'),(9,(-2,-70),'io'),(26,(-8,-72)),(30,(34,-52),'out'),(44,(40,-48))]);h2=KF(t,[(0,(-86,-34)),(8,(-70,-78),'io'),(26,(-64,-80)),(30,(-104,-88),'out'),(44,(-106,-82))]);tw=6*sin(t*.9) if 9<t<24 else 0;b.update(hF=(h[0]+tw*.5,h[1]+tw,'fist',2.8),hN=(h2[0]-tw*.5,h2[1]-tw,'fist',.3),over='F',eF=-.7,eN=.7,mouth='flat' if t<30 else 'smile');kn=t>=26
        if t>=36: b.update(mouth='flat',look=(-.75,.7))
    EV=[(52,(-96,-150)),(70,(70,-176)),(72,(-100,-96)),(92,(96,-120)),(94,(-92,-186)),(96,(-104,-60)),(99,(106,-168)),(110,(100,-80)),(112,(-104,-130)),(115,(-104,-176)),(119,(84,-150)),(123,(-84,-170)),(128,(104,-104)),(133,(-106,-88))]
    if t>=44:
        if t<62: h=KF(t,[(44,(112,-36)),(200,(112,-36))]);q=KF(t,[(52,(-86,-34)),(58,(-126,-128),'io'),(62,(-98,-150),'in')]);b.update(hN=(q[0],q[1],'open' if t<58 else 'flat',-.4),eN=.2,look=(-.8,.1))
        elif t<70: b.update(hN=(-98,-150,'flat',-.4),eN=.2,look=(-.6,-.1),mouth='smile',eye=(bl(t,66),)*2)
        elif t<90: a=KF(t,[(70,(112,-36)),(75,(104,-170),'io'),(78,(76,-178),'in'),(90,(76,-178))]);q=KF(t,[(70,(-98,-150)),(80,(-130,-100),'io'),(84,(-100,-98),'in'),(90,(-100,-98))]);b.update(hF=(a[0],a[1],'flat',.6),hN=(q[0],q[1],'flat',-.2),eF=.3,eN=.3,look=(.6,-.5) if t<79 else (-.7,.2),mouth='flat')
        elif t<138: k=t//5;z=[(-98,-60),(-80,-176),(-104,-128),(-70,-196),(-106,-84),(-90,-160),(-100,-110),(-60,-200),(-104,-70),(-88,-150)];y=[(96,-122),(60,-196),(104,-84),(30,-204),(92,-150),(70,-186),(104,-100),(50,-200),(100,-130),(80,-170)];i=k%10;u=ez('io',(t%5)/3.);m_=lambda L:(L[i-1][0]+(L[i][0]-L[i-1][0])*u,L[i-1][1]+(L[i][1]-L[i-1][1])*u);p_,q_=m_(z),m_(y);b.update(hN=(p_[0],p_[1],'flat',-.3),hF=(q_[0],q_[1],'flat',.5),eN=.4,eF=.4,look=(p_[0]/110. if k%2 else q_[0]/110.,-.4+.5*(k%3)/2.),eye=(1.18,1.18),mouth='grit',sy=.97+.02*sin(t*1.3),earN=(-.8+.2*sin(t*.9),.8,1.),earF=(.6+.2*sin(t*.8+1),.8,.98),sx=1.02-.10*(t-90)/48.)
        else: z=KF(t,[(138,0.),(150,1.,'io')]);b.update(sx=.92,sy=.97-.10*z,hN=(-70+20*z,-60+16*z,'flat',.3),hF=(80-20*z,-60+16*z,'flat',2.8),over='F',look=(-.2,.9),eye=(.7,.68),earN=(-.62-.35*z,1.0,1.),earF=(.46+.4*z,.95,.98),mouth='flat')
    if 46<=t<138: b.update(stance=0.,fN=(-46,0,0.),fF=(46,0,0.),turn=.55*b['look'][0]+.1,nod=-.4*b['look'][1])
    elif t<44: b.update(turn=1.)
    him(c,X,FY,s_,w,-1,t,**b)
    if t<44:
        q=(X+34*s_,FY-104*s_);A,B_=(X-b['hF'][0]*s_,FY+b['hF'][1]*s_),(X-b['hN'][0]*s_,FY+b['hN'][1]*s_)
        if 8<=t<26: [Pen(c,w*.6).stroke(cr([q,((q[0]+Q[0])/2,(q[1]+Q[1])/2+6),Q],False),2.6,False,col='#C9A24A') for Q in(A,B_)]
        if 26<=t<40: u=KF(t,[(26,1.),(33,1.),(39,0.,'io')]);[Pen(c,2.).stroke(cr([(q[0]+9*u*cos(a+sg*.5)*sg+9*u*sg,q[1]+16+7*u*sin(a))for a in np.linspace(0,2*pi,9,endpoint=False)],True),2.4,True,col='#C9A24A') for sg in(-1,1)] if u>.2 else None      # a bow, for one second
    for i,(t0,(lx,ly)) in enumerate(EV):
        if t0<=t<t0+46 and not(i==0 and t>=61): flakes(c,[(t0,X-lx*s_,FY+ly*s_,.5*(1 if lx<0 else -1),11+3*hs(i,1))],t,life=46)
    n=sum(t>=q+30 for q,_ in EV[1:]);trail(c,n,X-190,X+200,9)
    return homeend(fr,cam,t,8)
def a3(t):
    if 6<=t<46: from looks_b import a3_hole;return a3_hole(t-6)          # from where the button was
    if 48<=t<92: from acts4 import a3_thimble;return a3_thimble(t-48)   # not again like that: three times, quickly
    if 92<=t<106: from acts2 import a3_marble;return a3_marble(t-92)  # from the floor, where marbles live
    """what else could be a button? A cork. A thimble. A marble"""
    cam=cuts(t,[(0,(1112,800,2.80),(1112,800,2.80)),(48,(1104,784,1.92),(1100,784,1.98)),(92,(1092,790,2.0),(1088,790,2.08))]);fr,c,PL=home(t,cam,sl=-140.,lc='#CC7644',fc=('#D88F50','#B46C40'));w=lwz(cam)*1.04;X=SH_X;s_=1.15;trail(c,13,X-190,X+200,9);homecookie(c)
    ck=(-34,-104);W2=lambda q:(X-q[0]*s_,FY+q[1]*s_);b=dict(LOOSE,sx=.92,sy=.90,hN=(-80,-30,'rest',.2),hF=(104,-34,'rest',-.1),look=(-.1,.8),eye=(.9,.88),earN=(-.80,.9,1.),earF=(.66,.9,.98),mouth='flat',eN=.8,eF=-.8,turn=1.);cork=thim=mar=None
    a=t if t<48 else t-48 if t<92 else None
    if a is not None:                                            # out of the lint, breathe in, press it on, let go. Yes?
        th=t>=48;OUT,ON,GO,OFF=(5,14,22,33) if not th else (5,14,21,31);h=KF(a,[(0,(-80,-30)),(OUT,(-6,-44),'io'),(OUT+3,(-30,-46)),(ON-3,(-104,-120),'io'),(ON,(-66,-108),'in'),(GO,(-64,-107)),(GO+5,(-118,-92),'out'),(OFF,(-114,-80)),(60,(-86,-34),'io')])
        b.update(hN=(h[0],h[1],'fist' if a<GO else 'open',.3),eN=.7,over='n' if 0 else '');pr=max(0,1-abs(a-ON-2)/4.)
        if OUT-2<=a<OUT+4: b.update(look=(-.2,.85))
        elif a<GO: b.update(look=(-.75,.45),eye=(1.,1.) if a<ON else (.05,.05) if a<ON+5 else (.8,.78),sx=.92-.05*pr,bend=-.05*pr,mouth='flat' if a<ON else 'grit' if a<ON+5 else 'flat')
        elif a<OFF: k=ez('back',(a-GO)/6.);b.update(blend(b,dict(sy=1.02,nod=.10,earN=(-.40,.3,1.04),earF=(.26,.3,1.02)),k));b.update(look=KF(a,[(GO,(-.75,.45)),(GO+4,(.1,.0),'io')]),mouth='smile',eye=(1.1,1.1) if not th else (1.,1.))
        else: k=ez('out',(a-OFF)/5.);b.update(blend(dict(b,sy=1.02),dict(sy=.84,nod=-.30,earN=(-1.05,1.1,1.),earF=(.90,1.05,.98)),k));b.update(look=(-.5,.8),mouth='flat',eye=(1.15,1.15) if a<OFF+3 else (.72,.7))
        hold=W2((h[0]+(30 if a<OUT+3 else 18),h[1]-4));at=W2(ck);Q=(at[0]+4,at[1])
        if a>=OUT: P_=hold if a<ON else Q
        if a>=OUT and a<OFF: P_=(P_[0],P_[1]+(1.5*sin(t*1.5)*(a>OFF-5)));(thing(c,'thimble',P_[0],P_[1],1.55 if a>=ON else .5,.86,w) if 0 else None);cur=(P_,)
        if a>=OFF:
            u=a-OFF
            if not th: x=Q[0]+20.*min(u,12);y=min(FY-20,Q[1]-9*u+1.9*u*u) if u<8 else FY-20-(16 if u in(8,9) else 6 if u in(10,11) else 0);cur=((x,y),);r_=u*.55 if u<12 else 1.55
            else: k_=1-(1-min(1.,u/12.))**2;x=Q[0]+136*k_;y=min(FY-24,Q[1]+1.9*u*u);cur=((x,y),);r_=1.55+2.9*k_
        else: r_=1.55 if a>=ON else .4+.9*ez('io',(a-OUT)/6.)
        if a>=OUT: item=(cur[0],r_)
        else: item=None
        if not th: cork=item
        else: thim=item;cork=((W2(ck)[0]+244,FY-20),1.55)
    else:                                                        # and this one comes by itself
        u=t-92;cork=((W2(ck)[0]+244,FY-20),1.55);thim=((W2(ck)[0]+140,FY-24),4.45);b.update(sy=.84,nod=-.30,earN=(-1.05,1.1,1.),earF=(.90,1.05,.98),look=KF(u,[(0,(-.5,.8)),(5,(.55,.75),'io')]),turn=None,eye=(.8,.78));mx=KF(u,[(0,X-720.),(13,X-150.,'out')])
        if u<18: mar=((mx,FY-34),mx/34.)
        h=KF(u,[(10,(104,-34)),(16,(126,-34),'io'),(26,(40,-108),'io'),(40,(40,-108))]);b.update(hF=(h[0],h[1],'fist',.3 if u<18 else 2.4),eF=-.4)
        if u>=20: b.update(over='F',turn=1.,look=(-.3,.4),bend=.04)
        if u>=18: mar=((W2(h)[0]-4+(0 if u<20 else 10),W2(h)[1]+4),-2.+u*.1)
    front=None
    him(c,X,FY,s_,w,-1,t,**b)
    if cork: cork_(c,*cork[0],cork[1],1.05,w)
    if thim: thing(c,'thimble',*thim[0],thim[1],1.0,w)
    if a is not None and OUT+1<=a<GO: q_=item[0];fingers(c,q_[0]-(17 if a<ON else 24),q_[1]+(12 if a<ON else 2),w,1.0,.35 if a<ON else .1,3)
    if mar: thing(c,'marble',*mar[0],mar[1],1.0,w)
    for T,q in((33,None),(79,None)):
        if T<=t<T+6: at=W2(ck);[dash(c,at[0]+cos(v)*26,at[1]+sin(v)*26,at[0]+cos(v)*(44+5*(t-T)),at[1]+sin(v)*(44+5*(t-T)),5,'#F6E3B0') for v in(-1.2,-.4,.4,1.2)]
    flakes(c,[(34,X+50,FY-110,.6,9),(36,X+60,FY-90,.4,11),(80,X+48,FY-120,.5,10),(81,X+66,FY-96,.3,8)],t,life=46)
    return homeend(fr,cam,t,10)
@tl(((0,4),(46,66)))
def a4(t):
    """himself, small. In glass the room is round, and he is in the middle of it"""
    z=1+.0012*t;cx,cy,R=960.,556.,384.;ev=dict(sl=-160.,lc='#C86E40',fc=('#D08548','#AC653C'))
    # what the marble sees: the whole den, and somebody who holds a marble
    fr=Frame('#000000');c=fr.c;c.save();c.translate(cx,cy);c.scale(.60,.60);c.translate(-1010,-720);under(c,t,things=tuple(k for k in NS if k!='marble'),**ev);bedback(c);bedfront(c,up=.1)
    b=dict(LOOSE,sx=.86,sy=.95,look=(.05,.05),eye=(bl(t,34,70),)*2,mouth='flat',hN=(-58,-58,'flat',.3),hF=(70,-58,'flat',2.8),over='F',eN=.8,eF=-.8,earN=(-.85+.02*sin(t*.1),1.0,1.),earF=(.70,.95,.98));him(c,1010,820,1.0,5.6,-1,t,**b);flakes(c,[(16,940,640,-.3,9),(42,1080,650,.3,8),(66,960,620,-.2,9)],t,life=60);c.restore();fr.end() if 0 else None
    S_=fr.arr();g=np.arange(-R,R+1,dtype=np.float32);X_,Y_=np.meshgrid(g,g);r=np.sqrt(X_**2+Y_**2)/R;k=np.where(r<1,.50+.50*np.clip(r,0,1)**2.6,1.).astype(np.float32);B_=cv2.remap(S_,cx+X_*k*1.18,cy+Y_*k*1.18,cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    B_=cv2.transform(B_,np.array([[.66,.06,.02,8],[.04,.78,.08,22],[.02,.12,.80,26]],np.float32))                # through green glass
    fr=Frame('#2A1C24');c=fr.c;c.save();c.translate(960,540);c.scale(z,z);c.translate(-960,-540);c.save();c.scale(2.2,2.2);c.translate(-470,-330);under(c,t,things=tuple(k for k in NS if k!='marble'),**ev);c.restore();c.drawColor(C('#2A1420',.46))
    X=cr(ellp(cx,cy,R,R,24),True);D=topath(X);c.drawPath(D,strokep(INK,18));c.save();c.clipPath(D,doAntiAlias=True);c.drawImage(skia.Image.fromarray(cv2.cvtColor(np.ascontiguousarray(B_),cv2.COLOR_RGB2RGBA),colorType=skia.kRGBA_8888_ColorType),cx-R,cy-R)
    # the twist of colour in the glass, low down
    c.drawPath(topath(cr([(cx-R,cy+150),(cx-250,cy+262),(cx-60,cy+236),(cx+120,cy+286),(cx+300,cy+196),(cx+R,cy+120),(cx+R,cy+R),(cx-R,cy+R)],True)),fillp('#C99444',.80));c.drawPath(topath(cr([(cx-30,cy+R),(cx+70,cy+300),(cx+210,cy+276),(cx+R,cy+170),(cx+R,cy+R)],True)),fillp('#A8443A',.86))
    c.drawPath(topath(cr([(cx-R*.98,cy+60),(cx-R*.72,cy+R*.70),(cx,cy+R*.99),(cx+R*.74,cy+R*.68),(cx+R*.98,cy+40),(cx+R*.66,cy+R*.58),(cx,cy+R*.82),(cx-R*.66,cy+R*.60)],True)),fillp('#1A2E33',.42))
    # the light that comes through the fringe lies on it in bent stripes
    for i in range(4):
        a0=-1.22+i*.21;q=[(cx+cos(a)*R*q_,cy+sin(a)*R*q_) for q_,a in((.90,a0),(.90,a0+.10),(.62,a0+.10*.9+.03),(.62,a0+.03))];c.drawPath(topath(cr(q,True,4)) if 0 else topath(np.array(q)),fillp("#F2D6A8",.30))
    c.drawPath(ribbon([(cx+cos(a)*R*.93,cy+sin(a)*R*.93) for a in np.linspace(-2.75,-1.95,9)],[1,7,11,13,13,11,8,5,1],4),fillp('#E9F3EC',.55));c.restore()
    P=Pen(c,9.);P.tube([(300,1180),(430,980),(cx-R*.80,cy+R*.66)],(120,112,104),FU,ends=(False,False));P.tube([(1640,1180),(1500,980),(cx+R*.80,cy+R*.66)],(120,112,104),FU,ends=(False,False))
    for sg in(-1,1):
        T=lambda L:[(cx+sg*(q[0]+8),cy+q[1],*q[2:]) for q in L];P.shape(T([(330,300),(392,214),(402,120),(376,58),(336,64),(330,120),(300,150),(262,170),(250,206),(284,222),(236,238),(232,274),(268,290),(230,312),(240,344),(300,352),(350,350)]),FU);P.line(T([(322,214),(296,216),(284,222)]),7.,(.3,.1));P.line(T([(318,282),(290,288),(268,290)]),7.,(.3,.1))
    c.restore();vignette(c,U_,.75);return fr.arr()
@tl(((0,10),(70,130),(118,206)))
def a5(t):
    """it gets dark, and he doesn't notice"""
    n=210.;u=t/n;cam=KF(t,[(0,(SH_X-60,742,1.85)),(34,(SH_X-60,740,1.85)),(150,(1030,640,1.16),'io'),(210,(1030,636,1.14))]);ev=KF(t,[(0,.25),(60,1.,'io'),(110,.4,'io'),(200,.0)]);nk=KF(t,[(56,0.),(130,1.,'io'),(300,1.)]);lit=KF(t,[(0,.95),(50,.9),(104,.06,'io'),(120,.04),(172,.72,'io'),(300,.75)])
    day_=t<112;sl=KF(t,[(0,-160.),(110,-420.,'lin')]) if day_ else KF(t,[(112,330.),(210,150.,'out')]);lc=mix('#C86E40','#B8402E',min(1,t/90.)) if day_ else MOC;fc=(mix(mix('#D08548','#C2503A',min(1,t/70.)),'#5A5F86',KF(t,[(70,0.),(120,1.),(300,1.)])),mix(mix('#AC653C','#8E3A34',min(1,t/70.)),'#454A70',KF(t,[(70,0.),(120,1.),(300,1.)])))
    fr,c,PL=home(t,cam,things=tuple(k for k in NS if k!='marble'),lit=lit,sl=sl,lc=lc,fc=fc);w=lwz(cam)*1.04;outline(c,'cap',*CAPX,0,1.10);bedback(c);bedfront(c,up=.1);trail(c,22,X0_:=SH_X+80,1740);trail(c,14,SH_X-190,SH_X+200,9);homecookie(c);cork_(c,*REST[0],w);thing(c,'thimble',*REST[1],w)
    sx=.88-.06*u;b=dict(LOOSE,sx=sx,sy=.88+.008*sin(t*.10),look=(.55,.6),eye=(bl(t,40,95),)*2 if t<140 else (bl(t,168),)*2,earN=(-.95,1.0,1.),earF=(.80,.95,.98),mouth='flat',hN=(-60,-34,'rest',.2),hF=(92,-40,'fist',.3),eN=.8,eF=-.6)
    if t>=140: b.update(look=KF(t,[(140,(.55,.6)),(150,(-.75,.55),'io'),(176,(-.95,.0),'io'),(300,(-.95,.0))]),earN=KF(t,[(170,(-.95,1.0,1.)),(180,(-.40,.4,1.02),'io'),(300,(-.40,.4,1.02))]),earF=KF(t,[(170,(.80,.95,.98)),(182,(.24,.35,1.0),'io'),(300,(.24,.35,1.))]),sy=KF(t,[(170,.88),(184,.97,'io'),(300,.97)]),hF=(92,-40+8*ez('io',(t-150)/20.),'fist' if t<160 else 'rest',.3))
    g_=KF(t,[(14,0.),(56,1.,'io'),(150,1.),(180,0.,'io')]);b=blend(dict(b,hF=(104,-34,'rest',-.1)),dict(PO['small'],sx=PO['small']['sx']*sx/.9,look=(0.,.85) if t<140 else b['look']),g_);b['eye']=tuple(min(q,bl(t,40,95,168)) if bl(t,40,95,168)<.4 else q for q in b['eye'])
    if t<22:                                                     # he puts it down. It wasn't one either
        dn=ez('io',(t-10)/9.);b.update(hN=(-60+44*(1-dn)*0,-34,'rest',.2),hF=(96+18*dn,-86+52*dn,'open',.4),eF=-.4,over='',look=(.7,.45+.3*dn));him(c,SH_X,FY,1.15,w,-1,t,**b)
    else:                                                        # he goes flat like something somebody has let the air out of. Then, much later, he hears it
        z=t-22;st=math.exp(-z*.30)*cos(z*.75) if z<20 else 0.;hk=KF(t,[(168,0.),(178,1.,'back'),(300,1.)]);a=dmix(DR_['slump'],DR_['listen'],hk);br_=.014*sin(t*.10);a['sy']=1-.20*st+br_;a['sx']=1+.16*st-br_*.6
        lk=(.35,.85) if t<62 else KF(t,[(62,(.35,.85)),(74,(.95,.55),'io'),(118,(.95,.55)),(128,(.2,.9),'io'),(166,(.2,.9)),(171,(.95,-.1),'io'),(300,(.95,-.1))]);dr=KF(t,[(22,.50),(60,.50),(120,.64,'io'),(150,.70),(166,.62),(170,.0,'out'),(300,0.)]);o=bl(t,48,95,126,190)
        a['ey']=[(*q[:5],q[5]*o,*lk,dr,q[9]*(1-hk),0) for q in a['ey']];sg_=KF(t,[(100,0.),(106,1.,'io'),(114,0.,'io'),(300,0.)]);a['S']=[(p,q*(1+.05*sg_)) for p,q in a['S']]
        shadow(c,SH_X+16,FY+3,150,14,'#1A1017',.5);special(c,SH_X,FY+1,a,1.15,w,-1)
    thing(c,'marble',SH_X-KF(t,[(10,146.),(19,160.,'io'),(34,232.,'out'),(300,232.)]),FY-34-KF(t,[(10,84.),(19,0.,'in'),(300,0.)]),-4.4+KF(t,[(14,0.),(30,-1.9,'out'),(300,-1.9)]),1.0,w)
    flakes(c,[(12+i*26,SH_X+(-90 if i%2 else 80),FY-140-30*hs(i,3),.4*(1 if i%2 else -1)*-1,9) for i in range(7)],t,life=60)
    return homeend(fr,cam,t,14,nk=nk,ev=ev)
@tl(((0,6),(66,80)))
def a6(t):
    """over there, the same place, the same picture; only now it's night and somebody is snoring"""
    cam=(-117,520,.998);fr=Frame('#000000');fr.world(cam);c=fr.c;NH.back(c,cam);a=.5-.5*cos((t+20)/64.*2*pi)
    with NI.nlayer(c): shadow(c,-350,907,250,20,a=.45);vac(c,-380,905,1.18,4.8,seed=1,hd='34',hx=150,hy=-78-10*a,hr=.06-.05*a,jaw=.16+.30*a,lid=(1.,1.),lida=(0,0),bag=.55+.55*a,pole=.12-.10*a,sy=1+.03*a,sx=1-.02*a,tail=[(-420,-420),(-560,-160),(-900,-30),(-1300,-16)],plug=False,inside=(('btn',.72,.62,38),))
    nair(c,cam,t);fr.end();nvig(c,.6)
    for i in range(-1,14):
        x=70+i*142+3*sin(i*2.2);sw=6*sin(t*.07);k=math.exp(-((x-1500)/260.)**2);sg=1 if x>1500 else -1;Pen(c,5.).shape([(x-70,-40,0),(x+66,-40,0),(x+58+sw*.4+70*k*sg,168-120*k),(x+18+sw+90*k*sg,282-190*k,0),(x-44+sw*.4+70*k*sg,170-120*k)],('#23141F','#1D101A')[i%2])
    c.drawPath(topath(np.array([(-10,-20),(1930,-20),(1930,60),(-10,44)])),fillp('#150B14'));br=.02*sin(t*.1);tw=KF(t,[(0,-.10),(60,-.10),(70,0.,'io'),(200,0.)]);e=KF(t,[(0,(-.52,.95)),(40,(-.40,.6),'io'),(200,(-.36,.5))]);f=KF(t,[(0,(.50,.95)),(40,(.36,.6),'io'),(200,(.30,.5))])
    c.saveLayer(None,skia.Paint(ColorFilter=_LT_('#6E6E9C','#04040C')));c.save();c.translate(1500,1270);c.rotate(math.degrees(tw*.30));c.scale(2.3*.86,2.3*(1+br*.4));P=Pen(c,3.4,None,3);ear(P,-40,-196,*e,1.0);ear(P,30,-198,*f,1.0);c.save();c.scale(-1,1);P=Pen(c,3.4,None,1);P.shape(body(0,1),FU);[P.line([(q*1.1-10,r) for q,r in L[0]],2.6,(.45,.55)) for L in FUZZ];c.restore();botcap(c,-4,-214,.05+tw*.2,1.05,3.2);c.restore();c.restore()
    flakes(c,[(30,1350,700,-.6,17),(64,1660,720,.7,15)],t,'#7672A0',60);return fr.arr()
def a7(t):
    if 30<=t<87: from looks_b import a7_wall;return a7_wall(t-30)    # the cap goes back to its place. That's us
    if t<87: return a7_(int(round(float(np.interp(t,(0,14,34,44,62,86),(4,26,50,62,82,116))))))
    if t<135: return hookshot(t-87)
    from acts import a7_out;return a7_out(t-135)
    return a7_(int(round(float(np.interp(t,(135,181),(152,227))))))
CLP=[(-6,14),(-8,-14),(0,-22),(9,-14),(9,18),(2,26),(-5,20),(-4,-8),(1,-12),(4,-8),(4,12)];HKP=[(1,-40),(0,-30),(-1,-20),(0,-8),(2,2),(8,10),(9,18),(2,28),(-9,26),(-13,16),(-11,8)]
def wire(c,x,y,a,s,k,w):
    """k 0 = clip, 1 = hook"""
    X=cr(R_([(p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k) for p,q in zip(CLP,HKP)],a,x,y,s),False,6);P=Pen(c,w);P.stroke(X,3.6*s+w*1.4,False);P.stroke(X,3.6*s,False,col='#D8D2C4')
def hookshot(t):
    """he looks at what he still has. It can be bent"""
    X=866.;s_=1.15;cam=KF(t,[(0,(846,796,2.55)),(48,(842,794,2.7))]);fr,c,PL=home(t,cam,things=tuple(k for k in NS if k!='marble'),lit=.75,sl=150.,lc=MOC,fc=('#5A5F86','#454A70'));w=lwz(cam)*1.05;bedback(c);bedfront(c,up=.0);trail(c,14,SH_X-190,SH_X+200,9)
    b=dict(LOOSE,sx=.86,sy=.97,hide='c' if t<7 else 'ck',look=KF(t,[(0,(.3,-.3)),(3,(-.7,.6),'io'),(8,(-.7,.6)),(12,(.2,.7),'io'),(30,(.2,.7)),(35,(.35,.1),'io'),(48,(.35,.1))]),eye=(1.,1.),earN=(-.62,.8,1.),earF=(.44,.7,1.),mouth='flat')
    tg=max([math.exp(-((t-T)/1.7)**2) for T in(17,22)]+[0]);op=t>=27;k=KF(t,[(14,0.),(17,.16),(19,.10),(22,.30),(24,.24),(27,.5),(30,1.14,'out'),(33,.95),(36,1.)]);v_=math.exp(-(t-28)*.22)*sin((t-28)*1.5) if t>=28 else 0
    if t<7: h=KF(t,[(0,(-80,-36)),(4,(-84,-60),'io'),(6,(-84,-60))]);b.update(hN=(h[0],h[1],'fist',.2),hF=(98,-40,'rest',-.1),eN=.6)
    elif t<28: z=ez('io',(t-7)/6.);d=26*tg+(18 if t>=25 else 0)*ez('in',(t-25)/3.);b=blend(b,PO['strain'],max(.55*(t>=14),tg) if t>=13 else 0,keep=('hide','sx','hN','hF','earN','earF','fN','fF','turn'));b.update(hN=(-84+(106-d)*z,-60+16*z,'fist',.2),hF=(98-(34-d)*z,-40-6*z,'fist',2.8),eN=.7,eF=-.6,over='F' if t>=9 else '',sx=.86+.05*tg,turn=.9)
    else: z=ez('io',(t-33)/6.);b.update(hN=(-30-50*z,-60+24*z,'fist' if z<.5 else 'rest',.2),hF=(118-14*z,-66-102*z,'fist',.4-.6*z),eN=.7,eF=-.4,eye=(1.18,1.18) if t<33 else (bl(t,40),)*2,mouth='o' if t<33 else 'flat',m=.4,earN=(-.30,.2,1.05),earF=(.20,.2,1.04),sy=1.0+.05*math.exp(-abs(t-29)*.4))
    him(c,X,FY,s_,w,-1,t,**b);L,R2=b['hN'],b['hF']
    if 5<=t: m=((L[0]+R2[0])/2,(L[1]+R2[1])/2) if 9<=t<28 else (L[0]+10,L[1]-6) if t<9 else (R2[0]+4,R2[1]-30);wire(c,X-m[0]*s_,FY+m[1]*s_,(1.5 if 9<=t<28 else 1.2 if t<9 else KF(t,[(28,1.3),(35,.1,'io')]))+.5*v_,1.15+.18*(t>=9),k,w*.8)
    if 28<=t<34: q=(X-(R2[0]+4)*s_,FY+(R2[1]-30)*s_);[dash(c,q[0]+cos(a_)*34,q[1]+sin(a_)*34,q[0]+cos(a_)*(52+6*(t-28)),q[1]+sin(a_)*(52+6*(t-28)),4.5,'#E8E4F4') for a_ in(-2.6,-1.9,-1.2,-.5,.2)]
    if 38<=t<44: star4(c,X-(R2[0]+4)*s_,FY+(R2[1]-64)*s_,26*sin(pi*(t-38)/6.),.3)
    return homeend(fr,cam,t,10,nk=1.)
def a7_(t):
    """tidy, as somebody does who may not come back"""
    cam=cuts(t,[(0,(860,640,1.55),(850,636,1.64)),(118,(810,636,1.95),(810,632,2.05)),(152,(1080,650,1.20),(1156,650,1.27))]);k=dict(things=tuple(k for k in NS if k!='marble'),lit=.75,sl=150.,lc=MOC,fc=('#5A5F86','#454A70'));fr,c,PL=home(t,cam,**k);w=lwz(cam)*1.04;bedback(c);bedfront(c,up=.0);s_=1.15;on=t>=52;homecookie(c);trail(c,22,SH_X+80,1740);trail(c,14,SH_X-190,SH_X+200,9);cork_(c,*REST[0],w);thing(c,'thimble',*REST[1],w);thing(c,'marble',SH_X-232,FY-34,-6.3,1.0,w)
    outline(c,'cap',*CAPX,0,1.10);X=KF(t,[(0,1080.),(26,866.,'io'),(152,866.),(158,866.),(206,1420.,'lin'),(230,1740.,'lin')]);fl_=-1 if t<152 else 1;b=dict(LOOSE,sx=.86,sy=.97,hide='' if t<30 else 'c',look=(.5,-.5),eye=(.95,.95),earN=(-.40,.5,1.),earF=(.24,.4,1.),hN=(-80,-36,'rest',.2),hF=(98,-40,'rest',-.1),eN=.8,eF=-.8,mouth='flat');held=None;ta=0.
    if t<24: import gait;X=gait.on(b,gait.gait(t,0,1080.,866.,3,8,s_,-1,big=.8))
    elif t<30: X=866.;b['sy']=.97*(1.02 if t<26 else 1.)
    if 24<=t<52:                                                 # he takes it off with both hands
        q=loc(X,s_,CAPX[0]+4,CAPX[1]+30);h=KF(t,[(24,(98,-40)),(29,(34,-226),'io'),(33,(34,-226)),(40,(86,-150),'io'),(45,(86,-150)),(52,q,'io')]);b.update(hF=(h[0],h[1],'fist',.9),eF=.3,look=(.4,-.9) if t<33 else (.7,-.2) if t<46 else (.5,-.9));held=(X-h[0]*s_,FY+h[1]*s_-18) if t>=30 else None
    if 52<=t<118:                                                # a little to the left. No. A little to the right
        ta=KF(t,[(52,.22),(62,.22),(66,-.14,'io'),(76,-.14),(80,.0,'io'),(200,0.)]);q=loc(X,s_,CAPX[0]+44,CAPX[1]+22+30*ta);z=KF(t,[(52,1.),(56,.72,'io'),(60,.72),(63,1.,'io'),(81,1.),(92,0.,'io'),(200,0.)]);b.update(hF=(98+(q[0]-98)*z,-40+(q[1]+40)*z,'flat',.9*z),eF=.3 if z>.4 else -.8,look=(.45,-.85),lean=-.05*(1-z)*(t<81))
        if t>=92: b.update(look=KF(t,[(92,(.45,-.85)),(100,(.45,-.85)),(108,(-.55,-.7),'io'),(200,(-.55,-.7))]))
    if 118<=t<152: b.update(look=(.45,-.85),earN=(-.62,.8,1.),earF=(.44,.7,1.),eye=(bl(t,136),)*2)
    if t>=152: b.update(look=(.85,.0),earN=(-.35,.4,1.02),earF=(.20,.3,1.02));t>=158 and b.update(walkb(t,.62,34,16),lean=.05,look=(.9,.05));b['hide']='ck';b.update(hF=(96,-92,'fist',.1),eF=-.5)
    if t>=80: botcap(c,*CAPX,ta,1.05)
    elif on: botcap(c,CAPX[0],CAPX[1],ta,1.05)
    him(c,X,FY,s_,w,fl_,t,**b);t>=152 and wire(c,X+(b['hF'][0]+4)*s_,FY+(b['hF'][1]-30-b.get('up',0))*s_,-.1,1.2,1.,w*.8);held and botcap(c,*held,.1*sin(t*.2),1.10,w)
    flakes(c,[(16,X+60,FY-150,.5,9),(70,X+70,FY-160,.4,9),(126,X+50,FY-120,.4,10),(170,1010,FY-150,-.4,9),(196,1330,FY-160,-.4,9)],t,life=58)
    f=homeend(fr,cam,t,14,nk=1.);return f
_a5=a5
def a5(t):
    if 22<=t<70: from acts2 import a5_top;return a5_top(t-22)         # he is the hand of a clock
    return _a5(t)
_a2=a2
def a2(t):
    if 34<=t<54: from acts5 import a2_slap;return a2_slap(t-34)     # a hand on it. And it blows out at the top
    if t>=54: from acts import a2_search;return a2_search(t-54)   # four places, four drawings, and then he knows
    return _a2(t)
SHOTS=[('a1',84),('a2',112),('a3',134),('a4',46),('a5',118),('a6',66),('a7',182)]
