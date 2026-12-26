"""THE DOOR. Somebody rings. Two metres. python3 dr.py len | strip k a b step cols out | one k f out | render out"""
from dr_cast import *
CO=(20,342,.52)                                    # the couch inside the wide picture
def couch(s,*who):
    lw=s.lw; s.lw=lw/.52**.55
    with s.at(CO[0],CO[1],0,CO[2]): [w(s) for w in who]
    s.lw=lw
def cx(x,y): return (CO[0]+x*CO[2],CO[1]+y*CO[2])
def sl(s,n,x,y,k,f=1,r=0): shadow(s,x-10*f*k,y+4,250*k,34*k); put(s,n,x,y,k,f,r)
def aim(i,a,b,f0,f1): return a+(b-a)*max(0,min(1,(i-f0)/(f1-f0)))
def clutter(s,bowl_=True):
    popcorn(s,1386,1000,.17)
    if bowl_:
        with s.at(CO[0]+885*CO[2],CO[1]+806*CO[2],0,CO[2]): lw=s.lw; s.lw=lw*1.4; bowl(s,0,0,()); bowl_front(s,0,0); s.lw=lw
SZ=dict(jump=.47,rug=.37,door=.27)
# ============================================================== 1  somebody rings
def s1():
    M0=P(MOOSE,ar=MS['ar'],eyes=dict(px=0,py=.1,up=.5)); N0=P(SNAIL,eyes=dict(up=.46),af=dict(sp=[(1290,596),(1240,650),(1216,700),(1262,744)],h='rest',a=30,f=1))
    def belly(k): 
        m=P(M0,eyes=dict(px=.05,py=.9,up=.42)); B=[list(p) for p in m['body']]
        for q,d in((3,-16),(4,-10),(7,10),(8,16),(5,4),(6,4)): B[q][0]+=d*k
        m['body']=[tuple(p) for p in B]; return m
    UP=P(M0,eyes=dict(px=.85,py=-.1,up=.22),ear=-18,head=dict(y=352)); LK=P(MS,eyes=dict(px=.9,py=.2,up=.4,upf=.4,lo=0)); NO=P(M0,eyes=dict(up=.98),head=dict(y=384,sy=.97)); NOT=P(M0,eyes=dict(px=0,py=.1,up=.62),head=dict(y=380))
    Mm=Track().at(0,M0).at(26,belly(.6)).at(28,belly(1.4)).at(31,belly(.2)).at(34,belly(1.2)).at(37,belly(.1)).at(40,belly(.7)).at(43,P(M0,eyes=dict(px=.05,py=.9,up=.42))).at(54,P(UP,head=dict(y=340,sy=1.04))).at(56,UP).at(76,P(M0,eyes=dict(up=.97),head=dict(y=372))).at(78,LK).at(98,NO).at(104,NOT)
    N1=P(N0,eyes=dict(px=-.7,py=.7,up=.3)); NU=P(N0,head=dict(y=392,r=2),eyes=dict(px=.9,py=0,up=.05),L=((-30,-122),(-34,-194)),R=((34,-126),(58,-206))); NL=P(SW,eyes=dict(px=-.85,py=.1,up=.36,lo=0,tilt=0),af=N0['af']); NH=P(NU,eyes=dict(px=.9,py=-.1,up=0),mouth='oh')
    Nn=Track().at(0,N0).at(30,N1).at(54,P(NU,head=dict(y=378,sy=1.05))).at(56,NU).at(80,NL).at(100,P(NU,eyes=dict(up=.97))).at(102,NH)
    EB=P(N0,eyes=dict(px=-.85,py=.8,up=.24)); Nn.at(8,EB).at(20,P(N0,eyes=dict(up=.97))).at(23,N0)
    return 104,lambda i:two('day',Mm.get(i+12),Nn.get(i+12) if i>=24 else Nn.get(i),(),bx=885)
# ============================================================== 2  the headband
def s2():
    E=Track().at(0,dict(px=.9,py=-.1,up=0)).at(6,dict(px=.6,py=.1,up=.36,lo=.2,tilt=12)).at(22,dict(up=.98)).at(26,dict(px=.7,py=.1,up=.40,lo=.24,tilt=16))
    B=Track().at(0,0).at(10,6).at(12,30).at(14,56).at(16,66).at(20,72).at(22,-10).at(24,5).at(26,0)
    Mo=Track().at(0,'oh').at(6,'shut').at(12,'grit').at(22,'yell').at(26,'grit')
    X=Track().at(0,0).at(22,14).at(24,-5).at(26,0)
    def f(i):
        b=B.get(i); x=X.get(i)
        def d(s):
            with s.at(1330,430+x*.4,0,1+x*.0016,1-x*.005):
                lw=s.lw; s.lw=lw*.95; shell(s,60,150,-10,1.35); front(s,Mo.get(i),E.get(i),band=max(b,-8))
                if 8<=i<24:
                    hx,hy=(44,-52-b) if i<22 else (96,-120)
                    s.limb([(66,170),(150,120),(150,10),(hx+40,hy-6)],[40,34,32,30],N['skin'],9,join=1,end=1); mitt(s,hx+40,hy+10,200 if i<22 else 186,'pinch' if i<22 else 'open',-1,1.15); (i<22) and s.shape([(6,-46-b*.86),(30,-50-b),(56,-54-b),(56,-30-b),(30,-26-b),(6,-24-b*.86)],N['band'],0)
                s.lw=lw
        return two('day',None,None,(),cam=(2.5,1330,430,960,650),extra=d)
    return 40,f
