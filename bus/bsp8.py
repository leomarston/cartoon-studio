"""THE LONG WAY HOME 1 e: rules are rules"""
from btr import *
from bsp2 import inside,folk,SX,PK,sleepq,sleeper
from bsp3 import mcab,MO_T,tk9
from bsp4 import night,stw,CLOUDS
from bsp6 import sparkle9
NETY=150                                                                        # the luggage net
def label(s,x,y,r=0.,k=1.,sw=0.):
    with lwk(s,k),s.at(x,y,r+sw,k): s.line([(0,-46),(0,-20)],4,0,0,c='#a8623a'); s.shape(qd((-18,-14),(0,-30),(18,-14),(18,42),(-18,42)),'#f4e6c0',6); s.ell(0,-12,4.5,4.5,'#a8623a',3); s.shape(rr(-11,4,11,24,4),'#a8623a',4); s.line([(-5,4),(-5,-1),(5,-1),(5,4)],3.4,0,0)
def rulep(s,x,y,w,h,kind,ok):
    """one rule. people with tickets, yes. people without, no. luggage: look at the label"""
    s.shape(rr(x-w/2,y-h/2,x+w/2,y+h/2,10),'#fbf2dc',7); cx,cy=x-w*.2,y
    if kind=='man': s.ell(cx,cy-h*.2,h*.12,h*.12,INK,0); s.shape([(cx-h*.13,cy+h*.32,1),(cx-h*.15,cy-h*.02),(cx,cy-h*.07),(cx+h*.15,cy-h*.02),(cx+h*.13,cy+h*.32,1)],INK,0)
    if kind=='bag': s.shape(rr(cx-h*.24,cy-h*.12,cx+h*.24,cy+h*.28,8),INK,0); s.line([(cx-h*.1,cy-h*.12),(cx-h*.08,cy-h*.26),(cx+h*.08,cy-h*.26),(cx+h*.1,cy-h*.12)],7,0,0)
def book9(s,x,y,k,i,pg):
    """twelve rules and no exceptions. pg: how far he's got"""
    with lwk(s,k),s.at(x,y,0,k):
        s.shape(qd((-640,-330),(640,-330),(640,350),(-640,350)),'#7a2c3c',12); s.shape([(-600,-300,1),(-20,-290),(-4,-270,1),(-4,330,1),(-300,318),(-600,326,1)],'#fbf2dc',9); s.shape([(600,-300,1),(20,-290),(4,-270,1),(4,330,1),(300,318),(600,326,1)],'#fbf2dc',9)
        def man(X,Y,q=1.): s.ell(X,Y-58*q,26*q,26*q,INK,0); s.shape([(X-30*q,Y+66*q,1),(X-34*q,Y-14*q),(X,Y-28*q),(X+34*q,Y-14*q),(X+30*q,Y+66*q,1)],INK,0)
        def yes(X,Y): s.line([(X-26,Y),(X-6,Y+26),(X+34,Y-34)],15,0,0,c='#2f8a5a')
        def no(X,Y): [s.line([(X-28,Y-28*sg),(X+28,Y+28*sg)],15,0,0,c='#d8392f') for sg in(-1,1)]
        man(-470,-130); tk9(s,-330,-120,-6,1.3); yes(-150,-120); s.line([(-560,10),(-60,10)],4,0,0,c='#c8b898')
        man(-470,160); s.shape(qd((-388,120),(-270,120),(-270,196),(-388,196)),None,5,c='#a8a0a0'); no(-150,160)
        s.shape(rr(150,-160,290,-50,14),INK,0); s.line([(185,-160),(192,-196),(248,-196),(255,-160)],13,0,0); label(s,400,-112,0,1.9); yes(520,-120); s.line([(60,10),(560,10)],4,0,0,c='#c8b898')
        s.ell(220,150,74,74,INK,0); s.ell(220,150,42,42,'#fbf2dc',0); s.line([(230,90),(300,60),(330,110)],20,0,0); label(s,410,150,0,1.9); yes(520,160)
