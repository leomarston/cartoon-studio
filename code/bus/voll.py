"""voll.py: "The last bus", fifth one: full. python3 voll.py 480 1:0 1:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/bus5.mp4
It's full, but there are five more, so he pushes. So nobody can move, but somebody small has to get off, so it rings. So he brakes, so everybody leans,
so the balloon meets the cactus, but nothing happens, so they breathe out, so it does. So they're all outside, but it only wanted to look. So it has the bus for itself"""
from cast5 import *
from cast4 import *
import fahrschein as F1
from fahrschein import SK_,SA,GA,OY,nob,boun,HAND,STOLZ,BUECK,SCHRECK,STUTZ,WUT,SIT,renn,HALT
from rennen import U,S,punkt,qualm,welt,V,funken,s7 as fahrer7
def berg5(c,q,lw=6.,t=0):
    c.save();c.translate(0,-156);p={**dict(lid=(.2,.2)),**{k:v for k,v in q.items() if k in('lid','px','py','pr','eye','mouth','sq','lean','nod','hut','brow','yaw','backe','rot')}};p['lid']=tuple(max(0,z) for z in p['lid']);p['mouth']={'wob':'runter','zaehne':'schrei'}.get(p.get('mouth','zu'),p.get('mouth','zu'));p['at']=(0.,q.get('dy',0.));berg(c,p,lw,t);h=dict(hl=q.get('hl') or (-120.,-20.),hr=q.get('hr') or (120.,-20.));q.get('tk') and ticket5(Pic(c,lw),add(h['hr'],(0,-30)),.1,1.2);pranken(c,{**p,**h},lw);c.restore()
def oma5(c,q,lw=6.,t=0):
    for sg in(-1,1): f=q.get('fl' if sg<0 else 'fr',(sg*30.,0.,0.));Pic(c,lw).group([(blob([(f[0]*.8-22,f[1]*.5,0),(f[0]*.8-20,f[1]*.5-20),(f[0]*.8+20,f[1]*.5-20),(f[0]*.8+34,f[1]*.5-4),(f[0]*.8+34,f[1]*.5,0)]),'#6E2A3C')])
    c.save();c.translate(0,-312+q.get('dy',0.));p={k:v for k,v in q.items() if k in('lid','px','py','pr','eye','mouth','hop','brow','tilt','backe','rot')};p.setdefault('lid',(.15,.15));p['lid']=tuple(max(0.,z) for z in p['lid']);p['mouth']={'schrei':'hick','wob':'zu','runter':'zu'}.get(p.get('mouth','zu'),p.get('mouth','zu'));oma_v(c,p,lw,t);c.restore()
    if q.get('tk'): G=Pic(c,lw);h=q.get('hr') or (110.,-330.);ticket5(G,add(h,(4,-28)),.1);G.group([(z,'#F2C6A8') for z in handp(h,-pi/2,'faust',.8,1)]+[(tube([(80,-170),((80+h[0])/2+20,(h[1]-170)/2+10),(h[0],h[1]+16)],[20,17,13]),'#2F8F8A')],[(tube([(74,-160),((80+h[0])/2+12,(h[1]-170)/2+22),(h[0]-6,h[1]+20)],[10,8,6]),'#1C6370')])
def nob5(c,q,lw=6.,t=0): p={k:v for k,v in q.items() if k in('lid','px','py','pr','eye','sq','lean','hl','hr','ang')};p['mouth']={'schrei':'maul','zaehne':'grins','runter':'wob','zu':None}.get(q.get('mouth'),q.get('mouth'));p['hem']=t*.03;c.save();c.translate(0,q.get('dy',0.));nobody(c,p,lw,t);c.restore()
def sch5(c,q,lw=6.5,t=0): schaffner(c,{**C0,**q},lw,t=t)
W5={**WER,'berg':berg5,'oma':oma5,'nob':nob5,'sch':sch5,'maul':maulwurf}
def mann(c,n,x,y,s=1.,f=1,t=0,rot_=0.,lw=6.,**q): c.save();c.translate(x,y);rot_ and c.rotate(rot_);c.scale(s*f,s);W5[n](c,q,lw,t=t);c.restore()
def duester(c,f,m=(.74,.66,.80),o=(.03,.02,.11)):
    """who stands further back is darker and bluer"""
    p=skia.Paint();p.setColorFilter(skia.ColorFilters.Matrix([m[0],0,0,0,o[0], 0,m[1],0,0,o[1], 0,0,m[2],0,o[2], 0,0,0,1,0]));c.saveLayer(None,p);f(c);c.restore()
def dick(c,b,t,f,hell=0.):
    """the bus as fat as it feels. b: how much, f: what's drawn in 2000 x 860"""
    im=skia.Image.fromarray(surf(2040,900,lambda c:(c.translate(20,30),f(c))),skia.kBGRA_8888_ColorType);n=340;w=2040/n
    for i in range(n): x=(i+.5)/n;s=1+b*sin(pi*min(1,max(0,x)))**.7;yb=838.;c.save();c.translate(0,yb);c.scale(1,s);c.translate(0,-yb);c.drawImageRect(im,skia.Rect.MakeXYWH(i*w,0,w+.8,900),skia.Rect.MakeXYWH(i*w-20,-30,w+.8,900),SMP);c.restore()
FE5=[(130+i*232,160,196,210) for i in range(6)]
def drinnen(c,t,wer=('bass','wolke','kasten','berg','krake','oma'),druck=1.,wh=0.):
    """who one sees in the windows, as flat as a stamp"""
    dd=dict(bass=(-10,250,.62),wolke=(0,318,.80),kasten=(0,470,.86),berg=(0,300,.66),krake=(0,250,.86),oma=(0,300,.80),hals=(-10,470,.72),glas=(0,390,.78),kakt=(0,330,.80),kind=(0,190,.88),nob=(0,120,1.),sch=(0,440,.76))
    for i,n in enumerate(wer):
        if not n: continue
        x,y,w,h=FE5[i];u,v,s=dd[n];c.save();c.clipPath(rrect(x,y,w,h,20),doAntiAlias=True);c.translate(x+w/2+u*s+3*sin(t*.3+i*2),y+h*.52+v*s+(5*sin(t*.42+i*1.3)));c.scale(s*1.10,s);W5[n](c,dict(lid=(.35,.35) if (t+i*13)%60>3 else (1.,1.),px=.6*sin(i*2.1+t*.03),py=.1,mouth=('zu','runter','wob')[i%3],pr=.9),6.,t=t+i*9);c.restore()
        c.save();c.clipPath(rrect(x,y,w,h,20),doAntiAlias=True);Pic(c).fill(poly([(x+20,y-10),(x+70,y-10),(x+10,y+h),(x-40,y+h)]),'#FFFFFF',.35);c.restore()
def tag_(c,cam,bx=None,tuer=0.,fett=0.,rad=0.,hinten=(),wer=None,t=0,L=(),rock=0.,hop=0.,vorn_=True,P=PAL):
    """outside, in the morning"""
    kam(c,cam);c.drawImage(pic_('tag'),0,0,SMP);G=Pic(c);G.fill(R4(-900,1070,4800,600),'#E0AE94');G.fill(R4(-900,-700,4800,702),'#F9B98A');G.fill(R4(-900,0,902,1072),'#F9B98A');G.fill(R4(-900,784,902,110),'#6E5078');G.fill(R4(-900,884,902,190),'#E0AE94');G.fill(R4(2998,0,900,1072),'#F9B98A');G.fill(R4(2998,784,900,110),'#6E5078');G.fill(R4(2998,884,900,190),'#E0AE94')
    if bx is not None:
        Pic(c).fill(poly([(bx+60,872),(bx+1960,872),(bx+1900,902),(bx+10,902)]),'#4A2A4E',.45);c.save();c.translate(bx+1000,64+720);c.rotate(math.degrees(rock));c.translate(-1000,-720+hop);f=lambda c:(bus(c,tuer,True,rad,hinten,P=P),wer and drinnen(c,t,wer))
        dick(c,fett,t,f) if abs(fett)>.004 else f(c);c.restore()
    vorn_ and c.drawImage(pic_('stopp_t'),0,0,SMP)
    for f in L: f(c)
