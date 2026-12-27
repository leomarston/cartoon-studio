"""THE LONG WAY HOME: the bus"""
from bp import *
CRM,CRMD='#f2d9a0','#d0a878'; GRN,GRND='#2f7f78','#1f5a5c'; AMB='#ffd27a'; TYR='#2a2434'; CHR,CHRD='#c8d0dc','#8a94ac'
def wheel(s,x,y,r,a=0.,sx=1.):
    with s.at(x,y,0,sx,1): s.ell(0,0,r,r,TYR,8); s.ell(0,0,r*.58,r*.58,CHR,6); [s.line([(math.cos(a+q)*r*.2,math.sin(a+q)*r*.2),(math.cos(a+q)*r*.5,math.sin(a+q)*r*.5)],6,0,0,c=(0x8a,0x94,0xac)) for q in np.linspace(0,6.283,6)[:-1]]; s.ell(0,0,r*.2,r*.2,CHRD,5)
def icon(s,x,y,k=1.,w='moon',c='#ffe7a0',r=0.):
    """what's written over the windscreen isn't written"""
    with s.at(x,y,r,k):
        if w=='moon': s.shape([(8,-34),(-20,-26),(-32,2),(-18,28),(10,34),(-6,16),(-10,-4),(-4,-22)],c,0); star9(s,22,-6,11,c,0)
        if w=='house': s.shape(qd((-30,-2),(0,-34),(30,-2),(22,-2),(22,32),(-22,32),(-22,-2)),c,0); s.shape(qd((-8,32),(-8,8),(8,8),(8,32)),'#2a2434',0); s.shape(qd((12,-30),(20,-30),(20,-14),(12,-22)),c,0)
        if w=='bridge': s.shape([(-40,-10,1),(40,-10,1),(40,28,1),(28,28,1),(26,10),(14,0),(4,10),(2,28,1),(-6,28,1),(-8,10),(-18,0),(-28,10),(-30,28,1),(-40,28,1)],c,0); s.line([(-40,-18),(40,-18)],5,0,0,c=c)
        if w=='hut': s.shape(qd((-30,-14),(0,-38),(30,-14),(24,-14),(24,10),(-24,10),(-24,-14)),c,0); [s.line([(q*10,10),(q*14,24),(q*8,34),(q*20,36)],5,0,0,c=c) for q in(-1,1)]
        if w=='boat': s.shape([(-36,8,1),(36,8,1),(22,28),(-22,28)],c,0); s.shape(qd((-2,2),(-2,-34),(26,2)),c,0)
        if w=='skull': s.shape([(-28,-10),(-14,-32),(14,-32),(28,-10),(20,12),(14,28,1),(-14,28,1),(-20,12)],c,0); [s.ell(q*11,-6,7,8,'#2a2434',0) for q in(-1,1)]; [s.line([(q*6,18),(q*6,28)],4,0,0,c='#2a2434') for q in(-1,0,1)]
        if w=='tree': s.shape(qd((-5,34),(-5,14),(-28,14),(-12,-6),(-20,-6),(0,-36),(20,-6),(12,-6),(28,14),(5,14),(5,34)),c,0)
        if w=='clock': s.ell(0,0,32,32,c,0); s.line([(0,0),(0,-22)],5,0,0,c='#2a2434'); s.line([(0,0),(-10,-14)],5,0,0,c='#2a2434')
        if w=='fish': s.shape([(-34,0),(-6,-18),(18,0,1),(36,-16,1),(36,16,1),(18,0,1),(-6,18)],c,0); s.ell(-18,-3,4,4,'#2a2434',0)
        if w=='star': star9(s,0,2,36,c,0)
        if w=='cloud': [s.ell(a,b,q,q,c,0) for a,b,q in((-18,4,16),(2,-8,20),(20,4,15))]; s.shape(rr(-34,4,35,20,8),c,0)
        if w=='key': s.ell(-16,0,16,16,c,0); s.ell(-16,0,7,7,'#2a2434',0); s.shape(qd((-2,-5),(36,-5),(36,14),(28,14),(28,5),(20,5),(20,12),(12,12),(12,5),(-2,5)),c,0)
        if w=='crown': s.shape(qd((-32,24),(-34,-18),(-16,0),(0,-28),(16,0),(34,-18),(32,24)),c,0)
        if w=='bell': s.shape([(-28,18,1),(-20,4),(-18,-18),(0,-32),(18,-18),(20,4),(28,18,1)],c,0); s.ell(0,24,8,7,c,0)
        if w=='wave': [s.line([(-38,-14+q*16),(-20,-24+q*16),(0,-12+q*16),(20,-24+q*16),(38,-14+q*16)],6,0,0,c=c) for q in(0,1,2)]
        if w=='flake': [s.line([(math.cos(a)*34,math.sin(a)*34),(-math.cos(a)*34,-math.sin(a)*34)],6,0,0,c=c) for a in(0,1.047,2.094)]
        if w=='tooth': s.shape([(-24,-24),(0,-18),(24,-24),(24,2),(14,30,1),(4,8),(-4,8),(-14,30,1),(-24,2)],c,0)
        if w=='shoe': s.shape([(-30,-26,1),(-8,-26,1),(-4,-4),(24,6),(34,22,1),(-32,22,1)],c,0)
        if w=='eye': s.shape([(-36,0,1),(0,-22),(36,0,1),(0,22)],c,0); s.ell(0,0,12,12,'#2a2434',0)
        if w=='mush': s.shape([(-34,4),(-24,-20),(0,-30),(24,-20),(34,4),(0,8)],c,0); s.shape([(-10,6),(10,6),(12,32),(-12,32)],c,0)
        if w=='cat': s.shape([(-26,-34,1),(-10,-20),(10,-20),(26,-34,1),(30,4),(0,30),(-30,4)],c,0); [s.ell(q*11,0,4.5,6,'#2a2434',0) for q in(-1,1)]
