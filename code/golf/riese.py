"""riese.py: what the course lies on. It sleeps, face down, and hole nine and hole eighteen are its nose. python3 riese.py -> /tmp/riese.jpg
Own numbers: (0,0) is the ground of the course in the world at x 1700, one of its own is SK of the world's"""
from platz import *
SK=.42;ER,ERD,ERH,ERB='#A67C5E','#7C5945','#C09A78','#D0AC88'
RQ=dict(lid=1.,px=.3,py=0.,pr=1.,maul=0.,kipp=0.,pel=(-240.,1230.),fl=(-560.,2230.,0.),fr=(60.,2230.,0.),hl=(-900.,1500.),hr=(330.,1540.),al=1.6,ar=1.5,decke=0.,dy=0.,nase=0.,l1=38.,l2=38.,rot=0.,sq=1.,koerper=1,backe=0.,brow=0.)
wx=lambda x:(x-1700)*SK
def franse(G,x0,x1,y,seed=1,l=30,cl=GR,cd=GRD):
    R=random.Random(seed);P=[(x0,y-60)];x=x0
    while x<x1: w=R.uniform(20,40);P+=[(x,y,0),(x+w*.5,y+R.uniform(.5,1.2)*l,0)];x+=w
    P+=[(x1,y,0),(x1,y-60)];G.group([(poly(P),cl)],[(poly([(p[0],p[1]-l*.45 if i%2 else p[1]) for i,p in enumerate(P)]),cl)])
def pranke(G,w,a,s=1.):
    G.group([(ell(w[0]+40*s*cos(a),w[1]+40*s*sin(a),100*s,84*s,a),ER)]+[(tube([polar(w,a+b,70*s),polar(w,a+b*.9,l*s)],[34*s,28*s]),ER) for b,l in((-.6,150),(0,172),(.6,150))],[(ell(w[0]+90*s*cos(a+.7),w[1]+90*s*sin(a+.7),90*s,60*s,a),ERD)]);[G.group([(ell(*polar(w,a+b*.9,(l+14)*s),16*s,13*s,a),'#E9D8BC')],lw=G.lw*.8) for b,l in((-.6,150),(0,172),(.6,150))]
