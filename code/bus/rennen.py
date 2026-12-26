"""rennen.py: "The last bus", fourth one: two at once. python3 rennen.py 480 1:0 1:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/bus4.mp4"""
from cast4 import *
import fahrschein as F1
from fahrschein import SK_,SA,GA,OY,nob,boun,aussen,HAND,STOLZ,BUECK,SCHRECK,STUTZ,WUT,SIT,renn
from cast import koffer
from cast3 import schleim
V=150.
U=lambda f,a,b,t:EASE[f](lin(a,b,t))
def S(c,x,y,p,s=1.,f=1,t=0,rot_=0.,**k): c.save();c.translate(x,y);c.rotate(rot_);c.scale(s*f,s);schaffner(c,{**C0,**p,**k},t=t);c.restore()
def welt(c,L,B=(),tag=False,vor=()):
    """the street and who drives there. B: [(palette, dict for bus3)]"""
    himmel(c,L,tag);fern3(c,L,tag);stadt3(c,L,0,vor=[((b['x'],-300,b['z']),(lambda P,b:lambda c:bus3(c,L,P=P,**b))(P,b)) for P,b in B]+list(vor),tag=tag)
def punkt(L,p): q=L.cam(np.array([p],float));return tuple(float(v) for v in L.pr(q)[0])+(L.f/float(q[0,2]),)
def qualm(c,L,p,t,t0,n=5,r=150,seed=1,every=3,life=18,cl='#C9C2E8',cd='#8878B8',drift=(0,-6,0),stop=999):
    """tyres. a puff every few pictures, they stay where they were made. c None: a list for welt, so that who's nearer hides them"""
    o=[]
    for k in range(t0,min(t,stop)+1,every):
        u=(t-k)/life
        if 0<u<1:
            P=p(k) if callable(p) else p;W_=(P[0]+drift[0]*(t-k),P[1]+drift[1]*(t-k)-30,P[2]+drift[2]*(t-k));x,y,s=punkt(L,W_)
            if 0<s<9: o.append((W_,(lambda x,y,s,k,u:lambda c:staub(c,x,y,u,r*s,seed+k,cl,cd))(x,y,s,k,u)))
    if c is None: return o
    for _,f in o: f(c)