ROLL=('moon','bridge','hut','cloud','skull','fish','flake','star','clock','key','eye','tree','cat','bell','crown','mush','tooth','shoe','boat','house')
def bus(s,x,y,k=.5,flip=1,i=0,a=0.,r=0.,sq=1.,door=0.,lit=1,ppl=None,cab=None,ic='moon',sx=1.,night=1,glass=None,wy=(0.,0.),lean=0.,step=None,wh=1):
    """x,y: the road under its middle. a: how far the wheels have turned. ppl(s): who's behind the windows, in the bus's own numbers. lean: the body hangs back (action)"""
    w=8.
    with lwk(s,k),s.at(x,y,r,k*flip*sx,k*sq):
        sh=lambda p:[(q[0]-lean*(q[1]+70)*.0016*100/100.,q[1],*q[2:]) for q in p]
        wh and [s.shape(sh([(X-96,-60),(X-80,-160),(X,-190),(X+80,-160),(X+96,-60)]),'#1a1526',0) for X in(-430,236)]
        B=sh([(-704,-90,1),(-716,-300),(-700,-520),(-650,-604),(-540,-628),(300,-632),(560,-616),(648,-560),(690,-420),(712,-300),(716,-90,1)]); s.shape(B,CRM,0)
        G_='#ffcf74' if lit else '#3a4668'
        with s.inside(B):
            s.shape(sh(qd((-760,-320),(760,-320),(760,-40),(-760,-40))),GRN,0); s.shape(sh(qd((-760,-150),(760,-150),(760,-40),(-760,-40))),GRND,0); s.shape(sh([(-760,-324,1),(300,-324),(560,-300),(720,-250),(760,-240,1),(760,-280,1),(640,-330),(300,-352),(-760,-352,1)]),CRM,6); s.shape(sh(qd((-760,-640),(760,-640),(760,-596),(-760,-590))),'#fbecc4',0); s.shape(sh(qd((-760,-560),(-640,-560),(-650,-40),(-760,-40))),'#000000',0) if 0 else None
        WN=[sh(rr(-646+q*172,-556,-646+q*172+152,-376,22)) for q in range(6)]; WS=sh([(588,-560),(634,-540),(668,-440),(676,-376,1),(590,-376,1),(584,-470)]); D=sh(rr(398,-560,556,-92,16))
        for P_ in WN+[WS]: s.shape(P_,G_,0)
        s.shape(D,'#20182c' if door>.05 else GRND,7)
        if ppl: 
            for P_ in WN:
                with s.inside(P_): ppl(s); lit or s.flat(qd((-760,-640),(760,-640),(760,-300),(-760,-300)),'#1c2a58',150)
        if door>.05: 
            with s.inside(D): s.shape(sh(qd((398,-560),(556,-560),(556,-130),(398,-130))),'#e0a24e' if lit else '#2a3050',0); s.shape(sh(qd((398,-200),(556,-200),(556,-92),(398,-92))),'#6a4a4a',0); s.line(sh([(398,-146),(556,-146)]),6,0,0); s.line(sh([(530,-560),(530,-200)]),9,0,0,c=GLD); step and step(s)
        if cab:
            with s.inside(WS): cab(s)
        for P_ in WN+[WS]:
            with s.inside(P_): x0=P_[0][0]; s.shape([(x0+60,-600,1),(x0+92,-600,1),(x0+20,-340,1),(x0-12,-340,1)],'#fffaf0',0) if 0 else s.flat([(x0+66,-600,1),(x0+100,-600,1),(x0+28,-340,1),(x0-6,-340,1)],'#fffaf0',46)
            s.shape(P_,None,w)
        dw=79*(1-door)
        if dw>8:
            for q,(xa,xb) in enumerate(((398,398+dw),(556-dw,556))): s.shape(sh(qd((xa,-560),(xb,-556),(xb,-96),(xa,-92))),GRN,7); s.shape(sh(qd((xa+dw*.18,-530),(xb-dw*.18,-528),(xb-dw*.18,-230),(xa+dw*.18,-228))),G_,6)
        s.shape(D,None,w); s.shape(B,None,9.5)
        s.shape(sh(rr(-600,-676,320,-640,12)),'#a8683e',7) if 0 else None
        [s.line(sh([(X,-630),(X,-664)]),7,0,0) for X in(-600,-420,-240,-60,120,300)]; s.line(sh([(-620,-664),(320,-664)]),9,0,0,c='#5a4a5a')
        s.shape(sh(rr(566,-640,664,-572,12)),'#2a2434',7) if 0 else None
        s.shape(sh([(700,-236),(724,-240),(738,-200),(724,-164),(702,-166)]),'#fff4c0' if lit or night else CHR,w); s.shape(sh(rr(-724,-250,-700,-190,8)),'#e8503c',6.5); s.shape(sh(rr(640,-112,740,-76,12)),CHR,w); s.shape(sh(rr(-742,-112,-640,-76,12)),CHR,w); s.line(sh([(684,-420),(736,-440),(742,-520)]),7,0,0); s.shape(sh(rr(724,-556,756,-498,8)),CHR,6)
        for q,X in enumerate((-430,236)): s.line(sh([(X-104,-70),(X-88,-166),(X,-198),(X+88,-166),(X+104,-70)]),9,0,0); wh and wheel(s,X,-78+wy[q],80,a)