def riese(c,q,t=0,lw=6.,insel=None,obendrauf=None,**pl):
    """insel: the course on its head (what platz() wants). obendrauf(c): whoever is up there, in the world's numbers"""
    q={**RQ,**q};G=Pi(c,lw);c.save();c.translate(0,q['dy']);c.rotate(math.degrees(q['rot']),-240,2230);P=q['pel']
    if q['koerper']:
        def bein(F,sg): h=(P[0]+sg*300,P[1]+520);k=((h[0]+F[0])/2+40,(h[1]+F[1])/2-30);G.group([(tube([h,k,(F[0]-10,F[1]-150)],[230,180,140]),ER)],[(tube([(h[0]-120,h[1]),(k[0]-110,k[1]),(F[0]-110,F[1]-150)],[130,100,80]),ERD)]);G.group([(move(blob([(-190,0,0),(-200,-90),(-60,-170),(150,-130),(250,-40),(240,0,0)]),F[0],F[1],F[2]),ER)],[(move(R4(-220,-40,520,80),F[0],F[1],F[2]),ERD)]);[G.group([(move(ell(170+i*34,-30-26*(1-i),26,22),F[0],F[1],F[2]),'#E9D8BC')],lw=lw*.8) for i in(0,1)]
        def arm(s_,h,a_): m=((s_[0]+h[0])/2+(90 if h[0]>s_[0] else -110),(s_[1]+h[1])/2+40);G.group([(tube([s_,m,h],[150,120,96]),ER)],[(tube([(s_[0]-60,s_[1]+60),(m[0]-60,m[1]+50),(h[0]-60,h[1]+30)],[90,70,56]),ERD)]);pranke(G,h,a_)
        arm((P[0]+360,P[1]-470),q['hl'],q['al']) if 0 else None;bein(q['fl'],-1);arm((P[0]-440,P[1]-420),q['hl'],q['al'])
        G.group([(blob([(P[0]-420,P[1]-700),(P[0]-660,P[1]-200),(P[0]-740,P[1]+300),(P[0]-480,P[1]+700),(P[0]+40,P[1]+760),(P[0]+540,P[1]+620),(P[0]+660,P[1]+180),(P[0]+520,P[1]-300),(P[0]+420,P[1]-700)]),ER)],[(blob([(P[0]-700,P[1]-700),(P[0]-460,P[1]-300),(P[0]-480,P[1]+300),(P[0]-200,P[1]+660),(P[0]+100,P[1]+900),(P[0]-900,P[1]+900)]),ERD),(blob([(P[0]+120,P[1]-420),(P[0]-20,P[1]+60),(P[0]+120,P[1]+500),(P[0]+460,P[1]+540),(P[0]+900,P[1]+200),(P[0]+700,P[1]-420)]),ERB)]);R=random.Random(2);[G.fill(ell(P[0]+R.uniform(-600,0),P[1]+R.uniform(-420,560),R.uniform(18,44),R.uniform(12,26),R.uniform(-.5,.5)),mixc(ERD,'#5A4034',.5),.7) for _ in range(16)];bein(q['fr'],1);arm((P[0]-150,P[1]-430),q['hr'],q['ar'])
    c.save();c.rotate(math.degrees(q['kipp']),-300,500);m=q['maul']
    J=lambda p:rot(p[:2],.52*m,(250,430))+tuple(p[2:]);mund=[(240,400),(560,400),(900,330),J((880,372)),J((640,470)),(300,470)]
    G.group([(blob([J((180,420)),J((880,350)),J((890,420)),J((700,560)),J((300,640)),(-60,640),(-100,480)]),ER)],[(blob([J((180,560)),J((880,470)),J((800,700)),J((200,760)),(-100,700)]),ERD)])
    if m>.04: G.group([(poly([(220,380),(890,330),J((880,360)),J((700,430)),J((400,470)),(230,470)]),'#5A2A34')],[(blob([J((360,470)),J((520,400)),J((740,380)),J((800,430)),J((600,560))]),'#D9707C')]);[G.group([(rrect(x,y-6,46,40*min(1,m*2),8),'#F3EAD2')],lw=lw*.7) for x,y in((760,346),(660,358))]
    K_=blob([(-850,20,0),(-880,240),(-800,520),(-480,690),(-120,680),(120,520),(300,430+10*m),(620,400),(880,356),(930,230),(860,90),(760,20,0)]);G.group([(K_,ER)],[(blob([(-900,0),(-700,160),(-640,420),(-380,560),(-60,560),(100,480),(320,410),(300,800),(-900,800)]),ERD),(blob([(560,120),(900,100),(960,300),(760,330),(560,300)]),ERH,.6)]);G.group([(blob([(-560,330),(-640,240),(-620,130),(-520,110),(-440,190),(-450,310)]),ER)],[(blob([(-560,290),(-590,230),(-560,170),(-490,190),(-480,260)]),'#C98A78')])
    R=random.Random(4);[G.fill(ell(R.uniform(-760,700),R.uniform(90,330),R.uniform(14,30),R.uniform(9,18)),mixc(ERD,'#5A4034',.4),.55) for _ in range(12)];[G.line([(x,70),(x+14,110),(x-6,150),(x+10,180)],5.,ERD,(1,.3)) for x in(-300,-120,470)]
    bk=q['backe'];bk and G.group([(ell(330,360,120*bk,90*bk),ER)],lw=0);G.line([(900,336),(700,392),(420,410+10*m),(250,440),(200,400)],lw*1.4);ld=q['lid']
    for x,y,a,b in((250,205,66,74),(60,205,78,86)): 
        auge2(G,x,y,a,b,q['px'],q['py'],ld,q['pr'],ER,lw)
    b_=q['brow'];G.line([(-30,96-b_),(60,74-b_),(140,98-b_)],lw*3,ERD);G.line([(190,96-b_),(256,80-b_),(320,104-b_)],lw*3,ERD)
    d=q['decke']
    if q.get('band'):                                            # the carpet, right round its head
        u0,u1=q['band'];xa,xb=lerp(980,-900,u0),lerp(980,-900,u1);yb=lambda x,o:(108 if o else 306)+26*sin(x*.004+1.2)+(6 if o else -6)*sin(x*.02);xs=np.linspace(xb,xa,24);M=skia.Path(K_);c.save();G.group([(poly([(x,yb(x,1)) for x in xs]+[(x,yb(x,0)) for x in xs[::-1]]),TE)],[(poly([(x,yb(x,0)-22) for x in xs]+[(x,yb(x,0)+30) for x in xs[::-1]]),KA),(poly([(x,yb(x,1)-30) for x in xs]+[(x,yb(x,1)+14) for x in xs[::-1]]),KA),(poly([(-900,60),(-640,60),(-560,340),(-900,340)]),TED)]);[G.line([(x,yb(x,1)+34),(x+20,yb(x,1)+90),(x+10,yb(x,1)+150)],5.,TED,(.2,.2)) for x in(-420,-60,330,640) if xb<x<xa];c.restore()
    if d>0: Y=lerp(20,340,d);S=8*sin(t*.3);G.group([(blob([(-90,10,0),(-100+S,Y*.6),(-84+S,Y,0),(110+S,Y+26),(350+S,Y-6,0),(356,Y*.5),(350,10,0)]),TE)],[(poly([(-110+S,Y-26),(110+S,Y),(370+S,Y-32),(370+S,Y+60),(-110+S,Y+60)]),KA),(poly([(250,0),(400,0),(400,400),(270+S,400)]),TED)])
    if insel is not None:
        c.save();c.scale(SK,SK);c.translate(-1700,-GY);c.save();c.clipRect(skia.Rect.MakeLTRB(-600,-900,3900,GY+80));platz(c,0,t,insel=True,hinten=False,**{'laub_':0.,'nase':q['nase'],'l1':q['l1'],'l2':q['l2'],**insel});c.restore();obendrauf and obendrauf(c);franse(Pi(c,lw/SK*.8),-300,3500,GY+80,l=70);c.restore()
    c.restore();c.restore()