def funken(c,x,y,t,n=14,seed=3,s=1.):
    R=random.Random(seed+t//2);G=Pic(c)
    for i in range(n): a=R.uniform(-pi*.95,-pi*.05);r=R.uniform(30,190)*s;l=R.uniform(26,70)*s;G.line([(x+cos(a)*r,y+sin(a)*r),(x+cos(a)*(r+l),y+sin(a)*(r+l))],R.uniform(5,10)*s,('#FFF3C2','#FFC25A','#FF8A4A')[i%3],(.2,1.))
# ================================================================== 1  she waits. she has a suitcase with her that isn't one (0-86)
OX=1235.
def omast(c,t,x=OX,y=GA,f=-1,sx=1.,hop=0.,s=.93,auge=0.,kpx=0.,ku=0.,krot=0.,**q):
    """she sits on it"""
    c.save();c.translate(x,y-hop);c.scale(sx,1);u=ku+(.42 if auge>0 else 0.);c.save();c.scale(f,1);koffer(c,(0,0),u,krot,6.,auge,kpx);c.restore();c.translate(-6*f,-122-50*u);c.scale(s*f,s);oma(c,{**dict(lid=(.2,.2),mouth='zu'),**q},t=t);c.restore()
def s1(t):
    L=sm(34,66,t);cam=(1.62+.10*sm(0,86,t),1200-40*L,762);p=U('pop',38,48,t);h=dict(arm=0.) if p<=0 else dict(h=(lerp(66,150,p),lerp(-66,-150,p)),ha=lerp(.3,-.5,p),bend=1)
    wi=t in(20,21,22);bl=(1.,1.) if t<14 or t in(29,30) else (.2,.2)
    def go(c):
        aussen(c,t,cam,None);Pic(c).fill(R4(-600,1070,4400,600),'#6C5A9A');G=Pic(c);boden(c,OX,GA+4,130)
        omast(c,t,hop=10*abs(sin(max(0,t-40)*.30))*(40<t<62),nod=.14*sin(t*.10) if t<14 else -.06*p,mouth='schnarch' if t<14 else 'smile' if t>36 else 'zu',lid=bl,px=.5*sm(14,20,t),auge=0. if t<52 else min(1.,(t-52)/4.),kpx=-.6*sm(60,64,t),**h)
        if L>0: G.fill(poly([(OX-1500,560),(OX+900-300*(1-L),700),(OX+900,1080),(OX-1500,1080)]),'#FFF3C2',.20*L);G.fill(ell(OX+30,GA+20,360,44),'#FFF3C2',.16*L)
    return board(go)
# ================================================================== 2  the street. somebody is behind us (0-70)
def s2(t):
    x=110*t;s=EASE['soft'](lin(34,46,t));at=(lerp(x+3400-24*t,x+1500,s),-200-90*s,lerp(120,-520,s));to=(lerp(x+400,x-3000,s),lerp(-330,-300,s),lerp(260,-420,s));L=Linse(at,to,.04-.06*s,1250+650*s)
    au=EASE['pop'](lin(47,54,t));lid=1.-.74*au+(.74 if t in(58,59) else 0)*1.;bx=x-3700+(0 if t<62 else 10*(t-62)**2.2);on=t>=47
    q=dict(lid=min(1.,lid),ang=.55*au,licht=1. if on else 0.,fahrer=False,px=-.0,maul=0. if t<62 else .3)
    def go(c):
        welt(c,L,[(PAL,dict(x=x,y=ruck(t),z=420,rad=x/110.,roll=.006*sin(t*.5))),(NACHT,dict(x=bx,y=0,z=-420,q=q,nick=.05*sm(62,66,t),rad=x/110.))])
        if on:                                                   # its light, two red cones on the road
            for sg in(-1,1): flaeche(c,L,[(bx+960,-4,-420+sg*200-40),(bx+960,-4,-420+sg*200+40),(bx+2900,-4,-420+sg*300+260),(bx+2900,-4,-420+sg*300-260)],'#FF4A5A',a=.22*au)
        if 35<=t<=45: tempo(c,16,.35,t=t)
        t>=62 and tempo(c,18,.5,cx=960,cy=520,t=t//2,cl='#FF9AA8')
    return board(go)
# ================================================================== 3  the driver sees it in the mirror (0-40)
def s3(t):
    w=EASE['snap'](lin(12,15,t));v=dict(lid=(lerp(.45,-.1,w),)*2,pr=1-.45*w,px=.75*w,py=.1,ang=.1-.4*w,low=.12*(1-w)) if t<28 else dict(lid=(.42,.42),low=.2,ang=.9,px=.3,py=.1)
    def go(c):
        z=1.+.5*sm(13,20,t);c.translate(960,150);c.scale(z,z);c.translate(-960,-150);scheibe(c,t,1.2);cockpit(c);vorn(c,dict(a=.05*sin(t*.3)));spiegel(c,v);Pic(c).fill(poly([(1920,-20),(1920,1100),(300,1100),(900,-20)]),'#FF4A5A',.26*sm(6,16,t))
    return board(go)
# ================================================================== 4  side by side (0-116)
def s4(t):
    x=V*t;stand=t>=100
    bx=x-4200+4400*EASE['out'](lin(0,28,t))-160*sm(26,40,t);zu=U('pop',60,65,t)
    zb=-420-120*sm(52,62,t)+ (330*EASE['fall'](lin(62,66,t)) if t>=62 else 0)-210*sm(66,82,t);za=420+(240*EASE['out'](lin(66,72,t))-170*sm(76,92,t) if t>=66 else 0)
    ga=(.16*math.exp(-(t-66)*.10)*sin((t-66)*.55) if t>=66 else 0.);ra=(-.13*math.exp(-(t-66)*.12)*cos((t-66)*.5) if t>=66 else 0.)
    if t<100: at=(x+2850-3.*t,-430,20);to=(x,-330,0)
    else: d=t-100;at=(V*100+2550,-430,20);to=(V*100-2000+2000,-330,0);x+=1.2*d*d;bx+=1.8*d*d
    shake=(14*math.exp(-(t-66)*.25)*cos((t-66)*2.) if t>=66 else 0.);L=Linse((at[0],at[1]+shake*3,at[2]),(to[0],to[1]+shake*2,to[2]),.02+.05*math.exp(-abs(t-68)*.3)*(t>=66),1330)
    qb=dict(fahrer=False,ang=.55,lid=.26,px=0. if t<34 else -1.*U('snap',34,37,t)+1.*sm(92,96,t),py=.15*(34<t<92),maul=0. if t<38 else .34*U('pop',38,43,t)*(1 if t<92 else max(.0,1-(t-92)/4)))
    if t in(48,49): qb['lid']=.9
    qa=dict(lid=0.,pup=0)
    if t>=42: k=1.-abs(lin(42,45,t)-lin(45,48,t)*1.);u=lin(45,49,t);qa=dict(lid=1. if 43<=t<=45 else -.12,pup=1,px=(0. if t<46 else .9 if t<94 else .0),ang=-.3)
    if t>=66: qa=dict(lid=-.15 if t<78 else .30,pup=1,px=.9 if t<94 else 0.,ang=-.4 if t<78 else .6)
    if t in(76,77,78): qa['lid']=1.
    def go(c):
        welt(c,L,[(PAL,dict(x=x,y=ruck(t),z=za,rad=x/110.,gier=ga,roll=ra,q=qa,nick=.03*sm(96,102,t))),(NACHT,dict(x=bx,y=0,z=zb,q=qb,rad=x/110.,nick=.05*(1-lin(18,28,t)),roll=.05*sm(52,62,t)-.12*(62<=t<66)*lin(62,66,t)))],vor=qualm(None,L,lambda k:(V*k-500,0,760),t,66,r=170,drift=(V*.7,-8,8),stop=76) if t>=66 else ())
        if 66<=t<72: X,Y,s=punkt(L,(x+900,-330,(za-300+zb+300)/2));zack(c,X,Y,(420,520,500,470,440,400)[t-66],12,t//2,lw=9.)
        (t<26 or t>100) and tempo(c,20,.5,t=t//2)
    return board(go)
# ================================================================== 5  and he, inside (0-74)
PO=1400.                                                         # the pole
def flagge(t,**k): f=sin(t*.9);g=sin(t*.9-1.2);return dict(pel=(6*f,-236.),chest=(0.,-392.),head=(0.,-470.),yaw=.0,tilt=.06*f,lang=1.52,hl=(-10.,-668.),hr=(12.,-640.),kl='griff',kr='griff',al=0.,ar=pi,bl=-1,br=1,fl=(-24.+30*g,-8.-10*f,.4),fr=(20.+30*g,-2.+10*f,.5),lid=(-1.,-1.),pr=.6,brow=(18.,18.),ang=-.5,mouth='schrei',jaw=1.1,coat=.9*g,stache=1.2*f,cap=(0.,-8.-6*abs(f),.08*f),**k)
def s5(t):
    sh=22*math.exp(-(t-14)*.22)*cos((t-14)*1.7) if t>=14 else 0.;r=(.10*math.exp(-(t-14)*.10)*cos((t-14)*.42) if t>=14 else 0.);cam=fit((1.02+.12*sm(34,44,t),1310-90*sm(38,52,t),600))[:3]+(r,)
    x=900+7.*t if t<14 else 0
    def wer(c):
        if t<14: S(c,x,FLO,{**gang(t,7.,24.,hr=(120.,-420.),kr='griff',ar=-1.2,punch=2,po=.4),'br':1},SK_,1,t)
        elif t<30:                                               # through the air, round the pole
            u=lin(14,21,t)
            if t<21: X=lerp(998,PO+30,u);Y=FLO-240*sin(pi*u*.8)-40;S(c,X,Y,dict(SCHRECK,hl=(130.,-470.),bl=1,hr=(170.,-400.),br=1,fl=(-90.,-40.,.8),fr=(-40.,-10.,.9),coat=-1.2,cap=(-10.,-60.,-.3)),SK_,1,t,18+20*u)
            else: k=(t-21)/9.;f=(1 if int((t-21)/1.5)%2==0 else -1);S(c,PO+f*34,FLO-30-60*k+10*sin(t),dict(SCHRECK,hl=(-20.,-440.),hr=(-26.,-380.),kl='griff',kr='griff',bl=1,br=1,lf=1,rf=1,fl=(60.,-30.,-.5),fr=(110.,-80.,-.7),coat=1.),SK_,f,t,-10*f);[Pic(c).line([(PO-150,y),(PO,y+34),(PO+150,y)],9.,'#FFF8DC',(.1,.1),a=.8) for y in(560+(t%3)*20,700-(t%3)*10)]
        else:                                                    # and now it goes really fast
            u=EASE['pop'](lin(30,37,t));c.save();c.translate(PO,470+10*sin(t*1.3));c.rotate(20+70*u+4*sin(t*.8));c.scale(SK_,SK_);c.translate(0,654);schaffner(c,{**C0,**flagge(t)},t=t);c.restore();stange(c,PO) if 0 else None
    def zw(c):
        for f in range(1): pass
    sw=lambda x:(.12*sin(t*.11+x*.02) if t<14 else .7*math.exp(-(t-14)*.08)*sin((t-14)*.5+x*.004)) if t<30 else -1.05*EASE['pop'](lin(30,38,t))+.06*sin(t*1.1+x)
    def go(c): drin(c,t*(1. if t<30 else 1.),cam,[wer],1. if t<30 else 2.6,sway=sw);c.resetMatrix();t>=30 and tempo(c,20,.5,t=t//2,r0=600)
    c0=board(go);return np.roll(c0,int(sh),0) if t>=14 else c0
# ================================================================== 6  he looks across. there's nobody (0-94)
def s6(t):
    if t<30 or t>=66:
        T=t if t<30 else t-66;nah=t>=66
        def f(c):
            if not nah: u=U('pop',2,9,t);p=dict(yaw=.0,px=.75*sm(12,15,t)-.75*sm(20,23,t),py=.1,lid=(.1,.1),pr=.9,brow=(6.,6.),mouth='zu',hl=(-190.,-440.+300*(1-u)),kl='offen',al=-pi/2-.2,bl=-1,hr=(190.,-440.+300*(1-u)),kr='offen',ar=-pi/2+.2,br=1,cap=(0.,0.,0.)) ;c.save();c.translate(960,540+520*(1-u));c.scale(1.75,1.75);kopf_v(c,p,6.5);c.restore()
            else: a=EASE['snap'](lin(2,5,T));z=lerp(1.75,2.2,a);b=boun(T,5,.10,1.1,.2);c.save();c.translate(960,540-50*a);c.scale(z*(1+b),z*(1-b));kopf_v(c,dict(yaw=0.,px=0.,py=0.,lid=(lerp(.1,-1.,a),)*2,pr=lerp(.9,.36,a),eye=1+.34*a,brow=(lerp(6,30,a),)*2,ang=-.5*a,mouth='zu' if a<.5 else 'schrei',jaw=1.5,stache=2.6*a*(1+.3*sin(T*1.7)),cap=(0.,-70*a+(20*sin(T*1.2)*math.exp(-T*.08)),.0),hl=(-190.,-440.),kl='offen',al=-pi/2-.2,bl=-1,hr=(190.,-440.),kr='offen',ar=-pi/2+.2,br=1),6.);c.restore()
        def go(c): fenster(c,t,f,2.4);Pic(c).fill(poly([(0,0),(700,0),(300,1080),(0,1080)]),'#FF4A5A',.20)
        return board(go,'#F0DFB4')
    T=t-30;a=.5*sin(T*.22)+(1.9*EASE['pop'](lin(20,30,T)) if T>=20 else 0)
    def go(c): z=1.+.55*sm(0,12,T)+.05*sin(T*.5);k=1+.35*sm(2,14,T);c.translate(960,820);c.scale(k,k);c.translate(-960,-820);leer(c,T*1.,a,EASE['pop'](lin(12,18,T)),2.4)
    return board(go)
# ================================================================== 7  the driver. he doesn't hurry, he never hurries (0-56)
def s7(t):
    le=1.1*U('pop',6,13,t)-2.2*U('pop',16,24,t)+1.1*U('pop',26,33,t);he=U('pop',26,33,t);go_=t>=36;v=1.6 if not go_ else 1.6+3.4*sm(36,44,t);sh=(7*sin(t*2.3)+16*math.exp(-(t-36)*.3)*cos((t-36)*2.)) if go_ else ruck(t)
    T=t if not go_ else 36+(t-36)*2.6
    def go(c):
        k=1.+.05*sm(0,30,t)+.13*sm(36,42,t);c.translate(960,560+sh);c.scale(k,k);c.translate(-960,-560);scheibe(c,T,1.4);go_ and tempo(c,26,.7,960,470,300,t//2);cockpit(c)
        if he>.9 and t>=34: G=Pic(c);G.fill(R4(1530,570,50,240),'#24555F') if 0 else None
        vorn(c,dict(a=.06*sin(t*.4)+.05*sin(t*1.9)*go_,lean=le,ducken=.9*sm(36,41,t)-.35*le*0+.25*abs(le),hebel=he*(1.+.0*t)))
    return board(go)
# ================================================================== 8  she waits. they come (0-96)
def wisch(c,x,y,P,s=1.,l=2400,k=1.5):
    """a bus that's too fast to be seen: it leans forward and its colours stay behind"""
    G=Pic(c);c.save();c.translate(x,y);c.scale(s,s)
    for i,(y0,h,cl) in enumerate(((90,300,P['a']),(180,190,P['li']),(424,20,P['st']),(444,200,P['b']),(640,70,P['bd']))):
        R=random.Random(i);G.fill(blob([(300,y0,0),(-l*R.uniform(.7,1.),y0+h*.3,0),(-l*R.uniform(.35,.6),y0+h*.5,0),(-l*R.uniform(.7,1.),y0+h*.8,0),(300,y0+h,0)]),cl,.85)
    m=skia.Matrix();m.setAll(k,-.34,200,0,1,0,0,0,1);c.concat(m);bus(c,0.,True,x*.02,P=P,tuer_da=False);c.restore()
def blatt(c,t,x0,y0,vx,vy,seed=1,n=9):
    """what lies about in a street flies up"""
    R=random.Random(seed)
    for i in range(n):
        a=R.uniform(.5,1.4);x=x0+R.uniform(-300,300)+vx*a*(1-math.exp(-t*.09))/.09+30*sin(t*.2+i);y=y0-vy*a*t*math.exp(-t*.04)*.5+min(0,-60+3*t)*0-20*sin(t*.3+i*2);y=min(y,GA+40-R.uniform(0,30));w=26*abs(cos(t*.35+i))+4;G=Pic(c,4.);G.group([(move(R4(-w/2,-15,w,30),x,y,t*.2+i),('#F6F1E6','#F2C14E','#FBE6A8')[i%3])])
def s8(t):
    zug=22;d=t-zug;rm=(3+7*sm(8,22,t))*sin(t*2.7)*(6<t<zug);cam=(1.62-.40*EASE['snap'](lin(zug-2,zug+3,t))+.40*sm(62,82,t),1200+60*sm(zug,zug+4,t)*(1-sm(62,82,t)),762-60*(1-sm(62,82,t))*sm(zug,zug+4,t),0.)
    sh=26*math.exp(-d*.22)*cos(d*2.1) if d>=0 else rm*.4;cam=(cam[0],cam[1],cam[2]+sh,.03*math.exp(-d*.15)*cos(d*.8) if d>=0 else 0.)
    def go(c):
        kam(c,cam);c.drawImage(pic_('nacht'),0,0,SMP);Pic(c).fill(R4(-600,1070,4400,600),'#6C5A9A')
        for k,(P,o) in enumerate(((NACHT,0),(PAL,-1500))):
            x=-2600+1250*(t-zug+3)+o
            if -3000<x<5600: wisch(c,x,64+22*k,P)
        c.drawImage(pic_('stopp_n'),0,0,SMP);boden(c,OX,GA+4,130)
        if d<1: omast(c,t,hop=max(0.,rm*.8),mouth='smile',lid=(.2,.2),h=(150,-150),ha=-.5,bend=1,nod=-.06,auge=1.,kpx=-.5)
        else:
            u=lin(1,40,d);A=2*pi*5.5*(1-(1-u)**2.3);cs=cos(A);f=-1 if cs>0 else 1;hu=(0.,-190*sin(pi*lin(0,44,d))**.8 if d<44 else 0.,.0+.5*sin(d*.5)*(d<44))
            q=dict(mouth='o' if d<46 else 'zu',lid=(-.1,-.1) if d<46 else (1.,1.) if d in(52,53,60,61) else (.35,.35),ticket=d<2,h=(110,-150-10*sin(d)) if d<40 else (66,-66),ha=None if d<40 else .3,bend=-1 if d<40 else -1,cap=(hu[0]+(10 if d>=44 else 0),hu[1]-(9*abs(sin(d*.8))*math.exp(-(d-44)*.2) if d>=44 else 0),hu[2]+(.22 if d>=44 else 0.)),nod=.12*sin(d*.5)*math.exp(-d*.03))
            omast(c,t,f=1,sx=(max(.16,abs(cs)) if cs<0 else -max(.16,abs(cs))),hop=30*math.exp(-d*.1)*abs(sin(d*.5)),auge=1.,kpx=.6*sin(d*.4)*(d<40),**q)
            if d<36:
                G=Pic(c)
                for i in range(4): y=GA-60-i*78;w=(150-14*i)*(1.1);a0=A*1.0+i;G.line([(OX+w*cos(a0+j*.5),y+22*sin(a0+j*.5)) for j in range(6)],11.,'#FFF8DC',(.05,1.),a=.75*(1-d/40.))
            blatt(c,d,OX-200,GA-20,16,13)
        if 0<=d<9: G=Pic(c);[G.line([(-200+random.Random(i+d).uniform(0,900),160+i*78),(1700+random.Random(i*3+d).uniform(0,900),160+i*78)],random.Random(i).uniform(6,16),'#FFF8DC',(.1,1.),a=.55*(1-d/9.)) for i in range(11)]
    return board(go)
# ================================================================== 9  round the town (0-172)
def kurs(K,t): z=kv(K,t);return z,math.atan2((kv(K,t+2)-kv(K,t-2))/4.,V)*2.1
def s9(t):
    x=V*1.35*t
    if t<58:
        z1,g1=kurs([(0,420),(10,430),(20,-120),(30,500),(42,-430),(58,-400)],t);z2,g2=kurs([(0,-420),(12,-330),(20,-640),(32,-160),(44,460),(58,440)],t);dx=-250+500*sm(6,50,t)
        L=Linse((x-2650+300*sm(0,58,t),-1650+500*sm(20,58,t),-200+500*sm(10,50,t)),(x+900,-120,60),.12*sin(t*.09),1250)
        B=[(PAL,dict(x=x+dx+500,y=0,z=z1,gier=g1,roll=-.45*g1,rad=x/110.)),(NACHT,dict(x=x-dx+300,y=0,z=z2,gier=g2,roll=-.45*g2,rad=x/110.))]
        def go(c):
            welt(c,L,B,vor=[q for t0,z,o in((17,-120,500),(27,420,500),(40,-400,500),(30,-160,300),(41,440,300)) for k in range(5) for q in qualm(None,L,(V*1.35*(t0+k)-1100+o,0,z),t,t0+k,1,170,seed=t0+k,life=15,drift=(V*.6,-8,0),stop=t0+k)])
            if t in(18,19,20,21,22): X,Y,s=punkt(L,(x+500,-420,(z1+z2)/2));zack(c,X,Y,(300,420,400,370,330)[t-18],11,t//2)
        return board(go)
    if t<114:
        T=t-58;z1,g1=kurs([(0,-300),(8,-320),(18,380),(28,400),(38,-380),(56,-340)],T);z2,g2=kurs([(0,300),(6,430),(12,440),(20,-420),(30,-440),(40,430),(56,300)],T);nah=1500*sm(38,56,T)
        L=Linse((x+2050,-150-40*sin(T*.2),0+90*sin(T*.11)),(x,-330,0),.06*sin(T*.16),860);pl=lambda a,b:max(-1.,min(1.,-(b-a)/420.))
        qa=dict(pup=1,lid=.28,ang=.55,px=.9*(1 if (T//10)%2 else -1) if T<40 else 0.,spiegel=0.);qb=dict(fahrer=False,ang=.6,lid=.22,maul=.45+.25*sin(T*.4) if T>40 else .3,px=pl(z2,z1),py=0.);qa['px']=0.
        B=[(PAL,dict(x=x+300,y=ruck(t),z=z1,gier=g1,roll=-.6*g1,q=qa,rad=x/110.)),(NACHT,dict(x=x-1900+500*sm(38,56,T),y=0,z=z2,gier=g2,roll=-.6*g2,q=qb,rad=x/110.))]
        def go(c): welt(c,L,B,vor=[q for t0,z in((10,0),(31,0)) for k in range(4) for q in qualm(None,L,(V*1.35*(t0+k+58)-900,0,z),T,t0+k,1,150,seed=t0+k,life=13,drift=(V*.9,-8,0),stop=t0+k)]);tempo(c,22,.5,960,520,560,t//2)
        return board(go)
    T=t-114;reib=T%16;zz=70*abs(sin(T*pi/16.))**.6;ga=.62*EASE['pop'](lin(34,42,T));L=Linse((x+1950-600*sm(30,44,T),-250-500*sm(30,44,T),1240-500*sm(30,44,T)),(x+150,-360,-20),-.05-.10*sm(30,44,T),980)
    z1,z2=370+zz-160*sm(34,44,T),-330-zz-160*sm(34,44,T);qa=dict(pup=1,lid=.25,ang=.6,px=.8);qb=dict(fahrer=False,ang=.6,lid=.24,maul=.5,px=-.8)
    def go(c):
        welt(c,L,[(PAL,dict(x=x+80*sin(T*.2),y=ruck(t),z=z1,q=qa,gier=-ga,roll=-.10*math.exp(-(T%16)*.3)+.12*ga,rad=x/110.)),(NACHT,dict(x=x-60*sin(T*.2),y=0,z=z2,q=qb,gier=-ga,roll=.10*math.exp(-(T%16)*.3)+.12*ga,rad=x/110.))],vor=[q for k in range(0,22,2) for a in(-1,1) for q in qualm(None,L,(V*1.35*(114+34+k)+a*300-1500,0,z1),T,34+k,1,190,seed=k+a,life=16,drift=(V*.8,-10,6),stop=34+k)] if T>=34 else ())
        if T<34:
            for o in(700,250): X,Y,s=punkt(L,(x+o,-300,20));zz<46 and funken(c,X,Y,T,12,int(o),s*1.15)
        tempo(c,20,.45,960,520,600,t//2)
    return board(go)
# ================================================================== 10  she still waits (0-72)
PX=1485.
def s10(t):
    zug=14;d=t-zug;sh=26*math.exp(-d*.22)*cos(d*2.1) if d>=0 else 3*sin(t*2.7);cam=(1.62-.34*EASE['snap'](lin(zug-2,zug+3,t))*(1-sm(48,60,t)),1400+80*sm(zug,zug+4,t)*(1-sm(48,60,t)),750+sh*.7,.03*math.exp(-d*.15)*cos(d*.8) if d>=0 else 0.)
    def go(c):
        kam(c,cam);c.drawImage(pic_('nacht'),0,0,SMP);Pic(c).fill(R4(-600,1070,4400,600),'#6C5A9A')
        for k,(P,o) in enumerate(((PAL,0),(NACHT,-1500))):
            x=-2600+1250*(t-zug+3)+o
            if -3000<x<5600: wisch(c,x,64+22*k,P)
        c.drawImage(pic_('stopp_n'),0,0,SMP);w=EASE['pop'](lin(0,5,d));ab=EASE['fall'](lin(40,46,d));hold=dict(h=(20.,-236.),ha=-pi/2,bend=1,kind='griff',ticket=False)
        if d<0: boden(c,PX-96,GA+4,120);omast(c,t,x=PX-96,f=1,mouth='zu',lid=(.35,.35) if t not in(6,7) else (1.,1.),h=(104,-120.),ha=0.,bend=-1,ticket=False,auge=1.,kpx=-.7,cap=(10.,0.,.22))
        elif d<46:                                               # like a flag
            fl=sin(d*1.1);py=700+150*ab;a=-86*w*(1-ab)+5*fl*(1-ab)-0*ab;c.save();c.translate(PX+6,py);c.rotate(a);c.translate(-20*.93,236*.93)
            c.save();c.translate(14,16);c.rotate(8*sin(d*1.1-1.));koffer(c,(0,122+20),.42,0.,6.,1.,-.6);c.restore();c.scale(.93,.93);oma(c,{**dict(lid=(-.1,-.1) if d<30 else (.4,.4),mouth='o' if d<30 else 'zu',cap=(0.,-34-10*abs(fl),.25*fl)),**hold},t=t);c.restore()
            blatt(c,d,PX-300,GA-20,18,14,5)
        else: k=d-46;boden(c,PX+60,GA+4,130);omast(c,t,x=PX+72,f=1,hop=26*math.exp(-k*.3)*abs(cos(k*.7)),mouth='zu',lid=(1.,1.) if k in(6,7) else (.45,.45),ticket=False,h=(66,-66),ha=.3,auge=1. if k not in(8,9) else .12,kpx=0.,cap=(6.,-8.,-.3));staub(c,PX-10,GA,k/12.,24,3);staub(c,PX+150,GA,k/12.,24,4)
        if 0<=d<9: G=Pic(c);[G.line([(-200+random.Random(i+d).uniform(0,900),160+i*78),(2100+random.Random(i*3+d).uniform(0,900),160+i*78)],random.Random(i).uniform(6,16),'#FFF8DC',(.1,1.),a=.55*(1-d/9.)) for i in range(11)]
    return board(go)
# ================================================================== 11  up the hill, and then there's no more road (0-124)
SR={**PAL,'a':'#2B2048','b':'#241A3E','bd':'#1A1230','st':'#3A2C5E','sh':'#17102C','di':'#3A2C5E','tb':'#17102C','lid':'#F2A54E'};SN={**NACHT,'a':'#241A3E','b':'#1A1230','li':'#4A1230','lid':'#8A2038','st':'#2B2048'}
def s11(t):
    if t<56:
        def bahn(u,o):                                           # u: along the way
            if u<14: x=-300+u*66;return x,900-.42*(x+300)*1.,-22.
            k=u-14;x=624+k*13.5;y=512-13.*k+.30*k*k;return x,y,math.degrees(math.atan2(-13.+.6*k,13.5))*.55
        def go(c):
            z=1.+.22*sm(8,56,t);c.translate(960,520);c.scale(z,z);c.translate(-960-60*sm(14,56,t),-520+30*sm(14,56,t));G=Pic(c,6.,ink='#120C30');G.fill(R4(-300,-300,2600,1800),'#2A2160');R=random.Random(2);[G.fill(ell(R.uniform(0,2000),R.uniform(0,700),r,r),'#F6EBC4') for r in [R.uniform(2,4.6) for _ in range(60)]]
            G.fill(ell(1060,420,400,400),'#F6EBC4');[G.fill(ell(*p),'#E6D5A4') for p in((930,300,60,48),(1180,520,90,70),(1240,280,40,34),(960,600,50,36))];[G.fill(poly([(x,1200),(x,h),(x+w,h),(x+w,1200)]),'#3A2F74') for x,w,h in((-100,220,700),(130,160,820),(300,200,760),(1200,180,800),(1390,240,700),(1640,160,780),(1810,300,660))]
            G.group([(blob([(-400,960,0),(560,560),(640,548,0),(640,1300,0),(-400,1300,0)]),'#17102C')]);G.group([(blob([(1430,1300,0),(1430,800,0),(1560,812),(2400,1080,0),(2400,1300,0)]),'#17102C')]);[G.group([(R4(a,b,18,500),'#17102C')]) for a,b in((400,640),(200,720),(1540,820),(1760,880))]
            for P,o,dy in((SN,3.,-10),(SR,-11.,6)):
                x,y,a=bahn(t+o,0);sq=1.+.05*sin(t*.5);c.save();c.translate(x,y+dy);c.rotate(a);c.scale(.27,.27);c.translate(-1000,-808);bus(c,0.,True,t*.9,P=P,tuer_da=False);c.restore()
            t<16 and tempo(c,14,.4,t=t//2)
        return board(go)
    if t<94:
        T=t-56;sch=EASE['soft'](lin(0,8,T))*(1-EASE['fall'](lin(33,37,T)));y=FLO-190*sch-10*sin(T*.16);r=-14*sch+8*sin(T*.1)
        def wer(c):
            for i,(dx,dy,a,f) in enumerate(((330,-330,.9,'k'),(-320,-420,.4,'t'),(230,-560,-.6,'t'),(-420,-160,.2,'t'))):
                X,Y=1390+dx+6*sin(T*.1+i),FLO+(dy)*sch-(0 if f=='k' else 4);G=Pic(c,5.);(ticket(G,(X,Y),a+T*.05,True,6.) if f=='t' else (c.save(),c.translate(X,Y),c.rotate(T*3),c.scale(1.2,1.2),zange(G,(0,0),0.,SETS['rot'],.4,6.),c.restore()))
            p=dict(pel=(0.,-236.),chest=(-10.,-392.),head=(0.,-478.),yaw=.7*(1 if T<22 else 0.02),tilt=.05,px=(.4 if T<12 else .9 if T<22 else 0.),py=(0. if T<22 else .1),hl=(-190.,-400.+16*sin(T*.2)),hr=(190.,-430.+16*sin(T*.2+1)),kl='offen',kr='offen',bl=-1,br=-1,fl=(-70.,-60.+12*sin(T*.2),.5),fr=(90.,-90.+12*sin(T*.2+2),.4),lid=(.3,.3) if T not in(18,19) else (1.,1.),brow=(6.,6.) if T<22 else (12.,12.),ang=0.,mouth='zu',cap=(-20.,-90*sch,-.25),coat=.5*sin(T*.15),stache=1.4*sch)
            S(c,1390,y,p,SK_,1,T,r)
        def go(c): drin(c,t*.35,(1.0-.0*T,1390,560,.05*sin(T*.07)),[wer],.8,sway=lambda x:2.6*sch*(1 if 1 else 0)+.12*sin(T*.2+x))
        return board(go)
    T=t-94;x=V*T;fa=lambda t0:max(0.,1-lin(0,t0,T)**2)
    y1,y2=-1500*fa(7),-1700*fa(9);qd=lambda t0:1.-.30*math.exp(-(T-t0)*.22)*cos((T-t0)*.75) if T>=t0 else 1.06;sh=34*math.exp(-(T-7)*.2)*cos((T-7)*2.) if T>=7 else 0.
    L=Linse((x+2300,-150+sh*2,60),(x,-420,0),.03*math.exp(-(T-7)*.15)*cos(T*1.) if T>=7 else 0.,1000)
    def go(c):
        welt(c,L,[(PAL,dict(x=x+200,y=y1,z=420,duck=qd(7),rad=x/110.,nick=-.10*fa(7),q=dict(pup=1,lid=-.1 if T<9 else .28,ang=0. if T<9 else .6,px=.4))),(NACHT,dict(x=x,y=y2,z=-400,duck=qd(9),rad=x/110.,nick=-.12*fa(9),q=dict(fahrer=False,lid=.2,ang=.6,maul=.8 if T<12 else .3,px=-.5)))])
        for t0,z,xx in((7,420,200),(9,-400,0)):
            if T>=t0:
                X,Y,s=punkt(L,(V*T+xx+900,0,z));T<t0+4 and [Pic(c).line([(X+sg*(330+40*i)*s,Y-10-i*46*s),(X+sg*(700+60*i)*s,Y-40-i*120*s)],20*s,'#FFF8DC',(.1,1.)) for sg in(-1,1) for i in range(4)]
                [staub(c,X+sg*(380+26*(T-t0))*s,Y,(T-t0)/18.,150*s,sg+5,'#C9C2E8','#8878B8') for sg in(-1,1)]
    return board(go)
# ================================================================== 12  through the tunnel (0-92)
def imrohr(c,phi,P,q,s=.50,r=420.,duck=1.,k=1.,wx=0.):
    x,y=rohr(phi,r);x=960+(x-960)*k+wx;y=500+(y-500)*k;c.save();c.translate(x,y);c.rotate(-math.degrees(phi));c.scale(s*k*(2-duck),s*k*duck);Pic(c).fill(ell(0,6,350,34),'#120C30',.5);c.translate(-380,-808);front(c,P,q);c.restore()
def s12(t):
    st=EASE['soft'](lin(20,44,t));phi=lerp(-.52,-pi,st)+.05*sin(t*.3)*(1-st);pa=lerp(.46,.0,sm(20,34,t))+.03*sin(t*.24);fall=EASE['fall'](lin(78,86,t));bi=t in(58,59,60,66,67,68)
    qa=dict(pup=1,lid=.26,ang=.5,px=-.8) if t<24 else dict(pup=1,lid=lerp(.26,-.1,sm(34,40,t)),ang=.5-.9*sm(34,40,t),px=0.,py=-1.*sm(24,34,t))
    if t in(46,47): qa['lid']=1.
    qb=dict(fahrer=False,ang=.6,lid=.24,px=.8 if t<20 else 0.,py=0. if t<30 else -.0,maul=.34)
    if t>=50: qb.update(maul=.85 if not bi else .12,py=-.9)
    du=1-.22*max(0,sum(math.exp(-((t-k)*.45)**2) for k in(59,67)))
    if t>=78: qb.update(maul=1.,lid=.1,py=.2)
    def go(c):
        z=1.2+.03*sin(t*.2);c.translate(960,500);c.scale(z,z);c.rotate(3*sin(t*.08)-9*st*(1-fall));c.translate(-960,-500);tunnel(c,t,1.7)
        st<.98 and st>.02 and [Pic(c).line([rohr(lerp(-.52,-pi,max(0,st-.10*j-.02)),430-60*i) for j in range(4)],14.-3*i,'#FF9AA8',(.1,1.),a=.6) for i in range(3)]
        imrohr(c,pa,PAL,qa,duck=du);rr=lerp(420,376-(46 if bi else 0),st)
        if t<78: imrohr(c,phi,NACHT,qb,r=rr)
        else: imrohr(c,phi+.15*fall,NACHT,qb,r=lerp(376,58,fall),k=lerp(1.,5.2,fall**1.6))
        tempo(c,18,.4,960,500,620,t//2)
        if t>=86: Pic(c).fill(R4(-300,-300,2600,1800),'#0E0A1E',lin(85,88,t))
    return board(go)
# ================================================================== 13  here nobody gets through (0-76)
STOP=0.
def s13(t):
    br=EASE['out'](lin(26,46,t));xa=-6200+V*1.35*t if t<26 else lerp(-6200+V*1.35*26,-1150,br) if t<46 else -1150;tu=EASE['soft'](lin(8,30,t));xb=lerp(-3600,1150,EASE['out'](lin(-6,34,t)));gi=pi*tu+.10*math.exp(-(t-30)*.2)*sin((t-30)*.6)*(t>=30)
    na=-.085*sm(26,30,t)*(1-sm(44,48,t))+(.05*math.exp(-(t-46)*.16)*cos((t-46)*.55) if t>=46 else 0.)
    L=Linse((-300-500*(1-sm(0,30,t)),-300-520*(1-sm(6,44,t)),1500-20*sm(46,76,t)),(-900*(1-sm(0,34,t)),-330,0),-.05*(1-sm(0,30,t)),lerp(860,760,sm(10,34,t))+90*sm(48,76,t))
    qb=dict(fahrer=False,lid=.24,ang=.6,maul=.3)
    def go(c):
        P=lambda k,a:(lerp(-3600,1150,EASE['out'](lin(-6,34,k)))+a*800*cos(pi*EASE['soft'](lin(8,30,k))),0,a*800*sin(pi*EASE['soft'](lin(8,30,k)))+400)
        welt(c,L,[(PAL,dict(x=xa,y=0,z=60*br+360*(1-br),nick=na,rad=xa/110.,q=dict(pup=1,lid=.28,ang=.5))),(NACHT,dict(x=xb,y=0,z=60*tu-300*(1-tu),gier=gi,roll=-.16*sin(pi*tu),rad=xb/110.,q=qb))],vor=[q for a in(-1,1) for q in qualm(None,L,(lambda a:lambda k:P(k,a))(a),t,8,r=210,seed=a+3,every=2,life=22,drift=(4,-9,5),stop=32)+qualm(None,L,(lambda a:lambda k:(lerp(-6200+V*1.35*26,-1150,EASE['out'](lin(26,46,k)))+a*650,0,420))(a),t,26,r=150,seed=a+9,every=2,life=18,drift=(6,-7,5),stop=44)])
        26<=t<43 and [(lambda p:funken(c,p[0],p[1],t,10,a+5,p[2]*1.1))(punkt(L,(xa+a*560,-10,380))) for a in(-1,1)]
        t<26 and tempo(c,18,.45,t=t//2)
    return board(go)
# ================================================================== 14  eye to eye to eye (0-66)
def streif(c,y0,y1,x,cl,f):
    P=poly([(-60+x,y0+22),(1980+x,y0-22),(1980+x,y1-22),(-60+x,y1+22)]);G=Pic(c);G.fill(P,cl);G.clip(P,lambda:(c.save(),c.translate(x,0),f(),c.restore()));c.drawPath(P,skia.Paint(AntiAlias=True,Color=col('#0E0A1E'),Style=skia.Paint.kStroke_Style,StrokeWidth=22))
def s14(t):
    en=EASE['snap'];e=sm(44,50,t);bl=lambda a:a<=t<a+3
    def go(c):
        c.clear(col('#0E0A1E'))
        def lampen(P,q,y,s): c.save();c.translate(960+2.*sin(t*1.7)*(P is NACHT),y);c.scale(s,s);c.translate(-380,-540);front(c,P,q);c.restore()
        a=en(lin(0,6,t));t>=0 and streif(c,-40,350,-2100*(1-a),'#241C40',lambda:lampen(NACHT,dict(fahrer=False,ang=.62+.1*e,lid=.24+.12*e if not bl(33) else 1.,maul=.3,px=0.,py=.5),170,2.5+.12*sm(0,66,t)))
        a=en(lin(12,18,t));t>=12 and streif(c,372,708,2100*(1-a),'#C8333F',lambda:lampen(PAL,dict(pup=1,ang=.5+.1*e,lid=.26+.12*e if not bl(38) else 1.,py=-.2),540,2.5+.12*sm(0,66,t)))
        def er(): c.save();c.translate(960,934);k=5.0+.3*sm(24,66,t);c.scale(k,k);c.translate(0,18);kopf(Pic(c,5.),{**C0,'head':(0.,0.),'yaw':0.,'lid':(.28+.16*e,)*2,'low':.10+.16*e,'pr':.85,'px':0.,'py':0.,'ang':.9,'brow':(-2.-3*e,)*2,'mouth':'zu','stache':.4,'cap':(0.,0.,0.)},SETS['rot'],5.);c.restore()
        a=en(lin(24,30,t));t>=24 and streif(c,730,1130,-2100*(1-a),'#2F6F78',er)
    return board(go,'#0E0A1E')
# ================================================================== 15  he gets off (0-48)
def schuh(c,x,y,f=1,a=0.,s=5.):
    c.save();c.translate(x,y);c.scale(s*f,s);G=Pic(c,1.7);c.rotate(a);G.group([(tube([(-6,-28),(-4,-90),(4,-260)],[15,17,22]),'#33375F')],[(tube([(-18,-20),(-16,-90),(-10,-260)],[9,9,9]),'#22244A')]);G.group([(shoe(0,0,0.),'#1E1B33')],[(R4(-60,-9,140,12),'#0E0C1C'),(ell(36,-20,14,4),'#5A5688')]);c.restore()
def s15(t):
    a=EASE['fall'](lin(4,9,t));b=EASE['fall'](lin(16,21,t));g=max(0,t-30)
    def go(c):
        L=Linse((-2500,-110,900),(-1150,-150,260),.03,1100);sh=8*math.exp(-(t-9)*.5) if 9<=t<16 else 8*math.exp(-(t-21)*.5) if t>=21 else 0
        c.translate(0,sh);welt(c,L,[(PAL,dict(x=-1150-2000*0,y=0,z=-160,tuer=1.)),(NACHT,dict(x=1500,y=0,z=60,gier=pi,q=dict(fahrer=False,lid=.24,ang=.6,maul=.3)))])
        G=Pic(c);G.fill(R4(-100,960,2200,200),'#2B2552');G.fill(ell(960,1010,640,46),'#17142A',.45)
        for x0,u,t0,sd in((760,a,9,1),(1130,b,21,2)):
            y=lerp(-900,1000,u);x=x0
            if t>=30: w=(g if sd==1 else g-8);w=max(0,w);x=x0+520*EASE['soft'](lin(0,12,w));y=1000-190*sin(pi*lin(0,12,w));
            u>0 and schuh(c,x,y,1,-16*(1-u)+(22*sin(pi*lin(0,12,max(0,g-(0 if sd==1 else 8)))) if t>=30 else 0),4.3)
            if t>=t0: staub(c,x0+240,1000,(t-t0)/14.,60,sd);staub(c,x0-120,1000,(t-t0)/14.,60,sd+5)
    return board(go)
# ================================================================== 16  it roars. he stands (0-140)
def s16(t):
    gh=lin(0,34,t);rw=EASE['pop'](lin(50,56,t))*(1-EASE['soft'](lin(92,98,t)));an=sm(42,48,t)*(1-sm(50,53,t));kn=5*sin(t*2.9)*(1-sm(40,44,t))*(t<50);bb=9*sin(t*3.1)*rw;zu=sm(100,108,t)
    L=Linse((400+40*an-60*rw+.6*min(t,50),-215,-60),(1150,-440,-165),.03*sin(t*.05)+.05*rw*sin(t*1.3)*.5,820)
    q=dict(fahrer=False,ang=.6,lid=.24,maul=.28,py=.55,px=-.35)
    if an>.05: q.update(lid=.6*an+.24,maul=.1,ang=.8)
    if rw>.02: q.update(lid=.08,maul=max(0.,min(1.,rw*(.92+.08*sin(t*1.9)))),ang=.75)
    if t>=98: q.update(lid=.30 if t not in(110,111,112,126,127,128) else 1.,ang=.6-.6*zu,maul=.12*(1-zu),py=.7,px=-.35)
    def go(c):
        welt(c,L,[(NACHT,dict(x=1950+60*an-70*rw,y=min(0,kn+bb),z=-40,gier=pi,nick=.05*an-.06*rw,q=q,duck=1-.05*an+.05*rw+.012*sin(t*1.2)))])
        X,Y,s=punkt(L,(1000-70*rw,-190,-40))
        if t<50:
            for sg in(-1,1): qualm(c,L,(990,-60,-40+sg*390),t,2,r=60,seed=sg+4,every=9,life=16,drift=(-6,-5,sg*4))
        if rw>.3: tempo(c,30,.75,X,Y,300,t//2);[Pic(c).line([(X-160-60*((t*3+i*5)%14),Y-190+i*62),(X-420-150*((t*3+i*5)%14),Y-260+i*84+20*sin(t+i))],14.,'#FFC25A' if i%2 else '#FFF8DC',(.3,1.),a=.7) for i in range(7)]
        # he
        x=lerp(-160,470,gh)-26*sm(52,90,t)*(t>=50);w=(t<34);dy=(10*abs(sin(t*.42)) if w else 0);br=1.55 if not w else 1.+.3*sin(t*.42);wi=-1.25*rw*(1+.22*sin(t*1.7))
        a=sm(108,113,t);kl=(1 if t in(116,117,121,122) else 0);p=dict(dy=dy-6,breit=br,wind=wi,cap=(-8*rw,-8*rw+2*sin(t*2.)*rw,-.16*rw),stache=(1.5*rw*sin(t*1.6)),kopf=-.25*rw)
        if rw>.2: p.update(hl=(-58.,-612.),kl='griff',al=-.5,lang=1.45,lvor=1)
        if a>0: p.update(hr=(lerp(106,166,a),lerp(-262,-400,a)),kr='griff',ar=lerp(1.2,-.9,a),punch=1,po=.5*(1-kl))
        Pic(c).fill(ell(x,1072,230,26),'#0E0A22',.5);c.save();c.translate(x,1068);c.rotate(-7*rw);c.scale(1.18,1.18);ruecken(c,p);c.restore()
        if 54<t<92: staub(c,x-60,1070,((t-54)%12)/12.,40,t//12);staub(c,x+90,1070,((t-48)%12)/12.,40,t//12+4)
        if t in(116,117,121,122): knall(c,x+290,570,50,110,8,9.)
    return board(go)
# ================================================================== 17  your ticket, please (0-74)
def s17(t):
    zz=dict(STOLZ,pel=(0.,-236.),chest=(0.,-394.),head=(0.,-478.),tilt=0.,yaw=.55,px=.7,py=-.2)
    A=Act({**C0,'bag':True},[(0,dict(zz,lid=(.1,.1),stache=2.6,cap=(-26.,-12.,-.42),brow=(4.,4.),coat=-.4,ang=0.)),(13,dict(zz,hr=(40.,-620.),kr='griff',ar=-1.6,br=1,rf=0,lang=1.4,stache=2.6,cap=(-22.,-10.,-.36),lid=(.3,.3)),7,'soft'),(21,dict(zz,hr=(46.,-600.),kr='griff',ar=-1.6,br=1,rf=0,lang=1.4,stache=2.4,cap=(0.,0.,0.),lid=(.55,.55)),3,'snap'),(30,dict(zz,hr=(74.,-452.),kr='zeig',ar=-2.6,br=1,rf=1,stache=2.2,lid=(.5,.5)),6,'soft'),(37,dict(zz,hr=(110.,-440.),kr='zeig',ar=-1.2,br=1,rf=1,stache=.3,lid=(.5,.5)),4,'snap'),(46,dict(HAND,hr=(212.,-330.),lid=(.45,.45),ang=.3,brow=(8.,2.),py=-.3,px=.7,stache=.5,mouth='zu'),8,'pop')],x=800,y=1330,sc=1.62)
    def go(c):
        L=Linse((-60,-330,-40),(-1150,-350,60),.0,900);welt(c,L,[(PAL,dict(x=-1500,y=0,z=60,q=dict(pup=1,lid=0. if t not in(24,25,26) else 1.,py=.3,px=.2)))]);Pic(c).fill(R4(0,0,1920,1080),'#2A2160',.20);A.draw(c,t)
        if t in(38,39,40): knall(c,1040,560,30,80,7,8.)
        if t<14: x=900+9*t;Pic(c)
    return board(go)
# ================================================================== 18  a ticket? (0-100)
def s18(t):
    if t<62:
        ru=sm(24,40,t);q=dict(fahrer=False,maul=0.,ang=.35-.95*ru,lid=.26+.16*ru,px=0.,py=.3)
        if t in(6,7,8,12,13,14): q['lid']=1.
        if 17<=t<24: q['px']=-.9
        if 24<=t<31: q['px']=.9
        if t>=31: q.update(px=-.25,py=.95)
        q['lid']=round(q['lid'],2);dk=1-.07*ru+.02*sin(t*.2)*(ru>.9)
        def go(c):
            L=Linse((-700,-330,-40),(1150,-380,-40),0,800);himmel(c,L);fern3(c,L);stadt3(c,L,0);c.save();c.translate(960,1130);c.scale(1.36*(2-dk),1.36*dk);c.translate(-380,-808);front(c,NACHT,q);c.restore()
            t>=36 and [staub(c,960+sg*150,860+4*(t-36-k),(t-36-k)/16.,46,sg+k,'#C9C2E8','#8878B8') for k in(0,) for sg in(-1,1)]
        return board(go)
    T=t-62;tu=(.22*EASE['pop'](lin(3,8,T))+.16*EASE['pop'](lin(12,17,T))+.62*EASE['soft'](lin(21,31,T)));wo=.012*(sin(T*1.9)*(T<32))
    A=Act(C0,[(0,dict(STOLZ,lid=(.4,.4),px=.6)),(14,dict(STUTZ,hr=(104.,-250.),kr='faust',ar=None,lid=(.1,.1),pr=.9,brow=(8.,8.),px=.7,mouth='zu',ang=0.),7,'soft'),(28,dict(BUECK,hl=(-70.,-240.),hr=(70.,-236.),kr='faust',ar=None,lid=(.0,.0),ang=-.3,px=.8,py=-.2,brow=(12.,12.),mouth='zu'),8,'soft')],x=700,y=1010,sc=1.02)
    def go(c):
        z=1.12+.06*sm(0,38,T);c.translate(960,560);c.scale(z,z);c.translate(-960,-560);c.drawImage(pic_('nacht'),-900,-40,SMP);Pic(c).fill(poly([(-500,840),(1900,840),(1900,880),(-560,880)]),'#17142A',.45);c.save();c.translate(-640,120);c.rotate(math.degrees(wo));bus(c,tu,True,0.,(lambda c:netz(c,1532,152,150),),P=NACHT);c.restore();A.draw(c,T)
    return board(go)
# ================================================================== 19  nobody has ever sat here (0-150)
K19=Act({**C0,'bag':True},[(0,lambda t:gang(t,-8.2,30.,lid=(.15,.15),py=-.3,px=.6)),(40,dict(STOLZ,yaw=.6,px=.4,py=-.8,lid=(.0,.0),head=(-14.,-482.),tilt=-.16,brow=(12.,12.),mouth='zu',pel=(0.,-234.)),8,'soft'),(58,dict(BUECK,hr=(196.,-300.),kr='zeig',ar=.35,lid=(.3,.3),ang=0.,py=.5,px=.6,mouth='zu'),9,'soft'),(68,dict(BUECK,hr=(120.,-300.),kr='zeig',ar=.35,lid=(.4,.4),ang=0.,py=.5,px=.6,mouth='zu',chest=(34.,-334.),head=(90.,-396.)),8,'soft'),(79,dict(STOLZ,yaw=.6,hr=(110.,-440.),br=1,kr='zeig',ar=-1.25,rf=1,px=.75,py=.2,lid=(.05,.05),ang=-.4,brow=(12.,12.),mouth='zu',tilt=.06,head=(6.,-474.)),8,'pop')],x=lambda t:2583-8.2*min(t,40),y=FLO,sc=SK_,face=-1)
def s19(t):
    if t<96:
        def wer(c):
            K19.draw(c,t)
            if 60<=t<90: X=K19.x(t);[staub(c,X-(210-7*(t-62-k))*SK_,FLO-300*SK_+3*(t-60),(t-62-k)/20.,16,k,'#C9C2E8','#8878B8') for k in(0,4,8)]
        cam=fit((1.12+.10*sm(40,70,t),2260-160*sm(0,46,t),600))
        def go(c): dunkel(c,cam,[wer],0.,t);c.resetMatrix();Pic(c).fill(poly([(1920,0),(1920,1080),(1200,1080),(1660,0)]),'#8878B8',.10*(1-sm(0,40,t)))
        return board(go)
    T=t-96;se=EASE['soft'](lin(24,34,T));A=Act({**C0,'bag':False},[(0,dict(STOLZ,yaw=.0,px=-.7,py=0.,lid=(.2,.2),ang=-.4,brow=(10.,10.),mouth='zu',tilt=.0)),(12,dict(STOLZ,yaw=.0,px=.7,py=0.,lid=(.2,.2),ang=-.4,brow=(10.,10.),mouth='zu',tilt=.0),6,'soft')],x=1170,y=FLO,sc=SK_)
    p2=dict(SIT,hl=(64.,-52.),hr=(96.,-50.),kl='ruhe',kr='ruhe',al=.5,ar=.5,bl=1,br=1,lid=(.42,.42) if T not in(44,45) else (1.,1.),px=.3,py=0.,ang=-.1,brow=(6.,6.),mouth='zu' if T<44 else 'smile',stache=.8,tilt=0.)
    def wer(c):
        if T<25: A.draw(c,T)
        else: u=lin(25,31,T);sq=1-.16*math.exp(-(T-31)*.3)*cos((T-31)*.9) if T>=31 else 1.;S(c,lerp(1165,1126,u),lerp(OY-60*sin(pi*u)*.5-20,OY,u)+(1-sq)*60,p2,SK_,1,T);T>=31 and [staub(c,1130+sg*100,OY+8,(T-31)/22.,40,sg+3,'#C9C2E8','#8878B8') for sg in(-1,1)]
    def go(c): dunkel(c,fit((1.0+.16*sm(0,56,T),1400-200*sm(0,56,T),570)),[wer],0.,t)
    return board(go)
# ================================================================== 20  then something happens to it (0-92)
def s20(t):
    if t<48:
        o=EASE['snap'](lin(10,14,t));w=sm(20,40,t);P=misch(NACHT,NEU,round(w,2)) if w<1 else NEU;q=dict(fahrer=False,pup=1,ang=-.6*(1-o),lid=lerp(.44,-.2,o),px=lerp(-.25,.0,o),py=lerp(.95,0.,o),backe=sm(30,42,t),licht=1.)
        if t in(24,25,26): q.update(lid=1.)
        def go(c):
            L=Linse((-700,-330,-40),(1150,-380,-40),0,800);himmel(c,L);fern3(c,L);stadt3(c,L,0);k=2.25+.25*sm(10,48,t);hp=(26*abs(sin((t-34)*.45)) if t>=34 else 0);c.save();c.translate(960,520-hp);c.scale(k,k);c.translate(-380,-500);front(c,P,q);c.restore()
            if w>.05: [Pic(c).fill(ell(960+sg*226*k,520-hp+40*k,150*k*.9,150*k*.9),'#FFF3C2',.16*w) for sg in(-1,1)]
        return board(go)
    T=t-48;sw=lerp(-100,2200,sm(2,26,T));hp=(-60*abs(sin((T-28)*.36))*math.exp(-(T-28)*.03) if T>=28 else 0.);sq=1.+(.05*sin((T-28)*.72) if T>=28 else 0)
    def go(c):
        z=.86;c.translate(960,560);c.scale(z,z);c.translate(-1000,-560);c.drawImage(pic_('nacht'),-600,-40,SMP);c.save();c.translate(0,130+790+hp);c.scale(2-sq,sq);c.translate(0,-790)
        dr=(lambda c:None,)
        c.save();c.clipRect(skia.Rect.MakeLTRB(-50,0,sw,860));bus(c,1.,True,0.,P=NEU)
        c.save();c.clipPath(rrect(594,160,196,210,20),doAntiAlias=True);c.translate(700,420);c.scale(.66,.66);schaffner(c,{**C0,**SIT,'hl':(64.,-52.),'hr':(96.,-50.),'mouth':'smile','bag':False,'lid':(.1,.1),'py':-.4},t=t);c.restore();c.restore()
        c.save();c.clipRect(skia.Rect.MakeLTRB(sw,0,2100,860));bus(c,1.,True,0.,P=NACHT);c.restore()
        if 0<sw<2000: Pic(c).fill(R4(sw-16,60,32,760),'#FFF8DC',.9);funken(c,sw,420,T,16,2,1.4)
        c.restore()
        if sw>1500: tl=sm(1500,2100,sw);Pic(c).fill(poly([(1530,896+hp*0),(1720,896),(1590,1080),(1380,1080)]),'#FFE9A0',.42*tl)
        if T>=28: [staub(c,x,920,((T-28)%9)/9.,34,x) for x in(280,1500)]
    return board(go)
# ================================================================== 21  morning. always the same with buses (0-172)
def platz(c,mitte):
    G=Pic(c,6.,ink='#5A3A5E');G.fill(R4(0,0,1920,1080),'#F9B98A');G.fill(R4(0,260,1920,400),'#FBD59A');G.fill(ell(960,470,150,150),'#FFF3C2');R=random.Random(8);x=-20
    while x<1940: w=R.randrange(120,240);h=R.randrange(90,280);G.fill(R4(x,560-h,w+2,h+20),R.choice(('#D98A9E','#C97A96','#E09AA0')));x+=w
    G.fill(R4(0,556,1920,600),'#6E5078');[G.fill(poly([(960+(k-.5)*30,560),(960+(k-.5)*30+8,560),(960+(k-.5)*900+90,1080),(960+(k-.5)*900-90,1080)]),'#8A6A92',.5) for k in(-1,2)];mitte(c);G.fill(poly([(0,930),(1920,930),(1920,1080),(0,1080)]),'#E0AE94');G.fill(R4(0,916,1920,22),'#F6DCC4');G.line([(0,916),(1920,916)],6.,IK,(1,1),sm=False);G.line([(0,940),(1920,940)],4.,'#B07A8E',(1,1),sm=False)
def s21(t):
    an=EASE['out'](lin(0,26,t));nk=.10*math.exp(-(t-26)*.16)*cos((t-26)*.6) if t>=26 else -.04*sm(16,24,t);k=lerp(.10,1.16,an)
    eng=EASE['pop'](lin(92,98,t))*(1-EASE['pop'](lin(116,121,t)));wahl=t>=128
    qa=dict(pup=1,lid=-.05,px=.55,py=.9,ang=-.25);qb=dict(pup=1,lid=-.05,px=-.55,py=.9,ang=-.25,fahrer=False,backe=.6)
    if t<32: qa.update(px=0.,py=0.);qb.update(px=0.,py=0.)
    if t in(40,41,42,84,85,86): qa['lid']=1.
    if t in(52,53,54,86,87,88): qb['lid']=1.
    if 92<=t<128: qa.update(ang=.4,lid=.2);qb.update(ang=.4,lid=.2)
    if 110<=t<128: qa.update(px=.9,py=0.,ang=.6,lid=.3);qb.update(px=-.9,py=0.,ang=.6,lid=.3)
    if wahl: qb.update(lid=-.2,ang=-.3,py=.9,px=-.55,backe=1.);qa.update(lid=.46,ang=-.7,py=1.,px=0.)
    if t>=152: qa.update(lid=.30,ang=.7,px=.95,py=0.)
    def ding(c):
        for sg,P,q in((-1,PAL,qa),(1,NEU,qb)):
            lx=sg*lerp(60,560,an)-sg*150*eng;hb=(-40*abs(sin((t-130)*.5)) if wahl and sg>0 and t<150 else 0);dk=(1-.05*sm(130,136,t)*(1-sm(150,154,t))) if sg<0 else 1.;c.save();c.translate(960+lx,lerp(580,1000,an)+hb);c.rotate(-sg*4*eng+(sg*.55*sin(t*2.4) if t>=154 else 0));c.scale(k*(2-dk),k*(1-nk)*dk);c.translate(-380,-808);front(c,P,q);c.restore()
    W=[(0,-1,1.),(34,-1,.0),(46,-1,0.),(60,1,0.),(74,-1,0.),(81,1,0.),(88,-1,0.)];f=[w for w in W if w[0]<=t][-1][1];tw=min([abs(t-w[0]) for w in W[2:]]+[9]);sx=1. if tw>1 else .62 if tw>0 else .22
    q=dict(lid=(1.,1.) if t<34 or t in(66,67) else (.15,.15),nod=.12*sin(t*.10) if t<34 else 0.,mouth='schnarch' if t<34 else 'zu',px=.6,auge=0. if t<38 else 1.,kpx=.8*f*f if t<92 else 0.,ticket=True)
    if eng>.05: sx=1-.42*eng;q.update(lid=(-.1,-.1),mouth='o',cap=(0.,-26*eng,0.))
    if 121<=t<128: q.update(lid=(.4,.4),mouth='zu')
    if wahl: u=U('pop',128,135,t);f=1;q.update(h=(lerp(66,150,u),lerp(-66,-160,u)),ha=lerp(.3,-.6,u),bend=1,lid=(.3,.3),mouth='smile',nod=-.05)
    def go(c):
        z=1.+.12*sm(30,60,t);c.translate(960,980);c.scale(z,z);c.translate(-960,-980);platz(c,ding);boden(c,960,1034,150);omast(c,t,x=960,y=1030,f=f,sx=sx,s=1.12,hop=(18*eng),**q)
        if 92<=t<98: knall(c,960,820,150,260,10,11.)
        if t>=154: [staub(c,960+sg*620+sg*20*(t%9),1010,((t-154)%10)/10.,60,sg+t//10,'#F6E3C4','#CDA98C') for sg in(-1,1)]
    return board(go,'#F9B98A')
# ================================================================== 22  and who drives? (0-150)
def fahrerin(c,t,wild=0.,nah=0.):
    """behind the blue bus's window: (0,0) is the window's middle, it's 536 wide"""
    G=Pic(c,5.);w=.5*sin(t*.42)
    # he sits in the middle. it was not his idea
    c.save();c.translate(44,-6+3*sin(t*1.7));c.rotate(5*sin(t*.42-.6));c.scale(.70,.70);kopf_v(c,dict(yaw=0.,lid=(-1.,-1.) if t%64 not in(40,41) else (1.,1.),pr=.5,px=.25*sin(t*.42),py=.1,ang=-.5,brow=(16.,16.),mouth='zaehne',jaw=.9,stache=1.4*sin(t*.9),cap=(0.,-10-12*abs(sin(t*.55-.5)),.10*sin(t*.42))),5.5);c.restore()
    nob(c,178,124+8*sin(t*.9),.92,-1,t,mouth='grins',ears=.6+.5*sin(t*.9),lid=(0.,0.),px=.2,hl=(-60,-190-10*sin(t*.9)),hr=(66,-196+10*sin(t*.9)))
    c.save();c.translate(-118,-4+5*sin(t*1.1));c.scale(.92,.92);oma_v(c,dict(lid=(.12,.12) if t%50 not in(20,21) else (1.,1.),px=.3*sin(t*.42),py=.1,mouth='smile',brow=6*0-4,tilt=.10*sin(t*.42),hop=10*abs(sin(t*.55))),5.,t);c.restore()
    c.save();c.translate(-118,128);c.scale(1,.34);k=skia.Paint(AntiAlias=True,Color=col(IK),Style=skia.Paint.kStroke_Style,StrokeWidth=34);p=ell(0,0,150,150);c.drawPath(p,k);k.setColor(col('#3A2F5E'));k.setStrokeWidth(20);c.drawPath(p,k);c.restore()
    for sg in(-1,1): a=-pi/2+sg*1.05+w;h=(-118+150*cos(a),128+51*sin(a));e=(-118+sg*146,150);G.group([(z,OM['s']) for z in handp(h,-pi/2,'faust',.7,sg)]+[(tube([(-118+sg*96,150),e,(h[0],h[1]+14)],[24,20,15]),OM['m'])],lw=5.)
def s22(t):
    if t<46 or t>=106:
        T=t if t<46 else t-106;E=t>=106;x=V*T;y=0.
        if not E: at=(x+3100-14*T,-420,-20);to=(x,-340,0);dxa,dxb=120*sin(T*.12),160*sin(T*.12+2.);sp=0.
        else: d=max(0,T-0);zz=-400*EASE['soft'](lin(6,24,T));at=(V*T+2950-25*T,-360,zz);to=(V*T,-340,zz);dxa,dxb=-250,150;sp=0.
        L=Linse(at,to,.03*sin(T*.2),1300)
        if ('fr',t) not in IM: IM[('fr',t)]=skia.Image.fromarray(surf(760,730,lambda c:(c.translate(0,-78),front(c,NEU,dict(pup=1,fahrer=False,lid=.0 if not(E and T in(20,21,22,23)) else 1.,ang=.3,px=.7*(not E),backe=.5,drin=(lambda c:(c.save(),c.translate(380,276),fahrerin(c,t),c.restore()),))))),skia.kBGRA_8888_ColorType)
        qa=dict(pup=1,lid=.26,ang=.6,px=.7*(1 if E else -1)*(-1))
        def go(c):
            welt(c,L,[(PAL,dict(x=x+dxa,y=ruck(t),z=430,q={**qa,'px':.8},rad=x/110.,roll=.02*sin(T*.4),gier=.05*sin(T*.2))),(NEU,dict(x=x+dxb,y=-60*abs(sin(T*.5))*0.,z=-430,frontf=IM[('fr',t)],rad=x/110.,roll=.05*sin(T*.42),gier=.10*sin(T*.21)))],tag=True);tempo(c,18,.6,t=t//2,r0=600);IM.pop(('fr',t),None)
            if E and T>=20:                                      # the picture closes round it
                X,Y,s=punkt(L,(x+1100,-360,-430));u=EASE['soft'](lin(20,38,T));r=lerp(1500,0,u) if u<1 else 0;p=skia.Path();p.addRect(skia.Rect.MakeWH(1920,1080));p.addPath(ell(X,Y,max(.1,r),max(.1,r)));p.setFillType(skia.PathFillType.kEvenOdd);c.resetMatrix();c.drawPath(p,skia.Paint(AntiAlias=True,Color=col('#0E0A1E')))
        return board(go,'#F9B98A')
    def go(c):
        sh=5*sin(t*2.3);k=3.05;c.save();c.translate(960,520+sh);c.rotate(1.6*sin(t*.42));c.scale(k,k);c.translate(-380,-280);front(c,NEU,dict(fahrer=False,pup=1,drin=(lambda c:(c.save(),c.translate(380,276),fahrerin(c,t),c.restore()),)));c.restore();tempo(c,16,.5,960,520,760,t//2)
    return board(go,'#E09AA0')
SZ=[(s1,86),(s2,70),(s3,40),(s4,110),(s5,74),(s6,94),(s7,56),(s8,96),(s9,172),(s10,72),(s11,124),(s12,90),(s13,76),(s14,66),(s15,48),(s16,140),(s17,74),(s18,100),(s19,152),(s20,92),(s21,172),(s22,150)]
ST=np.cumsum([0]+[n for _,n in SZ]);N=int(ST[-1])
def frame(f): i=int(np.searchsorted(ST,f,'right')-1);return SZ[i][0](f-int(ST[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}bus4_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'b4.txt','w').write(''.join(f"file 'bus4_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'b4.txt','-c','copy',OUT+'bus4.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(ST[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
