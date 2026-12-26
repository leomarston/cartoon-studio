"""LAST CHIP. Drawings on an exposure sheet, 24 fps, mostly on twos, still holds. Every shot = the same couch, drawn from another distance."""
import sys, subprocess, os
from act import *
CHIP=(0,-28,6)
def lerp_sp(a,b,t): return [(x0+(x1-x0)*t,y0+(y1-y0)*t) for (x0,y0),(x1,y1) in zip(a,b)]
BX=885      # where the bowl stands after the moose has pulled it over
SHB=[(850,850),(960,840),(1080,852),(1040,884),(900,886)]
def sh_m(m): c=sum(p[0] for p in m['body'][3:9])/6-540; return [(330+c,880),(500+c,850),(760+c,860),(800+c,900),(700+c,940),(400+c,940)]
def sh_n(n): x=min(p[0] for p in n['body'] if p[1]>770)-6; return [(x,832),(x+(1800-x)*.45,822),(1800,800),(1764,846),(x+(1800-x)*.3,866),(x+12,858)]
# -------------------------------------------------------------------- light
_T={}
def _maps(k,cam=None):
    q_=(k,cam)
    if q_ in _T: return _T[q_]
    one=np.ones((H,W,3),np.float32); B=one.copy(); C=one.copy()
    if k=='dusk': B*=np.array([1.0,.85,.74],np.float32); C*=np.array([1.0,.88,.80],np.float32)
    if k=='night':
        m=np.zeros((H,W),np.uint8); K,x,y,px,py=cam or (1,0,0,0,0)
        for q in([(60,240),(322,240),(760,1080),(1080,1700),(-600,1700)],[(112,56),(270,56),(210,-30),(170,-30)],[(118,58),(264,58),(316,240),(66,240)]): cv2.fillPoly(m,[np.round((np.array(q,float)-(x,y))*K+(px,py)).astype(np.int32)],255,cv2.LINE_AA)
        m=cv2.GaussianBlur(m,(0,0),2.2*K).astype(np.float32)[...,None]/255
        B=(np.array([.46,.50,.80],np.float32)*(1-m)+np.array([1.0,.9,.68],np.float32)*m)*one
        C=(np.array([.80,.74,.92],np.float32)*(1-m)+np.array([1.0,.95,.82],np.float32)*m)*one
    _T[q_]=((B*256).astype(np.uint16),(C*256).astype(np.uint16)); return _T[q_]