# ------------------------------------------------------------------ luggage
def e1():
    d=700; DROP=0; LK=40; ASK=86; SHR=128; BKO=166; PG=(186,226,266,306); IDEA=330; MEA=346; TIE=402; CLK=442; LFT=470; UP_=512; HD=560; SAN=600
    XS=SX[0]+720
    def f(i):
        i=ST(i); sp=i*20.
        if BKO<=i<MEA: # it must be in here somewhere
            j=i-BKO; c=C(960,540); G=np.empty((H,W,3),np.uint8); c0=C(1100,560,1.); G=c0.bg('skyn',.05,-160,-160,1.25); c0.cut(G,'tubn',1.,0,0,1.); G=np.ascontiguousarray(cv2.GaussianBlur(G,(0,0),6)); n=sum(i>=p for p in PG)-1; hp=((-300,-110),(-300,170),(330,-110),(330,170))[max(0,n)]; prev=((-300,-110),(-300,-110),(-300,170),(330,-110))[max(0,n)]; u=S((i-PG[max(0,n)])/8.); X,Y=lerp9(prev[0],hp[0],u),lerp9(prev[1],hp[1],u); u0=pop9(j/12.)
            zc=1.+.10*S((i-PG[3])/14.); 
            def F(s):
                by=lerp9(1500,620,u0); book9(s,960,by,1.18,i,n)
                tx,ty=960+1.18*X+10*math.sin(i*.9)*(1-u),by+1.18*Y+30+(8*abs(math.sin((i-IDEA)*.9)) if i>=IDEA else 0); a9=math.radians(118); L9=350*1.35; HX_,HY_=tx-L9*math.cos(a9)*1.,ty-L9*math.sin(a9)
                with s.at(HX_,HY_,118,1.35,-1.35): shead(s,{**SQ_,'e':(.8,.3),'up':.3 if i<IDEA else .0,'op':4,'br':4 if i<IDEA else -14,'cap':1},6.)
                [s.shape([(960+sg*760+a*70,by+300-40*a),(960+sg*640+a*30,by+230-20*a),(960+sg*560,by+240+14*a),(960+sg*640+a*30,by+290+10*a)],'#5a5f7a',8) for sg in(-1,1) for a in(0,1,2)]
            return pic(G,(F,AM),vign(.4),cam=(gl(i,(PG[2],1.),(PG[3],1.34)),gl(i,(PG[2],960),(PG[3],1190)),gl(i,(PG[2],540),(PG[3],640))))
        c=C(gl(i,(0,900),(LK,780),(BKO,700),(MEA,560),(TIE,520),(LFT,560),(UP_,640),(d,600)),gl(i,(0,600),(BKO,600),(MEA,600),(LFT,600),(UP_,330),(HD,196),(d,190)),gl(i,(0,1.05),(BKO,1.2),(MEA,1.45),(CLK,1.5),(LFT,1.2),(UP_,1.15),(HD,1.7),(d,1.8))); G=inside(c,i,1.,sp,CLOUDS)
        lf=S((i-LFT)/float(UP_-LFT)); pop_=hop((i-UP_)/8.,20); lug=i>=TIE+10
        nx,ny=SX[0]+260,NETY-6                                                 # where he ends up
        def SK(s):
            q=dict(h=(196,-510),ha=18,e=(.7,.5),up=blk(i,20,70,150,390,470,540,up=.33),br=0,sac=.05)
            if i<ASK: q.update(h=(180,-560),ha=12,ar=((40,-300),'fist',80))
            elif i<SHR: q.update(ar=((150,-360-10*math.sin(i*.4)),'flat',-8))
            elif i<BKO: u=S((i-SHR-14)/10.); q.update(h=(150,-590),ha=0,e=(.2,-.7),ar=((150,-360),'flat',-8) if i<SHR+14 else ((lerp9(150,70,u),lerp9(-360,-260,u)),'fist',40))
            elif i<TIE: # hm. hm! coil: yes. handle: yes
                j=i-MEA; ph=j/56.*6.283; q.update(h=(228+40*math.sin(ph),-500+70*math.cos(ph)),ha=20+16*math.sin(ph),e=(.8,.2),br=-6,ar=((250+30*math.sin(ph),-420+60*math.cos(ph)),'point',10,1))
            elif i<CLK: u=S((i-TIE)/10.); q.update(h=(210,-480),ha=26,ar=((lerp9(100,292,u),lerp9(-280,-392,u)),'point',0),op=0)
            elif i<LFT: u=S((i-CLK+6)/5.)*(1-S((i-CLK-6)/7.)); q.update(h=(222,-470),ha=26,op=20*(1-u) if i<CLK else 0,ar=((60,-300),'fist',80))
            elif i<UP_+12: q.update(h=(lerp9(226,150,lf),lerp9(-430,-660,lf)),ha=lerp9(30,-46,lf),op=5,al=((lerp9(250,170,lf),lerp9(-300,-600,lf)),'flat',-40),ar=((lerp9(270,190,lf),lerp9(-250,-560,lf)),'flat',-40),dy=-30*lf)
            else: q.update(h=(150,-600),ha=-20,e=(.6,-.4),ar=((90,-580),'flat',-60) if i<HD else None)
            stk(s,XS-(0 if i<LFT else 250*S((i-LFT+8)/12.)),FL+34,1.05,-1,**q)
        def B(s):
            if i<LFT:
                bx,by=SX[0]+18,SY+4; j=i; qq=dict(tx=.55,dy=20,feet=((-20,52),(46,50)),es=1.08,e=(.7,-.5),up=blk(i,30,110,360,430,up=.0),m='flat',al=((-90,6),'open',95),ar=((60,10),'open',110,-1),hat=(0,2,0))
                if ASK+10<=i<SHR+30: u=S((i-ASK-10)/8.)*(1-S((i-SHR-16)/8.)); qq.update(al=((-100-20*u,-20-90*u),'open',-150,-1),ar=((100+20*u,-20-90*u),'open',-30),m='wob',br=(6,-12),hy=6*u,e=(.6,-.3)) # empty pockets
                if SHR+14<=i<BKO: qq.update(m='sad',e=(.2,.6),br=(4,-12))
                if MEA<=i<TIE: qq.update(e=(.8*math.sin((i-MEA)*.11+1.4),-.5*math.cos((i-MEA)*.11)),m='tight',es=1.15)
                if i>=TIE: qq.update(e=(.3,.8),m='o' if i<CLK+4 else 'smile',mo=.3,hy=4)
                boy(s,bx,by,PK*.98,1,**qq); lug and label(s,bx+PK*30,by-PK*(150-8*math.sin(i*.2)*0),0,1.05,8*math.sin((i-TIE)*.4)*math.exp(-(i-TIE-10)*.05)+(14*math.exp(-(i-CLK)*.2)*math.sin((i-CLK)*.9) if i>=CLK else 0))
            else:
                x=lerp9(SX[0]+18,nx,lf); y=lerp9(SY+4,ny-10,lf)-hop(lf,60)+pop_; r_=lerp9(0,84,S((lf-.3)/.7)); 
                if i<UP_-2:
                    with s.at(x,y-100*(1-lf),r_*.5): boy(s,0,100*(1-lf)*1.,PK*.86,1,tx=.4,dy=10,feet=((-34,20+14*math.sin(i*.8)),(40,20-14*math.sin(i*.8))),es=1.1,e=(.4,-.4),up=0,m='o',mo=.4,al=((-110,-60),'open',150,-1),ar=((112,-60),'open',30)); label(s,30*PK*.86,-150*PK*.86+100*(1-lf),0,.95,14*math.sin(i*.5))
                else: innet(s,i,nx,ny,HD,SAN)
        nt=g(lambda G:netfront(c,G)) if i>=UP_-6 else None
        hp=S((i-HD)/14.)
        def HH(s): # the other half of somebody who only paid once
            if i<HD: return
            x,y=lerp9(1100,nx+350,hp),lerp9(-60,ny+4,hp)-0; 
            hhead(s,x,y+4*math.exp(-max(0,i-HD-14)*.2),1.05,(-8+4*math.sin(i*.1)),-1,e=(.7,.1),up=blk(i,HD+30,HD+70,HD+110,up=.05),m=None if SAN+18<=i<SAN+60 else 'smile',br=4); label(s,x-30,y+44,0,.9,8*math.sin(i*.17)); SAN+18<=i<SAN+60 and s.shape([(x-40,y-34),(x-60,y-20-6*abs(math.sin(i*.9))),(x-28,y-10-6*abs(math.sin(i*.9))),(x-6,y-26)],'#5c1c2e',5)
        L=[c.L(lambda s:(night(s,i,look=-1 if i<LFT else None),seat(s,SX[0],SY,1.16),None),AM)]
        up9=i>=LFT+18
        SKL=c.L(SK,AM); BL=c.L(B,AM)
        return pic(G,*L,*( [BL,SKL] if i<LFT else [BL,SKL] if not up9 else [SKL,BL]),c.L(HH,AM),nt,c.L(lambda s:(straps(s,range(200,3400,240),7*math.sin(i*.11)) if i<LFT else straps(s,range(200,3400,240),7*math.sin(i*.11)),0<=i-CLK<8 and burst(s,SX[0]+18+PK*30,SY-PK*150+20,40+9*(i-CLK),80+13*(i-CLK),8,.2,8*(1-(i-CLK)/8.),'#fff6dc')),AM),vign(.34))
    return d,f
