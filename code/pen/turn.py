"""turn.py: him from the front, from behind, from above. The neck is (0,0), up is minus. python3 turn.py -> /tmp/turn.jpg"""
from body import *
FO=[(-120,-238),(-94,-284),(-40,-306),(24,-304),(84,-280),(116,-234),(122,-180),(136,-152,0),(174,-140,0),(142,-118,0),(166,-92,0),(130,-84,0),(120,-46),(80,-8),(20,8),(-46,4),(-100,-22),(-128,-62),(-134,-92,0),(-170,-100,0),(-144,-122,0),(-174,-148,0),(-136,-156,0),(-126,-196)]
FM=[(-66,-150),(-22,-172),(30,-172),(74,-148),(98,-96),(86,-34),(42,4),(-22,6),(-72,-18),(-94,-70),(-88,-118)]
EA=[(-100,-262,0),(-116,-340),(-148,-390),(-188,-408),(-226,-392),(-248,-346),(-254,-292,0),(-228,-332),(-198,-350),(-170,-336),(-150,-298),(-128,-222,0)];EAI=[(-116,-262,0),(-132,-330),(-158,-370),(-192,-384),(-222,-370),(-238,-336),(-216,-354),(-190,-362),(-164,-344),(-142,-296),(-126,-246,0)]
EU=[(-100,-262,0),(-126,-340),(-160,-410),(-196,-456),(-222,-482,0),(-214,-420),(-196,-350),(-164,-284),(-124,-220,0)];EUI=[(-112,-262,0),(-138,-330),(-170,-396),(-204,-446),(-196,-390),(-172,-328),(-126,-244,0)]
ER=[(48,-286,0),(52,-370),(74,-430),(112,-458),(144,-446),(152,-416,0),(134,-406,0),(148,-390,0),(140,-326),(108,-256,0)];ERI=[(68,-290,0),(74,-366),(96,-416),(120,-428),(126,-396),(120,-330),(96,-272,0)]
CF=[(-40,-304,0),(-56,-362),(-40,-380),(44,-392),(62,-380),(72,-318,0),(58,-308),(48,-318,0),(32,-304),(20,-314,0),(4,-300),(-8,-310,0),(-26,-298)]
Q0=dict(lid=(-.1,-.1),px=0.,py=4.,pr=6.6,pop=1.,brow=(0.,0.),ba=(0.,0.),mouth='flat',ear='arch',cap=True,rot=0.,s=1.,jaw=0.)
def front(c,q,x=0.,y=0.):
    q={**Q0,**q};I=Pen(c,4.1,q.get('seed') or sd(q));tw,sx_,nod=q.get('tw',0.),q.get('sx',1.),q.get('nod',0.);T0=lambda P:place([(p[0]*sx_,p[1])+tuple(p[2:]) for p in P],x,y,math.radians(q['rot']),q['s']);T=T0
    TW=lambda k,n=0.:(lambda P:T0([(p[0]+tw*k*max(.15,1-(abs(p[0])/190)**2),p[1]+nod*(k if n==0. else n)/28.)+tuple(p[2:]) for p in P])) if (tw or nod) else T0
    from body import swing
    if q.get('sw2'): r=T(swing(ER,(78,-280),q['sw2'],170.));r2=T(swing(ERI,(78,-280),q['sw2'],170.))
    else: r,r2=T(ER),T(ERI)
    I.fill(r,G);I.fill(r2,'#A98F8C');I.line(r);e,ei=q['earP'] if q.get('earP') else ((EA,EAI) if q['ear']=='arch' else (EU,EUI))
    if q.get('sw'): e,ei=swing(e,(-112,-242),q['sw'],240.),swing(ei,(-112,-242),q['sw'],240.)
    e=T(e);I.fill(e,G);I.fill(T(ei),'#B79D98');I.line(e)
    j=q['jaw'];o=[(a[0],a[1]+(j if a[1]>-30 and abs(a[0])<110 else 0))+tuple(a[2:]) for a in FO];m=[(a[0],a[1]+(j if a[1]>-40 else 0)) for a in FM];o=T(o);I.fill(o,G);I.clip(o,lambda:(I.fill(T([(60,-330,0),(92,-250),(96,-160),(100,-60),(60,20+j),(60,60+j,0),(220,60+j,0),(220,-330,0)]),GS),I.fill(TW(34)(m),GL)));T=TW(28);I.line(o,closed=True)
    I.ticks([(*p[:2],a) for p,a in zip(T([(-108,-60),(-88,-28),(-112,-190),(104,-200),(106,-60)]),(1.1,.9,1.5,1.7,2.1))],14,3.,GT)
    if q.get('plaster',PL[0]): p=T([(-122,-214,0),(-74,-230,0),(-68,-206,0),(-116,-190,0)]);I.fill(p,'#DDB892');I.line(p,2.8,closed=True)
    for i,(ex,a) in enumerate(((-42,43),(44,41))):
        b=46;k=q['pop'];E=T([(ex+a*k*cos(t),-206-(k-1)*30+b*k*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)]);I.fill(E,'#F4F0E3');L=q['lid'][i];sg=1 if i==0 else -1
        if L>=.95: I.fill(E,GS);I.line(E,3.2,closed=True);I.line(T([(ex-a*.95,-200),(ex-a*.35,-184),(ex+a*.35,-184),(ex+a*.95,-200)]),5.4,(.5,.5));continue
        px,py=q['px'],q['py'];n=math.hypot(px/(a-8.5),py/(b-8.5));px,py=(px/n,py/n) if n>1 else (px,py);pp=T([(ex+px,-206+py)])[0];c.drawCircle(float(pp[0]),float(pp[1]),q['pr']*q['s'],skia.Paint(AntiAlias=True,Color=col(INK)))
        if L>-1: sl=q['ba'][i]*10;I.clip(E,lambda:(I.fill(T([(ex-60,-290,0),(ex+60,-290,0),(ex+60,-206+L*b+sl,0),(ex-60,-206+L*b-sl,0)]),GS),I.line(T([(ex-56,-206+L*b-sl),(ex+56,-206+L*b+sl)]),4.6,(1,1),wob=0)))
        I.line(E,4.,closed=True)
        if k<1.05: I.line(T([(ex-26*sg-6,-152),(ex-6,-146),(ex+22,-152)]),3.,(.2,.2))
    b1,b2=q['brow'];a1,a2=q['ba'];I.line(T([(-84,-262+b1-a1*10),(-54,-278+b1),(-16,-268+b1+a1*12)]),8.,(.35,.35));I.line(T([(24,-270+b2+a2*-12),(58,-280+b2),(90,-264+b2+a2*10)]),8.,(.35,.35))
    T=TW(50);n=T([(-34,-142),(-14,-162),(22,-162),(44,-142),(34,-116),(6,-104),(-22,-114)]);I.fill(n,'#3B3038');I.line(n,4.,closed=True);T=TW(40);mk=q['mouth'];tt=lambda yy:(lambda t_:(I.fill(t_,'#F4F0E3'),I.line(t_,3.,closed=True)))(T([(2,yy,0),(24,yy-1,0),(25,yy+20,0),(4,yy+20,0)]))
    if mk!='yell': I.line(T([(6,-104),(6,-84)]),3.,(.4,.3))
    if mk=='flat': I.line(T([(-60,-62),(-22,-54),(30,-54),(70,-66)]),4.4,(.4,.4));I.line(T([(-66,-72),(-62,-60),(-68,-50)]),3.2,(.2,.2));tt(-54)
    if mk=='chew0': I.line(T([(-46,-50),(-16,-44),(20,-48),(50,-58)]),4.4,(.4,.4));I.line(T([(56,-68),(60,-56),(54,-46)]),3.2,(.2,.2));tt(-46)
    if mk=='chew1': I.line(T([(-34,-60),(-6,-52),(28,-50),(56,-44)]),4.4,(.4,.4));I.line(T([(-42,-70),(-40,-58),(-46,-48)]),3.2,(.2,.2));tt(-50)
    if mk=='hum0': I.line(T([(-30,-56),(-6,-50),(22,-54)]),4.6,(.5,.5));I.line(T([(30,-64),(34,-54),(28,-44)]),3.2,(.2,.2))
    if mk=='hum1': I.line(T([(-26,-60),(-2,-56),(20,-60)]),4.6,(.5,.5));I.line(T([(28,-72),(34,-60),(28,-48)]),3.2,(.2,.2))
    if mk=='smirk': I.line(T([(-54,-58),(-16,-50),(30,-54),(64,-76),(76,-90)]),4.6,(.4,.4));I.line(T([(66,-96),(78,-92),(86,-82)]),3.2,(.2,.2));tt(-52)
    if mk=='frown': I.line(T([(-56,-44),(-24,-60),(16,-62),(60,-46)]),4.6,(.4,.4));I.line(T([(-8,-34),(8,-32),(24,-36)]),3.,(.2,.2))
    if mk=='grit': o=T([(-62,-76),(-20,-84),(30,-84),(74,-76),(78,-52),(40,-40),(-24,-40),(-66,-52)]);I.fill(o,'#F4F0E3');I.line(o,3.8,closed=True);I.line(T([(-66,-62),(-10,-60),(76,-62)]),2.8);[I.line(T([(k,-82),(k+1,-42)]),2.6,(.6,.6)) for k in(-40,-14,12,38,60)]
    if mk=='ah': o=T([(-30,-76),(10,-84),(48,-74),(52,-50),(20,-34),(-14,-36),(-34,-54)]);I.fill(o,'#4A2430');I.clip(o,lambda:I.fill(T([(-30,-30),(6,-54),(46,-30)]),'#C26A72'));I.line(o,3.8,closed=True);tt(-80)
    if mk=='ooh': o=T([(-6,-72),(12,-76),(26,-64),(24,-48),(8,-42),(-8,-50)]);I.fill(o,'#4A2430');I.line(o,4.,closed=True);I.line(T([(-26,-70),(-30,-58),(-26,-46)]),3.,(.2,.2));I.line(T([(44,-72),(48,-60),(44,-48)]),3.,(.2,.2))
    if mk=='smile': I.line(T([(-70,-76),(-40,-48),(8,-40),(54,-50),(82,-80)]),4.4,(.4,.4));I.line(T([(-78,-72),(-68,-78),(-64,-88)]),3.2,(.2,.2));I.line(T([(90,-76),(80,-82),(78,-92)]),3.2,(.2,.2));tt(-42)
    if mk=='wob': I.line(T([(-56,-56),(-32,-66),(-10,-54),(14,-64),(40,-52),(66,-62)]),4.4,(.4,.4))
    if mk=='o': o=T([(-12,-74),(12,-78),(30,-62),(28,-40),(8,-30),(-14,-40),(-20,-58)]);I.fill(o,'#4A2430');I.line(o,3.8,closed=True)
    if mk=='yell': o=T([(-58,-74),(6,-92),(66,-76),(74,-30+j*.6),(40,-8+j),(-24,-8+j),(-66,-30+j*.6)]);I.fill(o,'#4A2430');I.clip(o,lambda:I.fill(T([(-60,20+j),(-30,-28+j*.8),(10,-36+j*.8),(46,-26+j*.8),(80,20+j)]),'#C26A72'));I.line(o,4.,closed=True);tt(-88)
    T=TW(8,1.)
    if q.get('feather'): from body import feath;feath(I,lambda P:T([(p[0]-672,p[1]-568)+tuple(p[2:]) for p in P]))
    q['cap'] and capf(I,T(CF),T)
