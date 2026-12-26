"""weit5.py: "Wide open". python3 weit5.py 480 1:0 2:20 -> /tmp/fa.jpg; 'all' -> /home/claude/test/weit5.mp4
Whoever sees one has to do one too. At five to six in the morning, with a train coming"""
from ort5 import *
OUT='/home/claude/test/'
def bahn(T,*K):
    v=K[0][1]
    for a,b in zip(K,K[1:]):
        if T>=a[0]: u=EASE[b[2] if len(b)>2 else 'soft'](lin(a[0],b[0],T));v=tuple(lerp(p,q,u) for p,q in zip(a[1],b[1])) if isinstance(b[1],tuple) else lerp(a[1],b[1],u)
    return v
def ruckeln(t,*T,s=16.):
    v=[(math.exp(-(t-a)*.26),t-a) for a in T if t>=a]
    if not v: return (0.,0.)
    e,d=max(v);return (s*e*sin(d*2.5),s*e*cos(d*2.1)*.8)
def fi(c,S,t,z=1.,**k): S.draw(c,t,**{'wisch':.45,'lw':3.7/(max(.05,float(S.sc(t)))*z)**.86,**k})
def flach(c,cl,cd=None,t=0): c.clear(col(cl));cd and pinsel(c,-60,640,1980,600,cd,5);papier(c)
def striche5(c,x,y,d,r=90.,n=9,cl=TI,w=7.):
    if 0<=d<7: G=Pic(c);[G.line([polar((x,y),a,r*(.5+.16*d)),polar((x,y),a,r*(.85+.28*d))],w*(1-d/7.)+1.,cl,(.9,.3),sm=False) for a in [i*2*pi/n+.2 for i in range(n)]]
def hauch(c,x,y,T,a=0.,s=1.,n=3,cl='#E9E4D0'):
    """a bit of breath one can see. it's cold"""
    G=P5(c,2.6)
    for i in range(n):
        u=(T-i*4)/20.
        if 0<u<1: p=polar((x,y),a+.2*sin(i*2.),s*(20+120*u));G.group([(ell(p[0],p[1]-20*u*s,s*(10+16*u)*(1-u*.6),s*(8+13*u)*(1-u*.6)),cl)],lw=2.2*(1-u))
# where they are
LX,LY,LS=1000.,935.,1.38;KX,KY,KS=1335.,790.,1.15
MUEDE=dict(lo=(.46,.46),px=.2,py=.2)
HM=dict(al=((-156.,-150.),(-46.,-92.)),ar=((156.,-150.),(46.,-92.)),wl=-.1,wr=pi+.1,pl='flach',pr='flach')     # both hands in front of it
GAE=lambda M,**k:dict(M=M,mb=1.,lo=(1.,1.),an=-.7,mu=(0.,0.,0.,0.,0.),**k)
GL=lambda J,**k:{**dict(J=J,lo=(1.,1.),an=-.7,ti=-.36*J,nb=26.-30*J,ohr=.55*J,hd=(44.-10*J,-458.-34*J),js=.5*sin(J*3.)),**k}
# ================================================================== 1  five to six (0-136)
def s1(t):
    if t<54:                                                     # here
        def go(c):
            z=bahn(t,(0,1.),(54,1.34));KZ(c,z,lerp(960,1190,sm(0,54,t)),lerp(540,640,sm(0,54,t)));himmel5(c,t);mond5(c,430,220,96,t,lw=3.);berg(c,t,0.,still=1.,sch=16*sin(t*.09));pinsel(c,-200,815,2200,500,BO5,9);gleis(c,t=t);vorn(c);huette(c,1500,960,1.,t);schranke(c,1330,990,560.,1.,.8,sg=-1);eule(c,1330,870,.62,t,lo=(.3,.3));G=P5(c,3.);[G.group([(ell(1580+14*sin((t+i*17)*.09)+u*30,560-u*150,(10+14*u)*(1-u*.7),(9+12*u)*(1-u*.7)),'#8FA3A2')],lw=2.4*(1-u)) for i in range(4) for u in(((t+i*17)%68)/68.,)];papier(c)
        return board(go)
    if t<106:                                                    # him and him
        T=t-54;S=La([(0,dict(MUEDE,cu=-.1)),(20,dict(MUEDE,cu=-.1,lo=(1.,1.))),(24,dict(MUEDE,cu=-.1,lo=(.5,.46)),4),(36,dict(MUEDE,cu=-.1,px=.9,py=.9),3,'pop')],x=LX,y=LY,sc=LS)
        tr=dict(ar=((150.,-160.),(70.,-150.)),pr='griff',wr=pi+.4);V=Kr([(0,dict(MUEDE,ar=((150.,-90.),(104.,-70.)),pr='griff',wr=-1.2)),(8,dict(MUEDE,**tr,ti=-.12,lo=(1.,1.),M=.16,mb=.2,ms=.3),4,'pop'),(22,dict(MUEDE,ar=((150.,-110.),(100.,-96.)),pr='griff',wr=-2.6,lo=(.1,.1),py=.8,px=.6),4,'pop'),(30,dict(MUEDE,ar=((140.,-200.),(60.,-210.)),pr='griff',wr=2.4,ti=-.16,lo=(-.1,.3),py=-.9,px=.3,M=.35,mb=.35,ms=.2,zu=.0),4,'pop'),(44,dict(MUEDE,ar=((150.,-90.),(118.,-66.)),pr='griff',wr=-1.2,mu=(14.,0.,-8.,0.,14.),lo=(.55,.55)),4,'pop')],x=KX,y=KY,sc=KS)
        def go(c):
            z=bahn(T,(0,1.12),(52,1.3));KZ(c,z,bahn(T,(0,1080.),(52,1160.)),bahn(T,(0,520.),(52,540.)));wand(c,t,std=5.93,eule_=dict(lo=(.35,.35)),tassen=4);fi(c,S,T,z);q=V.at(T);fi(c,V,T,z);w=V.welt(T,tuple(q['ar'][1]));a=(.2 if T<8 else -1.7 if T<22 else .3 if T<30 else -2.6 if T<44 else .2);c.save();c.translate(w[0]-10,w[1]-6);c.rotate(math.degrees(a)*.9);G=P5(c,3.4/z);G.group([(blob([(-24,22,0),(-27,-22,0),(27,-22,0),(24,22,0)]),WS)],[(R4(-30,-30,20,60),'#C9C0A6')]);c.restore();fi(c,V,T,z,vl=0,muetze=1.) if 0 else None
            if 36<=T<44: v=(T-36)/8.;Pic(c).fill(ell(w[0]-26,w[1]+20+60*v*v,4,6),'#6A3F2A')
        return board(go)
    T=t-106                                                      # when it has to be up, and when it is
    tick=12;std=5.93+.0166*EASE['snap'](lin(tick,tick+4,T))
    def go(c): z=2.35+.004*T;KZ(c,z,bahn(T,(0,830.),(30,1290.,'soft'))+20,bahn(T,(0,200.),(30,176.)));wand(c,t,std=std)
    return board(go)