def busf(s,x,y,k=.6,i=0,r=0.,sq=1.,lit=1,drv=None,ic='moon',beam=1,eyes=1,roll=0.,ic2='bridge',sx=1.):
    """it comes towards us. drv(s): whoever is behind the wheel, 0,0 is the top of the dashboard"""
    w=8.
    with lwk(s,k),s.at(x,y,r,k*sx,k*sq):
        [s.shape(rr(sg*190-46,-120,sg*190+46,4,18),TYR,w) for sg in(-1,1)]
        B=[(-292,-70,1),(-300,-300),(-286,-560),(-240,-646),(0,-672),(240,-646),(286,-560),(300,-300),(292,-70,1)]; s.shape(B,CRM,0)
        with s.inside(B): s.shape([(-340,-330,1),(-120,-318),(0,-250),(120,-318),(340,-330,1),(340,0,1),(-340,0,1)],GRN,8); s.shape(qd((-340,-150),(340,-150),(340,-20),(-340,-20)),GRND,0); s.shape(qd((-340,-700),(-212,-700),(-236,-20),(-340,-20)),'#a87a58',0) if 0 else None
        Wd=[(-256,-540),(-244,-566),(0,-580),(244,-566),(256,-540),(262,-370),(250,-350),(0,-340),(-250,-350),(-262,-370)]; s.shape(Wd,AMB if lit else '#3a4668',0)
        with s.inside(Wd): drv and drv(s); s.flat([(-150,-600,1),(-90,-600,1),(-180,-330,1),(-240,-330,1)],'#fffaf0',50); s.line([(0,-590),(0,-330)],10,0,0)
        s.shape(Wd,None,9); [s.line([(sg*30,-348),(sg*110,-470)],7,0,1) for sg in(-1,1)]
        s.shape(rr(-136,-650,136,-590,14),'#2a2434',8)
        with s.inside(rr(-136,-650,136,-590,14)): icon(s,0,-620+60*roll,.72,ic); roll and icon(s,0,-620+60*roll-60,.72,ic2)
        s.shape(B,None,9.5)
        for sg in(-1,1): s.ell(sg*206,-216,50,50,CHR,w); s.ell(sg*206,-216,36,36,'#fff4c0' if beam else '#a8a4a0',6); s.line([(sg*292,-470),(sg*346,-500),(sg*350,-560)],8,0,0); s.shape(rr(sg*350-20,-610,sg*350+20,-540,8),CHR,7)
        s.shape([(-110,-262),(0,-280),(110,-262),(96,-176),(0,-160),(-96,-176)],CHRD,w); [s.line([(-100+abs(q-1)*4,-244+q*26),(0,-252+q*28),(100-abs(q-1)*4,-244+q*26)],6,0,0) for q in range(3)]
        s.shape(rr(-316,-118,316,-74,16),CHR,w); s.shape(rr(-56,-134,56,-70,8),WHT,6.5); star9(s,0,-101,22,'#d8392f',0)