def light(s,G,k,cam=None):
    B,C=_maps(k,cam); g=(G[:,:,:3].astype(np.uint16)*B)>>8; a=s.a[:,:,3:4].astype(np.uint16); c=(((s.a[:,:,:3].astype(np.uint16)*C)>>8)*a+127)//255
    s.a[:,:,:3]=np.clip(c+(g*(255-a)+127)//255,0,255).astype(np.uint8); s.a[:,:,3]=255; return s
# -------------------------------------------------------------------- the couch with everybody on it, from any distance
_Z={}
def two(tod,m,n,chips=(),br=0,by=0,cam=None,pre=None,extra=None,chipz=(),bx=BX):
    """cam=(k,x,y,px,py): enlarged k times, couch point (x,y) at picture point (px,py)"""
    s=Sheet(); s.seed=1; s.lw=.80
    if cam:
        k,x,y,px,py=cam; key=(tod,)+tuple(cam); s.lw=.98/k**.94
        if key not in _Z: _Z[key]=cv2.warpAffine(bg(('night' if tod=='night' else 'day')+'2'),np.float32([[k/2,0,px-x*k],[0,k/2,py-y*k]]),(W,H),flags=cv2.INTER_LINEAR if k>1.9 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
        G=_Z[key]; s.c.save(); s.c.translate(px-x*k,py-y*k); s.c.scale(k,k)
    else: G=bg(tod)
    if m: shade(s,sh_m(m))
    if n: shade(s,sh_n(n))
    shade(s,[(x+bx-955,y) for x,y in SHB])
    if pre: pre(s)
    und=m and m.get('und')
    if m: draw_moose(s,P(m,ar=None,arx=m['ar']))
    if n and not n.get('over'): draw_snail(s,P(n,af=None))
    bowl(s,bx,806+by,chips,br)
    for c in chipz: chip(s,*c)
    late=m and m['ar'] and not und
    if late and m['ar']['sp'][-1][1]>690: sleeve(s,m['ar'])
    if n and not n.get('over') and n['af']: narm(s,n['af'])
    if n and n.get('over'): draw_snail(s,n)
    bowl_front(s,bx,806+by,br)
    if late and m['ar']['sp'][-1][1]<=690: sleeve(s,m['ar'])
    if extra: extra(s)
    if cam: s.c.restore()
    return light(s,G,tod,tuple(cam) if cam else None)
def swing(d,get,k=.055,c=.10,g=2.4):
    x=[]
    for i in range(d): h=get(i)['head']; x.append(h['x']+h['r']*5.2)
    th,v,o=0.,0.,[]
    for i in range(d):
        a=(x[min(i+1,d-1)]-2*x[i]+x[max(i-1,0)]); a=max(-60,min(60,a)); v+=-k*th-c*v+a*g*.1; th+=v; o.append(max(-55,min(55,th)))
    return o
def drag(tr,k=.42):
    """eyes on stalks come late: tips hang back against the way the head has just gone"""
    o=[]; q=None
    for f,p in tr.k:
        p2=p
        if isinstance(p,dict) and isinstance(q,dict):
            h,g=p['head'],q['head']; dx,dy=h['x']-g['x'],h['y']-g['y']; r=math.radians(-h['r']); lx,ly=dx*math.cos(r)-dy*math.sin(r),dx*math.sin(r)+dy*math.cos(r)
            c=lambda v,m:max(-m,min(m,v)); ax,ay=c(-lx*k,58),c(-ly*k*.6,34)
            if abs(ax)+abs(ay)>5:
                w=P(p)
                for n,e in(('L',1.0),('R',.8)): (bx,by),(tx,ty)=p[n]; w[n]=((bx+ax*.25*e,by+ay*.2*e),(tx+ax*e,ty+ay*e))
                p2=w
        o.append((f,p2)); q=p
    tr.k=o; return tr
def w2l(v,r):
    r=math.radians(r); x,y=v; return (x*math.cos(r)+y*math.sin(r),-x*math.sin(r)+y*math.cos(r))
# ==================================================================== 1  two on a couch, chewing
def arm_m(t):
    A=[(664,694),(740,744),(806,760),(866,762)]; M_=[(664,694),(784,706),(842,640),(810,560)]; F=[(664,704),(764,806),(826,764),(728,668)]
    if t<.5: sp=lerp_sp(A,M_,t*2); a=14-(t*2)*110
    else: sp=lerp_sp(M_,F,t*2-1); a=-96-(t*2-1)*58
    return dict(sp=sp,h='rest' if t<.12 else 'pinch',a=a,f=1 if t<.3 else -1)
def arm_n(t):
    A=[(1290,596),(1226,650),(1150,704),(1094,744)]; M_=[(1290,596),(1200,640),(1126,600),(1110,540)]; F=[(1290,596),(1214,640),(1186,560),(1250,486)]
    if t<.5: sp=lerp_sp(A,M_,t*2); a=160+(t*2)*92
    else: sp=lerp_sp(M_,F,t*2-1); a=252+(t*2-1)*64
    return dict(sp=sp,h='rest' if t<.12 else 'pinch',a=a,f=-1 if t<.3 else 1)
BO=((-36,-30,-20),(34,-32,24),(0,-22,4),CHIP)
def shot1():
    aM,aN=Track(),Track()
    for f,t in((0,1.0),(8,.72),(10,.3),(12,-.03),(14,0),(24,.1),(26,.45),(28,.86),(30,1.04),(32,1.0),(40,.7),(42,.28),(44,0)): aM.at(f,t)
    for f,t in((0,0),(6,.12),(8,.55),(10,1.05),(12,1.0),(20,.6),(22,.2),(24,0),(30,.15),(32,.6),(34,1.04),(36,1.0),(44,.62),(46,.2),(48,.0)): aN.at(f,t)
    chM=Track().loop(0,30,['c1','c2','c3','c4'],3).at(30,'shut').loop(33,50,['c1','c2','c3','c4'],3).at(50,'c2')
    chN=Track().loop(0,10,['chew','shut'],3).at(10,'yell').loop(14,34,['shut','chew'],2).at(34,'yell').loop(38,50,['shut','chew'],2).at(50,'chew')
    dyM=Track().at(0,0).at(28,8).at(30,20).at(32,14).at(36,4).at(40,0); dyN=Track().at(0,0).at(8,6).at(10,18).at(12,12).at(16,3).at(20,0).at(32,8).at(34,20).at(36,12).at(40,3).at(44,0)
    EM=Track().at(0,dict(px=0,py=.12,up=.45)).at(20,dict(px=0,py=.12,up=.95)).at(22,dict(px=0,py=.12,up=.5)).at(50,dict(px=0,py=.0,up=.26)).at(64,dict(px=.45,py=.5,up=.28)).at(66,dict(px=.8,py=.95,up=.3))
    EN=Track().at(0,dict(px=0,py=.12,up=.42)).at(50,dict(px=0,py=0,up=.10)).at(69,dict(px=-.45,py=.5,up=.12)).at(71,dict(px=-.8,py=.95,up=.14))
    opM=Track().at(0,0).at(26,14).at(28,40).at(30,34).at(32,0); cM=Track().at(0,0).at(24,1).at(31,0); cN=Track().at(0,0).at(6,1).at(12,0).at(30,1).at(36,0)
    rec=Track().at(0,0).at(50,-26).at(52,8).at(54,0)
    def f(i):
        m=P(MOOSE); n=P(SNAIL); d=dyM.get(i); e=dyN.get(i); k=rec.get(i)
        m['head'].update(y=366+d+(k<0)*-8,r=-3+d*.18); m['mouth']=chM.get(i); m['open']=opM.get(i); m['eyes'].update(EM.get(i)); m['ar']=arm_m(max(0,aM.get(i))); m['ant']=(d*.12,-d*.12); m['ear']=d*.5+(k<0)*16
        n['head'].update(y=408+e+(k<0)*-10,r=-e*.25); n['mouth']=chN.get(i); n['eyes'].update(EN.get(i)); n['af']=arm_n(max(0,aN.get(i)))
        n['L']=((-36,-110),(-52-e*.6,-176+e*.8)); n['R']=((30,-116),(46+e*.4,-190+e*.9))
        if k:
            for a,sx in((m['ar'],-1),(n['af'],1)): a['sp']=[q if j<2 else (q[0]+sx*abs(k)*.8*(1 if k<0 else -.6),q[1]+k*.9) for j,q in enumerate(a['sp'])]
        ch=BO if i<6 else BO[1:] if i<24 else BO[2:] if i<30 else BO[3:]
        def hold(z):
            for on,a,l in((cM.get(i),m['ar'],78),(cN.get(i),n['af'],62)):
                if on: x,y=a['sp'][-1][:2]; r=math.radians(a['a']); chip(z,x+math.cos(r)*l,y+math.sin(r)*l,a['a']+30,.95)
        return two('day',m,n,ch,br=3*(k<0)-2*(k>0),by=k*.35,extra=hold,bx=955)
    return 84,f
# ==================================================================== 2  the bowl from above
def shot2():
    """both let go. then two fat fingers hook the rim and the bowl goes home with the moose"""
    d=Track().at(0,0).at(7,.18).at(9,.55).at(11,.85).at(13,1); B=Track().at(0,0).at(26,-26).at(28,-120).at(30,-236).at(32,-312).at(34,-334).at(36,-326)
    Mh=Track().at(18,None).at(18,(330,560)).at(20,(440,566)).at(22,(492,570)).at(24,(484,570))
    Sn=Track().at(0,0).at(30,.25).at(32,.7).at(34,1)
    def f(i):
        s=Sheet(); s.a[:]=bg('seat'); t=d.get(i); b=B.get(i); s.c.save(); s.c.translate(b,0); s.lw=.9
        s.flat([(420,620),(960,1050),(1510,640),(1540,760),(980,1130),(400,740)],'#24493f',80)
        s.ell(960,545,520,462,'#f3efe2',12); s.ell(960,548,470,412,'#e2574a',0); s.ell(960,552,440,384,'#ebe5d5',7)
        s.shape([(560,640),(640,840),(860,930),(1120,910),(1320,780),(1390,600),(1300,760),(1100,860),(860,866),(660,770)],'#d6ccb6',0)
        for x,y,r in((820,400,9),(1130,700,8),(1210,470,7),(760,720,8),(1010,840,6),(1040,330,6)): s.ell(x,y,r,r*.7,'#d99327',0)
        chip(s,964,560,-14,4.2); s.c.restore(); s.lw=.36
        x,y=(560-t*330,610+t*46) if i<18 else (Mh.get(i)[0]+b,Mh.get(i)[1])
        k='rest' if i<18 else 'pinch'; hoof(s,x,y,2-t*4,k,1,3.4)
        with s.at(x,y,2-t*4): s.shape([(-900,-128),(-40,-124),(-26,0),(-40,126),(-900,140)],M['hood'],26,ink=[(0,1),(3,4)]); s.shape([(-70,-124),(12,-128),(22,0),(12,130),(-70,126),(-54,0)],M['hdk'],26)
        n=Sn.get(i); x,y=1380+t*330-n*90,500-t*36; mitt(s,x,y,184+t*3,'rest' if i<30 else 'open',-1,3.2)
        with s.at(x,y,184+t*3): s.shape([(-900,-52),(-10,-48),(-2,0),(-10,48),(-900,56)],N['skin'],26,ink=[(0,1),(3,4)])
        return s
    return 44,f
# -------------------------------------------------------------------- key poses
SW=P(SNAIL,head=dict(x=1320,y=410,r=-5),eyes=dict(px=-.85,py=.35,up=.42,lo=.12,tilt=-8),L=((-52,-106),(-96,-160)),R=((14,-116),(4,-186)),af=dict(sp=[(1290,596),(1240,650),(1216,700),(1262,744)],h='fist',a=30,f=1))
W1=P(SNAIL,body=[(1292,560),(1282,620),(1284,690),(1262,740),(1246,806),(1310,840),(1470,842),(1660,836),(1784,798,1),(1700,772),(1600,750),(1520,700),(1476,650),(1462,610),(1452,566)],
  shell=dict(x=1530,y=640,r=6),head=dict(x=1372,y=536,r=0,sx=1.16,sy=.82),eyes=dict(px=-.8,py=.4,up=.5,lo=.24,tilt=-14),L=((-50,-90),(-84,-134)),R=((24,-98),(20,-150)),mouth='shut',
  af=dict(sp=[(1310,670),(1236,690),(1216,740),(1262,786)],h='fist',a=30,f=1),ab=dict(sp=[(1440,670),(1530,680),(1546,740),(1490,784)],h='fist',a=150,f=-1))
W2=P(SNAIL,body=[(1287,322),(1290,430),(1304,540),(1290,660),(1262,800),(1320,838),(1470,840),(1660,834),(1788,798,1),(1700,772),(1590,750),(1480,690),(1430,580),(1416,440),(1420,330)],
  shell=dict(x=1512,y=600,r=-8),head=dict(x=1352,y=300,r=2,sx=.92,sy=1.16),eyes=dict(px=-.5,py=.3,up=.05,lo=0,tilt=0),L=((-40,-110),(-58,-160)),R=((30,-110),(44,-166)),mouth='grit',
  af=dict(sp=[(1300,500),(1210,470),(1170,380),(1190,280)],h='fist',a=-80,f=1),ab=dict(sp=[(1410,500),(1500,480),(1556,390),(1540,290)],h='fist',a=-100,f=-1))
W3=P(SNAIL,body=[(1520,462),(1500,550),(1460,630),(1392,710),(1316,784),(1356,836),(1500,842),(1670,836),(1790,800,1),(1756,772),(1736,744),(1722,690),(1706,620),(1690,560),(1668,484)],
  shell=dict(x=1748,y=604,r=34),head=dict(x=1594,y=432,r=22,sx=1.06,sy=.98),eyes=dict(px=-.9,py=.55,up=.46,lo=.26,tilt=-20),L=((-60,-96),(-116,-120)),R=((0,-118),(-34,-176)),mouth='grit',
  af=dict(sp=[(1520,612),(1420,650),(1396,560),(1466,520)],h='fist',a=-40,f=1),ab=dict(sp=[(1680,610),(1770,600),(1812,520),(1770,440)],h='fist',a=-124,f=1))
LA=P(SNAIL,over=True,body=[(1054,562),(1098,644),(1200,690),(1290,740),(1330,800),(1420,836),(1560,838),(1700,832),(1790,800,1),(1700,770),(1600,740),(1480,660),(1340,590),(1220,510),(1150,470)],
 shell=dict(x=1560,y=640,r=-24,k=1.0,sx=1.06),head=dict(x=1096,y=500,r=-38,sx=1.0,sy=1.06),eyes=dict(px=-.6,py=.3,up=.2,lo=0,tilt=-14),L=((20,-120),(70,-170)),R=((70,-110),(130,-150)),mouth='yell',
 af=dict(sp=[(1170,640),(1150,690),(1130,722),(1102,734)],h='reach',a=172,f=-1),ab=dict(sp=[(1290,640),(1380,560),(1450,480),(1500,430)],h='fist',a=-50,f=1))
L0=P(LA,body=[(1352,512),(1390,602),(1456,670),(1476,730),(1474,796),(1520,836),(1610,840),(1716,834),(1792,800,1),(1738,770),(1690,734),(1626,652),(1570,562),(1504,476),(1450,430)],
 shell=dict(x=1690,y=632,r=-14,sx=1.04),head=dict(x=1396,y=450,r=-34),af=dict(sp=[(1464,606),(1406,632),(1346,646),(1290,640)],h='reach',a=176,f=-1),ab=dict(sp=[(1560,640),(1646,566),(1700,490),(1736,424)],h='fist',a=-50,f=1))
def pull(n,dx,x0=1100):
    """draw the front end out to the left, the tail stays where it is"""
    g=lambda x:x+dx*max(0,min(1.05,(1790-x)/(1790-x0))); o=copy.deepcopy(n)
    o['body']=[(g(p[0]),)+tuple(p[1:]) for p in o['body']]; o['shell']['x']=g(o['shell']['x']); o['head']['x']+=dx*max(0,min(1.05,(1790-n['head']['x'])/(1790-x0)))
    for a in('af','ab'): o[a]['sp']=[(g(x),y) for x,y in o[a]['sp']]
    return o
LA=pull(LA,-70)
def crawl(t,i=0,**k):
    """somewhere on the endless way; the fingers shake with effort"""
    n=mix(L0,LA,t); j=(-1)**(i//2)*2.2; n['af']['sp']=[(x+j*(q>1),y-j*.6*(q>2)) for q,(x,y) in enumerate(n['af']['sp'])]; n['body'][8]=(1790,800,1); return P(n,**k)
MS=P(MOOSE,head=dict(v='s',x=536,y=362,r=-1),eyes=dict(px=.9,py=.3,up=.48,upf=.48,lo=.16,tilt=2),ar=dict(sp=[(664,694),(726,752),(712,820),(650,862)],h='rest',a=160,f=-1))
MT1=P(MS,head=dict(v='s',x=530,y=400,r=3,sx=1.06,sy=.9),eyes=dict(px=.9,py=.1,up=.6,upf=.6,lo=.3,tilt=0),ant=(6,-6))
MT2=P(MS,und=True,body=[(440,576),(376,626),(346,720),(338,820),(372,886),(470,908),(600,908),(700,886),(728,820),(706,720),(668,626),(610,572)],head=dict(v='s',x=508,y=338,r=-8,sx=.94,sy=1.08),eyes=dict(px=.7,py=.1,up=0,upf=0,lo=0,tilt=0),ant=(-4,4),ear=-24,mouth='teeth',open=30,
   al=dict(sp=[(410,690),(330,710),(262,660),(240,580)],h='open',a=260,f=1),ar=dict(sp=[(640,690),(724,710),(790,650),(806,570)],h='open',a=-80,f=1))
FL=P(MOOSE,und=True,body=[(330,566),(262,612),(230,700),(234,800),(280,876),(400,908),(530,904),(624,870),(646,800),(616,706),(566,624),(506,570)],kn=[(330,924),(610,850)],
 head=dict(v='s',x=396,y=336,r=-14,sx=.96,sy=1.02),eyes=dict(px=.6,py=.2,up=.66,lo=.40,upf=.66,tilt=-12),open=0,mouth='c2',ear=-20,ant=(-8,8),
 al=dict(sp=[(300,690),(200,720),(140,650),(160,570)],h='open',a=280,f=1),ar=dict(sp=[(566,690),(680,716),(744,620),(724,520)],h='open',a=-96,f=1))
FLp=P(FL,eyes=dict(px=.95,py=.3,up=.3,lo=.16,upf=.66,tilt=-4))
MD=P(MS,eyes=dict(px=.95,py=.35,up=.5,upf=.5,lo=0,tilt=0))
MF=P(MOOSE,eyes=dict(px=0,py=.12,up=.42,lo=0,tilt=0),ar=MS['ar'])
# ==================================================================== 3 / 4  eyes
def shot3():
    E=Track().at(0,dict(px=.5,py=.95,up=.3)).at(8,dict(px=.72,py=.6,up=.3)).at(10,dict(px=.95,py=.2,up=.3)).at(14,dict(px=.95,py=.18,up=.42,lo=.1)).at(16,dict(px=.95,py=.16,up=.5,lo=.2))
    def f(i): e=E.get(i); return two('day',P(MS,eyes={'tilt':2,'lo':0,**e,'upf':e['up']}),None,(),cam=(2.9,536,362,760,610))
    return 22,f
def shot4():
    A=Track().at(0,0).at(6,.3).at(8,.8).at(10,1.08).at(12,1); B=Track().at(0,0).at(13,.3).at(15,.8).at(17,1.08).at(19,1)
    def f(i):
        a,b=A.get(i),B.get(i)
        n=P(SW,head=dict(x=1330,y=410,r=0),eyes=dict(px=0,py=0,up=.2,lo=0,tilt=0),L=((-36-a*30,-112+a*6),(-52-a*88,-170+a*34)),R=((30-b*20,-116),(46-b*74,-196+b*18)),
            el=dict(px=-.1-a*.8,py=.7-a*.55,up=.2+a*.24,lo=a*.16,tilt=-a*9),er=dict(px=-.1-b*.8,py=.7-b*.5,up=.2+b*.24,lo=b*.16,tilt=-b*9),af=None)
        return two('day',None,n,(),cam=(2.6,1330,410,960,720))
    return 26,f
# ==================================================================== 5  the big wind-up
def puff(s,x,y,k,st):
    if st>2: return
    k*=(.7,1,.8)[st]
    if st<2: s.shape([(x-40*k,y),(x-46*k,y-26*k),(x-18*k,y-36*k),(x,y-58*k),(x+26*k,y-40*k),(x+54*k,y-30*k),(x+44*k,y-2*k),(x,y+6*k)],'#fbf3df',5)
    else:
        for a,b,r in((-30,-34,13),(22,-52,16),(46,-16,10)): s.ell(x+a*k,y+b*k,r*k,r*k,'#fbf3df',4.5)
def smear(s):
    shell(s,1690,640,0,1.0,1.06,200)
    s.shape([(1250,500),(1226,570),(1300,640),(1400,710),(1424,800),(1510,838),(1670,834),(1792,800,1),(1730,760),(1730,690),(1740,600),(1680,536),(1560,508),(1410,484),(1320,464)],N['skin'],9.5)
    for x,y in((1280,540),(1376,540),(1486,556)): s.shape([(x-40,y+20),(x-10,y-4),(x+60,y+6),(x+50,y+40),(x+10,y+48)],N['mouth'],7)
    s.shape([(1246,484),(1316,454),(1480,474),(1620,496),(1600,522),(1470,512),(1326,492),(1266,510)],N['band'],7); s.line([(1276,492),(1326,472),(1470,492),(1596,508)],9,c='#e2483d')
    for x,y in((1290,384),(1384,390),(1490,406),(1604,430)): s.limb([(x+36,488),(x+18,446),(x,y+20)],[26,22,22],N['skin'],7); eye(s,x,y,44,29,-.7,.2,.2,0,N['lid'],0,8)
LS=P(L0,body=mix(L0['body'],LA['body'],.24),head=dict(x=1318,y=474,r=-44,sx=1.16,sy=.94),L=((60,-110),(140,-138)),R=((106,-90),(200,-112)),af=dict(sp=[(1420,606),(1360,626),(1310,634),(1262,632)],h='reach',a=175,f=-1))
def rev(t,f0,n,x0=0):
    for k in range(n):
        j=(-1)**k*(8+k*.8); w=copy.deepcopy(W3); w['spin']=k*38; w['head']['x']+=j+max(0,k-n+4)*7; w['head']['y']+=-j*.6; w['shell']['x']+=-j*.6; w['shell']['y']+=j*.8
        w['body']=[(p[0]+(j if (q<4 or q>10) else 0),p[1])+tuple(p[2:]) for q,p in enumerate(w['body'])]; w['L']=((-60,-96),(-116-j,-120+j)); w['R']=((0,-118),(-34+j,-176-j)); w['af']['sp']=[(x+j*.5,y-j*.5) for x,y in w['af']['sp']]
        t.at(f0+k*2,w)
W12=P(mix(W1,W2,.45),af=dict(sp=[(1300,610),(1196,610),(1140,540),(1160,440)],h='fist',a=-74,f=1),ab=dict(sp=[(1440,610),(1546,612),(1600,540),(1576,440)],h='fist',a=-108,f=-1))
W23=P(mix(W2,W3,.5),af=dict(sp=[(1410,560),(1310,560),(1270,470),(1310,390)],h='fist',a=-66,f=1),ab=dict(sp=[(1550,550),(1650,540),(1700,450),(1680,360)],h='fist',a=-110,f=1))
W13=P(mix(W1,W3,.45),af=dict(sp=[(1400,640),(1310,664),(1270,590),(1320,520)],h='fist',a=-54,f=1),ab=dict(sp=[(1550,640),(1650,650),(1700,570),(1680,490)],h='fist',a=-106,f=1))
def smoke(i,a0,a1):
    def f(s):
        if a0<=i<a1:
            for j in range(5):
                a=(i-a0)//2-j*2
                if a>=0: a%=6; puff(s,1806+a*16-j*10,836-a*15,.95,a//2); puff(s,1850+a*9-j*6,852-a*7,.6,a//2)
        if a1<=i<a1+10: a=(i-a1)//2; puff(s,1822+a*10,806-a*10,1.5,a//2); puff(s,1868+a*8,850-a*4,1.0,a//2)
    return f
def shot5():
    Nn=Track().at(0,SW).go(16,SW,W1,(.5,1.08,1)).at(26,W12).at(28,mix(W1,W2,1.07)).at(30,W2).at(36,mix(W2,W23,.4)).at(38,W23).at(40,mix(W23,W3,1.12)).at(42,W3)
    M12=P(mix(MT1,MT2,.5),und=False,mouth='teeth',open=16,eyes=dict(px=.8,py=.1,up=.05,upf=.05,lo=0,tilt=0),al=dict(sp=[(410,694),(318,736),(250,706),(214,638)],h='open',a=236,f=1),ar=dict(sp=[(650,700),(742,742),(808,706),(842,640)],h='open',a=-62,f=1))
    Mm=Track().at(0,MS).at(8,P(MS,eyes=dict(up=.98,upf=.98))).at(10,MS).at(40,mix(MS,MT1,.6)).at(42,MT1).at(46,M12).at(48,mix(MT1,MT2,1.1)).at(50,MT2)
    Mm.at(48,P(MT2,head=dict(y=326,sy=1.11)))
    rev(Nn,44,10); Nn.at(64,'smear').at(65,LS).at(67,mix(LS,L0,.55)).at(69,L0)
    Mm.at(64,P(mix(MT2,FL,.5),mouth='teeth',open=26,eyes=dict(up=.5,upf=.5,lo=.34))).at(66,mix(MT2,FL,1.1)).at(66,P(mix(MT2,FL,1.08),mouth='c2',open=0)).at(68,FL)
    for k in range(1,10): Nn.at(69+k*4,crawl(.018*k,k*2))
    drag(Nn); so=swing(104,Mm.get)
    def f(i):
        m=P(Mm.get(i),sock=so[i//2*2]); n=Nn.get(i); sm=n=='smear'; q=smoke(i,44,64)
        return two('day',m,None if sm else n,(CHIP,),pre=(lambda s:(q(s),smear(s))) if sm else q)
    return 102,f
def shot5b():
    '''is it over?'''
    H_=P(FL,head=dict(y=344,r=-12),eyes=dict(px=.95,py=.25,up=.34,upf=.34,lo=0,tilt=0),mouth='c3',ar=dict(sp=[(566,690),(676,740),(744,676),(742,590)],h='open',a=-80,f=1))
    Mm=Track().at(0,FL).at(10,P(FL,eyes=dict(px=.95,py=.3,up=.5,lo=.36,upf=.66,tilt=-8))).at(12,FLp).at(24,P(FLp,eyes=dict(upf=.4,lo=.1))).at(26,P(FL,eyes=dict(px=.95,py=.25,up=.3,upf=.3,lo=0,tilt=0))).at(32,P(mix(FL,H_,.6),eyes=dict(px=.95,py=.25,up=.34,upf=.34,lo=0,tilt=0))).at(34,H_)
    return 40,lambda i:two('day',Mm.get(i),None,(CHIP,),cam=(1.8,420,360,762,500))
def leap(s,k,up=.12,grit=False):
    """the hero drawing: straight at us, one enormous hand first. k = drawing number"""
    q=[(0,0),(9,-7),(-6,8)]; w=lambda n:q[(k+n)%3]; j=(-1)**k*2.0; gr=1+.0016*k*2
    with s.at(1240,420,0,gr):
      with s.at(-1240,-420):
        shell(s,1352,404,16,.92)
        s.limb([(1190,560),(1306,520),(1392,430),(1420,318)],[60,46,38,34],N['skin'],9,join=1,end=1); mitt(s,1420,318,-84,'fist',1,1.25)
        B=[(1336,560),(1396,520),(1476,462,1),(1370,470),(1290,430),(1130,440),(930,560),(900,690),(990,770),(1130,744),(1250,660)]
        s.shape(B,N['skin'],0)
        with s.inside(B): s.shape([(1130,760),(1150,690),(1240,620),(1360,540),(1420,520),(1300,700),(1100,830),(900,800)],N['belly'],0); [s.line([(960+a*70,752-a*22),(1010+a*62,700-a*30),(1050+a*56,640-a*34)],5,1,1,c='#c9982f') for a in(0,1,2,3)]
        s.shape(B,None,10)
        with s.at(960+j,430-j*.7,-4,1.95):
            lw=s.lw; s.lw=lw*.56
            e=dict(px=-.42,py=.72,up=up,lo=0,tilt=-16)
            stalk(s,34,-60,(70,-120+j),(112+j,-150),38,42,{**e,'tilt':14},26); 
            Hd=[(-94,66),(-100,0),(-78,-58),(0,-84),(78,-58),(100,0),(94,66),(62,122),(0,136),(-62,122)]
            s.shape(Hd,N['skin'],17)
            Ba=[(-102,-34),(-90,-62),(-40,-46),(40,-46),(90,-62),(102,-34),(97,-4),(42,16),(-42,16),(-97,-4)]
            s.shape(Ba,N['band'],0)
            with s.inside(Ba): s.shape([(-120,-36),(-42,-24),(42,-24),(120,-36),(120,-18),(42,-4),(-42,-4),(-120,-18)],N['bs'],0)
            s.shape(Ba,None,13)
            stalk(s,-36,-60,(-66,-112-j),(-94-j,-158),44,48,e,28)
            if grit: Mo=[(-70,50),(-30,40),(0,44),(30,40),(70,50),(66,84),(34,98),(-34,98),(-66,84)]
            else: Mo=[(-68,46),(-30,36),(0,40),(30,36),(68,46),(72,88),(38,122),(-38,122),(-72,88)]
            s.shape(Mo,WHITE if grit else N['mouth'],13)
            with s.inside(Mo):
                if grit: s.line([(-80,72),(0,76),(80,72)],9,0,0); [s.line([(x,30),(x*1.04,110)],8,0,0) for x in(-48,-24,0,24,48)]
                else:
                    s.shape([(-80,30,1),(80,30,1),(66,58),(0,62),(-66,58)],WHITE,9); s.shape([(-46,130),(-28,92),(0,98),(28,92),(46,130)],N['ton'],9)
            s.shape([(-86,54),(-56,16),(-24,24),(0,14),(24,24),(56,16),(86,54),(42,38),(0,34),(-42,38)],N['mus'],12)
            for x in(-52,-30,30,52): s.line([(x,34),(x*.9,24)],7,1,1,c='#8a6048')
            s.lw=lw
            sx,sy=((-128,-30),(-134,6),(-128,40))[k%3]; s.shape([(sx,sy-24,1),(sx+11,sy),(sx,sy+12),(sx-11,sy)],'#a9dcec',6)
        # the arm comes out of the picture
        s.limb([(1086,712),(964,744),(836,764),(716,762)],[84,104,132,164],N['skin'],10,join=1,end=0)
        a,b,c,d=w(0),w(1),w(2),w(1); T=lambda p,o,f=1:(p[0]+o[0]*f,p[1]+o[1]*f)
        Ha=[(742,672),(664,640),T((582,556),a,.5),T((520,462),a),T((474,424),a),T((426,452),a),T((436,530),a),T((486,624),a,.4),(520,694),T((410,652),b,.5),T((300,626),b),T((234,650),b),T((230,712),b),T((292,746),b),T((400,764),b,.4),(492,794),T((418,850),c,.5),T((336,908),c),T((312,962),c),T((348,1006),c),T((414,988),c),T((516,914),c,.4),(604,878),T((640,930),d,.6),T((680,992),d),T((736,1004),d),T((768,956),d),T((752,880),d,.4),(770,820)]
        s.shape(Ha,N['skin'],11.5,ink=[(0,28)])
        pads=N['belly']
        for x,y,rx,ry,r,o in((470,478,30,40,-34,a),(286,690,42,29,8,b),(368,944,36,30,-44,c),(716,952,28,34,24,d)): s.ell(x+o[0],y+o[1],rx,ry,pads,0,r)
        s.ell(640,768,64,52,pads,0,-10); s.line([(560,712),(604,744),(612,800),(590,846)],7); s.line([(684,700),(664,752),(684,810)],6)
def shot5c():
    '''the greatest leap of all time, seen from the bowl'''
    def f(i):
        s=Sheet(); s.a[:]=bg('along'); s.lw=1.0; k=i//2
        shade(s,[(960,800),(1240,690),(1440,640),(1470,700),(1300,820),(1000,880)],60)
        leap(s,k,up=.12 if i<24 or i>=32 else .98 if 26<=i<29 else .6,grit=20<=i<36)
        s.ell(860,1150,640,150,'#f3efe2',12); s.ell(860,1160,560,112,'#d8d0bd',0); chip(s,952,1012,-6,4.6)
        s.shape([(214,1140,1),(300,1096),(860,1062+40),(1420,1096),(1506,1140,1),(1506,1200,1),(214,1200,1)],None,0)
        return s
    return 46,f
def shot5d():
    B=P(MF,eyes=dict(up=.97),head=dict(y=376,sy=.96,sx=1.02,x=540)); hf=P(MF,eyes=dict(up=.7)); dn=P(MF,eyes=dict(px=.7,py=.85,up=.36))
    SR=P(MF,body=[(452,574),(382,600),(346,706),(338,816),(372,886),(470,908),(600,908),(708,886),(746,816),(732,706),(700,600),(636,570)],head=dict(y=378,r=6),eyes=dict(px=0,py=.1,up=.56),mouth='c3',al=dict(sp=[(420,660),(330,720),(276,690),(250,620)],h='open',a=250,f=1),ar=dict(sp=[(668,660),(756,722),(816,692),(846,622)],h='open',a=-66,f=1),und=True)
    MF_=P(MF)
    Mm=Track().at(0,P(MD,eyes=dict(px=.95,py=.3,up=.44,upf=.44))).at(10,P(MD,eyes=dict(up=.97,upf=.97),head=dict(y=372,sy=.96))).at(12,B).at(14,P(MF,head=dict(y=362,sy=1.02))).at(16,MF).at(24,dn).at(34,B).at(36,MF).at(44,P(mix(MF,SR,.5),und=True,al=dict(sp=[(420,680),(326,730),(262,730),(222,690)],h='open',a=226,f=1),ar=dict(sp=[(668,680),(760,732),(826,732),(866,690)],h='open',a=-46,f=1))).at(46,mix(SR,SR,1)).at(46,P(SR,head=dict(y=384))).at(48,SR).at(60,P(mix(MF,SR,.4),und=True,al=dict(sp=[(420,682),(326,736),(262,744),(222,712)],h='open',a=220,f=1),ar=dict(sp=[(668,682),(760,738),(826,746),(866,712)],h='open',a=-40,f=1))).at(62,MF)
    return 72,lambda i:two('day',Mm.get(i),None,(CHIP,),cam=(1.55,545,430,800,500))
# ==================================================================== 6 / 7  hours
SW1=((-98,-20,1.0),(98,0,.8)); SW2=((-100,-26,1.1),(104,-6,1.0),(-64,-92,.7))
CK=P(MOOSE,body=[(410,612),(346,660),(322,740),(324,824),(366,888),(468,908),(600,908),(706,886),(736,820),(712,730),(670,650),(596,602)],kn=[(424,906),(664,912)],head=dict(v='f',x=494,y=404,r=-13,sx=1.0,sy=1.0),eyes=dict(px=.35,py=.3,up=.62,lo=.0,tilt=2),
   al=dict(sp=[(636,716),(716,766),(706,828),(650,866)],h='rest',a=160,f=-1),ar=dict(sp=[(394,730),(318,800),(372,856),(424,690)],h='fist',a=-78,f=1))
def shot6():
    Mm=Track().at(0,CK).at(12,P(CK,eyes=dict(up=.85))).at(15,P(CK,eyes=dict(up=.98))).at(20,P(CK,eyes=dict(up=.7)))
    return 32,lambda i:two('dusk',Mm.get(i),crawl(.52+.018*(i//4),i,sweat=SW1,mouth='grit',eyes=dict(up=.3,lo=.14)),(CHIP,))
def left(m,d):
    o=copy.deepcopy(m); o['body']=[(x+d,y) for x,y in o['body']]; o['kn']=[(x+d*.4,y) for x,y in o['kn']]; o['head']['x']+=d
    for a in('al','ar','ar2'):
        if o.get(a): o[a]['sp']=[(x+d,y) for x,y in o[a]['sp']]
    return o
ASL=P(MOOSE,cords=(-1,),body=[(560,640),(486,672),(420,744),(372,830),(384,892),(480,910),(610,910),(716,890),(778,820),(802,740),(800,672),(744,610)],kn=[(424,916),(650,912)],
   head=dict(v='s',x=770,y=440,r=14,sx=1.0,sy=1.0),eyes=dict(px=0,py=0,up=.97,upf=.97,lo=0,tilt=-9),mouth='sleep',open=26,ear=10,ant=(0,-20),drool=(150,300,24),
   al=dict(sp=[(500,740),(420,800),(420,870),(520,884)],h='rest',a=8,f=1),ar=None,ar2=dict(sp=[(734,752),(784,806),(752,862),(690,876)],h='rest',a=172,f=-1))
AIN=P(ASL,body=[(552,618),(470,656),(402,736),(360,830),(384,892),(480,910),(610,910),(724,890),(794,820),(816,734),(808,656),(740,590)],head=dict(y=418,r=9,sy=1.03),open=34,ear=0,drool=(150,308,14),ar2=dict(sp=[(738,744),(796,804),(758,862),(690,876)],h='rest',a=172,f=-1))   # breath in
AOUT=P(ASL,body=[(566,652),(494,684),(428,752),(378,834),(384,892),(480,910),(610,910),(712,890),(770,822),(794,746),(794,682),(748,622)],head=dict(y=456,r=17,sy=.98),open=18,ear=16,drool=(150,292,38))
ASL,AIN,AOUT=[left(q,-62) for q in(ASL,AIN,AOUT)]
def snore(t,a,b,p=30,off=0):
    f=a-off
    while f<b:
        for g,q in((0,ASL),(3,mix(ASL,AIN,.6)),(6,AIN),(15,mix(AIN,AOUT,.5)),(18,AOUT),(27,mix(AOUT,ASL,.6))):
            if f+g>=a-0 and f+g<b: t.at(f+g,q)
        f+=p
    return t
def shot7():
    Mm=snore(Track().at(0,ASL),0,40)
    return 40,lambda i:two('night',Mm.get(i),crawl(.80+.014*(i//4),i,sweat=SW2,mouth='pant',eyes=dict(up=.46,lo=.1,tilt=4)),(CHIP,))
# ==================================================================== 8  so close
CAM8=(1.62,885,806,985,922)
def shot8():
    Mm=Track().at(0,AOUT).at(8,mix(AOUT,ASL,.7)).at(12,ASL).at(16,mix(ASL,AIN,.6)).at(18,P(AIN,open=44)).at(24,P(AIN,open=56,head=dict(y=412,r=7,sy=1.05))).at(40,P(AIN,open=60,head=dict(y=410,r=6,sy=1.06),bite=(112,262,-60,1.0)))
    SHUT=P(ASL,mouth='shut',open=0,head=dict(y=452,r=17,sy=.95,sx=1.03),drool=None); Mm.at(42,SHUT).at(44,P(SHUT,head=dict(y=440,r=13,sy=1.02,sx=1.0))).at(46,P(SHUT,head=dict(y=444,r=14,sy=1,sx=1)))
    r=P(SHUT,head=dict(y=444,r=14,sy=1,sx=1)); Mm.at(60,P(r,mouth='c2')).at(63,P(r,mouth='c4')).at(67,P(r,mouth='c2')).at(70,r)
    C=Track().at(0,(885,778,6)).at(24,(883,775,0)).at(26,(885,778,8)).at(28,(881,772,-6)).at(30,(886,778,8)).at(32,(878,766,-18)).at(34,(864,738,-60)).at(36,(836,716,-120)).at(38,(806,722,-190)).at(40,None)
    E=Track().at(0,dict(px=-.55,py=.75,up=.12)).at(34,dict(px=-.75,py=.45,up=0)).at(38,dict(px=-.95,py=.1,up=0)).at(42,dict(px=-.95,py=.0,up=0,pr=5))
    Mo=Track().at(0,'pant').at(10,'yell').at(36,'oh').at(54,'shut')
    G=Track().at(0,'reach').at(50,'open').at(52,'fist').at(64,'fist')
    def f(i):
        n=crawl(min(.93+.012*(i//4),1.02),i if i<36 else 0,sweat=((-98,-24+min(i,40)*.8,1.0),),mouth=Mo.get(i),eyes={'lo':0,'tilt':0,**E.get(i)}); n['af']['h']=G.get(i)
        if i>=50: n['af']['a']=188 if i>=52 else 178
        c=C.get(i); inb=c and c[1]>764
        return two('night',Mm.get(i),n,(),cam=CAM8,chipz=(c,) if inb else (),extra=(lambda s:chip(s,*c)) if c and not inb else None)
    return 82,f
# ==================================================================== 9  he understands
W9=[None]
def shot9():
    L=Track().at(0,0).go(26,0,1,(.1,.4,.8,1.12,.94,1),2); R=Track().at(0,0).go(40,0,1,(.1,.4,.8,1.12,.94,1),2); D_=Track().at(0,0).go(42,0,1,(.2,.7,1.08,1),2)
    Ey=Track().at(0,0).at(14,.6).at(15,.98).at(18,.5).at(20,.08); Mo=Track().at(0,'shut').at(42,'sad'); Mm=snore(Track().at(0,ASL),0,74,30,8)
    La,Lb=(20,-120),(70,-170); Ra,Rb=(70,-110),(130,-150); la,lb=w2l((-62,-116),-38),w2l((-124,-26),-38); ra,rb=w2l((56,-150),-38),w2l((128,-84),-38); X=lambda a,b,t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
    def f(i):
        a,b,d=L.get(i),R.get(i),D_.get(i); u=Ey.get(i); n=P(LA,mouth=Mo.get(i),eyes=dict(px=-.5,py=.5,up=u,lo=0,tilt=0))
        n['el']=dict(px=-.55+a*.5,py=.5+a*.4,up=max(u,a*.46),tilt=30*a,pr=5+a*3); n['er']=dict(px=-.55+b*.3,py=.5+b*.4,up=max(u,b*.46),tilt=30*b,pr=5+b*3)
        n['L']=(X(La,la,a),X(Lb,lb,a)); n['R']=(X(Ra,ra,b),X(Rb,rb,b)); n['head'].update(y=500+d*22,x=LA['head']['x']-d*6); n['body']=[(x,y+d*(18 if q in(0,1,14) else 8 if q in(2,13) else 0))+tuple(z) for q,(x,y,*z) in enumerate(n['body'])]
        n['af']=dict(sp=[(x,y+d*z) for (x,y),z in zip(LA['af']['sp'],(10,14,20,34))],h='fist' if d<.5 else 'rest',a=188-d*60,f=-1)
        n['ab']=dict(sp=lerp_sp(LA['ab']['sp'],[(1246,640),(1336,600),(1392,650),(1398,730)],d),h='fist' if d<.5 else 'rest',a=-50+d*140,f=1)
        W9[0]=n
        return two('night',Mm.get(i),n,(),cam=(2.35,1026,500,980,590))
    return 74,f
# ==================================================================== 10  night, flat; and out it comes again
PU=P(SNAIL,over=True,body=[(1190,722),(1150,770),(1126,800),(1140,836),(1210,846),(1310,850),(1460,850),(1660,842),(1794,802,1),(1700,776),(1600,758),(1500,744),(1420,730),(1340,722),(1262,712)],
   shell=dict(x=1540,y=706,r=14),head=dict(x=1206,y=776,r=-78,sx=1.0,sy=1.0),eyes=dict(px=-.2,py=.7,up=.5,lo=0,tilt=6),L=((-20,-120),(30,-190)),R=((40,-110),(90,-160)),mouth='sad',
   af=dict(sp=[(1262,820),(1190,852),(1140,884),(1100,934)],h='rest',a=80,f=1),ab=dict(sp=[(1390,824),(1430,862),(1466,892),(1474,942)],h='rest',a=86,f=1))
PU=pull(PU,-52,1190)
def shot10():
    """the rest of him gives up too"""
    shot9()[1](73); w=P(W9[0],over=True); fl=P(mix(w,PU,1),head=dict(y=790,sy=1.12,sx=.86),shell=dict(y=716,r=20),body=[(x,y+(8 if y<790 else 0))+tuple(z) for x,y,*z in PU['body']],L=((-30,-96),(6,-150)),R=((36,-90),(104,-116)),eyes=dict(up=.9,lo=.1))
    Nn=Track().at(0,w).at(8,mix(w,PU,.12)).at(10,mix(w,PU,.42)).at(12,mix(w,PU,.8)).at(13,fl).at(16,P(PU,head=dict(y=768),L=((-16,-128),(34,-204)),R=((44,-116),(96,-176)),eyes=dict(up=.7))).at(18,PU)
    Mm=snore(Track().at(0,ASL),0,46,30,4)
    return 44,lambda i:two('night',Mm.get(i),Nn.get(i),(),by=(-7 if i==13 else 3 if i in(14,15) else 0))
def shot10b():
    r=P(ASL,open=20); 
    Mm=Track().at(0,AIN).at(6,P(AIN,head=dict(y=408,r=5,sy=1.05),open=20)).at(14,P(mix(AIN,AOUT,.5),open=40,bite=(96,268,-20,1.0))).at(16,P(AOUT,open=60,head=dict(y=466,r=20,sy=.95,sx=1.03),bite=(120,292,10,1.05),drool=None)).at(28,P(AOUT,open=58,head=dict(y=462,r=19,sy=.96,sx=1.02),drool=None)).at(34,P(AOUT,open=40)).at(37,AOUT)
    Mm.at(24,P(AOUT,open=62,head=dict(y=468,r=20,sy=.95,sx=1.03),bite=(134,300,30,1.05),drool=None))
    C=Track().at(0,None).at(28,(772,776,50)).at(30,(802,742,120)).at(32,(844,730,190)).at(34,(878,764,240)).at(36,(885,772,280)).at(38,(887,752,320)).at(40,(885,778,366))
    up=P(PU,eyes=dict(px=-.95,py=.2,up=0),L=((-6,-126),(66,-176)),R=((46,-104),(146,-120))); q=P(PU,eyes=dict(px=-.6,py=.5,up=.36)); Nn=Track().at(0,PU).at(38,q).at(41,mix(PU,up,.6)).at(43,mix(PU,up,1.15)).at(45,up).at(56,P(up,eyes=dict(up=.98))).at(58,up)
    def f(i):
        c=C.get(i); inb=c and i>=34; k={34:4,35:4,36:-2,37:-2}.get(i,0)
        return two('night',Mm.get(i),Nn.get(i),(),by=k,cam=CAM8,chipz=(c,) if inb else (),extra=(lambda s:chip(s,*c)) if c and not inb else None)
    return 66,f
def shot11():
    up=P(PU,eyes=dict(px=-.95,py=.2,up=0),L=((-6,-126),(66,-176)),R=((46,-104),(146,-120)))
    H1=P(mix(up,W1,.45),over=True,mouth='shut',eyes=dict(up=.3,lo=.1),af=dict(sp=[(1290,760),(1216,770),(1190,810),(1230,850)],h='fist',a=20,f=1),ab=dict(sp=[(1420,760),(1500,770),(1520,816),(1470,850)],h='fist',a=160,f=-1))
    Nn=Track().at(0,H1).at(2,mix(H1,W1,1.08)).at(4,W1).at(9,W13).at(11,mix(W13,W3,1.12)).at(13,W3); rev(Nn,15,7); Nn.at(29,'smear').at(30,LS).at(32,mix(LS,L0,.55)).at(34,L0)
    for k in range(1,18): Nn.at(34+k*4,crawl(.018*k if k<7 else .108,k*2 if k<7 else 0))
    drag(Nn); Mm=snore(Track().at(0,ASL),0,46,30,10)
    BIG=P(AIN,open=52,head=dict(y=408,r=6,sy=1.06)); SH=P(ASL,mouth='shut',open=0,head=dict(y=450,r=17,sy=.95,sx=1.03),drool=None); Mm.at(50,mix(ASL,BIG,.6)).at(52,BIG).at(68,P(BIG,open=58,bite=(112,262,-60,1.0))).at(70,SH).at(72,P(SH,head=dict(y=438,r=13,sy=1.02,sx=1.0))).at(74,P(SH,head=dict(y=442,r=14,sy=1,sx=1)))
    r=P(SH,head=dict(y=442,r=14,sy=1,sx=1)); Mm.at(84,P(r,mouth='c2')).at(87,P(r,mouth='c4')).at(91,P(r,mouth='c2')).at(94,r)
    C=Track().at(0,(BX,778,6)).at(54,(BX-2,775,0)).at(56,(BX+1,778,9)).at(58,(BX-4,773,-8)).at(60,(BX+1,778,10)).at(62,(BX-10,762,-20)).at(64,(BX-34,728,-80)).at(66,(BX-70,716,-150)).at(68,None)
    def f(i):
        n=Nn.get(i); sm=n=='smear'; q=smoke(i,15,29); m=Mm.get(i); c=C.get(i); inb=c and c[1]>764
        if not sm and i>=57: n=P(n,eyes=dict(px=-.95,py=.25 if i<64 else .05,up=.0,lo=0,pr=8 if i<74 else 5),mouth='oh')
        return two('night',m,None if sm else n,(),chipz=(c,) if inb else (),pre=(lambda s:(q(s),smear(s))) if sm else q,extra=(lambda s:chip(s,*c)) if c and not inb else None)
    return 104,f
SHOTS=[shot1,shot2,shot3,shot4,shot5,shot5b,shot5c,shot5d,shot6,shot7,shot8,shot9,shot10,shot10b,shot11]
NAMES='A1 A2 A3 A4 A5 AB AC AD A6 A7 A8 A9 A10 A10B A11'.split()
def total():
    n=0;o=[]
    for sh in SHOTS: d,f=sh(); o.append((n,d,f)); n+=d
    return n,o
def part(out,a,b):
    n,o=total(); b=min(b,n)
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p {out}',shell=True,stdin=subprocess.PIPE)
    for i in range(a,b):
        for s,d,f in o:
            if s<=i<s+d: p.stdin.write(np.ascontiguousarray(f(i-s).a[:,:,:3]).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    n,o=total(); c=sys.argv[1]
    if c=='len': print(n,[(k,a,d) for k,(a,d,_) in zip(NAMES,o)])
    if c=='strip':
        k,a,b,st,co=map(int,sys.argv[2:7]); d,f=SHOTS[k-1](); ims=[]
        for i in range(a,min(b,d),st):
            im=cv2.resize(cv2.cvtColor(f(i).a[:,:,:3],cv2.COLOR_RGB2BGR),(480,270),interpolation=cv2.INTER_AREA); cv2.putText(im,str(i),(6,20),0,.6,(0,0,255),2); ims.append(im)
        while len(ims)%co: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[7],np.vstack([np.hstack(ims[j:j+co]) for j in range(0,len(ims),co)]),[1,88])
    if c=='one': k,i=map(int,sys.argv[2:4]); SHOTS[k-1]()[1](i).png(sys.argv[4])
    if c=='render':
        out=sys.argv[2]; h=n//2; pid=os.fork()
        if pid==0: part('/tmp/lc_a.mp4',0,h); os._exit(0)
        part('/tmp/lc_b.mp4',h,n); os.waitpid(pid,0)
        open('/tmp/lc_l.txt','w').write("file '/tmp/lc_a.mp4'\nfile '/tmp/lc_b.mp4'\n"); subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i /tmp/lc_l.txt -c copy {out}',shell=True,check=True); print(n)