# ================================================================== 2  there's one coming (0-190)
def s2(t):
    if t<104:                                                    # he doesn't want to
        z0=bahn(t,(0,2.35),(24,2.5),(52,2.7),(62,2.4),(72,1.32,'snap'),(104,1.4));zi=dict(mu=(6.*sin(t*1.9),7.*sin(t*2.3+1),8.*sin(t*2.7+2),7.*sin(t*2.1+3),6.*sin(t*2.5+4)))
        V=Kr([(0,dict(MUEDE)),(9,lambda T:dict(MUEDE,lo=(.3,.3),mu=(3*sin(T*1.7),5*sin(T*2.1),6*sin(T*1.9+1),5*sin(T*2.3),3*sin(T*2.6)))),(17,dict(ae='leer',lo=(-.2,-.2),br_=12.,mu=(0.,-4.,-6.,-4.,0.)),2,'snap'),(24,dict(HM,ae='leer',lo=(-.2,-.2),br_=12.),3,'hau'),(30,lambda T:dict(HM,lo=(.1,.1),an=.7,backe=1.+.3*sin(T*1.8),px=0.,na=.3,sq=1.02)),(38,lambda T:dict(HM,ae='press',an=.8,backe=1.7+.3*sin(T*2.4),na=.6,sq=1.07),5),(50,dict(HM,ae='',lo=(.0,.0),pu=.6,an=-.5,backe=2.2,na=.9,sq=1.12),3,'pop'),(58,dict(HM,lo=(.8,.8),an=-.7,backe=.6,na=.9,M=.0),4),(62,GAE(.22,na=.8,al=((-170.,-110.),(-120.,-120.)),ar=((170.,-110.),(120.,-120.))),4),(68,GAE(1.22,na=.4,al=((-190.,-60.),(-210.,-20.)),ar=((190.,-60.),(210.,-20.)),wl=2.2,wr=.9,pl='offen',pr='offen'),7,'hau'),(88,GAE(.5,na=1.),5),(92,dict(M=.06,mb=1.,lo=(.9,.9),na=1.),3,'pop'),(95,dict(M=.2,mb=.5,lo=(.8,.8),na=1.),2),(97,dict(lo=(.7,.7),na=.8,mu=(-6.,3.,5.,3.,-6.)),2),(99,dict(M=.16,mb=.4,lo=(.7,.7),na=.6),2),(101,dict(lo=(.55,.55),na=.4,mu=(-8.,4.,6.,4.,-8.),px=-.2),2)],x=KX,y=KY,sc=KS,zwei=1)
        S=La([(0,dict(MUEDE,px=-.2)),(72,dict(MUEDE,px=.95,py=.7,lo=(.3,.3)),3,'snap')],x=LX,y=LY,sc=LS)
        def go(c):
            sh=(3*sin(t*2.9),2*cos(t*2.6)) if 38<=t<58 or 74<=t<86 else (0.,0.);KZ(c,z0,bahn(t,(0,KX-6),(62,KX),(72,KX-70,'snap'),(104,KX-90))+sh[0],bahn(t,(0,KY-140.),(62,KY-140.),(72,KY-262.,'snap'),(104,KY-270.))+sh[1]);wand(c,t+136,std=5.95,eule_=dict(lo=(.35,.35)));fi(c,S,t,z0);fi(c,V,t,z0);t>=74 and hauch(c,KX,KY-330,t-76,-pi/2,1.3,4)
        return board(go)
    T=t-104                                                      # and he shouldn't have looked
    A=dict(al=((-70.,-330.),(-20.,-460.)),ar=((90.,-330.),(70.,-470.)),wl=-1.2,wr=-1.8,vl=1)
    S=La([(0,dict(MUEDE,px=.95,py=.8,lo=(.3,.3),cu=-.2)),(5,dict(px=.95,py=.8,lo=(-.1,-.1),br_=8.,ohr=-.3,li=.3),2,'snap'),(12,dict(px=-.9,py=-.3,lo=(-.1,-.1),br_=8.,ti=-.12,hd=(8.,-466.),nb=-8.,li=.4),3,'snap'),(18,dict(A,ae='press',za=.7,ti=.05,hd=(30.,-446.),schuett=1.),3,'hau'),(30,dict(A,ae='zwinker',lo=(.1,.1),px=.95,py=.7,za=.0,li=.5,ti=.10,hd=(40.,-446.)),3,'pop'),(37,dict(A,lo=(-.2,-.2),ae='leer',br_=12.,ti=.0,hd=(30.,-456.),J=.1),2,'snap'),(42,lambda T:dict(lo=(.4,.4),an=-.6,za=.8,ti=-.1+.03*sin(T*2.4),hd=(40.+3*sin(T*2.9),-470.),nb=10.,na=.3,al=((-80.,-260.),(-100.,-190.)),ar=((84.,-260.),(104.,-190.)),pl='faust',pr='faust'),4),(54,GL(.3,na=.6),4),(59,GL(1.4,na=.5,hd=(10.,-540.),nb=-34.,ti=-.62,al=((-100.,-290.),(-150.,-330.)),wl=-2.6,pl='offen',ar=((110.,-290.),(160.,-330.)),wr=-.5,pr='offen'),7,'hau'),(76,GL(.35,na=1.),5),(81,dict(MUEDE,J=.1,zu=.2,na=.9,lo=(.7,.7)),3,'pop'),(84,dict(MUEDE,cu=.5,na=.6,lo=(.6,.6),px=.8,py=.6),2)],x=LX,y=LY,sc=LS,zwei=1)
    V=Kr([(0,dict(lo=(.5,.5),na=.3,mu=(-8.,4.,6.,4.,-8.),px=-.3)),(40,dict(lo=(.3,.3),px=-.9,py=-.9,mu=(4.,0.,-2.,0.,4.))),(60,dict(lo=(-.1,-.1),px=-.7,py=-1.,br_=9.,mu=(4.,-2.,-4.,-2.,4.)),2,'snap'),(76,dict(ae='leer',lo=(-.2,-.2),br_=13.,mu=(8.,-2.,-6.,-2.,8.)),2,'snap')],x=KX,y=KY,sc=KS)
    z=bahn(T,(0,2.0),(40,2.2),(56,2.0),(62,1.3,'snap'),(86,1.36))
    def go(c): sh=(3*sin(t*2.9),2*cos(t*2.6)) if 62<=T<74 else (0.,0.);KZ(c,z,bahn(T,(0,LX+90),(56,LX+80),(62,LX+150,'snap'),(86,LX+160))+sh[0],bahn(T,(0,330.),(56,340.),(62,470.,'snap'),(86,480.))+sh[1]);wand(c,t+136,std=5.95,eule_=dict(lo=(.1,.1),px=.9));fi(c,V,T,z);fi(c,S,T,z,**(dict(muetze=1.)));T>=64 and hauch(c,LX+130,250,T-66,-1.2,1.3,4)
    return board(go)