def netfront(c,G):
    """the front of the net, over whoever is lying in it"""
    return c.cut(G,'netf',1.,-600,100,1.)
def innet(s,i,nx,ny,HD=0,SAN=9999,sl=0):
    """lying down, first class"""
    t=((i-10)%44)/44.; 
    with s.at(nx-150,ny-46,-78): pass
    k=PK*.86
    # the horn lies on its side, he lies in the horn
    with s.at(nx-40,ny-60):
        tube9(s,[(-250,30),(-170,-26),(-40,-30),(90,8),(170,40)],46,8); s.limb([(150,20),(250,34),(330,52)],[40,42,46],NAV,8,end=1); s.limb([(150,44),(250,56),(320,66)],[40,42,46],NAV,8,end=1); [s.shape([(322,y-22),(344,y-44),(366,y-40),(364,y+14),(326,y+16)],BLKH,8) for y in(50,68)]
        J=[(-70,-20),(20,-46),(120,-30),(160,8),(150,56),(20,64),(-70,56)]; s.shape(J,RED,0)
        with s.inside(J): s.shape([(-100,34),(200,34),(200,90,1),(-100,90,1)],REDD,0); [s.shape([(-10+q*44,-60),(2+q*44,-60),(6+q*44,70),(-6+q*44,70)],GLD,4) for q in range(3)]
        s.shape(J,None,8); 
    bellf(s,nx-330,ny-96,118,.55,-6)
    with s.at(nx-118,ny-30,-68 if 0 else -14): 
        with s.at(0,0,0,k): 
            p={**BQ,'tx':.5 if i<SAN else .75,'hr':0,'up':.98 if sl else blk(i,HD+20,HD+66,HD+100,up=.15),'e':(.5,-.5) if i<HD+8 else (.8,.1),'m':'smile' if not(SAN+22<=i<SAN+58) else 'pout','hat':(4,6,6),'ts':-14,'puff':.3 if SAN+22<=i<SAN+58 else 0}; _bhead_(s,p)
    label(s,nx+40,ny-22,-6,.95,5*math.sin(i*.14))
    if i>=SAN and i<SAN+70: # he still has that sandwich
        u=S((i-SAN)/12.); x=nx+lerp9(60,196,u); y=ny-lerp9(60,116,u); 
        for q,sg in enumerate((-1,1)): s.shape([(x+sg*30-30,y+16),(x+sg*30,y-26),(x+sg*30+30,y+16)] if q else [(x-60,y+16),(x-30,y-26),(x+0,y+16)],'#f2dcae',6) if i<SAN+22 else None
        if i<SAN+22: s.line([(x-56,y+16),(x+56,y+16)],7,0,0,c='#7fc06a')
        limb2(s,(nx-20,ny-70),(x-20,y+20),70,-1,[34,34,34,36,42],RED,7,1.02); hnd(s,x-16,y+18,-20,'hold',1,WHT,.44)