def busr(s,x,y,k=.6,i=0,r=0.,sq=1.,who=None,lit=1,sx=1.,brk=0):
    """and there it goes. who(s): somebody at the back window, 0,0 is the window sill"""
    w=8.
    with lwk(s,k),s.at(x,y,r,k*sx,k*sq):
        [s.shape(rr(sg*190-46,-120,sg*190+46,4,18),TYR,w) for sg in(-1,1)]
        B=[(-292,-70,1),(-300,-300),(-290,-560),(-240,-640),(0,-660),(240,-640),(290,-560),(300,-300),(292,-70,1)]; s.shape(B,CRM,0)
        with s.inside(B): s.shape(qd((-340,-320),(340,-320),(340,0),(-340,0)),GRN,8); s.shape(qd((-340,-150),(340,-150),(340,-20),(-340,-20)),GRND,0)
        Wd=rr(-236,-560,236,-370,34); s.shape(Wd,AMB if lit else '#3a4668',0)
        with s.inside(Wd): 
            if who:
                with s.at(0,-370): who(s)
            s.flat([(-130,-600,1),(-80,-600,1),(-160,-330,1),(-210,-330,1)],'#fffaf0',46)
        s.shape(Wd,None,9); s.shape(B,None,9.5); [s.shape(rr(sg*236-26,-290,sg*236+26,-196,12),'#ff6a4a' if brk else '#d8392f',7) for sg in(-1,1)]; s.shape(rr(-70,-262,70,-196,10),WHT,7); star9(s,0,-228,24,'#d8392f',0); s.shape(rr(-316,-118,316,-74,16),CHR,w); [s.line([(170+q*30,-330),(170+q*30,-150)],6,0,0,c='#c8d0dc') for q in(0,1)]; [s.line([(170,-310+q*40),(200,-310+q*40)],6,0,0,c='#c8d0dc') for q in range(4)]
def drvm(s,a=0.,**h):
    """the driver at the wheel, for busf"""
    with s.at(0,-356): 
        with s.at(0,-34,0,.80): mhead(s,8.,**h)
        W_=el9(0,6,128,44); s.shape(W_,None,16); s.shape(W_,None,8,c=(0x6a,0x4a,0x3a)); [paw(s,sg*104,-22+a*sg*.4,90+sg*24,.62,sg,.6) for sg in(-1,1)]