# ================================================================== 3  him, him, him, him (0-138)
def s3(t):
    L=[(13,'k1'),(13,'l1'),(12,'k2'),(12,'l2'),(8,'k3'),(8,'l3'),(6,'k4'),(6,'l4')];a=0
    for d,n in L:
        if t<a+d: break
        a+=d
    else: n=None
    if n:
        T=t-a
        def go(c):
            if n[0]=='k':
                flach(c,*{'k1':('#5A7A74','#4E6C67'),'k2':('#8A5A48','#7C4F40'),'k3':('#4C6474','#425866'),'k4':('#9A7A3E','#8A6C36')}[n]);sc=2.5;q={'k1':[(0,dict(ae='leer',lo=(-.2,-.2),br_=12.,mu=(8.,-2.,-6.,-2.,8.))),(4,GAE(.3,na=.3),3),(7,GAE(1.05,na=.3),5,'hau')],
                 'k2':[(0,dict(al=((-160.,-250.),(-60.,-236.)),ar=((160.,-250.),(60.,-236.)),wl=.4,wr=pi-.4,za=1.,ae='press',an=.8)),(4,lambda T_:GAE(.35+.05*sin(T_*3),al=((-170.,-300.),(-60.,-290.)),ar=((170.,-300.),(60.,-290.)),wl=.4,wr=pi-.4),3),(7,GAE(1.1,al=((-180.,-440.),(-70.,-450.)),ar=((180.,-440.),(70.,-450.)),wl=.4,wr=pi-.4),4,'hau')],
                 'k3':[(0,dict(lo=(.2,.2),an=.7,mu=(10.,-6.,8.,-6.,10.),px=-.8)),(2,GAE(1.15,na=.8),4,'hau')],'k4':[(0,GAE(.4)),(1,GAE(1.25,ti=.2,na=1.),3,'hau')]}[n];V=Kr(q,x=960.,y=960.,sc=sc if n!='k2' else 2.1,zwei=1);fi(c,V,T)
            else:
                flach(c,*{'l1':('#7E6A52','#705D48'),'l2':('#46626E','#3C5560'),'l3':('#8E4F44','#7E453B'),'l4':('#5E7A58','#536C4E')}[n]);q={'l1':[(0,dict(lo=(-.1,-.1),br_=10.,li=.5,px=.9,py=.5)),(4,GL(.35),3),(7,GL(1.3,na=.3),5,'hau')],
                 'l2':[(0,dict(ohr=1.7,ae='press',za=1.,an=.7,ti=.15)),(5,lambda T_:dict(ohr=1.7,ae='press',J=.2+.05*sin(T_*3),an=.7,ti=.05)),(7,GL(1.3,ohr=1.2,hd=(20.,-500.)),4,'hau')],
                 'l3':[(0,dict(lo=(.1,.1),cu=-1.,an=-.8,px=.9)),(2,GL(1.4,na=.8,ti=-.7,nb=-30.),4,'hau')],'l4':[(0,GL(.5)),(1,GL(1.4,na=1.,ti=-.3,nb=40.),3,'hau')]}[n];S=La(q,x=800.,y=2070.,sc=3.15,zwei=1);fi(c,S,T)
        return board(go)
    T=t-a                                                        # one just mustn't look
    S=La([(0,dict(GL(.6),hd=(-10.,-470.))),(6,dict(lo=(.2,.2),za=.8,an=.4,px=-.9,ti=-.05,hd=(4.,-470.),nb=-18.,al=((-60.,-230.),(20.,-236.)),pl='faust',wl=0.,vl=1,ar=((66.,-236.),(-6.,-226.)),pr='faust',wr=pi),4,'pop'),(26,dict(lo=(.35,.35),cu=-.2,px=-.5,ti=-.05,hd=(4.,-466.),nb=-18.,al=((-60.,-230.),(20.,-236.)),pl='faust',wl=0.,vl=1,ar=((66.,-236.),(-6.,-226.)),pr='faust',wr=pi),6),(40,dict(lo=(.4,.4),cu=.6,px=-.5,ti=-.02,hd=(6.,-460.),nb=-16.,al=((-60.,-230.),(20.,-236.)),pl='faust',wl=0.,vl=1,ar=((66.,-236.),(-6.,-226.)),pr='faust',wr=pi),4,'pop')],x=1080.,y=LY,sc=LS,face=-1)
    V=Kr([(0,GAE(.4)),(5,dict(lo=(.2,.2),za=.7,an=.4,px=.9,al=((-150.,-70.),(-20.,-66.)),wl=0.,pl='faust',ar=((150.,-70.),(20.,-50.)),wr=pi,pr='faust'),4,'pop'),(24,dict(lo=(.35,.35),px=.6,mu=(4.,0.,0.,0.,4.),al=((-150.,-70.),(-20.,-66.)),wl=0.,pl='faust',ar=((150.,-70.),(20.,-50.)),wr=pi,pr='faust'),6),(38,dict(lo=(.4,.4),px=.6,mu=(-10.,4.,6.,4.,-10.),al=((-150.,-70.),(-20.,-66.)),wl=0.,pl='faust',ar=((150.,-70.),(20.,-50.)),wr=pi,pr='faust'),4,'pop')],x=KX+20,y=KY,sc=KS)
    z=1.32+.002*T
    def go(c): KZ(c,z,bahn(T,(0,1190.),(44,1190.),(60,900.)),520);wand(c,t+326,std=5.97,eule_=dict(lo=(-.15,-.15),px=.9,py=.1,pu=1.) if 0 else dict(lo=(-.15,-.15),px=.9));fi(c,S,T,z);fi(c,V,T,z);T<9 and [Pic(c).fill(ell(x+20*T*sg,y-8*T,5,8),'#BFE3EE') for x,y in((1100,330),(KX,620)) for sg in(-1,1)]
    return board(go)

# ------------------------------------------------------------------ the five to six... the six o'clock
ZR,ZRD='#8E3A36','#64282C'
def gast(c,x,y,s,i,M=0.,t=0,lw=3.):
    """who's on it. they're all asleep, more or less"""
    c.save();c.translate(x,y+3*sin(t*.12+i*2));c.scale(s,s);G=P5(c,lw/s**.8);cl,cd=(('#C98F6A','#9A6548'),('#8F9BB0','#66728A'),('#D8C08A','#AE945E'),('#A9756E','#7E524E'),('#7FA08E','#587868'))[i%5];h=34*M
    if i%5==0: [G.group([(ell(sg*40,-92-h,17,19),cl)],[(ell(sg*40,-88-h,8,9),cd)]) for sg in(-1,1)]
    if i%5==1: [G.group([(blob([(sg*14,-84-h,0),(sg*20,-150-h),(sg*34,-172-h),(sg*42,-140-h),(sg*36,-80-h,0)]),cl)],[(tube([(sg*27,-88-h),(sg*30,-150-h)],[6,5]),'#D9A0A0')]) for sg in(-1,1)]
    if i%5==3: [G.group([(blob([(sg*18,-88-h,0),(sg*44,-128-h,0),(sg*50,-76-h,0)]),cl)]) for sg in(-1,1)]
    G.group([(blob([(-60,60,0),(-52,-10),(-58,-50),(-46,-92-h),(0,-108-h),(46,-92-h),(58,-50),(52,-10),(60,60,0)]),cl)],[(blob([(-80,80,0),(-80,-140-h,0),(-22,-140-h,0),(-32,-40),(-24,80,0)]),cd)])
    if i%5==4: G.group([(blob([(-20,-98-h),(-40,-130-h),(-8,-126-h),(4,-146-h),(14,-124-h),(36,-128-h),(22,-98-h)]),cd)])
    [G.line([(sg*24-11,-62-h*.8),(sg*24,-56-h*.8),(sg*24+11,-62-h*.8)],3.6/s**.8) for sg in(-1,1)]
    if i%5==2: G.group([(blob([(-12,-52-h*.6),(16,-52-h*.6),(66,-22-h*.4),(70,-8-h*.3),(58,-6-h*.3),(4,-30-h*.3)]),cl)])
    if M>.05: G.group([(ell(0,-28+6*M,8+16*M,6+30*M),MA)],[(ell(0,-10+24*M,14*M,10*M),ZU)])
    else: G.line([(-11,-30),(0,-27),(12,-31)],3.4/s**.8)
    if i%5==1: G.fill(ell(0,-44-h*.4,5,3.6),TI)
    c.restore()