def _bhead_(s,p):
    import bc; bc._bhead(s,p,8.)
# ------------------------------------------------------------------ how far it is
def e2():
    d=520; PULL=30; ROLLD=150; HOME_=170; CNT=236; SIGH=330; CAPE=380; SLP=430
    def f(i):
        i=ST(i)
        if HOME_<=i<CNT: # the last one
            j=i-HOME_; c=C(960,540,1.+.0016*j); G=np.empty((H,W,3),np.uint8); G[:]=(58,34,40); 
            def F(s):
                s.shape(qd((-40,170),(1960,150),(1960,930),(-40,910)),'#2a2434',12); [s.shape(qd((-40+q*90-(0),190),(-6+q*90,190),(-6+q*90,214),(-40+q*90,214)),'#e8b45c',0) for q in range(24)]; [s.shape(qd((-40+q*90,868),(-6+q*90,868),(-6+q*90,892),(-40+q*90,892)),'#e8b45c',0) for q in range(24)]
                [s.line([(x,170),(x,910)],7,0,0,c='#6a5a6a') for x in(330,1590)]; icon(s,20,540,6.,'boat'); 
                with s.at(960,540): # it's really very small, but it's all there
                    s.shape(qd((-190,-20),(0,-240),(190,-20),(140,-20),(140,220),(-140,220),(-140,-20)),'#ffe7a0',0); s.shape(qd((76,-206),(126,-206),(126,-92),(76,-150)),'#ffe7a0',0); s.shape(qd((-50,220),(-50,70),(50,70),(50,220)),'#2a2434',0); [s.shape(rr(sg*96-30,-6,sg*96+30,54,4),'#2a2434',0) for sg in(-1,1)]
                    with s.at(-330,220): mum(s,0,0,.62,1,i,e=(.7,-.3),m='smile' if j>30 else 'flat',al=((-100,-300-26*math.sin(i*.6)*(j>30)),'open',-110,-1),lamp=0); 
                    dog(s,330,220,.86,-1,i,run=0,e=(.7,-.4),m=.6*(j>30),ear=6*math.sin(i*.5))
                s.shape([(1640,1100),(1600,900),(1500,760),(1470,700),(1500,680),(1560,720),(1640,800),(1760,880),(1900,1100)],WHT,11) if 0 else s.c.save(); s.c.translate(190,130); hnd(s,1430+4*math.sin(i*.2),700,-150,'point',1,WHT,2.4); s.limb([(1980,1010),(1720,860),(1540,760)],[190,180,170],RED,12); s.shape([(1560,690),(1500,820),(1448,790),(1506,660)],GLD,9); s.c.restore()
            return pic(G,(F,AM),vign(.4))
        sp=i*20.; u=E((i-PULL)/float(ROLLD-PULL)); X1=lerp9(SX[0]+700,SX[0]+700+2000,u)
        c=C(gl(i,(0,760),(PULL,760),(ROLLD,2560),(ROLLD+20,2560)) if i<HOME_ else gl(i,(CNT,1500),(SIGH,760),(CAPE,560),(d,520)),gl(i,(0,520),(PULL,600),(ROLLD,640)) if i<HOME_ else gl(i,(CNT,600),(SIGH,330),(d,220)),gl(i,(0,1.2),(PULL,1.0),(ROLLD,1.05)) if i<HOME_ else gl(i,(CNT,.98),(SIGH,1.2),(CAPE,1.5),(d,1.75))); G=inside(c,i,1.,sp,CLOUDS); RYY=FL+66
        def RO(s): # the roll, along the floor
            w=128; n=len(ROLL); xe=X1 if i<HOME_ else SX[0]+2700
            s.shape(qd((SX[0]+560,RYY-26),(xe,RYY-26),(xe,RYY+70),(SX[0]+560,RYY+70)),'#2a2434',8)
            for q in range(n):
                x=SX[0]+640+q*104; 
                if x<xe-30: s.c.save(); s.c.translate(x,RYY+22); s.c.scale(1.,.80); icon(s,0,0,1.05,ROLL[q],'#ffe7a0' if q!=0 else '#7a7080'); s.c.restore(); s.line([(x+52,RYY-20),(x+52,RYY+66)],3.4,0,0,c='#5a4a5a')
            if i<ROLLD+6: a=-(xe)/50.; s.shape(el9(xe,RYY+10,30+30*(1-u),44+22*(1-u)),'#2a2434',8); s.ell(xe,RYY+10,12,16,'#6a5a6a',5)
        nx,ny=SX[0]+260,NETY-6; ct=i-CNT
        def SK(s):
            if i<PULL+8: stk(s,SX[0]+620,FL+34,1.05,1,h=(170,-600),ha=8,e=(.6,.5),ar=((150,-300),'flat',10),up=.33)
            elif i<HOME_: x=min(X1-150,SX[0]+2500); w=i<ROLLD; ft,dy=stw(i,16.,70,50) if w else (((-46,0),(50,0)),0); stk(s,x-60,FL+34,1.05,1,h=(230,-420),ha=36,e=(.6,.6),feet=ft,dy=dy,up=.3,ar=((200,-120),'flat',40),al=((230,-130),'flat',40),r=16,sw=12*math.sin(i*.4)*w)
            elif i<CAPE: stk(s,1560,FL+34,1.05,-1,h=(170,-580),ha=6,e=(.6,-.3) if ct>40 else (.5,.7),up=blk(i,CNT+30,CNT+70,CNT+120,up=.33),ar=((60,-300),'fist',80))
            else: # he puts his own coat over him. nobody sees it
                u2=S((i-CAPE)/16.); ft,dy=stw(i,18.,60,40) if i<CAPE+18 else (((-46,0),(50,0)),0); x=lerp9(1240,SX[0]+640,u2); up2=S((i-CAPE-14)/12.)*(1-S((i-SLP-6)/12.)); stk(s,x,FL+34,1.05,-1,h=(170-20*up2,-580-70*up2),ha=6-30*up2,e=(.6,-.5),feet=ft,dy=dy,up=blk(i,SLP+20,up=.33),ar=((lerp9(80,190,up2),lerp9(-300,-640,up2)),'flat',-20) if i>=CAPE+10 else None)
        cv=S((i-CAPE-22)/14.)
        def BY(s):
            if CNT<=i<SIGH-10 or i<HOME_: innet(s,i+2000,nx,ny,2000,9999); return
            innet(s,i+(0 if i>=SLP else 2000),nx,ny,0 if i<SLP else 0,9999,sl=1 if i>=SLP-4 or i>=CAPE+30 else 0)
            if cv>.02: O=[(nx-100,ny-lerp9(260,86,cv)),(nx+40,ny-lerp9(300,120,cv)),(nx+220,ny-lerp9(270,100,cv)),(nx+350,ny-lerp9(200,60,cv)),(nx+360,ny+10),(nx+120,ny+26),(nx-90,ny+20)]; s.shape(O,CT,0); s.inside(O).__enter__(); s.shape([(nx-200,ny-30),(nx+400,ny-30),(nx+400,ny+100,1),(nx-200,ny+100,1)],CTD,0); [s.ell(nx-70+q*60,ny-lerp9(240,76,cv)-14,8,8,GLD,5) for q in range(1,5)]; s.c.restore(); s.shape(O,None,8)
        HH=lambda s:(hhead(s,nx+350,ny+4,1.05,-8+4*math.sin(i*.1),-1,e=(.7,.1),up=blk(i,60,300,up=.05) if i<SLP+16 else .98,m='smile' if i<SLP+16 else 'o',mo_=.4+.3*math.sin(i*.14),br=4),label(s,nx+320,ny+48,0,.9,8*math.sin(i*.17)))
        def CN(s): # eighteen, nineteen, twenty
            if CNT<=i<SIGH-20: q=int(min(19,max(0,(ct-6)//4))); x=SX[0]+640+(19-q)*104; s.line([(x-34,RYY+84),(x,RYY+100),(x+34,RYY+84)],8,1,1,c='#fff6dc')
        def lk(s): night(s,i,look=None if i<SLP else None) if i<SLP+10 else nightsl(s,i)
        return pic(G,c.L(lambda s:(lk(s),seat(s,SX[0],SY,1.16)),AM),c.L(BY,AM),c.L(HH,AM),g(lambda G:netfront(c,G)),c.L(lambda s:straps(s,range(200,3400,240),7*math.sin(i*.11)),AM),c.L(RO,AM) if i<CAPE else None,c.L(CN),c.L(SK,AM),c.L(lambda s:[zz(s,nx-330,ny-120,((i-SLP-20+q*22)%44)/44.,1.1) for q in(0,1)] if i>=SLP+20 else None),vign(.36))
    return d,f
def nightsl(s,i):
    """everybody. it's catching"""
    for j in range(7): seat(s,SX[j],SY,1.16)
    Y=lambda j:SY-10+1.8*math.sin(i*.9+j*1.7)+3*math.sin(i*.14+j); hdl(s,SX[1],Y(1),PK,1,i,lap=0,r=6); snow(s,SX[2],Y(2),PK,1,i,up=.98,hr=14,m='flat'); bog(s,SX[3],Y(3),PK,1,i,up=.98,m='smile'); hry(s,SX[4],Y(4),PK,1,i,up=.98,m='flat'); sheet9(s,SX[5],Y(5),PK,1,i,e=1.,up=.9); gnomes(s,SX[6]-60,Y(6)+6,1.05,1,i,up=.98)
# ------------------------------------------------------------------ and on
def e3():
    d=330; IR=250
    def f(i):
        i=ST(i); sp=i*14.; c=C(gl(i,(0,1040),(d,1000)),gl(i,(0,640),(d,560)),gl(i,(0,.86),(IR,.46),(d,.42))); G=c.bg('skyn',.05,-160,-160,1.25); c.cut(G,'moon',.08,620,-40,.98); G=glow(G,*c.p(992,332,.08),900,(210,235,220),.30); strip(c,G,'cla',.14,sp*.10,250,.9); strip(c,G,'clb',.30,sp*.24+700,560,1.05); strip(c,G,'cla',.42,sp*.36,860,1.2,tint=(.86,.92,.98)); strip(c,G,'via',1.,sp,ROAD-330)
        def BS(s): bus(s,BXX,ROAD,.62,1,i,a=sp/50.,r=.3*math.sin(i*.9),lit=1,lean=.12,ppl=lambda s:(snow(s,-216,-300,.9,1,i,fan=0,up=.98),bog(s,-44,-300,.9,1,i,bag=0,up=.98),hry(s,128,-250,.72,1,i,up=.98),sheet9(s,300,-300,.86,1,i,up=.9),bellf(s,-560,-470,70,.8)),cab=lambda s:mcab(s,i))
        BXX=1000; t=(i%44)/44.
        P_=pic(G,c.L(BS,MO_T),beam([c.p(BXX+440,ROAD-125),c.p(BXX+1700,ROAD-60),c.p(BXX+1700,ROAD+90),c.p(BXX+440,ROAD-105)],a=.40),brif(c,sp),glo(*c.p(BXX-60,ROAD-290),420*c.z,(255,206,120),.24),c.L(lambda s:[zz(s,BXX-360,ROAD-420,((i+q*22)%44)/44.,1.6) for q in(0,1)]),vign(.34))
        if i>=IR: 
            r=gl(i,(IR,1300),(IR+30,250),(IR+48,230),(IR+62,0)); X,Y=c.p(BXX-330,ROAD-330); P_.a[:,:,:3]=iris(np.ascontiguousarray(P_.a[:,:,:3]),X,Y,r)
        return P_
    return d,f
SHOTS=[e1,e2,e3]