S5_=.92                                                         # how big they are on the pavement
# ================================================================== 1  a morning at the stop (0-124)
REIHE=[('hals',1660,0),('wolke',1900,1),('glas',2110,2),('kakt',2320,3),('kind',2530,4)]
def steht(n,t,i):
    """how each of them waits"""
    q=dict(lid=(.3,.3) if (t+i*17)%64>3 else (1.,1.),px=-.6)
    if n=='hals': k=sm(24,34,t)*(1-sm(50,58,t));q.update(kopf=(26-150*k,-640+70*k),mitte=(8+20*k,-520),px=-.8,hl=(-94.,-196.),hr=(94.,-196.),py=-.2,tilt=-.25*k)
    if n=='wolke': u=max(0,sin(t*.30));q.update(hr=(96.,-260.+8*u),kl='ruhe',kr='offen',tilt=.05*sin(t*.15),ky=2*u,mouth='zu',px=.5*sin(t*.05))
    if n=='glas': q.update(fx=sin(t*.05),fd=1 if cos(t*.05)>0 else -1,px=.6*(1 if cos(t*.05)>0 else -1),fy=.4*sin(t*.09),hl=(-84.,-182.),hr=(60.,-250.+6*sin(t*.2)),wasser=.03*sin(t*.12))
    if n=='kakt': q.update(arme=(1.-.25*max(0,sin(t*.12)),.8+.2*sin(t*.12)),px=-.2,mouth='zu')
    if n=='kind': h=22*abs(sin(t*.24))*(1 if (t//40)%2==0 else .2);q.update(dy=-h,hl=(-62.,-62.-h),hr=(52.,-170.-h),kr='faust',ar=-pi/2,mouth='smile',lid=(.05,.05),px=-.3,py=-.5*sin(t*.1),fl=(-30.,-h*1.6,.2),fr=(30.,-h*1.6,.2))
    return q
def warten(c,t,wer=REIHE,**k):
    for n,x,i in wer:
        boden(c,x,GA+4,110);q={**steht(n,t,i),**k};mann(c,n,x,GA,S5_,1,t+i*11,**q)
        if n=='kind': h=-q['dy'];ballon(c,x+66+10*sin(t*.07),GA-430*S5_-h*.4,66,1.+.02*sin(t*.2),.12*sin(t*.07),(x+52*S5_,GA-176*S5_-h*S5_),5.)
def s1(t):
    u=EASE['soft'](lin(8,96,t));cam=(1.42,lerp(2318,1790,u),664);wd=sm(100,112,t)
    def go(c):
        tag_(c,cam);warten(c,t);t>104 and blatt5(c,t-104,1300,GA)
    return board(go,'#F9B98A')
def blatt5(c,t,x0,y0):
    R=random.Random(5)
    for i in range(6): x=x0+R.uniform(-200,200)+20*t+30*sin(t*.2+i);y=y0-R.uniform(10,160)-20*sin(t*.3+i*2);Pic(c,4.).group([(move(R4(-13*abs(cos(t*.35+i))-3,-14,26*abs(cos(t*.35+i))+6,28),x,y,t*.2+i),('#F6F1E6','#F2C14E','#FBE6A8')[i%3])])
# ================================================================== 2  it comes. it's full (0-122)
def wand(c,t,f=1.,kopf_=1.):
    """what one sees when the door opens: no gap"""
    b=5*sin(t*.25);W5['berg'](c_t(c,1590,760+b,.92),dict(px=.4,lid=(.2,.2),mouth='wob'),6.,t=t);c.restore()
    W5['kasten'](c_t(c,1712,790-b,.80),dict(px=-.6,lid=(.3,.3),mouth='runter',hl=(-160.,-520.),hr=None),6.,t=t);c.restore()
    W5['krake'](c_t(c,1530,820+b,.74),dict(px=.5,mouth='wob',arme=[(60,-60),(90,-20),(-40,0),(130,-120),(84,0),(210,-200),(120,-380),(200,-520)]),6.,t=t);c.restore()
    if kopf_>0: c_t(c,1634,640+b*.5,.78,-24);schaffner(c,{**C0,'yaw':.0,'lid':(.0,.0),'pr':.7,'px':.5*sin(t*.2),'mouth':'zu','hl':(-60.,-470.),'kl':'flach','al':-1.6,'hr':(70.,-440.),'kr':'flach','ar':-1.5,'stache':1.5,'cap':(-14.,-8.,-.3)},6.5,t=t);c.restore()
def c_t(c,x,y,s,r=0.): c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);return c
FL2=Act({**C0},[(0,dict(SCHRECK,fl=(-60.,-20.,.4),fr=(70.,-40.,-.4))),(9,dict(BUECK,pel=(0.,-170.),chest=(20.,-300.),head=(50.,-370.),hl=(-140.,-330.),kl='offen',hr=(170.,-330.),kr='offen',lid=(-.3,-.3),mouth='o',ar=None),5,'pop'),(20,dict(STOLZ,hr=(20.,-590.),kr='griff',ar=-1.7,br=1,lang=1.4,yaw=.4,lid=(.4,.4)),8,'pop'),(32,dict(STOLZ,yaw=.75,px=.8,lid=(.15,.15),ang=0.)),(44,dict(STUTZ,hr=(104.,-250.),kr='faust',ar=None,px=.9,lid=(-.6,-.6),mouth='zu',yaw=.8),6,'snap'),(58,dict(STOLZ,yaw=-.7,px=-.9,lid=(.0,.0),head=(-20.,-476.),ang=-.2,mouth='zu',brow=(10.,10.)),8,'soft'),(72,dict(STOLZ,yaw=.0,px=0.,py=0.,lid=(.45,.45),mouth='runter',stache=-1.2),8,'soft'),(84,dict(WUT,hl=(-60.,-330.),hr=(150.,-330.),yaw=.7,ang=.9,mouth='zu',lid=(.35,.35)),7,'pop')],x=lambda t:lerp(1236,1330,EASE['out'](lin(0,9,t))),y=lambda t:GA-150*sin(pi*lin(0,9,t))*(t<9),sc=.98)
def s2(t):
    an=1-(1-lin(0,40,t))**2.6;bx=lerp(-3000,HALT,an);w=boun(t,40,1.,.55,.10);tu=EASE['pop'](lin(50,56,t));cam=(lerp(.78,1.12,EASE['soft'](lin(40,56,t))),lerp(1300,1390,EASE['soft'](lin(40,56,t))),lerp(500,640,EASE['soft'](lin(40,56,t))))
    ho=(10*sin(t*1.1) if t<40 else 8*w)
    def go(c):
        L=[lambda c:warten(c,t+124,px=-.8,py=-.1)]
        if t>=60: L.append(lambda c:FL2.draw(c,t-60))
        if 60<=t<72: L.append(lambda c:knall(c,1236,700,120,240,11,10.,a0=.2))
        tag_(c,cam,bx,tu,.045+.012*w,bx/110.,[lambda c:wand(c,t,1.,1. if t<60 else 0.)],('bass','wolke' if 0 else 'oma','nob','berg','kasten','krake') if 1 else None,t,L,-.012*w,ho)
        t>=40 and t<62 and [staub(c,x,900,(t-40)/20.,50,x,'#F6E3C4','#CDA98C') for x in(0,960)]
    return board(go,'#F9B98A')
# ================================================================== 3  there's always room for one more (0-168)
TAKT=[0,30,54,74,90]                                            # when he starts on whom
def s3(t):
    j=max([i for i,a in enumerate(TAKT) if a<=t]);T=t-TAKT[j];L_=(30,24,20,16,14)[j];sf=30./L_;stoss=12/sf;drin_=max(0,min(5,j+(1 if T>stoss+3 else 0)));fett=.045+.022*(drin_)+.05*boun(T,stoss,1.,1.1*sf*.8,.22)*(T>=stoss)
    zu=t>=106;cam=(1.12+.05*sm(100,118,t),1370-70*sm(100,118,t),640);sh=6*math.exp(-(T-stoss)*.5) if T>=stoss and not zu else 0
    def figur(c):                                               # whoever is being pushed
        n,x0,i=REIHE[j]
        if zu or T>stoss+4: return
        a=EASE['soft'](lin(-8/sf,stoss-2/sf,T)) if j else EASE['soft'](lin(0,stoss-2/sf,T));x=lerp(1520,1246,a);p=lin(stoss-1,stoss+4,T);q=steht(n,t,i);q.update(lid=(-.1,-.1) if T>stoss-3 else (.2,.2),px=-.7,mouth='o' if T>stoss-3 else 'zu');n=='hals' and q.update(kopf=(26-60*p,-640+260*p),mitte=(70*p,-480))
        def f(c): c.save();c.translate(x,GA-70*p);c.scale(S5_*(1-.62*p)*(1-.25*p),S5_*(1+.10*p)*(1-.20*p));W5[n](c,q,6.,t=t+i*11);c.restore();n=='kind' and ballon(c,x+60*(1-p),GA-400*S5_+90*p,60*(1-.3*p),1.,.2,(x+20,GA-150),5.)
        if p>0: c.save();c.clipRect(skia.Rect.MakeLTRB(1118,190,1332,900));f(c);c.restore()
        else: f(c)
    def er(c):
        if zu: return
        an=lin(0,stoss-1,T);st=lin(stoss-1,stoss+4,T);x=lerp(930,1012,EASE['fall'](an))+86*EASE['out'](st)-150*EASE['soft'](lin(stoss+6/sf,L_,T))
        if T<stoss-2/sf: p=dict(renn(t,18.,8.),bag=True);p.update(hl=(130.,-380.),hr=(170.,-330.),lid=(.3,.3),ang=.8,mouth='zaehne')
        else: k=boun(T,stoss,1.,1.2,.3);p=dict(pel=(-20.,-190.),chest=(64.,-318.),head=(96.,-396.),tilt=.22,yaw=.8,hl=(150.,-350.),hr=(168.,-290.),kl='flach',kr='flach',al=.0,ar=.0,bl=1,br=1,lid=(.9,.9) if st<.9 else (.3,.3),ang=1.,mouth='zaehne',fl=(-120.-16*k,0.,.0),fr=(-40.-16*k,0.,.0),stache=1.,cap=(0.,-10*k,-.1*k))
        S(c,x,GA,p,.98,1,t)
    def fuenf(c):
        for i in range(j+1,5):
            n,x,_=REIHE[i];x-=170*(j)+170*EASE['soft'](lin(stoss,L_,T))*0;boden(c,x,GA+4,110);q=steht(n,t+40,i);q['px']=-.8;mann(c,n,x,GA,S5_,1,t+i*11,**q);n=='kind' and ballon(c,x+66,GA-430*S5_,66,1.,.1,(x+52*S5_,GA-176*S5_),5.)
    def selbst(c):                                              # and now he himself
        T=t-106
        if T<16: S(c,lerp(1070,1226,EASE['soft'](lin(0,12,T))),GA,dict(STOLZ,yaw=lerp(.7,0.,lin(4,12,T)),lid=(.5,.5),mouth='smile',hl=(-60.,-300.),kl='flach',al=.5,hr=(60.,-300.),kr='flach',ar=2.6,bl=-1,br=1),.98,1,t)
        elif T<34:
            u=EASE['pop'](lin(16,22,T));k=1-.08*max(0,sin((T-16)*.9));c.save();c.clipRect(skia.Rect.MakeLTRB(1118,190,1334,900));S(c,1228,GA-60*u,dict(yaw=0.,lid=(1.,1.),pr=.7,mouth='zaehne',hl=(-52.,-300.),hr=(52.,-300.),kl='flach',kr='flach',al=-1.6,ar=-1.5,stache=1.6,pel=(0.,-236.),cap=(0.,-6*u,0.)),.92*k,1,t);c.restore()
    tu=1. if t<130 else 1.-1.08*EASE['pop'](lin(130,137,t));nase=0 if t<137 else 1-EASE['snap'](lin(150,153,t))
    if zu: T_=t-106;fett=.155+.05*boun(T_,17,1.,.9,.2)*(T_>=17)+.03*boun(t,152,1.,1.,.2)*(t>=152)
    def go(c):
        L=[fuenf,figur,er] if not zu else [selbst] if t<140 else []
        if not zu and stoss<=T<stoss+4: L.append(lambda c:knall(c,1226,560,130,250,11,11.,a0=T))
        if nase>0 and t>=137: L.append(lambda c:(c.save(),c.translate(1234,610),(lambda G:G.group([(blob([(-13,-20,0),(13,-20,0),(20+3*sin(t*.9),18),(13,44),(0,50),(-13,44),(-20,18)]),mixc('#F0BC93','#E8503F',.35+.5*lin(137,148,t)))],[(ell(-10,40,14,18),'#C9543F')],lw=6.))(Pic(c,6.)),c.restore()))
        wd=('bass','oma','nob','berg','kasten','krake') if drin_<1 else ('bass','hals','nob','berg','kasten','krake') if drin_<2 else ('wolke','hals','nob','berg','kasten','krake') if drin_<3 else ('wolke','hals','glas','berg','kasten','krake') if drin_<4 else ('wolke','hals','glas','kakt','kasten','krake')
        tag_(c,(cam[0],cam[1],cam[2]+sh),HALT,max(-.05,tu),fett,0.,[lambda c:wand(c,t,1.,0.)] if t<122 else [lambda c:wand(c,t,1.,0.),lambda c:None],wd,t,L,.01*boun(T,stoss,1.,1.1,.2)*(T>=stoss and not zu))
        if 150<=t<160: staub(c,1240,640,(t-150)/10.,18,3)
    return board(go,'#F9B98A')
# ================================================================== 4  it drives, if one wants to call it that (0-60)
def scheibenvolk(c,t):
    """everybody against the windscreen. the driver doesn't mind"""
    W5['wolke'](c_t(c,210,560,.62,-8),dict(lid=(.3,.3),px=.5,mouth='wob'),6.,t=t);c.restore();W5['hals'](c_t(c,470,640,.60),dict(kopf=(90.+6*sin(t*.4),-560.),mitte=(40.,-520.),tilt=1.2,lid=(.4,.4),mouth='runter'),6.,t=t);c.restore();W5['kakt'](c_t(c,560,520,.60),dict(lid=(.2,.2),px=-.4,mouth='wob'),6.,t=t);c.restore();W5['nob'](c_t(c,300,240+3*sin(t*.5),.7),dict(lid=(.1,.1),sq=.7),6.,t=t);c.restore()
    G=Pic(c,7.);G.group([(blob([(250,440,0),(262,350),(330,320),(430,320),(498,350),(510,440,0)]),'#2E7F86')]);G.group([(blob([(318,252,0),(312,216),(380,202),(448,216),(442,252,0)]),'#2E7F86')]);G.group([(rrect(296,240,168,64,16),'#3A2F5E')],[(rrect(306,250,148,44,10),'#8FC4D0')])
def s4(t):
    x=62*t;sto=(t%19)/19.;b=math.exp(-sto*4)*cos(sto*22);dk=.90+.07*b;L=Linse((x+1750-9*t,-210,-170),(x,-380,250),.02+.02*b,1050)
    im=skia.Image.fromarray(surf(760,730,lambda c:(c.translate(0,-78),front(c,PAL,dict(fahrer=False,lid=.42 if t%46>3 else 1.,pup=1,ang=-.5,py=.2,drin=(lambda c:scheibenvolk(c,t),))))),skia.kBGRA_8888_ColorType)
    def go(c):
        welt(c,L,[(PAL,dict(x=x,y=-14*max(0,b),z=420,duck=dk,roll=.03*sin(t*.33),rad=x/110.,frontf=im))],tag=True)
        X,Y,s=punkt(L,(x+950,-10,420));[knall(c,X+sg*250*s,Y-20*s,30*s,90*s,5,7.) for sg in(-1,1) if t%19 in(0,1,2)]
    return board(go,'#F9B98A')
# ================================================================== 5  inside (0-176)
RG=250.                                                         # where the rings hang
SI=1.10
def gedraenge(c,t,ln=0.,off=None,sq=1.,karte=lambda n:0.,blick=(0.,0.),mund=None,ruhig=False,weg=(),ballon_=True,schreck=0.,er=True,erq=None):
    """everybody who fits, and the rest. ln: how far they all lean. karte(n): 0..1 how far somebody's ticket is up"""
    b=lambda i:4.5*sin(t*.42-i*.5)*(0 if ruhig else 1);le=lambda i:ln*(1-.06*(i%3))+.03*sin(t*.21-i*.35)*(0 if ruhig else 1);bl=lambda i:(t+i*19)%71<3
    def einer(n,x,i,s=SI,f=1,**q):
        if n in weg: return
        k=karte(n);h=q.pop('hoch',(110.,-470.));d=dict(lid=(.3,.3) if not bl(i) else (1.,1.),px=blick[0],py=blick[1],pr=1.-.45*schreck,mouth=(mund(n,i) if mund else ('zu','runter','wob')[i%3]),dy=b(i),lean=le(i),sq=sq);schreck>0 and not bl(i) and d.update(lid=(.3-1.1*schreck,)*2,eye=1+.10*schreck,brow=10*schreck);d.update(q)
        if k>0: d.update(tk=2,hr=(lerp(80.,h[0],k),lerp(-250.,h[1],k)),kr='faust',ar=-pi/2)
        mann(c,n,x,FLO,s,f,t+i*11,**d)
    ring=lambda x,i,s=SI:((x)/s,(RG+22-FLO)/s)
    duester(c,lambda c:(einer('hals',1330,1,1.08,kopf=(70.+4*sin(t*.2),-690.),mitte=(8.,-560.),tilt=.55,hoch=(150.,-520.)),einer('glas',1010,2,1.14,wasser=.10*sin(t*.21)+ln*.8,fx=.6*sin(t*.06),hoch=(120.,-540.)),einer('oma',1610,3,1.10,hoch=(120.,-440.)),einer('nob',2200,4,1.4,dy=-262.+b(4),hl=(-30.,-206.),hr=(70.,-206.)))) if 1 else None
    einer('bass',820,5,1.10,hoch=(150.,-520.));einer('wolke',1120,6,1.12,hoch=(120.,-440.));einer('berg',1470,7,1.0,hoch=(150.,-360.))
    if er and 'sch' not in weg: q=dict(yaw=.0,lid=(.05,.05),pr=.8,px=blick[0],py=blick[1],mouth='zu',hl=(-40.,-300.),hr=(40.,-300.),kl='flach',kr='flach',stache=.8,pel=(0.,-236.+b(8)),chest=(0.,-392.+b(8)),head=(0.,-478.+b(8)));q.update(erq or {});c.save();c.translate(1690,FLO);m=skia.Matrix();m.setAll(.86,-le(8)*.9,0,0,1.10,0,0,0,1);c.concat(m);schaffner(c,{**C0,**q},6.5,t=t);c.restore()
    einer('kasten',1900,9,1.04,hoch=(190.,-560.));einer('kakt',2196,10,1.10,hoch=None or (128.,-440.),arme=(.9,.8));A=None
    kx=2360
    if ballon_ and 'kind' not in weg: X,Y=off or (kx+46+10*sin(t*.13),520+8*sin(t*.17));ballon(c,X,Y,64,1.,.1*sin(t*.13)+ln*.5,(kx+34*SI+le(11)*150,FLO-190+b(11)),5.)
    einer('kind',kx,11,1.12,hr=(36.,-168.) if karte('kind')<=0 else None or (36.,-168.),kr='faust',ar=-pi/2,mouth=(mund('kind',11) if mund else 'smile'),lid=(.1-.6*schreck,)*2)
    g=lambda k:(2340+140*k-2590)/1.12
    einer('krake',2590,12,1.12,arme=[(-150,-6),(-96,0),(-30,0),(40,0),(g(3),(RG+26-FLO)/1.12),(g(4),(RG+26-FLO)/1.12),(g(1),(RG+26-FLO)/1.12),(g(2),(RG+26-FLO)/1.12)])
def lochen(t): return [('bass',62),('glas',68),('wolke',74),('hals',80),('oma',86),('berg',92),('kasten',98),('kakt',104),('kind',110)]
ORT=dict(bass=(985,358),glas=(1147,314),wolke=(1254,437),hals=(1492,368),oma=(1742,446),berg=(1620,414),kasten=(2098,347),kakt=(2337,446),kind=(2404,700))
def s5(t):
    cam=fit((lerp(1.0,1.03,sm(0,40,t)),lerp(1560,1640,sm(0,60,t))+160*sm(100,140,t),600));LO=lochen(t);kt=lambda n:0. if n not in dict(LO) else EASE['pop'](lin(dict(LO)[n]-26+3*(hash_(n)%3),dict(LO)[n]-19+3*(hash_(n)%3),t))*(1-EASE['soft'](lin(dict(LO)[n]+14,dict(LO)[n]+22,t)))
    un=t>=34;hd=None
    def go(c):
        eq={} if t<20 else dict(px=.8*sin((t-20)*.35),lid=(.1,.1)) if t<34 else dict(lid=(.3,.3),ang=.5,mouth='smile',cap=(0.,-4.,0.))
        def L(c):
            gedraenge(c,t,karte=kt,erq=eq)
            if t>=34:                                            # his arm. it's longer than one thinks
                P=[(1690+40,470),(1720,250)]+[ORT[n] for n,_ in LO];w=[34,44]+[a for _,a in LO];i=max(k for k,a in enumerate(w) if a<=t);a,b=P[i],P[min(i+1,len(P)-1)];u=EASE['soft'](lin(w[i],w[min(i+1,len(w)-1)]-1,t)) if i+1<len(w) else 0.;h=(lerp(a[0],b[0],u),lerp(a[1],b[1],u)-(60*sin(pi*u) if i>0 else 0));h=(h[0]-4,h[1]-34 if i>0 else h[1]);zu_=1. if any(abs(t-a)<=1 for _,a in LO) else 0.
                if t>118: v=EASE['soft'](lin(118,130,t));h=(lerp(h[0],1740,v),lerp(h[1],480,v))
                if t<130:
                    s=(1738,506) if h[0]>1690 else (1640,506);m=((s[0]+h[0])/2,min(s[1],h[1])-70-abs(h[0]-s[0])*.12);G=Pic(c,6.5);d=-1 if h[0]<s[0] else 1;aa=pi/2 if i>0 else -pi/2;zange(G,polar(h,aa,10),aa,SETS['rot'],.5*(1-zu_),6.);G.group([(z,GL) for z in handp(h,aa,'griff',1.05,d)]+[(tube([add(h,(0,-16 if i>0 else 16)),h],[17,16],False),GL)]);cf=add(h,(0,-22 if i>0 else 22));G.group([(tube([s,((s[0]*2+h[0])/3,m[1]+20),((s[0]+h[0]*2)/3,m[1]),cf],[22,18,17,16]),'#B8324A')],[(tube([add(s,(-6,10)),((s[0]*2+h[0])/3-4,m[1]+30),((s[0]+h[0]*2)/3-4,m[1]+10),add(cf,(-6,4))],[11,9,9,8]),'#7D1E3D')])
                    for n,a in LO:
                        if a<=t<a+16: loecher(c,ORT[n][0],ORT[n][1]-20,t-a,a,5)
                        if a<=t<a+3: knall(c,ORT[n][0],ORT[n][1]-20,34,74,7,7.)
        drin(c,t,cam,[L],.8,tag=True)
    return board(go)
def hash_(n): return sum(map(ord,n))
# ================================================================== 6  down there somebody wants to get off (0-128)
from rennen import schuh
def hose(c,x,y,f,s):
    """a whole leg, its owner is far up there"""
    from cast import shoe
    c.save();c.translate(x,y);c.scale(s*f,s);G=Pic(c,1.7);G.group([(tube([(-6,-28),(-4,-90),(4,-260),(12,-900)],[15,18,24,26]),'#33375F')],[(tube([(-18,-20),(-16,-90),(-14,-260),(-6,-900)],[9,9,11,12]),'#22244A')]);G.group([(shoe(0,0,0.),'#1E1B33')],[(R4(-60,-9,140,12),'#0E0C1C'),(ell(36,-20,14,4),'#5A5688')]);c.restore()
MX,MS=2262.,.60;KNO=(2420.,520.)
def knopf(c,x,y,an=0.,lw=5.): G=Pic(c,lw);G.group([(rrect(x-30,y-40,60,80,14),'#2F6F78')],[(R4(x-40,y-50,24,100),'#1C4A56')]);an>0 and G.fill(ell(x,y,60,60),'#FF8A6A',.35*an);G.group([(ell(x,y+(4 if an>0 else 0),20,20),'#FF6A5A' if an>0 else '#D9405A')],[(ell(x-6,y+10,20,20),'#A82848')],lw=lw*.9)
def s6(t):
    au=EASE['pop'](lin(78,98,t));hx=lerp(MX,2352,EASE['soft'](lin(80,98,t)));hy=lerp(FLO,634,au);dr=100<=t<106;an=1. if t>=101 else 0.;bl_=sm(56,66,t)*(1-sm(70,78,t))
    cy=lerp(836,lerp(836,560,bl_),1.) if t<78 else lerp(836,566,EASE['soft'](lin(80,98,t)));cx=lerp(2262,2350,bl_ if t<78 else EASE['soft'](lin(80,98,t)));st1,st2=EASE['fall'](lin(12,17,t)),EASE['fall'](lin(28,33,t));sh=(7*math.exp(-(t-17)*.4)*(17<=t<30)+7*math.exp(-(t-33)*.4)*(33<=t<50))*cos(t*2.4)
    def go(c):
        kam(c,(2.9,cx,cy+sh));G=Pic(c,3.4,ink=IT);G.fill(R4(1500,-200,1700,1100),'#4A9FA0');[G.fill(poly([(1500+k*150,200),(1570+k*150,200),(1480+k*150,900),(1410+k*150,900)]),'#58ADAC',.6) for k in range(11)];G.fill(R4(1500,600,1700,26),'#F2C14E');G.fill(R4(1500,350,1700,250),'#F9C08F');[G.fill(R4(((1500+k*210-t*9)%1900)+1400,430-60*(k%3),120,200),('#D98A9E','#C97A96','#E09AA0')[k%3]) for k in range(9)];[G.group([(R4(x,340,40,262),'#E8D9A8')]) for x in(1830,2560)];G.group([(R4(1500,900-8,1700,12),'#4B2C35')]);G.fill(R4(1500,904,1700,400),'#96604A');[G.line([(1500,y),(3200,y)],2.6,'#7A4A3E',(1,1),sm=False) for y in(930,966,1010)]
        stange(c,KNO[0]);knopf(c,*KNO,an,4.)
        b=lambda i:3*sin(t*.42-i)
        duester(c,lambda c:(hose(c,1990,FLO-12,1,1.5),hose(c,2500,FLO-14,1,1.4)));ballon(c,2640+8*sin(t*.13),520,64,1.,.1*sin(t*.13),(2606,FLO-180),4.4)
        mann(c,'kakt',2090,FLO,1.10,1,t,0,5.,dy=b(1),lean=.02*sin(t*.2),lid=(.3,.3),px=.5)
        kd=0 if t<66 else 0;mann(c,'kind',2560,FLO+8,1.12,1,t,0,5.,dy=b(2),lid=(.1,.1),px=-.4,py=.4 if 30<t<100 else 0,mouth='smile',hr=(36.,-168.),ar=-pi/2)
        gr=0. if t<74 else 1.;tx,ty=hx+4,hy+4;lo=[(-286+ (0),-8)]
        T_=((tx-2790)/1.12,(ty+16-FLO)/1.12) if t>=78 else ((MX+58-2790)/1.12+30*(1-sm(66,72,t)),-6)
        kr=[(-150,-6),(-96,0),T_,(40,0),(-190,-600),(-60,-600),(80,-600),(200,-600)]
        def tier(c): W5['krake'](c_t(c,2790,FLO,1.12),dict(arme=kr,lid=(.1,.1) if 70<t else (.3,.3),px=-.8,py=.35 if t>70 else 0,dy=b(3)),5.,t=t);c.restore()
        # it
        w=t<60;q=dict(px=0.,py=0.,lid=(0.,0.))
        if t<12: q.update(px=.0,fl=(-20.,0.,0.))
        elif t<34: q.update(px=-.7 if t<24 else .7,py=.3)
        elif t<56: q.update(uhr=1,hr=(34.,-96.),px=.5,py=.6)
        elif t<76: q.update(py=-.9,px=.5,kx=0.,ky=2.,tilt=.12)
        elif t<100: q.update(py=-.7,px=.5)
        if t in(20,21,49,50,115,116): q['lid']=(1.,1.)
        hop=0.;x=MX
        if t<17: x=MX-18
        elif t<33: x=MX+22*EASE['pop'](lin(15,19,t))-18;hop=16*sin(pi*lin(15,20,t))
        else: x=MX+4-4*EASE['pop'](lin(31,35,t));hop=16*sin(pi*lin(31,36,t))
        if t>=78: x=hx
        if 66<=t<76: q.update(hr=(96.,-24.-16*abs(sin((t-66)*.8))),px=.8,py=.4)       # may I?
        if t>=94: q.update(hr=(88. if dr else 74.,-118.),px=.8,py=-.1)
        if t>=108: u=EASE['pop'](lin(108,113,t))*(1-lin(120,125,t));q.update(hut=(0.,-24*u,.2*u),hr=(48.,-196.*u-52*(1-u)),px=.7,py=.4,yaw=.5)
        for X,u,sd in((2196,st1,1),(2350,st2,2)):
            u>0 and hose(c,X-(34 if sd==1 else 0),lerp(480,FLO+6,u),1 if sd==1 else -1,1.7);T0=17 if sd==1 else 33;T0<=t<T0+12 and [staub(c,X+sg*60,FLO+6,(t-T0)/12.,20,sg+sd) for sg in(-1,1)]
        t>=78 and tier(c)
        c.save();c.translate(x,(hy if t>=78 else FLO)-hop+6);c.scale(MS,MS);maulwurf(c,q,6.6,t);c.restore()
        if t>=78: G=Pic(c,5.);sg=1;G.group([(tube([(hx+66,hy+34),(hx+20,hy+26),(hx-26,hy+16),(hx-44,hy-6)],[16,13,10,6]),'#F0705A')],[(tube([(hx+60,hy+42),(hx+14,hy+34),(hx-30,hy+22)],[8,6,5]),'#B8405A')])
        else: tier(c)
        if 101<=t<106: knall(c,*KNO,30,64,8,5.)
    return board(go,'#4A9FA0')
# ================================================================== 7  and he stops, that's his job (0-52)
def s7(t):
    if t<24:
        br=t>=13;v=1.4 if not br else 1.4*(1-lin(13,24,t));T=t*1.4 if not br else 18+5*EASE['out'](lin(13,24,t))
        def go(c):
            sh=14*math.exp(-(t-13)*.2)*cos(t*2.2) if br else ruck(t);z=1.04+.10*sm(13,17,t);c.translate(960,600+sh);c.scale(z,z);c.translate(-960,-600);scheibe(c,T,1.)
            Pic(c).fill(R4(-300,-300,2600,1080),'#F9B98A',.58);cockpit(c);an=t>=3;G=Pic(c,7.);G.group([(R4(1688,690,24,80),'#8894B0')]);an and G.fill(ell(1700,660,110,110),'#FF6A5A',.30);G.group([(ell(1700,660,46,46),'#FF6A5A' if an else '#8C2A3E')],[(ell(1688,674,44,44),'#D9304A' if an else '#5E1F3A')])
            vorn(c,dict(a=.05*sin(t*.4),lean=.35*EASE['pop'](lin(5,10,t)),ducken=-.5*EASE['pop'](lin(11,15,t)) if br or t>10 else 0.))
        return board(go,'#F9B98A')
    T=t-24;br=EASE['out'](lin(0,18,T));x=lerp(-2600,0,br);na=-.12*(1-sm(15,20,T))+(.06*math.exp(-(T-18)*.2)*cos((T-18)*.6) if T>=18 else 0.);L=Linse((2300-300*sm(0,20,T),-260,1330),(420,-330,300),.03,980)
    im=skia.Image.fromarray(surf(760,730,lambda c:(c.translate(0,-78),front(c,PAL,dict(fahrer=False,lid=-.1,pup=1,py=.3,drin=(lambda c:scheibenvolk(c,t*3),))))),skia.kBGRA_8888_ColorType)
    def go(c):
        welt(c,L,[(PAL,dict(x=x,y=0,z=420,nick=na,duck=.93,rad=x/110.,frontf=im))],tag=True,vor=[q for a in(-1,1) for q in qualm(None,L,(lambda a:lambda k:(lerp(-2600,0,EASE['out'](lin(0,18,k)))+a*560,0,760))(a),T,0,r=150,seed=a+4,every=2,life=20,drift=(8,-7,3),stop=16)])
        T<16 and [(lambda p:funken(c,p[0],p[1],T,10,a+5,p[2]))(punkt(L,(x+a*560,-10,740))) for a in(-1,1)];T<12 and tempo(c,16,.5,t=T//2)
    return board(go,'#F9B98A')
# ================================================================== 8  slowly now (0-128)
KNALL=104
def streifen(c,x0,x1,cl,f):
    P=poly([(x0+20,-20),(x1+20,-20),(x1-20,1100),(x0-20,1100)]);G=Pic(c);G.fill(P,cl);G.clip(P,f);c.drawPath(P,skia.Paint(AntiAlias=True,Color=col('#0E0A1E'),Style=skia.Paint.kStroke_Style,StrokeWidth=20))
def s8(t):
    ln=.46*EASE['pop'](lin(0,7,t))-.30*sm(8,20,t) if t<22 else lerp(.13,.25,sm(22,64,t)) if t<84 else lerp(.25,.05,EASE['soft'](lin(84,92,t)));edge=2264+410*ln
    gap=lerp(150,0,sm(20,64,t)) if t<64 else -9 if t<84 else lerp(-9,34,EASE['soft'](lin(84,92,t))) if t<96 else 34-46*EASE['fall'](lin(96,KNALL-1,t));off=(edge+64+gap,516+3*sin(t*.2))
    if t<KNALL:
        if 34<=t<56:                                             # whoever sees it
            def go(c):
                c.clear(col('#0E0A1E'));en=EASE['snap'];sw=lambda i:lin(38+i*3,56,t)
                a=en(lin(34,38,t));streifen(c,-60,650-1200*(1-a),'#F4C98A',lambda:(W5['wolke'](c_t(c,300-1200*(1-a),1560,3.2+.1*sm(34,56,t)),dict(lid=(-.6,-.6),pr=.5,eye=1.15,px=.8,py=-.1,mouth='wob',brow=10),4.,t=t),c.restore()))
                a=en(lin(38,42,t));t>=38 and streifen(c,670,1250,'#8FC4D0',lambda:(W5['glas'](c_t(c,960,1900+1300*(1-a),3.1),dict(lid=(-.4,-.4),pr=.5,px=.8,mouth='o',wasser=.12,fx=.2),4.,t=t),c.restore()))
                a=en(lin(42,46,t));t>=42 and streifen(c,1270+1200*(1-a),1990,'#7FB0E0',lambda:(W5['kasten'](c_t(c,1620+1200*(1-a),2560,4.2+.1*sm(34,56,t)),dict(lid=(-.6,-.6),pr=.5,eye=1.2,px=.8,mouth='runter',brow=6),4.,t=t),c.restore()))
                for i,(x,y0) in enumerate(((150,300),(1040,560),(1800,330))): y=y0+((t-34)*9+i*50)%260;t>=40+i*3 and Pic(c,5.).group([(blob([(x,y-26,0),(x+13,y+4),(x,y+18),(x-13,y+4)]),'#BFE8F6')])
            return board(go,'#0E0A1E')
        nah=t>=22;k=(lerp(1.7,2.7,sm(22,64,t)) if t<84 else lerp(2.7,1.25,EASE['soft'](lin(84,91,t)))) if nah else 1.02;fx,fy=(lerp(2330,2362,sm(22,64,t)),540) if nah else (1700,600)
        if t>=84: u=EASE['soft'](lin(84,91,t));fx,fy=lerp(2362,2080,u),lerp(540,600,u)
        at=EASE['pop'](lin(92,99,t))*(t>=92);sc=(.8 if t<84 else .5*(1-lin(84,90,t)))
        cam=fit((k,fx,fy))+((.10*EASE['pop'](lin(0,7,t))-.08*sm(8,22,t),) if t<22 else (0.,))
        mu=(lambda n,i:'wob') if t<84 else (lambda n,i:'smile') if t<92 else (lambda n,i:'o');mq=dict(off=off,mund=mu,schreck=sc,ruhig=t>=22,blick=(.9,0.) if t<84 else (0.,0.),sq=1.+.03*sm(86,91,t)-.06*at)
        def go(c):
            def L(c):
                gedraenge(c,t,ln,**mq)
                if 64<=t<84:                                     # so close
                    a=(edge+2,516);G=Pic(c,3.);[G.line([(a[0]+22*cos(g),a[1]+22*sin(g)),(a[0]+40*cos(g),a[1]+40*sin(g))],4.,'#FFF8DC',(1,.2)) for g in(2.3,2.8,3.4,3.9)] if (t//4)%2 else None
                if 93<=t: [Pic(c).line([(1500+i*150+18*(t-93),470+60*(i%4)),(1600+i*150+26*(t-93),462+60*(i%4)+6*sin(t+i))],8.,'#FFFFFF',(.1,1.),a=.6) for i in range(6)]
            drin(c,t if t<8 else 8,cam,[L],.8 if t<8 else 0.,tag=True,sway=lambda x:-(1.1*EASE['pop'](lin(0,7,t))-.7*sm(8,22,t)-.3*sm(84,92,t)))
        return board(go)
    T=t-KNALL                                                    # so it does
    def go(c):
        c.clear(col('#E8333F'));zack(c,960,540,1500+30*(T%3),15,T//3,'#FFD84A','#0E0A1E',14.);zack(c,960,540,620+18*(T%3),13,T//3+4,'#FFFDF4','#FF8A3A',10.)
        for i,(n,x,y,r) in enumerate((('hals',560,1010,-14),('berg',1000,980,4),('glas',330,960,-22),('wolke',780,930,-10),('kasten',1360,1010,8),('kakt',1620,960,20),('krake',1230,820,12),('oma',160,980,-30),('kind',1800,900,30))): g=1.+.10*EASE['out'](lin(0,8,T));mann(c,n,960+(x-960)*g,540+(y-540)*g-30+(4*sin(T*2.6+i)),1.02*g,1,t+i*7,r,7.,mouth='schrei',lid=(-1.,-1.),pr=.45,eye=1.2,brow=14,J=1.+.25*(i%3),hl=(-130.-10*(i%2),-420. if n not in('kind','wolke') else -230.),hr=(130.,-440. if n not in('kind','wolke') else -240.),kl='offen',kr='offen',fl=(-70.,-40.,.5),fr=(70.,-50.,-.5),**({'arme':(1.4,1.4)} if n=='kakt' else {'arme':[(200*cos(a),-170+220*sin(a)) for a in np.arange(0,2*pi,pi/4)]} if n=='krake' else {'kopf':(26.,-660.)} if n=='hals' else {}))
        S(c,960,1130,dict(SCHRECK,yaw=0.,hl=(-190.,-520.),hr=(190.,-520.),mouth='schrei',jaw=1.4,cap=(0.,-60.,.2)),1.2,1,t)
    return board(go,'#E8333F')
# ================================================================== 9  so they're all outside (0-104)
# who, when, where he lands (x, how high over the pavement, turned by, facing), how much he turns in the air
LAND=[('kind',8,2030,0,0,1,360),('oma',10,1690,0,0,1,-360),('glas',13,1880,0,-24,-1,340),('kakt',16,2230,0,9,1,380),('bass',19,470,0,-78,1,-440),('kasten',22,820,0,0,1,360),('wolke',25,655,404,180,1,540),('hals',28,1010,34,-86,1,-450),('berg',32,820,470,6,-1,366),('krake',37,1590,0,0,1,360),('nob',41,1290,0,0,1,720),('sch',46,1165,26,82,1,802)]
def pose9(n,k,t):
    """how they lie there. k: pictures since they came down"""
    q=dict(lid=(.6,.15) if (t+hash_(n))%50>3 else (1.,1.),px=.2,mouth='wob',dy=0.);w=max(0.,1-k/14.)
    if n=='hals': q.update(kopf=(110.,-560.),mitte=(-10.,-480.),hl=(-120.,-290.),hr=(120.,-400.),kl='offen',kr='offen',tilt=.5,fl=(-50.,-30.,.4),fr=(50.,0.,0.))
    if n=='wolke': q.update(fl=(-30.+26*w*sin(t),-20.,.2),fr=(40.,-30.-20*w*cos(t),-.3),hl=(-120.,-180.),hr=(120.,-180.),kl='offen',kr='offen')
    if n=='krake': q.update(arme=[(-150,-6),(-96,0),(-40,0),(30,0),(120,-330+6*sin(t*.2)),(170,-240+6*sin(t*.2+1)),(80,-420+6*sin(t*.2+2)),(210,-150)])
    if n=='kind': q.update(hr=(36.,-168.),kr='faust',ar=-pi/2,mouth='runter',lid=(.1,.1),py=-.9,px=.3)
    if n=='nob': u=EASE['pop'](lin(34,41,k));q.update(sq=.30+.70*u+.04*sin(t*.3)*(1-u),mouth='wob' if u<.5 else 'zu',lid=(.6,.15) if u<.5 else (.05,.05))
    if n=='glas': q.update(wasser=.35*math.exp(-k*.06)*cos(k*.4),fx=.5*sin(t*.1),mouth='o')
    if n=='kasten': q.update(sq=.86+.02*sin(t*.23),py=-.8 if 24<k<64 else 0.,fl=(-90.,0.,0.),fr=(90.,0.,0.),hl=(-190.,-160.),hr=(190.,-160.),mouth='runter')
    if n=='berg': w_=sin(t*.115);q.update(mouth='wob' if k<30 else 'zu',lean=.10*w_*sm(4,16,k),hl=(-160.-30*w_,-60.-50*max(0,w_)),hr=(160.-30*w_,-60.-50*max(0,-w_)),px=.5*w_)
    if n=='sch': q=dict(yaw=.7,lid=(.5,.15),mouth='zaehne',hl=(-150.,-470.),kl='offen',hr=(130.,-560.),kr='offen',fl=(-50.,-10.,.5),fr=(60.,0.,-.3),stache=2.,cap=(0.,-5000.,0.),bag=True)
    return q
def ringe(c,x,y,t,s=1.): [griff_(c,x+dx*s,y+dy*s,a,s) for dx,dy,a in((120,-352,0.),(170,-262,.4),(80,-442,-.2),(210,-172,.7))]
def griff_(c,x,y,a,s): G=Pic(c,3.6);c.save();c.translate(x,y);c.rotate(math.degrees(a)+8*sin(a*9));G.group([(tube([(0,-24*s),(4,-74*s)],[6*s,6*s],False),'#8A5638')]);k=skia.Paint(AntiAlias=True,Color=col('#2A1C36'),Style=skia.Paint.kStroke_Style,StrokeWidth=15*s);e=ell(0,0,23*s,26*s);c.drawPath(e,k);k.setColor(col('#E9E2D6'));k.setStrokeWidth(8*s);c.drawPath(e,k);c.restore()
def haufen(c,t,blick=None,muetze=True):
    """everybody, where he came down. t counts from the bang"""
    for n,t0,x,h,r,f,sp in sorted(LAND,key=lambda l:(l[0] in('berg','sch'),l[0]=='sch',l[1])):
        k=t-t0
        if k<14: continue
        q=pose9(n,k-14,t);sq=1-.22*math.exp(-(k-14)*.28)*cos((k-14)*.75)
        if blick is not None: u,v=blick;q.update(px=u*f if r==0 else u*.3,py=v,lid=(.1,.1) if (t+hash_(n))%50>3 else (1.,1.))
        c.save();c.translate(x,GA-h*S5_*(sq if n=='berg' else 1.)+6);c.scale(2-sq if n!='nob' else 1,sq);boden(c,0,2,110) if h==0 else None;c.rotate(r);c.scale(S5_*f,S5_);W5[n](c,q,6.,t=t+hash_(n));c.restore();n=='krake' and ringe(c,x,GA,t,S5_)
    if muetze and t>=60: k=t-60;y=lerp(560,GA-14,min(1.,(k/16.)**2)) if k<16 else GA-14-40*abs(sin((k-16)*.35))*math.exp(-(k-16)*.12);mu5(c,1330+20*sin(t*.2)*(k<16),y,(8*sin(t*.3) if k<16 else 6*sin(k*.7)*math.exp(-(k-16)*.1)))
def mu5(c,x,y,a,s=1.06):
    S_=SETS['rot'];G=Pic(c,6.);c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.translate(0,54);top=blob([(-49,-54,0),(-50,-80),(-62,-108),(-50,-124),(0,-131),(52,-124),(64,-108),(50,-80),(49,-54,0)]);G.group([(top,S_['j'])],[(blob([(-80,-50,0),(-34,-54),(-28,-90),(-40,-140,0),(-90,-140,0)]),S_['jd']),(tube([(-60,-64),(60,-64)],[11,11],False),S_['k']),(ell(10,-92,13,14),S_['g'])]);G.group([(blob([(-50,-56,0),(-20,-60),(22,-60),(50,-56,0),(72,-44),(44,-37),(20,-35),(-28,-37),(-46,-44)]),S_['k'])]);c.restore()
def s9(t):
    auf=EASE['pop'](lin(0,7,t));fett=.155+.20*auf*(1-sm(8,44,t))-.155*sm(8,46,t)+.03*boun(t,46,1.,.7,.12);tu=1.12*EASE['snap'](lin(6,9,t)) if t<60 else 1.;cam=(lerp(1.05,.80,EASE['out'](lin(4,14,t))),lerp(1300,1330,EASE['out'](lin(4,14,t))),lerp(600,470,EASE['out'](lin(4,14,t))))
    sh=16*math.exp(-t*.12)*cos(t*2.1)
    def go(c):
        def flug(c):
            for n,t0,x,h,r,f,sp in LAND:
                k=t-t0
                if 0<=k<14:
                    u=k/14.;X=lerp(1226,x,u);Y=lerp(650,GA-h*S5_,u)-330*sin(pi*u**.85);s=lerp(.30,S5_,u**.8);q=dict(lid=(-1.,-1.),pr=.5,eye=1.2,brow=14,mouth='schrei',J=1.4,hl=(-130.,-400. if n not in('kind','wolke') else -230.),hr=(130.,-420. if n not in('kind','wolke') else -230.),kl='offen',kr='offen',fl=(-70.,-40.,.5),fr=(70.,-50.,-.5));n=='hals' and q.update(kopf=(26.,-660.));n=='kakt' and q.update(arme=(1.4,1.4),hl=None,hr=None);n=='krake' and q.update(arme=[(200*cos(a+t*.3),-170+220*sin(a+t*.3)) for a in np.arange(0,2*pi,pi/4)]);n=='sch' and q.update(SCHRECK)
                    H_=250*s;a=r-sp*(1-u);c.save();c.translate(X,Y-H_*(1-u));c.rotate(a);c.translate(0,H_*(1-u));c.scale(s*f,s);W5[n](c,q,6.,t=t);c.restore()
                    if k<3: knall(c,1226,640,60,150,8,9.,a0=t)
                elif 14<=k<30: staub(c,x-60,GA,(k-14)/16.,44,t0,'#F6E3C4','#CDA98C');staub(c,x+70,GA,(k-14)/16.,44,t0+1,'#F6E3C4','#CDA98C')
        L=[lambda c:haufen(c,t),flug]
        tag_(c,(cam[0],cam[1],cam[2]+sh),HALT,tu,fett,0.,[lambda c:wand(c,t,1.,0.)] if t<9 else [],('wolke','hals','glas','kakt','kasten','krake') if t<14 else None,t,L,.012*sin(t*1.3)*math.exp(-t*.05))
        if t<3: Pic(c).fill(R4(-900,-700,4800,2400),'#FFF3C2',.35*(1-t/3.))
    return board(go,'#F9B98A')
# ================================================================== 10  quiet. somebody's still in there (0-150)
def leerbus(c,t,cam,L,ohne=True):
    """inside, with nobody in it"""
    drin(c,8,cam,[],0.,tag=True,sway=lambda x:.10*math.exp(-t*.012)*sin(t*.12+x*.01));[f(c) for f in L]
def s10(t):
    if t<36:
        def go(c):
            z=.80+.16*sm(0,36,t);tag_(c,(z,1330-50*sm(0,36,t),470+70*sm(0,36,t)),HALT,1.,0.,0.,[],None,t,[lambda c:haufen(c,t+92,(0.,0.) if t<12 else (.2,-.75),True)])
        return board(go,'#F9B98A')
    if t<102:
        T=t-36;x=760+9.2*T;p=T/9.5;q=dict(lauf5(p,60.,40.),px=.7,yaw=.8,lid=(0.,0.) if T not in(30,31) else (1.,1.));q['fl'],q['fr']=((q['fl'][0]*1.2,q['fl'][1]),(q['fr'][0]*1.2,q['fr'][1]))
        q['fl']+= (0.,);q['fr']+=(0.,)
        def go(c):
            leerbus(c,T,(1.0,1250+2.2*T,540),[lambda c:(boden(c,x,FLO+2,34),c.save(),c.translate(x,FLO+4),c.scale(MS*1.05,MS*1.05),maulwurf(c,q,6.6,t),c.restore()),lambda c:ticket5(Pic(c,4.),(1490,FLO+20),1.3,1.),lambda c:ticket5(Pic(c,4.),(1130,FLO+36),.4,1.)])
        return board(go)
    T=t-102                                                      # so they make way. as well as one can
    def go(c): tag_(c,(.90,1226,520),HALT,1.,0.,0.,[],None,t,[lambda c:gasse5(c,T,EASE['pop'](lin(0,13,T)),(0.,-.2),T)])
    return board(go,'#F9B98A')
RECHTS=[('oma',1446,0),('krake',1920,1),('kasten',1640,2),('kakt',2090,3),('kind',1786,5)]
LINKS=[('bass',360,0),('hals',770,1),('berg',560,2),('wolke',930,3),('glas',210,4),('nob',700,5)]
def gasse5(c,t,u=1.,bl=(0.,0.),wirbel=99,mund=lambda n,i:'zu',mehr=None,hut_=True,s0=1.,stil=None):
    """two rows and a way between them. bl: where they look, in the direction of the door (+) and up (-)"""
    A=[(n,x,i,1) for n,x,i in LINKS]+[(n,x,i+3,-1) for n,x,i in RECHTS]
    for n,x,i,sg in sorted(A,key=lambda a:a[2] if a[0]!='nob' else 9):
        q=dict(px=bl[0]*sg,py=bl[1],lid=(.05,.05) if (t+i*23)%67>3 else (1.,1.),mouth=mund(n,i),dy=1.5*sin(t*.12+i),lean=.05*sg*s0);n=='hals' and q.update(kopf=(70.,-610.),mitte=(6.,-520.),tilt=.12);n=='krake' and q.update(arme=[(-150,-6),(-96,0),(-40,0),(30,0),(100,0),(170,-180+5*sin(t*.2)),(60,-430+5*sin(t*.2)),(-170,-90)]);n=='nob' and q.update(sq=1.,mouth='zu' if q['mouth']=='zu' else q['mouth'])
        if stil: q.update(stil(n,i,sg))
        xx=x+(1-u)*(-40*sg+60*sin(i*2.));boden(c,xx,GA+4,110);mann(c,n,xx,GA-(30*abs(sin(u*pi)) if u<1 else 0),S5_*(1 if n!='nob' else 1.2),1,t+i*9,**q)
        if u<1: staub(c,xx,GA,u,60,i,'#F6E3C4','#CDA98C')
    p=dict(BUECK,pel=(-46.,-214.),chest=(30.,-344.),head=(84.,-396.),tilt=.34,hr=(196.,-190.),kr='flach',ar=.55,hl=(-70.,-250.),kl='faust',lid=(.3,.3),ang=0.,brow=(6.,6.),px=.8,py=-.5,mouth='smile',fl=(-70.,0.,0.),fr=(26.,0.,0.))
    if mehr: p.update(mehr)
    boden(c,1010,GA+4,110);S(c,1010,GA,p,.98,1,t)
# ================================================================== 11  is this it? (0-150)
def zeit11(t): return float(np.interp(t,(0,50,66,78,98,110,130),(0,50,72,92,114,128,150)))
def s11(t):
    t=zeit11(t);wach=int(round(t))
    na=EASE['soft'](lin(14,30,t))*(1-EASE['soft'](lin(134,146,t)));cam=(lerp(.90,2.75,na),lerp(1226,1240,na),lerp(520,716,na));an=EASE['soft'](lin(0,14,t))
    q=dict(px=0.,lid=(0.,0.),yaw=0.);x=lerp(1186,1236,an);
    if t<14: q.update(lauf5(t/9.,50.,30.),px=.4)
    elif t<50: u=1 if 34<=t<50 else 0;q.update(px=.9*u,py=-.6*u,yaw=.7*EASE['pop'](lin(34,39,t)))
    elif t<78: q.update(uhr=1,hr=(lerp(62,36,EASE['pop'](lin(50,55,t))),lerp(-52,-100,EASE['pop'](lin(50,55,t)))),px=.45,py=.7 if t>=55 else 0.)
    elif t<94: q.update(px=.9 if t<87 else 0.,py=-.6 if t<87 else 0.,yaw=.7*(t<87))
    elif t<114: w=sin((t-94)*pi/5.);q.update(yaw=.8*w,px=.3*w,tilt=.05*w)
    elif t<128: u=EASE['pop'](lin(114,118,t))*(1-lin(124,128,t));q.update(hut=(0.,-30*u,.22*u),hr=(lerp(62,40,u),lerp(-52,-206,u)),tilt=.14*u,py=.3)
    else: q.update(rs=1);x=lerp(1236,1190,EASE['soft'](lin(130,146,t)));t>130 and q.update(lauf5((t-130)/9.,50.,30.))
    if wach in(28,29,46,47,72,73,91,92): q['lid']=(1.,1.)
    for k in('fl','fr'):
        if k in q: q[k]=tuple(q[k])+(0.,)*(3-len(q[k]))
    mu=(lambda n,i:'smile') if t<94 else (lambda n,i:'zu')
    def go(c):
        def er(c): c.save();c.clipRect(skia.Rect.MakeLTRB(1130,214,1320,800));boden(c,x,763,26);c.translate(x,764);c.scale(.60,.60);maulwurf(c,q,6.6,t);c.restore()
        tag_(c,cam,HALT,1.,0.,0.,[],None,t,[er,lambda c:gasse5(c,t+38,1.,(.8,-.2),99,mu,dict(lid=(.3,.3),px=.8,py=-.7) if t<98 else dict(lid=(-.1,-.1),px=.8,py=-.7,mouth='zu',brow=(12.,12.)))])
    return board(go,'#F9B98A')
# ================================================================== 12  it only wanted to look (0-128)
def s12(t):
    if t<70:
        tu=1-1.0*EASE['pop'](lin(8,14,t));bx=HALT+(1.5*max(0,t-24)**2.05);fo=sm(26,46,t);lk=lerp(.8,1.,0)
        def bl(n,i,sg): return dict(px=(.8*sg if t<26 else lerp(.8*sg,.95,fo)),py=-.2,lid=(-.2,-.2) if (t+i*23)%67>3 else (1.,1.),mouth='zu' if t<16 else 'o' if i%2 else 'zu',lean=.05*sg*(1-fo)+.06*fo)
        def go(c):
            tag_(c,(.90,1226+40*fo,520),bx if bx<3300 else None,tu,0.,(bx-HALT)/110.,[],None,t,[lambda c:gasse5(c,t+190,1.,(.8,-.2),99,lambda n,i:'zu',dict(lid=(-.2,-.2),px=.9,py=-.5 if t<26 else -.1,mouth='zu',brow=(12.,12.),yaw=.8) if t<44 else dict(STOLZ,hr=(196.,-300.),kr='flach',ar=.2,lid=(-.4,-.4),px=.9,mouth='o',brow=(14.,14.),yaw=.8,stache=-1.),stil=bl)],0.,-6*abs(sin(t*.7))*(t<24)*0)
            24<=t<54 and [staub(c,bx+60-90*k-30*(t%5),880,((t+k*4)%14)/14.,70,k,'#C9A8B8','#8A6A92') for k in range(3)]
        return board(go,'#F9B98A')
    T=t-70;s=EASE['snap'](lin(20,23,T));zi=1+.05*sm(0,20,T)+.06*s
    WO=[('hals',330,1250,1.45,-4),('berg',1010,1240,1.55,2),('kasten',1640,1290,1.62,3),('krake',640,1130,1.42,-5),('wolke',215,1330,1.62,-6),('glas',1330,1330,1.45,5),('kakt',1790,1330,1.5,8),('bass',470,1500,1.5,-3),('kind',1130,1330,1.7,3),('oma',800,1420,1.55,-2)]
    def go(c):
        c.clear(col('#F2A58A'));G=Pic(c);[G.fill(poly([(960,540),polar((960,540),a+T*.0,1500),polar((960,540),a+.13,1500)]),'#F9C9A0',.8) for a in np.arange(0,2*pi,pi/12)]
        c.translate(960+(5*sin(T*2.4) if s>.5 else 0),540);c.scale(zi,zi);c.translate(-960,-540)
        for i,(n,x,y,k,r) in enumerate(WO):
            q=dict(px=0.,py=0.,lid=(.15,.15) if not(T in(11,12)) else (1.,1.),mouth='zu',pr=.9) if s<.02 else dict(px=0.,py=0.,lid=(-1.,-1.),pr=.42,eye=1+.25*s,brow=14*s,mouth=('schrei','o','schrei','zaehne','schrei')[i%5] if n!='glas' else 'schrei',J=(1.7,1.4,1.1,1.3,2.)[i%5],hl=(-110.,-430. if n not in('kind','wolke') else -250.),hr=(110.,-430. if n not in('kind','wolke') else -250.),kl='offen',kr='offen',backe=0.)
            n=='hals' and q.update(kopf=(10.,-640.-70*s));n=='krake' and q.update(arme=[(-150,-6),(-96,0),(40,0),(140,0),(-190,-330),(190,-330),(-230,-200),(230,-200)]);n=='kakt' and s>.02 and q.update(hl=None,hr=None,arme=(1.5,1.5));mann(c,n,x,y-(26*s if i%2 else 0),k,1,t+i*7,r*(1+s),6.4,**q)
        p=dict(yaw=0.,head=(0.,-476.),lid=(.1,.1) if T not in(11,12) else (1.,1.),px=0.,pr=.9,mouth='zu') if s<.02 else dict(yaw=0.,head=(0.,-490.),lid=(-1.,-1.),pr=.4,eye=1.2,brow=(24.,24.),mouth='schrei',jaw=1.9,stache=2.6,cap=(0.,-46.,.1),hl=(-150.,-520.),kl='offen',hr=(150.,-520.),kr='offen')
        S(c,965,1560,p,1.75,1,t)
    return board(go,'#F2A58A')
# ================================================================== 13  but they had tickets (0-104)
def s13(t):
    if t<46:
        dr=sm(4,14,t);ka=lambda i:EASE['pop'](lin(16+i*1.5,22+i*1.5,t))
        def st_(n,i,sg):
            h=(110.,-430.) if n not in('kind','wolke','oma','nob') else (96.,-250.) if n!='oma' else (110.,-330.);u=ka(i);q=dict(px=lerp(.9,(.95 if sg>0 else -.95),dr) if n!='nob' else .9,py=0.,ang=.7*dr if n not in('oma','berg') else 0.,lid=(.35*dr,.35*dr),mouth='runter' if t>14 else 'zu',lean=.10*sg*dr)
            if u>0 and n!='nob': sd='hr' if sg>0 else 'hl';H_=(h[0]*(1 if sg>0 else -1)*1.3,lerp(-200,h[1]*.86,u));q.update(tk=2 if sg>0 else 1);q[sd]=H_;q['ar' if sg>0 else 'al']=0. if sg>0 else pi
            if n in('oma',): q['hr']=(lerp(100,110,u),lerp(-200,-330,u))
            if n=='berg' and u>0: q.update(hr=(210.,-150.-60*u))
            return q
        def go(c):
            z=.90+.30*sm(10,40,t);w=boun(t,30,1.,.9,.06);p=dict(STUTZ,hr=(104.,-250.),kr='faust',ar=None,hl=(-96.,-250.),kl='faust',yaw=.7 if t<14 else -.7 if t<24 else .7 if t<30 else 0.,px=.8 if t<14 else -.9 if t<24 else .9 if t<30 else .5*sin(t*.5),lid=(-.2,-.2),mouth='zu' if t<30 else 'zaehne',brow=(12.,12.),ang=-.5,stache=-1.+2*(t>=30),cap=(0.,0.,0.),tilt=.03*w)
            if t>=30: p.update(hl=(-180.,-420.),hr=(180.,-420.),kl='offen',kr='offen',al=-1.9,ar=-1.2,bl=-1,br=-1,pel=(0.,-232.),chest=(0.,-386.),head=(0.,-458.))
            tag_(c,(z,1200,lerp(520,600,sm(10,40,t))),None,0,0,0,(),None,t,[lambda c:gasse5(c,t+260,1.,(0.,0.),99,lambda n,i:'runter',p,stil=st_)])
            if t>=32: x,y=1140,470;[Pic(c,4.).group([(blob([(x+k*46,y-22+((t*4+k*30)%60),0),(x+k*46+9,y+4+((t*4+k*30)%60)),(x+k*46,y+14+((t*4+k*30)%60)),(x+k*46-9,y+4+((t*4+k*30)%60))]),'#BFE8F6')]) for k in(-1,0)]
        return board(go,'#F9B98A')
    T=t-46;vx=21.;X0=1450+vx*T;REN=[('nob',-190,7.,1.3),('kind',-330,6.5,1.),('kasten',-560,11.,1.),('hals',-760,13.,1.),('glas',-930,9.,1.),('wolke',-1130,7.,1.),('krake',-1390,10.,1.),('kakt',-1640,6.,1.),('berg',-1920,14.,1.),('oma',-2210,8.,1.),('bass',-2440,12.,1.)]
    def go(c):
        tag_(c,(.92,1050+15.6*T,560),None,0,0,0,(),None,t,vorn_=False)
        c.drawImage(pic_('stopp_t'),0,0,SMP)
        for n,dx,per,s in REN[::-1]:
            x=X0+dx+(4.*T if n!='bass' else 0)*.5+20*sin(T*.2+per);p=T/per+per;D=dict(kind=110,wolke=110,oma=90,kakt=100,kasten=190,berg=180).get(n,170);l=lauf5(p,D,64.);l={**l,'fl':l['fl'],'fr':l['fr']};q={**l,'px':.8,'lid':(.3,.3),'ang':.8 if n not in('oma','berg') else 0.,'mouth':'schrei' if n!='oma' else 'zu','J':1.,'lean':.16}
            if n in('hals','glas','kasten'): q.update(tk=2,hr=((150.,-430.+20*sin(T*.7+per)) if n!='kasten' else (290.,-440.+20*sin(T*.7))),ar=-.9,hl=(-120.,-260.+30*sin(T*.6)),kl='faust')
            if n in('kind','wolke'): q.update(tk=2,hr=(110.,-250.+10*sin(T*.8)),ar=-1.)
            if n=='hals': q.update(kopf=(170.,-560.),mitte=(40.,-470.),tilt=.35)
            if n=='krake': q.update(arme=[(150*cos(p*2*pi+k*pi/2)*1.,-50*max(0,sin(p*2*pi+k*pi/2))) for k in range(4)]+[(170,-330+20*sin(T)),(200,-240),(-170,-180),(-120,-60)])
            if n=='nob': q=dict(px=.9,lid=(0.,0.),mouth='grins',lean=.5,dy=-30*abs(sin(T*.5)),ears=.5)
            if n=='glas': q.update(wasser=.22*sin(T*.7))
            if n=='bass': q.update(lean=.10)
            boden(c,x,GA+4,100);mann(c,n,x,GA,S5_*s,1,t+int(per*7),**q);n!='nob' and staub(c,x-90,GA,(T%8)/8.,34,int(per)+T//8,'#F6E3C4','#CDA98C')
        p=dict(renn(t,22.,9.));p.update(chest=(p['chest'][0]-10,p['chest'][1]),hl=(-120.+30*sin(T*.8),-520.),kl='offen',hr=(150.,-560.+30*cos(T*.8)),kr='offen',br=-1,bl=-1,lid=(-.8,-.8),pr=.6,brow=(16.,16.),mouth='schrei',jaw=1.2,cap=(-6.,-16.-10*abs(sin(T*.7)),-.12));p.pop('al',None);p.pop('ar',None);boden(c,X0+90,GA+4,90);S(c,X0+90,GA,p,.98,1,t);staub(c,X0-20,GA,(T%7)/7.,34,T//7+30,'#F6E3C4','#CDA98C')
    return board(go,'#F9B98A')
# ================================================================== 14  breakfast (0-214)
SX,SY=2160.,742.
def tisch(c,t,auf=lambda k:1.):
    """what was in the case"""
    G=Pic(c,3.6);x,y=2262,746;a=auf(0)
    if a>.02: G.group([(R4(x-62,y-8,124,FLO-y),'#8A5638')],[(R4(x-70,y-10,30,300),'#5E3632'),(R4(x-8,y+50,16,14),'#F4C04A')]) if 0 else None
    # the case stands on its end, that's the table
    G.group([(rrect(x-44,y+10,88,FLO-y-14,10),'#8A5638')],[(R4(x-60,y,40,260),'#5E3632'),(R4(x-50,y+84,100,8),'#5E3632')]);G.group([(rrect(x+38,y+80,16,30,5),'#F4C04A')],lw=3.)
    if a>.02: w=70*a;G.group([(blob([(x-w,y+4,0),(x+w,y+4,0),(x+w+6,y+34),(x+w-10,y+44+4*sin(t*.2),0),(x+w*.4,y+30),(x,y+44),(x-w*.4,y+30),(x-w+10,y+44,0),(x-w-6,y+34)]),'#F6F1E6')],[(R4(x-90+k*36,y,16,60),'#E8505A') for k in range(5)])
    b=auf(1);b>.02 and (c.save(),c.translate(x-28,y+4),c.scale(b,b),G.group([(tube([(20,-22),(38,-30),(42,-40)],[5,4,4]),'#7ED6E8')]),G.group([(ell(0,-22,24,22),'#7ED6E8'),(ell(0,-46,7,6),'#F4C04A')],[(ell(-14,-14,20,26),'#4AA3D0')]),c.restore())
    b=auf(2);b>.02 and (c.save(),c.translate(x+42,y+4),c.scale(b,b),G.group([(ell(0,-3,20,4),'#F6F1E6')]),G.group([(blob([(-13,-6),(-12,-16),(0,-20),(12,-16),(13,-6)]),'#E0A04A')],[(tube([(-8,-18),(-2,-8)],[2,2]),'#A8702E'),(tube([(2,-20),(8,-8)],[2,2]),'#A8702E')]),c.restore())
    b=auf(3);b>.02 and (c.save(),c.translate(x+8,y+4),c.scale(b,b),G.line([(0,0),(0,-30)],3.6,'#4F8A4A',(1,1)),G.group([(ell(0+8*cos(k*1.257),-36+8*sin(k*1.257),6,6),'#F27AA8') for k in range(5)]+[(ell(0,-36,4,4),'#F4C04A')],lw=2.6),G.group([(blob([(-7,0,0),(-8,-12),(8,-12),(7,0,0)]),'#F6F1E6')]),c.restore())
def tasse5(c,x,y,s=1.,a=0.): G=Pic(c,3.4);c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);G.group([(tube([(12,-10),(20,-14),(16,-4),(10,-3)],[2.6,2.6,2.6]),'#F6F1E6')]);G.group([(blob([(-13,-18,0),(13,-18,0),(9,0,0),(-9,0,0)]),'#F6F1E6')],[(R4(-16,-11,40,5),'#E8505A')]);c.restore()
def s14(t):
    if 96<=t<132:                                                # they know each other
        T=t-96;wi=EASE['snap'](lin(14,17,T))*(1-EASE['snap'](lin(22,25,T)))
        def go(c): c.translate(960,110);c.scale(1.28,1.28);c.translate(-960,-150);scheibe(c,T,.9);Pic(c).fill(R4(-300,-300,2600,1080),'#F9B98A',.58);cockpit(c);vorn(c,dict(a=.04*sin(T*.3)));spiegel(c,dict(lid=(.45,.45),px=.55*sm(3,8,T),py=.35*sm(3,8,T),ang=-.25,low=.12+.16*sm(12,16,T),wink=wi))
        return board(go,'#F9B98A')
    A=lambda k:EASE['pop'](lin(26+k*9,32+k*9,t));heb=EASE['pop'](lin(134,140,t))*(1-EASE['soft'](lin(150,157,t))) if t>=132 else 0.;tr=EASE['soft'](lin(158,164,t));hop=60*EASE['fall'](1-lin(0,7,t));tas=t>=62
    q=dict(px=.6,py=.3 if t<62 else 0.,yaw=.4,koffer=False,hut=(0.,0.,0.),dy=0.,fl=(24.+6*sin(t*.2),20.,0.),fr=(58.+6*sin(t*.2+2),16.,0.),lid=(0.,0.) if t%53 not in(20,21) else (1.,1.),hl=(-20.,-40.),hr=(78.,-66.))
    if t<62 and t>=24: k=(t-26)%9;q.update(hr=(96.,-60.+16*(k<4)))
    if 62<=t<82: q.update(px=.5,py=.4,hr=(74.,-92.),tilt=.05)
    if 82<=t<96: q.update(px=.9,py=-.8,yaw=.7,hr=(78.,-78.))
    if t>=132: q.update(px=lerp(.0,.9,heb),py=-.8*heb,hr=(lerp(78,84,heb),lerp(-78,-150,heb)),yaw=.5)
    if t>=158: q.update(px=0.,py=.4,hr=(lerp(78,40,tr),lerp(-78,-104,tr)),lid=(1.,1.) if t>=164 else (.2,.2),yaw=.3)
    def go(c):
        k=1.82+.14*sm(0,96,t)+(.10*sm(132,200,t) if t>=132 else 0);cam=(k,2262,612)
        def lauf(c):                                             # outside, somebody runs
            if t<132: return
            T=t-128;c.save();c.clipPath(rrect(2170,232,440,318,22),doAntiAlias=True);x0=2650-8.2*T
            for n,dx,per in(('sch',0,9.),('nob',62,7.),('kind',112,6.5),('kasten',200,11.),('hals',290,13.),('wolke',370,7.),('berg',480,14.),('krake',600,10.)):
                x=x0+dx+0.;p=T/per+per;c.save();c.translate(x,700+8*sin(T*.7+per));c.scale(.40,.40)
                if n=='sch': pp=dict(renn(t,22.,9.));pp.update(hl=(-120.,-520.),kl='offen',hr=(150.,-560.+40*cos(T*.8)),kr='offen',br=-1,bl=-1,lid=(-.8,-.8),pr=.6,mouth='schrei');pp.pop('al',None);pp.pop('ar',None);schaffner(c,{**C0,**pp},9.,t=t)
                else:
                    q_={**lauf5(p,150.,64.),'px':.8,'lid':(.3,.3),'mouth':'schrei','lean':.12,'tk':2,'hr':(120.,-420.+30*sin(T*.7+per)) if n not in('kind','wolke') else (100.,-240.)}
                    if n=='nob': q_=dict(px=.9,mouth='grins',lean=.4,dy=-40*abs(sin(T*.5)),lid=(0.,0.))
                    W5[n](c,q_,9.,t=t)
                c.restore()
            c.restore();Pic(c).line([(2170,324),(2610,324)],7.,IT,(1,1),sm=False)
        def wer(c):
            tisch(c,t,A if t<96 else lambda k:1.);tas and t<62+3 and None
            c.save();c.translate(SX,SY-hop+2);c.scale(.62,.62);maulwurf(c,q,6.4,t);c.restore()
            if tas: h=(SX+(q['hr'][0]+12)*.62,SY+(q['hr'][1]+8)*.62);tasse5(c,h[0],h[1],1.,-26*tr);[Pic(c).line([(h[0]-3+4*j,h[1]-24),(h[0]+4*j+5*sin(t*.2+j),h[1]-40),(h[0]+4*j-3,h[1]-56)],3.4,'#FFFFFF',(.2,.2),a=.55) for j in(-1,1)]
            else: tasse5(c,2262,750,EASE['pop'](lin(56,61,t))) if t>=56 else None
        drin(c,t,cam,[lauf,wer],.55,tag=True,sway=lambda x:.08*sin(t*.09+x*.01))
        if t<8: [staub(c,SX+s_*60,SY+6,t/9.,24,s_+3) for s_ in(-1,1)]
        if t>=184: X,Y=SX+10,SY-70;u=EASE['soft'](lin(184,204,t));c.resetMatrix();X,Y=960+(X-2262)*k,540+(Y-612)*k;r=lerp(1500,0,u);p=skia.Path();p.addRect(skia.Rect.MakeWH(1920,1080));p.addPath(ell(X,Y,max(.1,r),max(.1,r)));p.setFillType(skia.PathFillType.kEvenOdd);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col('#0E0A1E')))
    return board(go)
SZ=[(s1,124),(s2,122),(s3,164),(s4,60),(s5,140),(s6,128),(s7,50),(s8,122),(s9,92),(s10,140),(s11,130),(s12,128),(s13,104),(s14,214)]
ST=np.cumsum([0]+[n for _,n in SZ]);N=int(ST[-1])
def frame(f): i=int(np.searchsorted(ST,f,'right')-1);return SZ[i][0](f-int(ST[i]))
if __name__=='__main__':
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}bus5_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'b5.txt','w').write(''.join(f"file 'bus5_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'b5.txt','-c','copy',OUT+'bus5.mp4'])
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