def wagen(c,x,y,t,s=1.,L=900.,M=lambda i:0.,i0=0,lw=3.4,lok=0):
    """seen from the side. x: its left end"""
    c.save();c.translate(x,y);c.scale(s,s);G=P5(c,lw);[G.group([(ell(u,18,44,44),'#4C5558')],[(ell(u,18,18,18),'#8D968F')]) for u in(120,240,L-240,L-120)]
    G.group([(R4(20,-40,L-40,44),'#2C3338')]);F=blob([(0,-30,0),(0,-330),(24,-366,0),(L-24,-366,0),(L,-330),(L,-30,0)]) if not lok else blob([(40,-30,0),(-30,-110),(4,-250),(110,-360,0),(L-24,-366,0),(L,-330),(L,-30,0)]);G.group([(F,ZR)],[(R4(-60,-100,L+80,90),ZRD),(R4(-60,-118,L+80,16),WS)])
    n=int((L-120)//190)
    for i in range(n):
        u=80+i*190+(130 if lok else 0)
        if u+130>L-20: break
        W=rrect(u,-318,134,160,14);G.group([(W,LI5)],[(poly([(u,-158),(u,-230),(u+100,-318),(u+134,-318),(u+134,-300)]),'#F7DC96')]);G.clip(W,lambda:gast(c,u+67,-150,.84,i+i0,M(i+i0),t))
    if lok: W=blob([(30,-210,0),(120,-330,0),(180,-330,0),(180,-210,0)]);G.group([(W,'#26343C')],[(poly([(80,-330),(120,-330),(70,-210),(30,-210)]),'#4A616A')]);G.group([(ell(6,-140,20,22),'#FBEFC0')])
    c.restore()
def zug_hinten(c,x,y,s,lw=3.4,wackel=0.):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(wackel);G=P5(c,lw/s**.8);G.group([(R4(-120,-40,240,34),'#2C3338')]);G.group([(blob([(-150,-30,0),(-154,-260),(-120,-320,0),(120,-320,0),(154,-260),(150,-30,0)]),ZR)],[(R4(-170,-110,340,90),ZRD),(blob([(-170,-20,0),(-170,-340,0),(-100,-340,0),(-112,-20,0)]),ZRD)]);G.group([(R4(-44,-250,88,214),ZRD)]);[G.group([(rrect(sg*88-32,-262,64,84,8),LI5)]) for sg in(-1,1)];G.group([(rrect(-28,-238,56,70,6),LI5)]);[G.group([(ell(sg*112,-74,15,15),'#F26A4E')]) for sg in(-1,1)];c.restore()
def lok_vorn(c,x,y,s,lw=3.4,wackel=0.,M=0.,t=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(wackel);G=P5(c,lw/s**.8);G.group([(poly([(-150,-20),(150,-20),(120,20),(-120,20)]),'#2C3338')]);G.group([(blob([(-156,-20,0),(-166,-150),(-140,-290),(-80,-340,0),(80,-340,0),(140,-290),(166,-150),(156,-20,0)]),ZR)],[(R4(-190,-110,380,100),ZRD),(blob([(-190,-10,0),(-190,-360,0),(-90,-360,0),(-116,-10,0)]),ZRD)]);G.fill(R4(-160,-126,320,14),WS);W=blob([(-124,-180,0),(-106,-290),(-70,-316,0),(70,-316,0),(106,-290),(124,-180,0)]);G.group([(W,LI5)]);G.clip(W,lambda:gast(c,0,-186,1.,0,M,t));G.line([(0,-316),(0,-180)],4./s**.8,sm=False) if 0 else None;G.group([(ell(0,-70,34,34),'#FBEFC0')],[(ell(-8,-62,30,30),LI5)]);[G.group([(ell(sg*112,-64,18,18),'#FBEFC0')]) for sg in(-1,1)];c.restore()
# ================================================================== 4  who else was looking (0-176)
def s4(t):
    if t<56:                                                     # he was
        z=bahn(t,(0,2.2),(20,2.9),(40,3.2),(56,2.6));T=t;M=bahn(T,(14,0.),(20,.25),(24,.18),(28,1.1,'hau'),(40,1.),(46,.0));lo=bahn(T,(0,-.15),(10,-.15),(16,.5),(24,1.),(44,1.),(50,.5));dr=0
        q=dict(M=max(0.,M),lo=(lo,lo),px=.9 if T<12 else 0.,sq=1.+.06*sin(T*2.2)*(14<T<28),ae='leer' if 5<=T<12 else '')
        def go(c): KZ(c,z,bahn(t,(0,600.),(20,500.),(46,480.),(56,470.)),bahn(t,(0,730.),(46,700.),(56,560.,'fall' if 'fall' in EASE else 'in')));wand(c,t+464,std=5.975,eule_=q,still=1.);T>=30 and hauch(c,490,650,T-31,-.8,.7,3);T>=48 and None
        return board(go)
    if t<132:                                                    # and he's got a big one
        T=t-56;M=bahn(T,(22,0.),(28,.22),(32,.14),(35,.25),(42,1.25,'hau'),(58,1.15),(64,.0));lo=bahn(T,(6,1.),(10,.5,'pop'),(14,.1,'pop'),(26,.3),(34,1.),(62,1.),(70,.6));py=bahn(T,(0,0.),(12,.9));weg=sm(38,58,T)
        def go(c):
            sh=(4*sin(T*2.9),3*cos(T*2.4)) if 40<=T<58 else (0.,0.);u=EASE['soft'](lin(0,9,T));c.save();c.translate(*sh);c.translate(0,lerp(-520,0,u)*0+lerp(900,0,u) if T<9 else 0);himmel5(c,t,weg=weg,ziel=(960,560),hz=1300)
            [wolke(c,lerp(x0+T*1.6*(1 if i%2 else -1),900,weg),lerp(y,560,weg),w_*(1-weg*.93),lerp(60,14,weg),'#5C7E84',.9,31+i) for i,(x0,y,w_) in enumerate(((100,300,520),(1350,500,480),(200,860,480),(1300,900,420)))] if weg<.97 else None
            mond5(c,960,470,bahn(T,(0,250.),(40,270.),(44,300.),(76,290.)),t,max(0.,M),(lo,lo),px=-.3*(T>12),py=py,lw=4.4,cu=.6 if T>64 else 0.,ae='press' if 28<=T<33 else '')
            if T>=66: k=T-66;x,y=1040+k*16,560-k*22+k*k*2.;Pic(c).fill(poly([polar((x,y),i*pi/5+k*.3,(22 if i%2==0 else 9)) for i in range(10)]),'#F3EBCB')
            c.restore();papier(c)
        return board(go)
    T=t-132                                                      # from down here
    zug_=bahn(T,(0,.6),(16,1.),(26,.0));S=La([(0,dict(lo=(-.1,-.1),py=-1.,px=.2,J=.3,ti=-.45,hd=(20.,-466.),nb=-10.,ohr=-.4,br_=9.)),(27,dict(lo=(.2,.2),py=-1.,px=.2,J=.0,cu=-.4,ti=-.40,hd=(20.,-460.),nb=-6.)),(34,dict(lo=(-.1,-.1),ae='',px=.9,py=.0,J=0.,ohr=-.8,br_=8.,hd=(40.,-470.)),2,'snap')],x=LX,y=LY,sc=LS);V=Kr([(0,dict(lo=(-.2,-.2),py=-1.,br_=10.,M=.35,mb=.4,ti=-.06)),(27,dict(lo=(.1,.1),py=-1.,mu=(6.,0.,-4.,0.,6.))),(34,dict(lo=(-.2,-.2),px=-.6,py=-.2,br_=10.,mu=(8.,-2.,-6.,-2.,8.)),2,'snap')],x=KX,y=KY,sc=KS)
    def go(c):
        z=1.5;KZ(c,z,LX+170,500);wand(c,t+464,std=5.985,eule_=dict(lo=(1.,1.)),tassen=4,lampe=1.-.5*zug_*(T<26));q=S.at(T);fi(c,S,T,z,muetze=0.,schuett=-1.2*zug_);v=V.at(T);fi(c,V,T,z,muetze=0.)
        for (x,y,d) in((LX+40*LS,LY-(568+90*zug_+6*sin(T*1.7)*zug_)*LS,0.),(KX+4,KY-(200+100*zug_+6*sin(T*1.5)*zug_)*KS,1.)): c.save();c.translate(x,y);c.scale(1.36,1.36);c.rotate(-10+16*zug_*sin(T*.9+d));G=P5(c,2.4);G.group([(blob([(-34,4,0),(-36,-26),(-28,-34,0),(30,-34,0),(36,-24),(34,4,0)]),UN)],[(poly([(-50,10),(-50,-50),(-14,-50),(-18,10)]),UND),(R4(-50,-8,120,12),KN)]);G.group([(blob([(8,2,0),(54,0),(66,10,0),(36,12),(6,10,0)]),HO5)]);c.restore()
        if T<26: G=Pic(c);[G.line([(x,560-((T*26+i*90)%700)),(x+4,480-((T*26+i*90)%700))],4.,'#E9E4D0',(.2,1),.5,sm=False) for i in range(12) for x in(700+i*97,)]
    return board(go)
# ================================================================== 5  six o'clock (0-206)
STRAMM=dict(lo=(.1,.1),px=.6,an=.4,hd=(34.,-474.),nb=8.,al=((-52.,-250.),(-50.,-170.)),ar=((132.,-420.),(104.,-556.)),pr='flach',wr=-2.75,cu=.2)
def s5(t):
    if t<30:                                                     # it has to come down
        T=t;K=T*.9;S=La([(0,dict(lo=(-.1,-.1),px=.9,ohr=-.8,br_=8.,hd=(40.,-470.))),(6,STRAMM,4,'hau')],x=1240.,y=LY,sc=LS)
        def dreh(T_): a=T_*.9;return dict(lo=(.1,.1),an=.6,za=.8,px=.6,al=((40.,-190.),(150.+50*cos(a),-196.+50*sin(a))),pl='griff',wl=0.,ar=((150.,-160.),(176.+50*cos(a),-180.+50*sin(a))),pr='griff',wr=0.,ro=.10*sin(a),sq=1.+.06*sin(a),lo_=0)
        V=Kr([(0,dreh)],x=1580.,y=905.,sc=KS,zwei=1)
        def go(c): z=1.25;KZ(c,z,lerp(1180,860,sm(12,30,T)),560);wand(c,t+640,std=6.,rad=K,schr=1.-sm(2,24,T),eule_=dict(lo=(1.,1.)),tassen=4);fi(c,S,T,z);fi(c,V,T,z);T>=20 and None
        return board(go)
    if t<78:                                                     # there it goes
        T=t-30;X=1980-T*92.;S=La([(0,STRAMM)],x=860.,y=LY,sc=LS);V=Kr([(0,dict(lo=(.1,.1),an=.4,px=-.5,mu=(-4.,0.,0.,0.,-4.),ar=((150.,-160.),(70.,-240.)),pr='flach',wr=-2.6))],x=1260.,y=935.,sc=KS)
        def go(c):
            z=1.02+.001*T;KZ(c,z,960,540);wand(c,t+640,std=6.,schr=0.,eule_=dict(lo=(1.,1.)),tassen=4);fi(c,S,T,z);fi(c,V,T,z);nah=1.55;[wagen(c,X+x,1150,t,nah,L,lambda i:0.,i0,3.4,lok) for x,L,i0,lok in((0,900.,0,1),(1410,900.,3,0),(2820,900.,6,0))] if X+4300>-100 else None;G=Pic(c);[G.line([(200+i*330+((T*150)%330),960+(i%3)*30),(420+i*330+((T*150)%330),960+(i%3)*30)],5.,WS,(.1,1),.5,sm=False) for i in range(6)] if X+4200>0 else None
        return board(go)
    if t<154:                                                    # and in it goes. or
        T=t-78;ex=30;zs=lambda T:lerp(1.7,.30,min(1.,(T/44.))**.6);P=lambda T:(lerp(620,1000,min(1.,(T/44.))**.42),lerp(1180,832,min(1.,(T/44.))**.42));M=bahn(T,(20,0.),(26,.14),(30,.08),(33,.2),(42,1.12,'hau'),(50,1.1),(54,.0,'in'));lo=bahn(T,(8,1.),(14,.45,'pop'),(22,.4),(34,1.),(60,1.),(66,.75));zu=1. if T>=54 else 0.;st=1. if T<7 else 0.
        def go(c):
            sh=ruckeln(T,54,s=16.) if T>=50 else (3*sin(T*2.8),3*cos(T*2.5)) if 40<=T<54 else (0,0);z=bahn(T,(0,1.),(76,1.12));KZ(c,z,960+40*sm(0,60,T)+sh[0],540-20*sm(0,60,T)+sh[1]);himmel5(c,t);mond5(c,430,220,96,t,lo=(.6,.6),lw=3.,cu=.6);berg(c,t,max(0.,M),(lo,lo),px=-.6 if T<26 else 0.,py=-.5 if T<24 else .3,still=st,zu=zu,sch=16*sin(t*.09),cu=.5 if T>64 else 0.,an=-.3 if T>=34 else 0.,s=1.+(.03*sin((T-54)*1.3)*math.exp(-(T-54)*.12) if T>=54 else 0.))
            pinsel(c,-200,815,2200,500,BO5,9);gleis(c,t=t);T<52 and zug_hinten(c,*P(T),zs(T)*(1.-.6*lin(46,52,T)),wackel=1.5*sin(T*1.4));vorn(c);huette(c,1500,960,1.,t);schranke(c,1330,990,560.,0.,.8,sg=-1);eule(c,1330,870,.62,t,lo=(1.,1.))
            if 57<=T: G=P5(c,3.);[G.group([(tube([polar((1010+(i-1)*14,60-((T-58-i*4)*7)),k*pi/10,(26+(T-58-i*4)*3)) for k in range(21)],[max(1.,9-(T-58-i*4)*.35)]*21,False),'#C9D2C8')],lw=2.6) for i in range(3) if 0<=T-58-i*4<24]
            papier(c)
        return board(go)
    T=t-154                                                      # that wasn't
    n=0 if T<20 else 1 if T<38 else 2
    def go(c):
        if n<2: flach(c,'#3F5A66','#354E59');u=T-(0,20)[n]
        if n==0: S=La([(0,dict(STRAMM,lo=(.1,.1),al=((-52.,-250.),(-50.,-170.)),ar=((66.,-252.),(62.,-178.)),wr=1.5,pr='offen')),(5,dict(STRAMM,ae='leer',lo=(-.2,-.2),br_=8.,al=((-52.,-250.),(-50.,-170.)),ar=((66.,-252.),(62.,-178.)),wr=1.5,pr='offen')),(9,dict(STRAMM,ae='leer',lo=(-.2,-.2),br_=16.,J=.55,ohr=-.9,li=.4,al=((-52.,-250.),(-50.,-170.)),ar=((66.,-252.),(62.,-178.)),wr=1.5,pr='offen'),2,'hau'),(15,dict(STRAMM,ae='leer',lo=(-.2,-.2),br_=16.,J=.75,ohr=-1.1,al=((-52.,-250.),(-50.,-170.)),ar=((66.,-252.),(62.,-178.)),wr=1.5,pr='offen'),3,'pop')],x=780.,y=2040.,sc=3.1,zwei=1);fi(c,S,u)
        elif n==1: V=Kr([(0,dict(lo=(.1,.1),an=.3,px=-.4)),(4,dict(ae='leer',lo=(-.2,-.2),br_=12.)),(8,dict(ae='leer',lo=(-.2,-.2),br_=20.,M=.95,mb=.55),2,'hau')],x=960.,y=960.,sc=2.5,zwei=1);fi(c,V,u)
        else:
            u=T-38;z=1.45;KZ(c,z,1080,560);wand(c,t+640,std=6.,schr=0.,eule_=dict(lo=(1.,1.)),still=0.,zu=1.,blo=(.75,.75));a=u<4
            S=La([(0,dict(STRAMM,ae='leer',lo=(-.2,-.2),J=.5,br_=14.,al=((-52.,-250.),(-50.,-170.)),ar=((66.,-252.),(62.,-178.)),wr=1.5,pr='offen')),(3,dict(lo=(-.1,-.1),px=.95,py=.6,J=.25,br_=10.,al=((-60.,-250.),(-50.,-178.)))),(9,dict(lo=(-.1,-.1),px=0.,ya=.0,py=.1,J=0.,li=.4,br_=10.),2,'snap')],x=930.,y=LY,sc=LS,zwei=1);V=Kr([(0,dict(ae='leer',lo=(-.2,-.2),br_=16.,M=.6,mb=.5)),(3,dict(lo=(-.1,-.1),px=-.9,py=-.7,br_=10.,M=.2,mb=.3)),(9,dict(lo=(-.1,-.1),px=0.,py=.1,br_=10.,mu=(10.,0.,-6.,0.,10.)),2,'snap')],x=1260.,y=LY,sc=KS,zwei=1);fi(c,S,u,z);fi(c,V,u,z)
    return board(go)

# ================================================================== 6  nobody can do it when he has to (0-194)
def davor(c,t,s=1.9,x=960.,y=1000.,hell=0.,papier_=1,zug_=None,**k):
    """right in front of his mouth"""
    himmel5(c,t,hell);berg(c,t,x=x,y=y,s=s,lw=3.4/s**.8,hell=hell,**k);bo=mixc('#35494A','#7E7A5C',hell);pinsel(c,-100,y-12,2020,500,bo,23);gleis(c,x=x,y=y+4,bis=1160,b0=74.*s/1.9,b1=300.,x1=x-60,t=t);zug_ and zug_()
def rennt5(T,wer='l'):
    a=T*1.05
    if wer=='l': return dict(lo=(0.,0.),px=.4,py=-.6,J=.12,hd=(62.,-440.+8*sin(2*a)),nb=30.,ti=.06,sp=((0.,-162.-8*abs(sin(a))),(6.,-210.),(20.,-270.),(34.,-308.)),ll=((-10.+44*sin(a),-88.),(-20.+76*sin(a),-8.-46*max(0,cos(a)))),lr=((10.-44*sin(a),-88.),(20.-76*sin(a),-8.-46*max(0,-cos(a)))),fl=.5*max(0,-sin(a)),fr=.5*max(0,sin(a)),al=((-60.-30*sin(a),-250.),(-30.-70*sin(a),-190.)),ar=((70.+30*sin(a),-250.),(60.+70*sin(a),-190.)))
    h=max(0.,sin(T*.55))*60;return dict(lo=(0.,0.),py=-.5,mu=(6.,0.,-4.,0.,6.),hd=(0.,-104.-h),ll=((-130.,-60.-h*.7),(-120.-.4*h,-6.-h*.6)),lr=((130.,-60.-h*.7),(120.+.4*h,-6.-h*.6)),sq=1.+.10*sin(T*.55*2),al=((-160.,-90.-h),(-170.,-40.-h)),ar=((160.,-90.-h),(170.,-40.-h)))
def s6(t):
    if t<56:                                                     # hello
        T=t;an=16;kl=(34,38,42);A=bahn(T,(45,1.),(48,.35,'pop'),(54,.45));S=La([(0,lambda T:rennt5(T)),(an,dict(lo=(-.1,-.1),py=-1.,px=-.4,ti=-.25,hd=(24.,-466.),nb=-6.,li=.4)),(24,dict(lo=(.4,1.),px=-.6,cu=-.2,hd=(92.,-410.),nb=30.,ti=.0,ohr=.8,sp=((0.,-168.),(4.,-214.),(26.,-268.),(44.,-304.)),ar=((90.,-270.),(120.,-330.)),pr='offen',wr=-.6)),(46,dict(ae='',lo=(-.2,-.2),py=-1.,px=.2,br_=10.,J=.2,ti=-.2,hd=(30.,-466.),nb=-4.),2,'snap')],x=lambda T:bahn(T,(0,1900.),(an,1330.,'linear') if 'linear' in EASE else (an,1330.),(22,1330.),(26,1270.)),y=1040.,sc=.80,face=lambda T:-1,zwei=1)
        V=Kr([(0,lambda T:rennt5(T,'k')),(an,dict(lo=(-.1,-.1),py=-1.,mu=(6.,0.,-4.,0.,6.)))]+[x for k in kl for x in((k-2,dict(lo=(.1,.1),py=-.4,an=.3,ar=((150.,-170.),(110.,-220.)),pr='faust',wr=-1.6),2),(k,dict(lo=(.1,.1),py=-.4,an=.3,ar=((150.,-150.),(90.,-180.)),pr='faust',wr=-1.9),1))]+[(46,dict(ae='leer',lo=(-.2,-.2),py=-.9,br_=14.,M=.3,mb=.2),2,'snap')],x=lambda T:bahn(T,(0,2300.),(an+4,690.+0*T),) if 0 else bahn(T,(0,2160.),(an+6,820.)),y=1050.,sc=.72,zwei=1)
        def go(c): z=1.;davor(c,t,lo=(1.,A) if T>=45 else (1.,1.),zu=1.,cu=.3,px=.35 if T>=45 else 0.,py=.95);fi(c,V,T);fi(c,S,T);[striche5(c,830,850,T-k,60.,7,WS,6.) for k in kl];papier(c)
        return board(go)
    if t<86:                                                     # wait. if that's how it works
        T=t-56;S=La([(0,dict(lo=(.2,.2),px=.6,cu=-.2)),(6,dict(lo=(.3,.1),px=.3,py=-.9,li=.5,js=.6,ar=((90.,-300.),(116.,-400.)),pr='zeig',wr=-2.4),4,'pop'),(14,dict(lo=(-.1,-.1),br_=12.,ohr=-.5,cu=.8,px=.9,ar=((110.,-340.),(120.,-500.)),pr='zeig',wr=-1.5),3,'hau'),(22,lambda T:dict(lo=(.1,.1),an=.2,cu=.9,px=.9,py=.3,J=.55+.4*sin(T*1.1),ar=((120.,-330.),(170.,-440.)),pr='zeig',wr=-2.7),3,'pop')],x=800.,y=1880.,sc=2.55,zwei=1)
        def go(c): flach(c,'#6E6A48','#5F5C3E');fi(c,S,T)
        return board(go)
    n=(t-86)//27;T=(t-86)%27
    if t<140:                                                    # one: theatre. two: by hand
        def go(c):
            if n==0:
                a=sin(T*.8);S=La([(0,lambda T:dict(lo=(-.15,-.15),px=-.9 if T%12>8 else .3,py=-.3,J=.75+.35*sin(T*.8),ti=-.25,br_=6.,ohr=-.2,ar=((120.,-370.),(150.+16*sin(T*1.6),-470.)),pr='flach',wr=-2.6,vl=0,al=((-90.,-260.),(-140.,-230.)),wl=2.9,pl='offen'))],x=760.,y=1500.,sc=1.75,zwei=1);davor(c,t,s=3.2,y=1500.,x=1000.,lo=(.45,.12) if T<14 else (.4,.4),px=-.3,py=.7,zu=1.,cu=-.4,an=.5 if T>=14 else -.2);fi(c,S,T)
            else:
                V=Kr([(0,lambda T:dict(GAE(.75+.22*sin(T*.7)),lo=(-.15,-.15),ae='',px=.5*sin(T*.35),an=.0,br_=8.,al=((-190.,-260.-60*sin(T*.7)),(-96.,-200.-90*sin(T*.7))),ar=((190.,-260.-60*sin(T*.7)),(96.,-200.-90*sin(T*.7))),wl=-1.2,wr=-1.9,pl='flach',pr='flach'))],x=960.,y=1010.,sc=1.5,zwei=1);davor(c,t,s=3.2,y=1500.,x=960.,lo=(.35,.35) if not 12<=T<15 else (1.,1.),px=0.,py=.9,zu=1.,cu=-.6,an=.3);fi(c,V,T)
            papier(c)
        return board(go)
    T=t-140;fa=34                                                # three: a tune. nearly
    lo=bahn(T,(0,.35),(12,.5),(24,.72),(33,.93),(fa,.93),(fa+2,-.15,'snap'),(54,-.1))
    S=La([(0,lambda T:dict(ae='froh',cu=.5,ti=.12*sin(T*.32),hd=(44.+24*sin(T*.32),-458.),nb=26.*cos(T*.32),al=((-10.,-250.),(60.,-226.)),pl='flach',wl=.2,vl=1,ar=((80.,-240.),(40.,-206.)),pr='flach',wr=pi-.2)),(fa+2,dict(ae='leer',lo=(-.2,-.2),br_=14.,J=.4,ohr=-.9),2,'snap'),(fa+10,dict(lo=(.4,.4),px=.9,py=.9,cu=-1.,an=.6),4,'pop')],x=1130.,y=1050.,sc=1.05,zwei=1)
    V=Kr([(0,lambda T:dict(lo=(1.,1.),ti=.08*sin(T*.32),al=((-150.,-120.),(-60.+30*sin(T*.32),-96.)),wl=-.1,pl='griff',ar=((150.,-120.),(60.+30*sin(T*.32),-96.)),wr=pi+.1,pr='griff',ro=.05*sin(T*.32))),(fa+2,dict(ae='leer',lo=(-.2,-.2),br_=16.,M=.3,mb=.2,al=((-150.,-120.),(-60.,-96.)),ar=((150.,-120.),(60.,-96.))),2,'snap'),(fa+10,dict(lo=(.2,.2),px=-.9,py=.5,mu=(12.,0.,-8.,0.,12.)),3,'pop')],x=760.,y=1050.,sc=.92,zwei=1)
    def go(c):
        sh=ruckeln(T,fa+1,s=6.);c.translate(*sh);davor(c,t,s=1.9,lo=(lo,lo),px=0.,py=.6,zu=1.,cu=.2 if T<fa else -.7,an=-.4*lin(0,30,T) if T<fa else .7);q=V.at(T);fi(c,V,T);fi(c,S,T)
        if T<fa+2: w=V.welt(T,(30*sin(T*.32),-100));G=P5(c,3.);G.group([(rrect(w[0]-52,w[1]-13,104,26,6),'#B9C2BC')],[(R4(w[0]-60,w[1]+1,120,20),'#7C8580')]);fi(c,V,T,vl=1) if 0 else None;[(lambda u,x:(G.group([(ell(x,770-160*u,11,9),TI)],lw=.5),G.line([(x+10,770-160*u),(x+10,730-160*u),(x+24,740-160*u)],4.,sm=False)))(((T+i*9)%27)/27.,700+i*70+20*sin(T*.3+i)) for i in range(3)]
        # one cup too many
        x=1130-40;y=bahn(T,(fa-9,700.),(fa,1040.,'in'))
        if T>=fa-12: G=P5(c,3.2);c.save();c.translate(1290,min(1032,lerp(690,1032,EASE['in'](lin(fa-10,fa,T))))-(34*abs(sin((T-fa)*.7))*math.exp(-(T-fa)*.2) if T>fa else 0));c.rotate((T-fa+10)*22 if T<fa+8 else 18*22);G.group([(blob([(-24,22,0),(-27,-22,0),(27,-22,0),(24,22,0)]),'#5C7A80')],[(R4(-30,-30,20,60),'#40585E')]);G.line([(26,-12),(44,-8),(38,12),(23,14)],5.);c.restore();striche5(c,1290,1040,T-fa,80.,9,WS,7.)
        papier(c)
    return board(go)
# ================================================================== 7  and then it comes by itself (0-250)
SITZL=dict(sp=((0.,-60.),(-6.,-108.),(4.,-168.),(16.,-208.)),hd=(50.,-346.),ll=((40.,-104.),(70.,-8.)),lr=((62.,-96.),(100.,-8.)),al=((-50.,-140.),(-30.,-70.)),ar=((66.,-140.),(70.,-84.)))
def s7(t):
    if t<46:                                                     # it's getting light
        T=t;S=La([(0,dict(SITZL,lo=(.4,.4),cu=-.6,an=-.3,py=.5)),(16,dict(SITZL,lo=(.8,.8),cu=-.6,an=-.3,py=.5,hd=(50.,-356.),nb=14.),6),(24,dict(SITZL,lo=(.5,.5),cu=-.5,an=-.3,py=.6,hd=(66.,-320.),nb=36.,ti=.12,ohr=1.),8)],x=900.,y=1050.,sc=1.,face=-1);V=Kr([(0,dict(lo=(.45,.45),px=.4,mu=(12.,0.,-8.,0.,12.))),(28,dict(lo=(.55,.55),px=.4,py=.6,mu=(12.,0.,-8.,0.,12.),sq=.94),6)],x=1110.,y=1052.,sc=.85)
        def go(c): z=1.+.002*T;KZ(c,z,960+T*1.,560+T);davor(c,t+194,hell=.12+.10*sm(0,46,T),lo=(.3,.3) if not 10<=T<13 else (1.,1.),px=.1,py=.95,zu=1.,cu=-.3,an=.1);fi(c,V,T);fi(c,S,T);hauch(c,790,720,T-18,pi+.3,1.,3);papier(c)
        return board(go)
    if t<128:                                                    # don't move
        T=t-46;K=1.9;zt=lambda T,a:(a*sin(T*2.3),a*.6*cos(T*2.9))
        S=La([(0,dict(lo=(.5,.5),cu=-.4,py=.4,an=-.2)),(12,lambda T:dict(lo=(.5,.5),cu=-.4,py=.4,an=-.2,li=.35*max(0,sin(T*1.9)),mz=1.+.012*sin(T*2.3))),(20,lambda T:dict(lo=(.1,.1),px=.7,py=1.,an=-.3,li=.5*abs(sin(T*1.6)),br_=6.),3,'pop'),(28,lambda T:dict(lo=(-.1,-.1),px=.9,py=-.1,br_=10.,li=.5*abs(sin(T*1.6)),J=.06,ohr=-.5),2,'snap'),(38,GL(.28,na=.4,ti=-.05,hd=(40.,-466.),nb=10.),5),(46,lambda T:dict(lo=(.1,.1),px=.7,py=.9,J=.05,an=-.6,br_=4.,li=.3),3,'pop'),(54,lambda T:dict(lo=(.35,.35),px=.2,py=.2,J=.04+.04*sin(T*2.),an=-.5,li=.2,na=.3)),(60,GL(.35,na=.6,ti=-.10,hd=(36.,-470.),nb=6.),4),(65,GL(.30,na=.6,ti=-.08,hd=(36.,-466.),nb=8.),3),(69,GL(1.4,na=1.,ti=-.55,hd=(14.,-530.),nb=-30.),6,'hau')],x=720.,y=1690.,sc=2.6,zwei=1)
        V=Kr([(0,dict(lo=(.45,.45),px=-.6,py=-.7,mu=(8.,0.,-6.,0.,8.))),(29,dict(lo=(-.2,-.2),px=-.9,py=-.9,br_=14.,mu=(2.,-2.,-4.,-2.,2.)),2,'snap'),(47,dict(lo=(-.2,-.2),px=-.9,py=-.9,br_=14.,an=-.9,mu=(16.,2.,-8.,2.,16.),za=0.),2,'snap'),(52,lambda T:dict(lo=(-.1,-.1),px=-.9,py=-.9,br_=8.,an=-.6,za=.7,al=((-200.,-190.),(-250.,-250.+46*sin(T*.8))),pl='flach',wl=-2.6),4,'pop'),(72,dict(ae='stern_' if 0 else 'froh',mu=(-22.,6.,12.,6.,-22.),br_=8.,al=((-160.,-190.),(-150.,-280.)),wl=-1.6,pl='faust',ar=((160.,-190.),(150.,-280.)),wr=-1.5,pr='faust'),3,'pop')],x=1530.,y=1160.,sc=2.0,zwei=1)
        def go(c): h=.22+.06*sm(0,82,T);himmel5(c,t,h);wolke(c,200+T,180,700,70,mixc('#6F8F92','#F0C090',h*2),.8,3);wolke(c,1200-T,330,560,54,mixc('#6F8F92','#F0C090',h*2),.8,8);pinsel(c,-60,880,1980,400,mixc(BO5,'#6A7A56',h),21);fi(c,V,T);fi(c,S,T);T>=74 and hauch(c,1180,190,T-75,-.9,2.,4);papier(c)
        return board(go)
    if t<150:                                                    # that's a real one. those one can feel
        T=t-128;V=Kr([(0,dict(ae='froh',mu=(-22.,6.,12.,6.,-22.))),(4,dict(lo=(.4,.4),an=-.4,mu=(4.,-4.,4.,-4.,4.)),2),(8,GAE(.35,na=.6),3),(11,GAE(1.2,na=.8),5,'hau')],x=960.,y=1075.,sc=1.7,zwei=1);lo=bahn(T,(0,.3),(9,.35),(20,.9))
        def go(c): sh=(3*sin(T*2.9),2*cos(T*2.5)) if T>=14 else (0,0);c.translate(*sh);davor(c,t+194,s=2.9,y=1400.,x=960.,hell=.28,lo=(lo,lo),py=.8,zu=1.,cu=-.2,an=-.5*lin(6,20,T));fi(c,V,T);papier(c)
        return board(go)
    if t<218:                                                    # and it's a really, really big one
        T=t-150;o=16;M=bahn(T,(o,0.),(o+3,.12),(o+7,.06),(o+14,1.15,'hau'),(68,1.1));zu=1. if T<o else 0.;lo=bahn(T,(0,.85),(6,1.));zg=max(0.,T-o-16);k=min(1.,zg/30.);sz=.22+2.9*k**2.6;zx,zy=960+30*sin(T*.6)*k,lerp(960,1330,k**2.)
        l=T<o+30;S=La([(0,dict(lo=(-.1,-.1),py=-1.,px=0.,ti=-.3,hd=(24.,-460.),nb=-4.,br_=8.)),(o,dict(ae='leer',lo=(-.2,-.2),br_=14.,J=.3,ohr=-1.),2,'snap'),(o+8,lambda T:dict(ae='press',za=1.,ohr=1.6,schuett=1.4,sp=((0.,-150.),(-26.,-190.),(-70.,-234.),(-92.,-262.)),hd=(-150.,-352.),ti=-.5,nb=30.,ll=((40.,-80.),(60.,-8.)),lr=((70.,-70.),(100.,-8.)),al=((-130.,-270.),(-200.,-290.+10*sin(T*2.))),wl=pi,pl='offen',ar=((-30.,-270.),(-110.,-300.+10*sin(T*2.+1))),wr=pi,pr='offen'),4,'hau'),(o+26,dict(lo=(-.2,-.2),ae='leer',J=1.,ohr=-1.,br_=16.,al=((-90.,-300.),(-140.,-380.)),wl=-2.,pl='offen',ar=((100.,-300.),(150.,-380.)),wr=-1.,pr='offen'),2,'snap')],x=lambda T:bahn(T,(0,1460.),(o+28,1460.),(o+36,1830.,'snap')),y=1040.,sc=.85,face=lambda T:1,zwei=1)
        V=Kr([(0,dict(lo=(-.1,-.1),py=-1.,br_=8.,mu=(6.,0.,-4.,0.,6.))),(o,dict(ae='leer',lo=(-.2,-.2),br_=16.,M=.5,mb=.3),2,'snap'),(o+8,lambda T:dict(ae='press',za=1.,sq=.84,ro=.14+.03*sin(T*2.),al=((-170.,-60.),(-190.,-10.)),ar=((170.,-60.),(190.,-10.))),3),(o+26,dict(lo=(-.2,-.2),ae='leer',br_=18.,M=.9,mb=.6),2,'snap')],x=lambda T:bahn(T,(0,520.),(o+28,520.),(o+36,110.,'snap')),y=1050.,sc=.80,zwei=1)
        def go(c):
            sh=(6*sin(T*2.9),5*cos(T*2.5)) if o<=T else (0,0);c.save();c.translate(*sh);davor(c,t+194,hell=.30,M=max(0.,M),lo=(lo,lo),zu=zu,cu=-.2,an=-.5);zg>0 and lok_vorn(c,zx,zy,sz,wackel=1.5*sin(T*1.7),t=t)
            if T>=o+6: G=Pic(c);[G.line([lin2((960,800),polar((960,760),R_,1300),1-((T*.09+i*.37)%1.)),lin2((960,800),polar((960,760),R_,1300),min(1.,1-((T*.09+i*.37)%1.)+.12))],6.,WS,(.2,1),.55,sm=False) for i in range(18) for R_ in(i*2*pi/18+.1,)] if T<o+22 else None
            if zg<28 or 1: fi(c,V,T);fi(c,S,T)
            c.restore();papier(c)
        return board(go)
    T=t-218                                                      # it goes round, that sort of thing
    Mi=lambda i:max(0.,sin(T*.30-i*1.15+.6))**.7*1.15
    def go(c): himmel5(c,t,.34);pinsel(c,-60,820,1980,400,'#4E6650',21);z=1.;[wagen(c,-2600+T*86+x,1130,t,2.5,900.,Mi,i0,3.4) for x,i0 in((0,0),(2260,4))];G=Pic(c);[G.line([(200+i*330-((T*170)%330),1000+(i%3)*24),(420+i*330-((T*170)%330),1000+(i%3)*24)],5.,WS,(1,.1),.5,sm=False) for i in range(8)];papier(c)
    return board(go)
# ================================================================== 8  good morning (0-196)
def s8(t):
    HL=lambda t:bahn(t,(0,.42),(60,.62),(92,.95),(122,.95),(142,.0))
    SCHL=dict(lo=(1.,1.),cu=.3,sp=((0.,-60.),(6.,-108.),(24.,-160.),(42.,-196.)),hd=(150.,-226.),nb=44.,ti=.38,ohr=.7,ll=((56.,-96.),(66.,-2.)),lr=((74.,-90.),(92.,0.)),al=((-40.,-130.),(-10.,-70.)),ar=((70.,-130.),(50.,-70.)));SCHK=dict(lo=(1.,1.),mu=(-4.,3.,5.,3.,-4.),ti=-.05)
    LX2,KX2=1010.,1240.
    if t<150:
        T=t;S=La([(0,dict(SCHL,hd=(60.,-340.),nb=24.,ti=.0,lo=(.7,.7))),(10,dict(SCHL,hd=(84.,-316.),nb=34.,ti=.12,lo=(.85,.85))),(20,SCHL,10,'soft'),(78,dict(SCHL,J=.25),4),(82,dict(SCHL,J=.75,ti=.22,hd=(144.,-240.)),5,'hau'),(94,SCHL,5)],x=LX2,y=790.,sc=1.2);V=Kr([(0,dict(lo=(.7,.7))),(16,SCHK,8),(70,GAE(.2),4),(74,GAE(.5,ti=0.),4,'hau'),(86,SCHK,4)],x=KX2,y=KY,sc=KS)
        su=bahn(T,(34,560.),(58,232.),(64,214.),(112,214.),(118,200.),(140,700.,'in'));sl=bahn(T,(50,1.),(58,.2,'pop'),(100,.35),(110,1.));sM=bahn(T,(96,0.),(100,.2),(104,.12),(110,1.2,'hau'),(120,1.1),(126,.1));hell=max(0.,HL(t))
        def go(c):
            z=bahn(T,(0,1.12),(30,1.22),(60,1.02),(150,1.08));cu_=94<=T<124;KZ(c,z,bahn(T,(0,1080.),(30,1060.),(60,880.),(140,880.),(150,900.)),540) if not cu_ else KZ(c,2.35+.004*(T-94),400,290+10*sin(T*.2));atmen=.5+.5*sin(T*.16)
            # it has to come up behind everything
            himmel5(c,t,hell,hz=640);mond5(c,330,su,120,t,max(0.,sM),(sl,sl),px=.9 if 62<=T<98 else 0.,py=.3 if 62<=T<98 else 0.,lw=3.4,cu=.9 if T<94 else -.3,ae='press' if 97<=T<103 else 'froh' if 60<=T<66 else '',cl='#F4BE58',cd='#DE9238',strahlen=1) if T>=30 else None
            wand5(c,t,hell,std=6.55,schr=0.);fi(c,S,T,z,**({'cu':.3}));fi(c,V,T,z,sq=1.+.03*sin(T*.16));q=S.at(T)
            if 26<=T<130: G=P5(c,2.6);[(lambda u,x:G.group([(ell(x+14*sin(u*7),560-190*u,5+9*u,5+9*u),'#E9E4D0')],lw=2.*(1-u)+.6))(((T+i*14)%42)/42.,1330) for i in range(3)]
        return board(go)
    T=t-150                                                      # five to six
    if T<18:
        def go(c): z=2.6;KZ(c,z,820,200);wand(c,t,std=6.55-.62*EASE['soft'](lin(2,14,T)),lampe=1.,eule_=None)
        return board(go)
    u=T-18;S=La([(0,SCHL),(5,dict(SCHL,lo=(1.,-.1),px=.2),2,'snap'),(11,dict(SCHL,lo=(1.,-.1),px=.0,py=.9),2)],x=LX2,y=790.,sc=1.2);V=Kr([(0,SCHK),(5,dict(SCHK,lo=(-.1,1.),px=.0),2,'snap'),(13,lambda T_:dict(lo=(-.1,.0),mu=(5*sin(T_*1.9),6*sin(T_*2.3+1),8*sin(T_*2.7+2),6*sin(T_*2.1+3),5*sin(T_*2.5)))),(18,GAE(.3),3),(21,GAE(1.3),5,'hau')],x=KX2,y=KY,sc=KS,zwei=1)
    def go(c):
        z=bahn(u,(0,1.7),(18,2.2),(29,9.5,'in'));KZ(c,z,bahn(u,(0,1170.),(18,KX2),(29,KX2)),bahn(u,(0,600.),(18,640.),(29,640.)));wand(c,t,std=5.93,eule_=dict(lo=(.3,.3)));fi(c,S,u,min(z,3.));fi(c,V,u,min(z,3.));u>=26 and (c.resetMatrix(),Pic(c).fill(R4(0,0,1920,1080),'#14090C',lin(26,30,u)))
    return board(go)
SZ=[(s1,136),(s2,190),(s3,138),(s4,176),(s5,210),(s6,194),(s7,250),(s8,206)]
AB=np.cumsum([0]+[n for _,n in SZ]);N=int(AB[-1])
def frame(f): i=int(np.searchsorted(AB,f,'right')-1);return SZ[i][0](f-int(AB[i]))
if __name__=='__main__':
    NAME='weit5'
    if sys.argv[1]=='all':
        n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}{NAME}_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+NAME+'.txt','w').write(''.join(f"file '{NAME}_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+NAME+'.txt','-c','copy',OUT+NAME+'.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);h=w*9//16;R_=[]
        for d in sys.argv[2:]:
            f=int(AB[int(d.split(':')[0])-1])+int(d.split(':')[1]) if ':' in d else int(d);a=cv2.resize(np.ascontiguousarray(frame(f)),(w,h),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