def auge2(G,x,y,a,b,px,py,lid,pr,haut,lw):
    if lid>=.97: G.line([(x-a,y+b*.1),(x,y+b*.42),(x+a,y+b*.1)],lw*1.4);[G.line([(x+k*a*.6,y+b*.34),(x+k*a*.75,y+b*.6)],lw*.8) for k in(-1,0,1)];return
    e=ell(x,y,a,b);G.group([(e,'#FBF3DC')]);G.clip(e,lambda:(G.fill(ell(x+px*a*.5,y+py*b*.5,a*.42*pr,a*.46*pr),'#7A9A3E'),G.fill(ell(x+px*a*.5,y+py*b*.5,a*.24*pr,a*.28*pr),LI),G.fill(ell(x+px*a*.5-a*.12,y+py*b*.5-a*.16,a*.09,a*.09),'#FFFFFF'),lid>.02 and (G.fill(R4(x-a*1.3,y-b*1.5,a*2.6,b*.5+2*b*lid),haut),G.line([(x-a*1.2,y-b+2*b*lid),(x,y-b+2*b*lid+b*.10),(x+a*1.2,y-b+2*b*lid)],lw))))
def welt(c,X=0.,t=0,horizont=900):
    """where it walks when it walks: fields, a small town, everything tiny"""
    himmel(c,wolken=X*.1,t=t);G=Pi(c);Y=horizont
    for h,w,cl,par in((150,700,'#DDB98A',.1),(90,520,'#C2AC74',.2)): [G.fill(ell(i*w*1.2-(X*par)%(w*1.2)-w,Y+10,w,h),cl) for i in range(int(3400/(w*1.2))+3)]
    G.fill(R4(-600,Y,3400,900),GR)
    for i,cl in enumerate(('#D9C06A','#8DA552','#C98F4E','#A9BE68')): x=(i*760-X*.5)%3040-600;G.fill(poly([(x,Y+30),(x+560,Y+30),(x+700,Y+120),(x-60,Y+120)]),cl)
    for i in range(16): R=random.Random(i+40);x=(i*210-X*.35)%3360-500;h=R.uniform(26,46);G.group([(R4(x,Y+14-h,R.uniform(34,54),h),R.choice(('#F0DDB4','#E3C29A','#D9A98A')))],lw=2.);G.group([(poly([(x-5,Y+14-h),(x+24,Y-8-h),(x+56,Y+14-h)]),'#B8554A')],lw=2.)
    for i in range(26): R=random.Random(i+90);x=(i*137-X*.6)%3500-500;y=Y+60+R.random()*50;s=R.uniform(.7,1.2);G.group([(R4(x-3,y-20*s,6,22*s),ST)],lw=1.6);G.group([(ell(x,y-34*s,20*s,22*s),R.choice(LAUB))],lw=2.)
if __name__=='__main__':
    def a(c): welt(c,0,0);c.save();c.translate(960,190);c.scale(.36,.36);riese(c,dict(lid=.35,maul=.0),10,insel=dict(sand=.4));c.restore()
    def b(c): welt(c,0,0);c.save();c.translate(700,420);c.scale(1.05,1.05);riese(c,dict(lid=.2,maul=0.,px=.2,py=-.6),10,insel=dict(sand=.4));c.restore()
    def d(c): welt(c,0,0);c.save();c.translate(700,420);c.scale(1.05,1.05);riese(c,dict(lid=1.,maul=.9,band=(0.,1.),brow=10.),10,insel=dict(sand=.4));c.restore()
    cv2.imwrite('/tmp/riese.jpg',np.vstack([np.hstack([board(a),board(b)]),np.hstack([board(d),board(a)])])[::2,::2],[1,92])