def capf(I,cp,T):
    I.fill(cp,'#A8483A');I.clip(cp,lambda:(I.fill(T([(-64,-400,0),(80,-402,0),(72,-368),(6,-356),(-60,-354)]),'#C8654E'),I.fill(T([(38,-362),(88,-370,0),(88,-290,0),(44,-290,0)]),'#86352D')));I.line(cp,4.1,closed=True);[I.line(T([(a_,-344-a_*.12),(a_+2,-320-a_*.12)]),2.8,(.3,.2)) for a_ in(-26,2,28,50)];I.line(T([(-54,-358),(6,-356),(62,-370)]),3.,(.4,.4))
def back(c,q,x=0.,y=0.):
    """what those see who stand behind him"""
    q={**Q0,**q};I=Pen(c,4.1,sd(q));M=lambda P:[(-a[0],)+tuple(a[1:]) for a in P];T=lambda P:place(P,x,y,math.radians(q['rot']),q['s'])
    sh=T([(-70,-20,0),(-120,40),(-170,110),(-196,230),(-200,420,0),(196,420,0),(190,240),(166,116),(120,46),(74,-18,0)]);I.fill(sh,G);I.clip(sh,lambda:I.fill(T([(-90,-20,0),(-120,120),(-130,420,0),(-260,420,0),(-260,-20,0)]),GS));I.line(sh)
    e=T(M(ER));I.fill(e,G);I.line(e);a=EA if q['ear']=='arch' else EU;e=T(M(a));I.fill(e,G);I.line(e);o=T(M(FO));I.fill(o,G);I.clip(o,lambda:I.fill(T([(-200,-330,0),(-84,-300),(-92,-200),(-96,-90),(-40,30,0),(-200,60,0)]),GS));I.line(o,closed=True);I.ticks([(*p[:2],g) for p,g in zip(T([(-30,-120),(20,-90),(60,-150),(-60,-60),(30,-190),(80,-80),(-20,-30)]),(1.5,1.4,1.3,1.7,1.5,1.2,1.6))],18,3.,GT)
    I.line(T([(20,-240),(28,-222),(22,-206)]),3.,(.3,.2))
    if q['cap']: capf(I,T(M(CF)),T)