# ============================================================== 3  down he goes
def s3():
    MM=P(MOOSE,ar=MS['ar'],eyes=dict(px=.5,py=.3,up=.55)); M2=P(MS,eyes=dict(px=.95,py=.8,up=.42,upf=.42,lo=0)); Mm=Track().at(0,MM).at(26,P(MM,eyes=dict(up=.97))).at(28,M2)
    A=P(SNAIL,eyes=dict(px=.7,up=.3),mouth='grit'); J=P(W2,eyes=dict(px=.5,up=0)); HO=P(SNAIL,eyes=dict(px=-.85,py=0,up=.2),mouth='grit',af=dict(sp=[(1290,596),(1220,560),(1150,520),(1110,440)],h='open',a=-84,f=1))
    T=Track().at(0,(HO,1330,838,1,1,1)).at(12,(W1,1380,838,1,1,1)).at(16,(W2,1480,700,1,1.1,.94)).at(18,(J,1660,560,1,1,1)).at(20,(J,1880,640,1,1,1)).at(22,(J,2060,880,1,1.12,.92)).at(24,(W1,2120,1092,1,.8,1.2)).at(26,(W1,2120,1092,1,.93,1.06)).at(28,(P(SNAIL,mouth='grit',eyes=dict(px=-.8,py=.1,up=.3,tilt=-8)),2120,1092,-1,1,1))
    def f(i):
        n,x,y,fl,sy,sx=T.get(i)
        def d(s):
            couch(s,lambda s:sitting(s,Mm.get(i)))
            clutter(s)
            if y>880: X,Y=cx(x,y); shadow(s,X,Y+3,108,16)
            X,Y=cx(x,y)
            lw=s.lw; s.lw=lw/.52**.55
            kk=.52 if i<16 else SZ['jump']; j=((-1)**(i//2)*1.2 if i>=36 else 0)
            with s.at(X+j+(max(0,i-34)//4)*2,Y,0,kk*fl*sx,kk*sy): 
                with s.at(-1400,-838): draw_snail(s,n)
            s.lw=lw
        return stage('wide',d)
    return 52,f
# ============================================================== 4  how far it is
def s4():
    Z=Track().at(0,0); [Z.at(20+k*3,k) for k in range(1,8)]
    U=Track().at(0,0).at(20,-14).at(24,30).at(26,90).at(28,130).at(30,150).at(33,132).at(36,138); K=Track().at(0,0).at(26,16).at(28,-14).at(30,8).at(32,0)
    def f(i):
        u=U.get(i); 
        def d(s):
            with s.at(960,1024,0,.98): snail_back(s,((-52-u*.12,-420-u,0),(54+u*.12,-430-u*.92,0)),0,K.get(i))
        return stage(f'hall{Z.get(i)}',d)
    return 66,f
# ============================================================== 5  gulp. and go
def s5():
    E=Track().at(0,dict(px=0,py=-.2,up=0,pr=5)).at(14,dict(up=.97)).at(17,dict(px=0,py=.1,up=.42,lo=.26,tilt=16))
    Y=Track().at(0,0).at(8,10).at(10,-8).at(12,0).at(30,0)
    def f(i):
        j=((-1)**(i//2)*(1.5+(i-22)*.35)) if i>=22 else 0
        def d(s):
            with s.at(960+j*2,640+Y.get(i),0,2.35):
                lw=s.lw; s.lw=lw*.52
                shell(s,(6 if i<22 else 6+j),120,0 if i<22 else 0,1.9,1,None if i<22 else (i//2)*38)
                front(s,'oh' if i<12 else 'shut' if i<17 else 'grit',E.get(i),j*.6); s.lw=lw
        return stage('back5',d)
    return 44,f
# ============================================================== 6  the start (seen from the skirting board)
def flip_snail(n): return n
def s6():
    LSx=P(LS,over=False); T=Track(); 
    T.at(0,W3); rev(T,0,8); T.at(16,'smear').at(17,LS).at(19,mix(LS,L0,.55)).at(21,L0)
    for k in range(1,12): T.at(21+k*4,crawl(.022*k,k*2))
    drag(T)
    def f(i):
        n=T.get(i)
        def d(s):
            s.line([(190,838),(168,896),(150,958)],13,0,0,c='#fbf6ea'); s.line([(176,836),(154,896),(136,958)],3,1,1); 
            with s.at(1960,30,0,-1,1):
                shade_=[(1290,846),(1500,836),(1800,816),(1760,860),(1400,880),(1300,872)]; s.flat(shade_,'#5a3a24',70)
                if i<26: smoke(i,0,16)(s)
                if n=='smear': smear(s)
                else: draw_snail(s,n)
        return stage('floor',d)
    return 52,f
# ============================================================== 7  the jungle
def strand(s,x,y0,y1,b=0,w=92,c='#a5713a',top=True,bot=True):
    P_=[(x-w/2+b,y0),(x-w*.46+b*.4,(y0+y1)/2),(x-w*.5,y1-50),(x-w*.2,y1),(x+w*.3,y1+4),(x+w*.5,y1-50),(x+w*.46+b*.4,(y0+y1)/2),(x+w/2+b,y0)]
    if not bot: P_=[(x-w/2+b,y0,1),(x-w*.46+b*.4,(y0+y1)/2),(x-w*.48,y1-24,1),(x+w*.48,y1+16,1),(x+w*.46+b*.4,(y0+y1)/2),(x+w/2+b,y0,1)]
    s.shape(P_,c,10)
    for j in range(max(2,int((y1-y0)/110))): y=y0+50+j*104; s.line([(x-w*.34,y),(x+w*.06,y+26),(x+w*.36,y+20)],5,1,1,c='#7a4c22')
SL0=dict(sp=[(1284,600),(1200,560),(1170,470),(1236,400)],h='fist',a=-60,f=1); SL1=dict(sp=[(1284,600),(1210,600),(1130,590),(1060,560)],h='fist',a=186,f=-1); SL2=dict(sp=[(1284,600),(1230,660),(1170,720),(1110,760)],h='fist',a=140,f=-1)
def hack(k,i=0):
    """0 ready, 1 raised, 2 through, 3 down"""
    a=(march(i)['af'],SL0,SL1,SL2)[k]; n=march(i,eyes=dict(px=-.8,py=(0,-.2,.2,.5)[k],up=.24,lo=.12,tilt=-12),mouth=('shut','grit','yell','grit')[k]); n['af']=a; n['head']['x']+=(0,16,-14,-10)[k]; n['head']['r']=(-4,8,-12,-10)[k]; return n
def swordhand(s,n,ang): x,y=n['af']['sp'][-1][:2]; pick(s,x,y,ang,250)
ANG=(-110,-30,182,140)
def s7():
    X=lambda i:380+aim(i//3*3,0,190,0,22)+aim(i//3*3,0,240,44,72)
    H_=Track().at(0,0).at(22,1).at(30,2).at(32,3).at(40,0).at(66,1).at(72,2).at(74,3).at(86,0)
    F1=Track().at(0,None).at(30,(0,0)).at(32,(30,6)).at(34,(110,20)).at(36,(240,46)).at(38,(420,80)).at(40,(700,120))
    F2=Track().at(0,None).at(72,(0,0)).at(74,(30,-6)).at(76,(110,-20)).at(78,(240,-46)).at(80,(420,-80)).at(82,(700,-120))
    def f(i):
        k=H_.get(i); w=0 if k else i//4; n=hack(k,w); x=X(i) if k==0 else X(i)
        def d(s):
            for q,(xs,F) in enumerate(((800,F1),(1290,F2))):
                g=F.get(i)
                if g is None: strand(s,xs,-60,930,30-60*q)
                else:
                    strand(s,xs,-60,430,30-60*q,bot=False); 
                    with s.at(xs+g[1]*2.2,640+g[0],g[1]): s.shape([(-44,-230,1),(44,-206,1),(46,200),(20,280),(-20,280),(-46,200)],'#a5713a',10); [s.line([(-32,y),(6,y+24),(32,y+18)],5,1,1,c='#7a4c22') for y in(-140,-40,60,160)]
            sh=x; shadow(s,sh,948,190,22,c='#5a2420')
            lw=s.lw; s.lw=lw/.8**.6
            with s.at(sh,946,0,-.80,.80):
                with s.at(-1400,-838):
                    draw_snail(s,P(n,af=None)); swordhand(s,n,ANG[k]); narm(s,n['af'])
                    if k==2: s.shape([(1236,360,1),(1080,420),(960,560),(900,700,1),(1010,600),(1120,500)],'#fbf6ea',0)
            s.lw=lw
            strand(s,120,-60,1000,-50,120,'#7d4f26'); strand(s,1800,-60,1010,60,130,'#7d4f26')
        return stage('jungle',d)
    return 100,f
# ============================================================== 8  the same thing, from the couch
def s8():
    M2=P(MS,eyes=dict(px=.9,py=.95,up=.40,upf=.40,lo=0),head=dict(r=5,x=560,y=372)); Mm=Track().at(0,M2).at(26,P(M2,eyes=dict(up=.97,upf=.97))).at(28,M2)
    H_=Track(); [H_.at(k*10,1).at(k*10+4,2).at(k*10+6,3) for k in range(7)]
    def tassel(s,x,y,h=66,b=0,cut=False):
        w=15; Q=[(x-w/2,y),(x-w*.6+b*.4,y-h*.55),(x-w*.4+b,y-h+6),(x+b,y-h),(x+w*.5+b,y-h+8),(x+w*.6+b*.4,y-h*.55),(x+w/2,y)] if not cut else [(x-w/2,y,1),(x-w*.55,y-h*.34,1),(x+w*.55,y-h*.26,1),(x+w/2,y,1)]
        s.shape(Q,'#a5713a',6); [s.line([(x-4+b*.4,y-h*u),(x+4+b*.4,y-h*u+4)],2.5,1,1,c='#7a4c22') for u in((.3,.55,.78) if not cut else (.14,))]
    def f(i):
        def d(s):
            couch(s,lambda s:sitting(s,Mm.get(i))); clutter(s); h=H_.get(i)
            row=[(1184+q*7,862+q*13.2) for q in range(10)]
            for q in(0,1,2,3,4): tassel(s,row[q][0],row[q][1],62+(q%3)*6,(4,-3,6)[q%3])
            n=hack(h); X,Y=1186,942; shadow(s,X,Y+2,84,12); lw=s.lw; s.lw=lw/SZ['rug']**.5
            with s.at(X,Y,0,-SZ['rug'],SZ['rug']):
                with s.at(-1400,-838): draw_snail(s,P(n,af=None)); swordhand(s,n,ANG[h]); narm(s,n['af'])
            s.lw=lw
            for q in(5,6): tassel(s,row[q][0]+36,row[q][1]+4,60,0,cut=True)
            b=(0,-7,10)[h-1] if h else 0; tassel(s,1300,950,70,b+4); tassel(s,1318,962,64,b*.6)
            with s.at(1392,968,80): tassel(s,0,0,58)
            with s.at(1356,1000,104): tassel(s,0,0,54)
            for q in(8,9): tassel(s,row[q][0]+10,row[q][1]+10,58,5)
        return stage('wide',d,cam=(1.32,760,640,1000,560))
    return 58,f
# ============================================================== 9  on the landing
def man(s,x,y,k=1.,f=1,**q):
    shadow(s,x-10,y+8,170*k,24*k,c='#3a3a30')
    with s.at(x,y,0,k*f,k): guy(s,**q)
def s9():
    def f(i):
        q=dict(arm='box',eyes=dict(px=-.5,py=0,up=.42))
        if i<8 or 14<=i<22: q.update(arm='bell')
        elif i>=36 and i<62: q.update(arm='watch',eyes=dict(px=-.5,py=.75,up=.34),head=(0,4,-6))
        elif i>=62: q.update(mouth='oh' if i<70 else 'shut',eyes=dict(px=-.5,py=0,up=.62),head=(0,6,3))
        y=0 if i<8 or 14<=i<22 else 3
        return stage('land',lambda s:(s.ell(1068,440,13,13,'#a83c30' if q['arm']=='bell' else '#d9695a',4),man(s,1376,952,**q),None),cam=(1.75,1330,440,1020,540) if i>=36 else None)
    return 78,f
# ============================================================== 10  the desert
def s10():
    St=Track().at(0,0).at(52,1).at(86,0)
    def f(i):
        a=min(i,52)+max(0,i-86); x=340+(a//3)*15; st=St.get(i)
        th=i*.075; fx,fy=1050+430*math.cos(th),230+70*math.sin(th); fl=1 if math.sin(th)>0 else -1
        def d(s):
            shadow(s,fx,760,40,7,50,'#a0502a'); shadow(s,1230,918,150,20,c='#a0502a'); popcorn(s,1230,884,1.25)
            if st==0: n=march(i//4,mouth='pant',eyes=dict(px=-.5,py=.2,up=.58),sweat=((-96,-20+(i%12)*2,1.0),(90,-10+((i+6)%12)*2,.8)))
            else: n=march(0,mouth='shut' if i<58 else 'oh' if i<64 or i>=76 else 'shut',eyes=dict(px=-.9,py=.55,up=.05 if i>=56 else .5,lo=0,tilt=0),sweat=((-96,-6,1.0),)); n['head']['y']+=6 if 66<=i<70 else 0
            sl(s,n,x,872+(x-340)*.03,.62,-1); fly(s,fx,fy,i//2,.95,-1 if fl<0 else 1)
        return stage('desert',d,cam=(1.75,860,760,960,600) if 52<=i<90 else None)
    M3=P(MOOSE,ar=MS['ar'],eyes=dict(px=.85,py=.35,up=.55)); M4=P(M3,eyes=dict(px=0,py=.1,up=.6))
    def g(i):
        if i<90: return f(i)
        i-=90
        def d(s):
            couch(s,lambda s:sitting(s,M3 if i<22 else P(M3,eyes=dict(up=.97)) if i<25 else M4)); clutter(s)
            n=march(0,mouth='oh',eyes=dict(px=-.9,py=.55,up=.05)); shadow(s,1270,1006,70,10); lw=s.lw; s.lw=lw/.32**.5
            with s.at(1262,1004,0,-.32,.32):
                with s.at(-1400,-838): draw_snail(s,n)
            s.lw=lw; fly(s,1340+44*math.cos(i*.16),850+12*math.sin(i*.16),i//2,.22,-1 if math.sin(i*.16)<0 else 1)
        return stage('wide',d,cam=(1.32,760,640,1000,560))
    return 128,g
# ============================================================== 11  the mountain
def s11():
    path_=[(500,610),(570,540),(640,452),(706,372),(778,300),(840,252)]
    def f(i):
        def d(s):
            for x,y,r,k in((300,300,0,1.0),(1500,240,0,1.2)): s.shape([(x-120*k,y),(x-90*k,y-40*k),(x-20*k,y-60*k),(x+50*k,y-44*k),(x+120*k,y-10*k),(x+90*k,y+14*k),(x-80*k,y+14*k)],'#fdfaf0',0)
            if i<50:
                q=min(4,i//10); u=(i%10); t=0 if u<5 else (.5 if u<7 else 1); (x0,y0),(x1,y1)=path_[q],path_[q+1]; x,y=x0+(x1-x0)*t,y0+(y1-y0)*t
                n=march(0,mouth='grit',eyes=dict(px=-.6,py=-.2,up=.2,tilt=-10)); n['af']=SL0 if u<5 else SL1; n['head']['x']+=0 if u<5 else -16
                lw=s.lw; s.lw=lw/.32**.5
                with s.at(x,y,-46,-.32,.32):
                    with s.at(-1400,-838): swordhand(s,n,-40 if u<5 else 176); draw_snail(s,n)
                s.lw=lw
            elif i<82:
                k=i-50; n=march(0,mouth='yell' if k>=10 else 'grit',eyes=dict(px=-.4,py=-.4,up=0 if k>=10 else .2))
                n['af']=SL0 if k<6 else dict(sp=[(1284,600),(1200,560),(1150,470),(1160,370)],h='fist',a=-84,f=1); n['ab']=dict(sp=[(1392,600),(1470,560),(1510,470),(1490,370)],h='fist',a=-100,f=1) if k>=12 else n['ab']
                if k>=6: sockflag(s,962,(270 if k>=8 else 236),(0,8,0,-8)[(i//3)%4])
                lw=s.lw; s.lw=lw/.32**.5
                with s.at(872,244-(10 if 10<=k<13 else 0),0,-.32,.32):
                    with s.at(-1400,-838): draw_snail(s,n)
                s.lw=lw
            else:
                sockflag(s,962,270,(0,8,0,-8)[(i//3)%4]); k=(i-82)/2
                SL,_,_2=curve([(880,238),(960,272),(1050,382),(1190,472),(1290,592),(1460,692),(1620,802),(1980,902),(2200,960)],False,4); q=int(min(len(SL)-20,(max(0,int(k)-1)*.09)**1.35*len(SL)*1.0)); q=max(6,q)
                pts=[tuple(p) for p in SL[6:q:10]]
                if len(pts)>2: s.line([(x-6,y-5) for x,y in pts],7,0,1,c='#fbf7ee')
                x,y=SL[q]; t=SL[min(len(SL)-1,q+14)]-SL[max(0,q-14)]; r=math.degrees(math.atan2(t[1],t[0])); lw=s.lw; s.lw=lw/.34**.5
                n=P(PU,mouth='yell',eyes=dict(up=0,px=-.6,py=0,lo=0,tilt=0),L=((10,-120),(100,-120)),R=((40,-100),(140,-60)),af=dict(sp=[(1262,800),(1200,740),(1140,690),(1090,640)],h='open',a=-130,f=1),ab=dict(sp=[(1390,790),(1430,730),(1440,660),(1410,600)],h='open',a=-100,f=1))
                with s.at(x,y,r,-.34,.34):
                    with s.at(-1440,-850): draw_snail(s,n)
                s.lw=lw
                if k>3 and x<1960: puff(s,x-90,y-40,.5,int(k)%3)
        return stage('mountain',d)
    return 112,f
# ============================================================== 12  night, a fire, company
def s12():
    FX=Track().at(0,None).at(40,(1700,.0)).at(44,(1640,.0)).at(48,(1580,0)).at(66,(1500,0)).at(70,(1440,0)).at(74,(1390,0))
    FE=Track().at(0,dict(px=-.8,py=0)).at(54,dict(up=.97)).at(57,dict(px=-.8,py=.1)).at(80,dict(px=-.8,py=-.1)).at(112,dict(px=-.7,py=.3)).at(128,dict(up=.97)).at(131,dict(px=-.5,py=.2,up=.3))
    off=12; ST=Track().at(0,'toast').at(44,'see').at(84,'give').at(104,'gave').at(128,'rest')
    def f(i):
        i+=off; st=ST.get(i); fb=FX.get(i)
        e=dict(px=-.6,py=.5,up=.5) if st in('toast','rest') else dict(px=-.95,py=0,up=.05 if i<56 else .3)
        if st=='rest': e.update(up=.62)
        n=march(0,eyes=e,mouth='shut' if st!='see' or i>=56 else 'oh'); n['head'].update(r=0,y=412); n['shell'].update(r=0)
        AR=dict(toast=[(1284,600),(1216,640),(1150,630),(1096,600)],see=[(1284,600),(1216,640),(1150,630),(1096,600)],give=[(1284,600),(1200,600),(1110,560),(1030,540)],gave=[(1284,600),(1216,640),(1150,650),(1090,650)],rest=[(1284,600),(1230,650),(1210,700),(1256,742)])
        n['af']=dict(sp=AR[st],h='fist' if st!='rest' else 'rest',a=182 if st!='rest' else 30,f=-1 if st!='rest' else 1)
        def d(s):
            shadow(s,560,974,220,26,60,'#5a2c1a')
            lw=s.lw; s.lw=lw/.78**.6
            with s.at(560,966,0,-.78,.78):
                with s.at(-1400,-838):
                    if st!='rest':
                        x,y=n['af']['sp'][-1]; a={'toast':176,'see':176,'give':188,'gave':176}[st]; pick(s,x,y,a,300)
                        if st!='gave' and i<98: r=math.radians(a); chip(s,x+math.cos(r)*290,y+math.sin(r)*290,20,1.1)
                    draw_snail(s,n)
            s.lw=lw; match(s,960,980,i//3,.78)
            if fb:
                x=fb[0]; q=(i//2)%2; eat=104<=i<128
                shadow(s,x,980,100,16,60,'#5a2c1a'); fluff(s,x,972,.95,FE.get(i),sq=(.88 if (40<=i<50 or 66<=i<76) and q else 1.0) if not eat else (1.0,.92)[(i//3)%2],i=i//6 if i<76 else 12,mouth='o' if 80<=i<104 else 'smile' if i>=128 else None)
                if eat and i<112: chip(s,x-14,926+(i//3%2)*3,10,.62)
                elif eat and i<120: chip(s,x-14,930+(i//3%2)*3,40,.34)
            if 98<=i<104: q_=(i-98)//2; X_,Y_=((1010,700),(1160,640),(1300,770))[q_]; chip(s,X_,Y_,q_*110,.86)
        return stage('camp',d,tint=(1,.85,.72),cam=(1.5,1100,860,960,750) if 80<=i<126 else None)
    return 146,f
# ============================================================== 13  still there
def s13():
    def f(i):
        b=(0,3,7,10,7,3)[(i//5)%6]
        def d(s):
            man(s,1376,952,arm='box',eyes=dict(up=.97),head=(-8,10+b,-10-b*.5),box=(0,14+b*.5,3),mouth='yawn' if b>5 else 'shut')
            w_=[(1330,300+b),(1100,300),(960,240),(956,96)]; [s.line([(1240,330+b),p],2.2,0,0,c='#d8dcea') for p in((960,110),(960,220),(1096,398),(1000,520))]; [s.line([(1240+(960-1240)*t,330+b+(110-330)*t),(1240+(960-1240)*t+8,330+(220-330)*t+4),(1240+(1096-1240)*t,330+(398-330)*t+10)],2,0,0,c='#d8dcea') for t in(.3,.52,.74,.93)]
            x=1120; s.line([(x,-20),(x+2,250+b*2)],2.5,0,0,c='#d8dcea'); s.ell(x+2,268+b*2,17,15,'#3a3a4c',5); [s.line([(x+2,266+b*2),(x+2+q*26,252+b*2+abs(q)*4),(x+2+q*32,276+b*2)],4,0,1) for q in(-1.2,-.7,.7,1.2)]; s.ell(x-4,266+b*2,4,4,WHITE,0); s.ell(x+8,266+b*2,4,4,WHITE,0)
        return stage('landn',d,tint=(.78,.76,.94))
    return 60,f
# ============================================================== 14  there it stands
def s14():
    U=Track().at(0,0).at(26,60).at(28,130).at(30,190).at(33,176).at(56,176).at(60,60).at(62,-60).at(64,-84).at(66,-74)
    def f(i):
        y=1200-min(i,20)//4*24 if i<20 else 1080; u=U.get(i); dr=u<0
        def d(s):
            with s.at(960,y,0,.74):
                k=((-66-u*.1,-420-u,-20),(66+u*.1,-430-u,20)) if not dr else ((-120,-420-u*1.9,-50),(120,-430-u*1.9,50))
                snail_back(s,k,0,0)
        s=stage('tower',d); s.a[:]=s.a[:,::-1].copy(); return s
    return 76,f
# ============================================================== 15  up
def s15():
    PT=[]; y=1230
    for k in range(15):                                                    # up, up, a slip, up
        y+=46 if k==8 else -8 if k==9 else -50; PT.append((800+(1230-y)*.42,y))
    K=(0,14,0,-12); A=Track().at(0,0).at(66,-3).at(72,-8).at(78,8).at(80,28).at(82,37).at(84,31).at(86,34)
    def f(i):
        a=A.get(i)
        def d(s):
            if i<72:
                k=min(14,i//4) if i<60 else 14; X,Y=PT[k]; slip=k==8
                if i>=60: X+=(20,44,70)[(i-60)//4]; Y-=(30,84,150)[(i-60)//4]
                lever(s,1420,440,a,1.35); lw=s.lw; s.lw=lw/.72**.6; q=k%2
                with s.at(X,Y,12+(4 if q else -2),.72):
                    for sg in(-1,1):
                        u=0 if (sg>0)==bool(q) else 40
                        if slip: u=-60
                        if i>=60: u=60
                        s.limb([(sg*70,-190),(sg*170,-230-u),(sg*196,-330-u)],[40,32,30],N['skin'],9.5,join=1,end=1); mitt(s,sg*196,-330-u,-90,'open',sg,1.0)
                    e=70 if slip else 0; snail_back(s,((-40-e*.5,-420-e,20-e*.3),(58+e*.5,-430-e,46+e*.2)),0,K[k%4])
                s.lw=lw
            else:
                g=dict(px=0,py=.5,up=0) if i<90 else dict(px=-.6,py=.2,up=.3)
                n=P(SNAIL,mouth='grit' if i<90 else 'shut',eyes=g); n['af']=dict(sp=[(1290,596),(1236,640),(1240,700),(1262,742)],h='rest',a=60,f=1)
                perched(s,1420,440,1.35,a,n,.62,by=-10 if i<76 else 0)
        s=stage('handle',d); s.a[:]=s.a[:,::-1].copy(); return s
    return 100,f
# ============================================================== 16  good evening
def perch(e=None,mouth='shut',**k):
    n=P(SNAIL,mouth=mouth,eyes={**dict(px=-.8,py=-.2,up=.2),**(e or {})}); n['af']=dict(sp=[(1290,596),(1236,640),(1220,700),(1262,744)],h='rest',a=40,f=1); return P(n,**k)
def s16():
    G=Track().at(0,dict(arm='offer',eyes=dict(up=.97))).at(26,dict(arm='offer',eyes=dict(px=-.5,py=.5,up=.6))).at(30,dict(arm='offer',eyes=dict(up=.97))).at(33,dict(arm='offer',eyes=dict(px=-.6,py=.5,up=.36))).at(60,dict(arm='offer',eyes=dict(px=-.6,py=.6,up=.36),box=(-30,-6,0))).at(62,dict(arm='offer',eyes=dict(px=-.6,py=.6,up=.36),box=(-46,-8,0))).at(74,dict(arm='offer',eyes=dict(px=-.4,py=.9,up=.4),box=(-46,-8,0),lid=.5)).at(76,dict(arm='offer',eyes=dict(px=-.4,py=.9,up=.4),box=(-46,-8,0),lid=1))
    Sn=Track().at(0,perch(dict(up=.05),'oh')).at(40,perch(dict(up=.3))).at(74,perch(dict(px=-.8,py=.4,up=.1))).at(84,perch(dict(px=-.8,py=.4,up=0),'oh')).at(104,perch(dict(px=-.8,py=.3,up=.5,tilt=6),'sad'))
    def f(i):
        q=dict(G.get(i)); hd=(0,0,0) if i<26 else (0,6,4)
        def d(s):
            with s.at(690,1260,0,-1.42,1.42): guy(s,age=1,web=1 if i<62 else 0,head=hd,**q)
            perched(s,1690,560,1.25,30,Sn.get(i),.60)
            if 26<=i<34: [s.ell(640+a*40+(i-26)*6,470+b*20+(i-26)*8,10-(i-26),9-(i-26),'#d8d4ca',4) for a,b in((-1,0),(0,2),(1,-1),(2,1))]
            if 76<=i<92:
                k=(i-76)//2; [puff(s,980+a*70+k*8,560-b*30-k*22,1.0+.1*k,min(2,k//3)) for a,b in((-1,0),(0,1),(1,0))]
            if i>=80:                                                     # what lived in there
                t=(i-80)*.35; x,y=980+140*math.sin(t*1.3)+t*14,520-t*34+30*math.cos(t*2.1); w=(1,.35)[(i//2)%2]
                s.shape([(x,y),(x-34,y-34*w),(x-46,y-4),(x-22,y+12)],'#c9b79a',5); s.shape([(x,y),(x+34,y-34*w),(x+46,y-4),(x+22,y+12)],'#c9b79a',5); s.shape([(x-5,y-12),(x+5,y-12),(x+4,y+18),(x-4,y+18)],'#8a765c',4)
        return stage('opened',d)
    return 122,f
# ============================================================== 17  two metres
def s17():
    X=Track().at(0,None).at(24,(560,0)).at(26,(545,-6)).at(28,(700,10)).at(30,(1300,24)).at(32,(1960,16)).at(34,(2150,4)).at(36,(2100,0)).at(62,(2100,0)).at(66,(2010,8)).at(68,(1400,24)).at(70,(760,10)).at(72,(560,-4)).at(74,(548,60)).at(76,(545,120)).at(78,None)
    F2=Track().at(0,640).at(8,640).at(10,900).at(12,1800).at(13,2700).at(14,2560).at(66,2560).at(68,1700).at(70,900).at(72,740)
    seat=P(MS,eyes=dict(px=.95,py=0,up=.46,upf=.46,lo=0)); HD=Track().at(0,0).at(92,.12).at(94,.42).at(96,.8).at(98,1.0).at(110,.62).at(112,.2).at(114,0); OP=Track().at(0,0).at(94,16).at(96,46).at(102,0); CH_=Track().at(0,'shut').at(102,'c2').loop(105,146,['c1','c2','c3','c4'],4)
    REACH=[(130,430),(300,480),(470,440),(642,398)]; IDLE=[(120,440),(200,520),(190,590),(120,610)]; HOLD=[(130,430),(250,480),(390,480),(500,460)]
    R=Track().at(0,IDLE).at(38,lerp_sp(IDLE,REACH,.5)).at(40,lerp_sp(IDLE,REACH,1.04)).at(42,REACH).at(52,lerp_sp(REACH,HOLD,.5)).at(54,HOLD)
    def f(i):
        XY=X.get(i); fo=F2.get(i); has=i>=52
        def moo(s):
            if XY is None:
                if i<8: sitting(s,seat); return
                if i<24:
                    m=P(seat,kn=[(424,912)]); 
                    if i>=14: m['eyes']=dict(px=.95,py=.1,up=.46,upf=.46,lo=0,tilt=0)
                    X0,Y0=640,860; mx,my=(X0+fo)/2,(Y0+1060)/2-abs(fo-X0)*.16
                    s.limb([(X0,Y0),(mx,my),(fo-26,1006),(fo,1062)],[134,112,104,100],M['fur'],9.5); t=np.linspace(.12,.86,int(3+abs(fo-X0)/160))
                    for u in t: px,py=X0+(fo-X0)*u,Y0+(1050-Y0)*u-abs(fo-X0)*.16*(1-(2*u-1)**2); s.line([(px-8,py-6),(px-3,py+12)],5,1,1,c='#5f3826')
                    sitting(s,m)
                    s.shape([(fo-58,1041),(fo-64,1079),(fo-30,1101),(fo+60,1103),(fo+98,1089),(fo+80,1059),(fo+54,1041)],M['hoof'],9.5); return
                dead=dict(px=0,py=.1,up=.5); m=P(MOOSE,eyes=dead,mouth=CH_.get(i),open=OP.get(i)); m['ar']=arm_m(HD.get(i)); m['head']['y']+=(0,10)[98<=i<101]
                draw_moose(s,P(m,ar=None)); hooves(s,m)
                on=92<=i<134
                if on: slheld(s,m['ar'],(566,612+(10 if 98<=i<101 else 0)),1 if i>=102 else 0)
                sleeve(s,m['ar']); lapbox(s)
                if 101<=i<113: q_=(i-101)//2; [puff(s,600+a*60+q_*7,640+b*30-q_*12,.62,min(2,q_//2)) for a,b in((0,0),(1,-1),(-1,1))]
                if i>=116:                                                 # somebody moves out
                    t=(i-116)*.34; x,y=610+90*math.sin(t*1.3)+t*26,560-t*46; w=(1,.35)[(i//2)%2]
                    s.shape([(x,y),(x-34,y-34*w),(x-46,y-4),(x-22,y+12)],'#c9b79a',6); s.shape([(x,y),(x+34,y-34*w),(x+46,y-4),(x+22,y+12)],'#c9b79a',6); s.shape([(x-5,y-12),(x+5,y-12),(x+4,y+18),(x-4,y+18)],'#8a765c',5)
                return
            x,y=XY; ar=dict(sp=[(x+a,b) for a,b in R.get(i)],h='rest' if i<38 else 'open' if i<42 else 'pinch',a=160 if i<38 else -4,f=-1 if i<38 else 1)
            m=P(MS); stand(s,x,[(640,1085),(fo,1085)],m,y=y,head=dict(r=6 if i<66 else -4),eyes=dict(px=.9 if i<66 else -.2,py=.2,up=.46,upf=.46,lo=0),arm=dict(ar=ar))
            if has: pizza_open(s,ar['sp'][-1][0]+130,ar['sp'][-1][1]+6,.95)
        def d(s):
            turn=i>=30; e=dict(up=.97) if 28<=i<32 else dict(px=-.6,py=.2,up=.3)
            with s.at(1540,770,0,.60*(1 if turn else -1),.60): guy(s,age=1,arm='offer' if not has else 'none',eyes=e,lid=1,box=(0,0,0))
            sn=perch(dict(px=-.85 if i<76 else -.95,py=.1 if i<76 else .3,up=0 if i>=12 else .4),'oh' if i>=13 else 'shut'); perched(s,1772,530,.42,30,sn,.24)
            clutter(s); couch(s,moo)
        return stage('wideo',d,cam=(2.15,560,640,960,590) if i>=86 else None)
    return 146,f
def pizza(s,x,y):
    with s.at(x,y,0,1.15):
        s.shape([(-140,-6,1),(-104,-46,1),(168,-54,1),(136,-14,1)],G_['box'],8.5); s.shape([(-10,-20,1),(30,-42,1),(66,-26,1)],'#d9695a',5); s.shape([(-140,-8,1),(136,-16,1),(140,14,1),(-136,22,1)],G_['bdk'],8.5)
# ============================================================== 18  he has seen it all
def s18():
    E=Track().at(0,dict(px=-.9,py=0,up=0)).at(18,dict(up=.97)).at(21,dict(px=0,py=.1,up=0,pr=5)).at(40,dict(px=-.9,py=.4,up=.3)).at(52,dict(px=-.9,py=.6,up=.3))
    def f(i):
        def d(s):
            perched(s,1690,560,1.25,30,perch(E.get(i),'oh' if i<40 else 'shut'),.60)
        return stage('opened',d,cam=(2.0,1430,440,960,580))
    return 60,f
# ============================================================== 19  and back
def s19():
    Z=[0,2,4,5,6,7]; T=Track().at(0,0); [T.at(18+k*3,Z[k]) for k in range(1,6)]
    U=Track().at(0,0).at(18,-14).at(22,40).at(24,100).at(26,150).at(29,134).at(52,134).at(56,30).at(58,0); K=Track().at(0,0).at(60,20).at(62,46).at(64,52).at(70,-20).at(72,8).at(74,0)
    MM=P(MOOSE,ar=MS['ar']); CH_=Track().loop(0,120,['c1','c2','c3','c4'],4)
    def f(i):
        u=U.get(i); b=K.get(i); z=T.get(i)/7; e=lambda a,b_:a+(b_-a)*z**.72; w,bb=e(430,46),e(790,588); q=w*1.62/1920
        j=((-1)**(i//2)*(1.5+(i-78)*.4)) if i>=78 else 0
        def d(s):
            lw=s.lw; s.lw=lw/q**.5
            with s.at(960-900*q,bb-1010*q,0,q): 
                for p in([(-20,790),(960,800),(1940,790)],[(960,460),(958,790)]): s.line(p,9,0,0)
                draw_moose(s,P(MM,mouth=CH_.get(i))); lapbox(s)
            s.lw=lw
            if i>=78: puff(s,700-(i%6)*8,1000,1.1,(i//2)%3); puff(s,1230+(i%6)*8,1004,1.0,((i+2)//2)%3)
            with s.at(960+j*1.5,1024+(8 if 70<=i<73 else 0),0,.98): snail_back(s,((-52-u*.12,-420-u,j),(54+u*.12,-430-u*.92,-j)),0,b+j)
        s=stage(f'back{T.get(i)}',d)
        if i>=116: s.a[:,:,:3]=0
        return s
    return 126,f
SHOTS=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19]
def total():
    n=0;o=[]
    for sh in SHOTS: d,f=sh(); o.append((n,d,f)); n+=d
    return n,o
def part(out,a,b):
    n,o=total(); b=min(b,n); p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p {out}',shell=True,stdin=subprocess.PIPE)
    for i in range(a,b):
        for s,d,f in o:
            if s<=i<s+d: p.stdin.write(np.ascontiguousarray(f(i-s).a[:,:,:3]).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    c=sys.argv[1]
    if c=='len': n,o=total(); print(n,round(n/24,1),[(k+1,a,d) for k,(a,d,_) in enumerate(o)])
    if c=='strip':
        k,a,b,st,co=map(int,sys.argv[2:7]); d,f=SHOTS[k-1](); ims=[]
        for i in range(a,min(b,d),st):
            im=cv2.resize(cv2.cvtColor(f(i).a[:,:,:3],cv2.COLOR_RGB2BGR),(384,216),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{k}:{i}',(6,18),0,.5,(0,0,255),2); ims.append(im)
        while len(ims)%co: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[7],np.vstack([np.hstack(ims[j:j+co]) for j in range(0,len(ims),co)]),[1,88])
    if c=='one': k,i=map(int,sys.argv[2:4]); SHOTS[k-1]()[1](i).png(sys.argv[4])
    if c=='part': part(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