def above(c,q,x=0.,y=0.,s=1.,ph=0,flip=1):
    """from the ceiling: a cap, two ears, a nose that goes ahead"""
    I=Pen(c,4.1/max(s,.45)**.5,17+ph);T=lambda P:[(x+a[0]*s*flip,y+a[1]*s)+tuple(a[2:]) for a in P];u=[1,.2,-1,-.2][ph%4]
    for sg in(1,-1): fx=30+70*u*sg;f=T([(fx-34,60*sg-22+30),(fx+20,60*sg-26+30),(fx+58,60*sg+30),(fx+22,60*sg+22+30),(fx-32,60*sg+18+30)]);I.fill(f,GS if sg<0 else G);I.line(f,closed=True)
    b=T([(-96,-40),(-40,-92),(50,-86),(104,-30),(104,50),(48,104),(-44,106),(-98,48)]);I.fill(b,G);I.clip(b,lambda:I.fill(T([(-120,40),(0,70),(120,30),(120,140,0),(-120,140,0)]),GS));I.line(b,closed=True)
    for sg in(1,-1): h=T([(66,96*sg+10),(100-40*u*sg,112*sg+10),(150-60*u*sg,96*sg+10),(142-60*u*sg,76*sg+10),(98-40*u*sg,84*sg+10)]);I.fill(h,GS if sg<0 else G);I.line(h,closed=True)
    e=T([(-10,-52,0),(-60,-110),(-128,-134),(-190,-112,0),(-140,-94),(-84,-64),(-30,-18,0)]);I.fill(e,GS);I.line(e);e=T([(-16,30,0),(-80,44),(-146,40),(-206,8,0),(-196,64),(-130,92),(-60,86),(0,70,0)]);I.fill(e,G);I.fill(T([(-40,48),(-110,62),(-180,40),(-130,78),(-60,72)]),'#B79D98');I.line(e)
    h=T([(-60,-14),(-36,-66),(30,-76),(84,-48),(150,-30),(186,2),(152,34),(88,56),(30,82),(-36,70)]);I.fill(h,G);I.clip(h,lambda:I.fill(T([(92,-60),(110,0),(92,70),(220,70,0),(220,-60,0)]),GL));I.line(h,closed=True);n=T([(160,-16),(186,-14),(196,4),(184,20),(160,18)]);I.fill(n,'#3B3038');I.line(n,closed=True)
    for yy in(-28,32): E=T([(78+20*cos(t),yy+17*sin(t)) for t in np.linspace(0,2*pi,12,endpoint=False)]);I.fill(E,'#F4F0E3');I.line(E,3.6,closed=True);p=T([(86,yy)])[0];c.drawCircle(p[0],p[1],5.*s+1,skia.Paint(AntiAlias=True,Color=col(INK)))
    if q.get('cap',True):
        C_=T([(12+46*cos(t)*(1.+.06*(i%2)),0+42*sin(t)*(1.+.06*(i%2))) for i,t in enumerate(np.linspace(0,2*pi,28,endpoint=False))]);I.fill(C_,'#A8483A');I.fill(T([(12+32*cos(t),-3+28*sin(t)) for t in np.linspace(0,2*pi,14,endpoint=False)]),'#C8654E');I.line(C_,closed=True);I.line(T([(12+33*cos(t),-3+29*sin(t)) for t in np.linspace(.4,5.6,14)]),2.8)
    else: [I.line(T(p),3.4,(.7,.1)) for p in([(4,-12),(-10,-22),(-26,-20)],[(10,4),(-8,8),(-22,18)],[(20,-6),(30,-20),(28,-34)])]
if __name__=='__main__':
    L=[lambda c:front(c,{}),lambda c:front(c,dict(lid=(-1.2,-1.2),pop=1.15,pr=4.6,mouth='wob',brow=(-22,-22),ba=(-.8,-.8),ear='up')),lambda c:front(c,dict(lid=(.05,.05),ba=(.9,.9),px=16,mouth='flat',brow=(12,12))),lambda c:front(c,dict(lid=(.98,.98),mouth='smile',brow=(-8,-8),cap=False)),lambda c:front(c,dict(lid=(-1.2,-1.2),pop=1.2,pr=4.6,mouth='yell',jaw=40,brow=(-30,-30),ear='up')),lambda c:back(c,{}),lambda c:back(c,dict(ear='up',rot=6)),lambda c:above(c,{},0,-200,1.1,0)]
    S=skia.Surface(2080,1240);c=S.getCanvas();c.clear(0)
    for i,f in enumerate(L): c.save();c.clipRect(skia.Rect.MakeXYWH(520*(i%4),620*(i//4),520,620));c.translate(520*(i%4)+270,620*(i//4)+(500 if i not in(5,6) else 470));c.scale(.9,.9);f(c);c.restore()
    a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3:].astype(np.float32)/255;cv2.imwrite('/tmp/turn.jpg',(a[...,:3]*al+np.array([214,226,230])*(1-al)).astype(np.uint8),[1,90])
