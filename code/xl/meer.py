"""meer.py: the sea, the harbour, the gulls, and who lives down there. python3 meer.py -> /tmp/meer.jpg"""
from bo import *
def mz(a,b,k): return [mixc(x,y,k) for x,y in zip(a,b)]
HI=(('#0D2646','#12345A','#1A466E','#265D84','#3B7A9A'),('#4C7884','#5E8A92','#729EA2','#8AB3B0','#A6C8BF'),('#38407E','#76589A','#C56F90','#F2957E','#FFCB8C'))
SE=(('#2E6C8C','#235878','#1A4666','#133756','#0E2A46'),('#86AEAC','#6E9A9C','#58868C','#46737C','#375F6A'),('#E08F88','#A9719A','#74609A','#51508E','#3A3F7A'))
def pal(P,k): i=int(min(1,k));return mz(P[i],P[i+1],k-i)
def luft(c,t,k=0.,hz=560.,mond=None,st=1.,X=0.):
    """k: 0 night, 1 fog, 2 the morning"""
    G=Pic(c);F=pal(HI,k);n=len(F);[G.fill(R4(-400,-700 if i==0 else hz*(i/n)**.9,3000,2200),F[i]) for i in range(n)];s=st*max(0,1-k)
    if s>0:
        for i in range(70): R=random.Random(i);x,y=R.uniform(0,1920),R.uniform(0,hz*.8);G.fill(ell(x-X*.02,y,*(2*[R.uniform(1.4,3.2)*(1+.3*sin(t*.2+i))])),'#EAF4FF',s*R.uniform(.4,.95))
    if mond: x,y,r=mond;G.fill(ell(x,y,r*1.5,r*1.5),'#FFF3D0',.08);G.fill(ell(x,y,r*1.2,r*1.2),'#FFF3D0',.12);G.fill(ell(x,y,r,r),'#FFF3D0');[G.fill(ell(x+a*r,y+b*r,r_*r,r_*r*.9),'#E6D4AE') for a,b,r_ in((-.4,-.2,.16),(.34,.2,.2),(.1,-.55,.1))]
def welle_(x,t,i,A=1.): return A*(16*sin(x*.0062+t*.050*(1+.2*i)+i*1.7)+7*sin(x*.017-t*.08+i*2.3))
def band(c,y,cl,t,i,A=1.,X=0.,h=1400.,kamm=None,sp=.35,x0=-200,x1=2120):
    """one row of the sea. its crest is made of arcs, like a paper sea"""
    G=Pic(c);B=150*(1+.28*i);o=-((X*(1+.0*i)+t*(3.2+i*1.1))%B);P=[(x0,y+h,0)];x=x0+o-B;L=[]
    while x<x1+B:
        for j in range(7): u=j/6.;xx=x+B*u;yy=y+welle_(xx+X,t,i,A)-(20+5*i)*A**.5*(4*(u-.5)**2-.5);P.append((xx,yy,0) if j in(0,) else (xx,yy));
        L.append((x,B));x+=B
    P.append((x1,y+h,0));p=skia.Path();p.moveTo(*P[0][:2]);[p.lineTo(*q[:2]) for q in P[1:]];p.close();G.fill(p,cl)
    if kamm:
        for x,B_ in L: Q_=[(x+B_*u,y+welle_(x+B_*u+X,t,i,A)-(20+5*i)*A**.5*(4*(u%1.-.5)**2-.5)+6) for u in(-.16,-.10,-.05,-.01)];Pic(c).line(Q_,5+i*1.2,kamm,(.2,.2),sp)
def meer_(c,t,k=0.,y0=600.,n=(0,5),A=1.,X=0.,dy=(0,46,112,206,330),glanz=None):
    F=pal(SE,k)
    for i in range(*n): band(c,y0+dy[i],F[i],t,i,A*(.35+.22*i),X*(.2+.2*i),kamm=mixc(F[i],'#FFFFFF',.55))
    if glanz and n[0]==0: [Pic(c).line([(glanz+R.uniform(-1,1)*(60+j*9),y0+12+j*15),(glanz+R.uniform(-1,1)*(60+j*9)+R.uniform(40,130),y0+12+j*15)],5.,'#FFF3D0',(.2,.2),.5,sm=False) for j in range(14) for R in [random.Random(j*7+int(t//4))]]
def spritz(c,x,y,d,s=1.,n=9,cl='#D9F4F6',seed=1,L=16):
    """water that goes up and comes down again"""
    if not 0<=d<L: return
    G=Pn(c,3.6,None);u=d/L
    for i in range(n): R=random.Random(i+seed*31);a=-pi/2+R.uniform(-.95,.95);v=R.uniform(.6,1.15)*330*s;px=x+cos(a)*v*u+R.uniform(-50,50)*s;py=y+sin(a)*v*u*1.5+620*s*u*u;r=R.uniform(8,20)*s**.6*(1-u*.75);G.group([(move(blob([(r*1.7,0,0),(0,-r*.8),(-r,0),(0,r*.8)]),px,py,atan2(sin(a)*1.5+3.6*u,cos(a))),cl)])
def platsch(c,x,y,d,s=1.,seed=1,L=22,cl='#E4F8FA',cd='#8FC7D6'):
    """something big fell in. a crown first, then the drops"""
    if not 0<=d<L: return
    G=Pn(c,5.,None);u=d/L;h=sin(pi*min(1,u*1.25))**.7*430*s;w=(120+260*u)*s;P=[(x-w*1.1,y+40*s,0)];R=random.Random(seed)
    for i in range(9): k=(i-4)/4.;hh=h*(1-.55*abs(k)**1.5)*R.uniform(.7,1.1);P+=[(x+k*w-w*.06,y-hh*.35),(x+k*w*1.25,y-hh,0),(x+k*w+w*.10,y-hh*.35)]
    P.append((x+w*1.1,y+40*s,0));h>8 and G.group([(blob(P),cl)],[(blob([(p[0]-w*.10,p[1]+h*.30+10)+tuple(p[2:]) for p in P]),cd)]);spritz(c,x-w*.5,y-h*.4,d-2,1.15*s,12,cl,seed,L-2);spritz(c,x+w*.5,y-h*.4,d-2,1.15*s,12,cl,seed+3,L-2)
def gischt(c,x,y,s,t,seed=0,cl='#E9FAFA',cd='#A8D3DC'):
    """foam, round whatever's in the water"""
    G=Pic(c,3.6);P=[(x+(i-3.5)*46*s,y+6*sin(t*.5+i*1.9+seed)*s,(26+9*sin(t*.7+i*2.7+seed))*s) for i in range(8)];G.group([(ell(a,b,r,r*.62),cl) for a,b,r in P],[(R4(x-300*s,y+4*s,600*s,60*s),cd)])
# ------------------------------------------------------------------ gulls
GW,GWD,GR_,GRD,GS='#FFFFFF','#B9CBE0','#8FA3C2','#5F7499','#F8A63A'
def moewe(c,x,y,s=1.,t=0,art='flieg',fl=1,ph=0.,px=.4,py=0.,lid=.25,voll=0.,auf=0.,ti=0.,zu=False,rand=MO,schau=1.):
    """art: flieg, sitz. voll: what it's eaten. auf: beak"""
    G=Pn(c,4.2,rand,(4.*fl,3.));c.save();c.translate(x,y);c.scale(s*fl,s);c.rotate(ti);b=1+.55*voll
    def fluegel(near):
        if art=='sitz': 
            if near: G.group([(blob([(-20,-62),(-60,-50),(-112,-22,0),(-70,-16),(-18,-24)]),GR_)],[(blob([(-120,-30,0),(-60,-34),(-10,-30),(-20,0),(-120,0,0)]),GRD)])
            return
        w=sin(t*.62+ph);k=1 if near else .8;e=(-10+(0 if near else 20),-60-62*w*k);z=(-54+(0 if near else 26),-60-(112*w-14*cos(t*.62+ph))*k);cl=GR_ if near else GRD;G.group([(blob([(24,-52),(e[0]+22,e[1]),(z[0]+6,z[1],0),(e[0]-34,e[1]+18),(-34,-44)]),cl)],[(blob([(z[0]+30,z[1]-20,0),(z[0]-50,z[1]-20,0),(e[0]-60,e[1]*.4+z[1]*.6),(e[0]+30,e[1]*.4+z[1]*.6)]),'#39476E',.9)])
    fluegel(False)
    if art=='sitz': [G.group([(tube([(u,-14),(u+2,4)],[3.4,3.4]),GS),(blob([(u-6,2,0),(u+18,6,0),(u-6,8,0)]),GS)],lw=3.2) for u in(-8,12)]
    G.group([(blob([(-96,-46,0),(-40,-58-6*b),(10,-66-6*b),(44,-54),(48,-30),(20,-8+8*b),(-20,-6+10*b),(-60,-28)]),GW)],[(blob([(-110,-30,0),(-20,-20),(50,-26),(50,30,0),(-110,30,0)]),GWD)])
    hx,hy=(44,-92) if art=='sitz' else (64,-66);G.group([(tube([(24,-46),(hx-8,hy+16)],[20,19]),GW),(ell(hx,hy,31,29),GW)],[(blob([(hx-60,hy+60,0),(hx-60,hy-10,0),(hx-14,hy+4),(hx+4,hy+30),(hx,hy+60,0)]),GWD)])
    a=auf*.55;[G.group([(move(blob(P),hx+24,hy+4,A_),GS)],lw=3.6) for P,A_ in(([(-2,-2),(18,4),(44,4,0),(16,-4)] if 1 else 0,a),([(-4,-9),(22,-10),(50,2),(47,10,0),(20,2),(-2,4)],-a*.5))]
    for sg in(0,1):
        if sg==0 and schau<.5: continue
        ex,ey=hx+(20 if sg==0 else -1),hy-8
        if zu: G.line([(ex-7,ey-2),(ex,ey+4),(ex+8,ey-2)],3.6,TK);continue
        G.group([(ell(ex,ey,12,13),'#FFFFFF')],lw=3.2,rand=False);G.fill(ell(ex+px*6,ey+py*6,4.4,5.4),TK);yy=ey-13+lid*26;G.clip(ell(ex,ey,12,13),lambda:G.fill(R4(ex-20,ey-40,40,yy-ey+40),GWD));lid>0 and G.line([(ex-11,yy),(ex+11,yy)],3.,TK,(1,1),sm=False)
    fluegel(True);c.restore()
# ------------------------------------------------------------------ the one who ordered this time
RO,ROD,ROL='#E86FA0','#A8447A','#FFA8C8'
def fangarm(c,P,R_=(60,50,36,22,10),naepfe=1,lw=5.4,rand=MO,seite=1,cl=RO,cd=ROD,r=(6.,5.)):
    """a tentacle through these points. seite: where the suckers are"""
    G=Pn(c,lw,rand,r);Q_=np.asarray(spline(list(P),7.),float);m=len(Q_);rr=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(R_)),R_);T_=np.gradient(Q_,axis=0);T_/=np.hypot(*T_.T)[:,None]+1e-6;N_=np.stack([-T_[:,1],T_[:,0]],1)*seite;G.group([(tube(list(P),list(R_)),cl)],[(tube([tuple(p) for p in (Q_+N_*rr[:,None]*.5)[::6]],[x*.62 for x in rr[::6]]),cd)])
    if naepfe:
        d=0;i=2
        while i<m-3:
            p=Q_[i]+N_[i]*rr[i]*.52;a=rr[i];G.group([(move(ell(0,0,a*.24,a*.32),p[0],p[1],atan2(T_[i][1],T_[i][0])),'#FFD9E8')],[(move(ell(0,a*.06,a*.12,a*.17),p[0],p[1],atan2(T_[i][1],T_[i][0])),'#C96A94')],lw=2.6 if a<30 else 3.6,rand=False);i+=max(2,int(a*.9/7*1.1))
    return Q_
def uhr_(c,x,y,s=1.,h=9.4):
    """the church's, probably"""
    G=Pn(c,4.6);G.group([(ell(x,y,62*s,62*s),'#E9B45E')],[(blob([(x-90*s,y-90*s,0),(x-14*s,y-90*s,0),(x-30*s,y),(x-10*s,y+90*s,0),(x-90*s,y+90*s,0)]),'#A8702A')]);G.group([(ell(x,y,48*s,48*s),'#FFF9E8')],lw=4.);[G.line([polar((x,y),i*pi/6,42*s),polar((x,y),i*pi/6,(32 if i%3==0 else 37)*s)],4.*s,TK,(1,1),sm=False) for i in range(12)];G.line([(x,y),polar((x,y),h/12*2*pi-pi/2,24*s)],8.*s,TK,(1,.6),sm=False);G.line([(x,y),polar((x,y),h*2*pi-pi/2,36*s)],5.6*s,TK,(1,.5),sm=False)
M_0=dict(lid=(.45,.45),px=0.,py=0.,pu=1.,mu='zu',br=0.,ti=0.,ya=0.,ring=1.,wange=0.,J=1.,an=0.)
def mama(c,x,y,s=1.,q=None,t=0,tropf=1.,rand=MO):
    """as big as the harbour. it's the middle of the night, she's got her curlers in. (x,y): the middle of her face. about 1100 wide"""
    q={**M_0,**(q or {})};G=Pn(c,7./max(.6,s**.5),rand,(9.,7.));c.save();c.translate(x,y);c.rotate(math.degrees(q['ti']));c.scale(s,s);X=q['ya']*60;b=8*sin(t*.09)
    # hair she hasn't got. buoys it's rolled round
    def boje(u,v,a,k=1.):
        c.save();c.translate(u,v);c.rotate(a);c.scale(k,k);G.group([(rrect(-86,-58,172,116,50),'#E8453C')],[(R4(-90,4,180,70),'#9C2A34'),(R4(-26,-70,52,140),'#FFF3DC'),(R4(-26,14,52,70),'#C9B4A8')]);G.group([(tube([(-100,0),(-126,-10),(-118,-40)],[9,9,7]),'#E9B45E')],lw=5.);c.restore()
    G.group([(blob([(-470,520,0),(-500,180),(-520,-60),(-440,-330),(-220,-470-b),(0,-500-b),(220,-470-b),(440,-330),(520,-60),(500,180),(470,520,0)]),RO)],[(blob([(-700,-700,0),(-190+X,-700,0),(-300+X,-200),(-280+X,120),(-200+X,560,0),(-700,560,0)]),ROD),(tube([(250,-400),(380,-290),(440,-120)],[12,22,8]),ROL),(ell(300,-130,30,22),ROL,.7),(ell(360,-60,18,14),ROL,.7),(ell(-60,-380,34,22),ROL,.5),(ell(20,-420,20,12),ROL,.5)])
    boje(-330,-400,-34,1.05);boje(330,-400,34,1.05);boje(-118,-500-b,-10,1.15);boje(122,-500-b,10,1.15)
    for i,sg in enumerate((-1,1)):
        u=X*1.2+sg*196;v=-60;l=q['lid'][i];c.save();c.translate(u,v);c.scale(sg,1);E=ell(0,0,136,140);G.fill(ell(0,0,156,160),mixc(RO,ROD,.55))
        # it's been like that for weeks
        [G.line([(-104+j*14,120+j*24),(0,166+j*20),(112-j*14,112+j*24)],11.-j*2,mixc(ROD,DUNK,.25),(.2,.2),.9) for j in(0,1)]
        if l>.94: G.line([(-124,-4),(-10,54),(130,-10)],15.,TK);[G.line([(a_,b_),(a_*1.22,b_+22)],9.,TK,(1,.3),sm=False) for a_,b_ in((60,42),(98,20))]
        else:
            G.fill(E,'#FFFDF0')
            def in_():
                p=q['pu'];a,b_=sg*q['px']*58,q['py']*54;G.fill(ell(a,b_,76*p,80*p),'#2A8C8A');G.fill(ell(a,b_+24*p,58*p,48*p),'#6FD9C4');G.fill(rrect(a-54*p,b_-22*p,108*p,44*p,22*p),TK);G.fill(ell(a-sg*30*p,b_-34*p,17,19),'#FFFFFF');[G.line([polar((0,0),k,134),polar((0,0),k+.05,104),polar((0,0),k-.06,88)],4.,'#E8737A',(1,.3),.8) for k in(.3,2.7,3.5,5.9)] if q['ring'] else None;yy=-146+l*280;an=q['an'];l>-.4 and (G.fill(poly([(-200,-260),(200,-260),(200,yy-an*90),(-200,yy+an*90)]),mixc(RO,ROD,.35)),G.line([(-200,yy+an*90),(200,yy-an*90)],10.,TK,(1,1),sm=False))
            G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(TK),Style=skia.Paint.kStroke_Style,StrokeWidth=8.));l>-.3 and [G.line([(a_,-146+l*280-6),(a_*1.12+10,-146+l*280+20)],10.,TK,(1,.3),sm=False) for a_ in(66,104)]
        c.restore()
    mx,my=X*1.4,196;m=q['mu'];J=q['J'];G.fill(ell(mx-250,my-10,62,34),'#FF7A9E',q['wange']);G.fill(ell(mx+250,my-10,62,34),'#FF7A9E',q['wange'])
    if m=='zu': G.line([(mx-60,my+6),(mx,my+16),(mx+64,my+2)],12.)
    elif m=='traurig': G.line([(mx-70,my+26),(mx,my),(mx+70,my+26)],12.)
    elif m=='schief': G.line([(mx-70,my+20),(mx-10,my+12),(mx+76,my-14)],12.)
    elif m=='smile': G.line([(mx-90,my-20),(mx,my+34),(mx+90,my-20)],12.)
    elif m=='o': G.group([(ell(mx,my+16,34*J,42*J),'#5A1238')],lw=8.,rand=False)
    elif m=='zaehne': G.group([(blob([(mx-110,my-16,0),(mx,my-8),(mx+110,my-16,0),(mx+86,my+46),(mx-86,my+46)]),'#FFFFFF')],[(R4(mx-130,my+12,260,6),TK)]+[(R4(mx+u,my-30,6,90),TK) for u in(-66,-24,20,62)],lw=8.,rand=False)
    if tropf>0: [G.fill(blob([(u,v+(t*13+i*140)%h-40,0),(u+13,v+(t*13+i*140)%h+16),(u,v+(t*13+i*140)%h+34),(u-13,v+(t*13+i*140)%h+16)]),'#CFF3F6',.8*tropf) for i,(u,v,h) in enumerate(((-460,-240,640),(-380,-300,640),(-150,-420,300),(40,-440,320),(380,-300,640),(460,-200,560),(-300,160,300),(320,170,300)))]
    c.restore()
def baby(c,x,y,s=1.,q=None,t=0,rand=MO,hinter=None):
    """the reason. about as big as a girl"""
    q={**dict(lid=(.0,.0),px=0.,py=0.,pu=1.,mu='zu',J=1.,ti=0.,ya=0.,wein=0.,wange=.4,sq=1.,arme='ruhe',br=0.,schlaf=0),**(q or {})};G=Pn(c,4.8,rand,(5.,4.));c.save();c.translate(x,y);c.rotate(math.degrees(q['ti']));c.scale(s/q['sq']**.5,s*q['sq']);X=q['ya']*16;k=q['arme'];cl,cd,ch='#FFB07A','#D9704E','#FFD6A8'
    for i in(0,5,1,4,2,3):
        u=(i-2.5)*30;sg=-1 if u<0 else 1;w=8*sin(t*.3+i*1.3)
        if isinstance(k,(list,tuple)):
            z_=k[i];P=[(u*.7,-6),(u*.7*.4+z_[0]*.6,(z_[1]-6)*.5+22*(1 if z_[1]>-20 else -.2)),z_] if z_ else [(u*.8,0),(u*1.1,30),(u*1.2+w,58)]
        elif k=='ruhe': P=[(u*.8,0),(u*1.2,34),(u*1.6+w,60),(u*1.9+sg*18+w,50)]
        elif k=='hoch': P=[(u*.8,0),(u*1.8+sg*20,10),(u*2.+sg*44+w,-34),(u*1.9+sg*50+w*1.6,-80-w)]
        elif k=='drueck': P=[(u*.8,0),(u*1.9+sg*18,16),(u*2.6+sg*30,-4+w*.3),(u*2.9+sg*26,-30)]
        else: P=[(u*.7,0),(u*.9,26),(u*.7+sg*6,44),(u*.3,46)]
        G.group([(tube(P,[17,14,10,5]),cl if i in(2,3) else mixc(cl,cd,.4))],[(tube([add(p,(-6,7)) for p in P],[11,9,6,3]),cd)])
    G.group([(blob([(-74,6),(-92,-50),(-70,-112),(0,-138),(70,-112),(92,-50),(74,6),(0,24)]),cl)],[(blob([(-120,-160,0),(-34+X,-160,0),(-50+X,-60),(-30+X,40,0),(-120,40,0)]),cd),(ell(40,-104,18,10,.5),ch)]);w=6*sin(t*.25);G.line([(0,-136),(4,-166),(26+w,-174),(24+w,-152),(10+w,-156)],8.,TK,(1,.5));G.line([(0,-136),(4,-166),(26+w,-174),(24+w,-152),(10+w,-156)],3.4,cd,(1,.4))
    for i,sg in enumerate((-1,1)):
        u,v=X*1.2+sg*38,-46;l=q['lid'][i]
        if l>.92: G.line([(u-20,v-2),(u,v+(10 if not q['wein'] else -8)),(u+20,v-2)],6.6,TK)
        else:
            p=q['pu'];E=ell(u,v,27,31);G.fill(E,'#FFFDF4');G.clip(E,lambda:(G.fill(ell(u+q['px']*8,v+q['py']*8,20*p,24*p),'#5A2A4E'),G.fill(ell(u+q['px']*8,v+q['py']*8+8,15*p,12*p),'#B0568A'),G.fill(ell(u+q['px']*8-7,v+q['py']*8-10,7,8),'#FFFFFF'),G.fill(ell(u+q['px']*8+7,v+q['py']*8+9,3.4,3.4),'#FFFFFF'),l>0 and G.fill(R4(u-40,v-60,80,29+l*62),mixc(cl,cd,.45))));c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(TK),Style=skia.Paint.kStroke_Style,StrokeWidth=4.6))
        G.line([(u-16,v-44-q['br']+(8 if q['wein'] else 0)*-sg*-1),(u+16,v-44-q['br']-(8 if q['wein'] else 0)*-sg*-1)],5.,cd,(.8,.8))
        G.fill(ell(X*1.3+sg*62,-16,15,9),'#F0607E',q['wange'])
        if q['wein']:                                            # fountains
            for j in range(9): z=((t*.09+j/9.)%1.);xx=u+sg*(20+190*z);yy=v-6-190*z+330*z*z;G.group([(ell(xx,yy,15-6*z,13-4*z),'#CFF3F6')],lw=3.2)
    m=q['mu'];mx,my=X*1.3,-6;J=q['J']
    if m=='zu': G.line([(mx-12,my),(mx,my+6),(mx+12,my)],5.)
    elif m=='o': G.group([(ell(mx,my+4,9*J,11*J),'#6A1838')],lw=4.,rand=False)
    elif m=='smile': G.line([(mx-20,my-6),(mx,my+8),(mx+20,my-6)],5.4)
    elif m=='schrei': G.group([(blob([(mx-38,my-14),(mx,my-26),(mx+38,my-14),(mx+34,my+22*J),(mx,my+36*J),(mx-34,my+22*J)]),'#6A1838')],[(ell(mx,my+34*J,22,14),'#F0687E'),(R4(mx-9,my-30,18,12),'#FFFFFF')],lw=4.6,rand=False)
    elif m=='kau': w=sin(t*1.2);G.line([(mx-15+7*w,my-3+3*w),(mx+7*w,my+4),(mx+15+7*w,my-3-3*w)],5.);G.fill(ell(mx+(46 if sin(t*.3)>0 else -46),my-2,17+5*w,15),ch)
    if q['schlaf']: z=(t%40)/40.;G.group([(ell(mx+12+13*sin(pi*z),my+4,17*sin(pi*z)+.1,17*sin(pi*z)+.1),'#CFF3F6')],lw=3.,rand=False)
    c.restore()
if __name__=='__main__':
    R=[]
    def z1(c): luft(c,8,0.,600,(1300,260,130));meer_(c,8,0.,600,glanz=1300);moewe(c,300,300,1.8,3);moewe(c,700,320,1.8,9,ph=1.,auf=1.);moewe(c,1100,560,2.4,0,'sitz');moewe(c,1500,560,2.4,0,'sitz',-1,voll=1.,zu=True)
    def z2(c): luft(c,8,1.,600);meer_(c,8,1.,600)
    def z3(c): luft(c,8,2.,600);meer_(c,8,2.,600)
    def z4(c): luft(c,8,1.,900);mama(c,960,560,1.,{},8);fangarm(c,[(1500,1100),(1560,800),(1500,560),(1640,440),(1740,480)],(90,76,56,36,14));uhr_(c,1530,680,1.3)
    def z5(c): luft(c,8,1.,900);mama(c,960,560,1.,dict(lid=(-.1,-.1),mu='zaehne',pu=.6),8)
    def z6(c): luft(c,8,2.,900);mama(c,960,560,1.,dict(lid=(1.,1.),mu='smile',wange=.8),8,0)
    def z7(c): luft(c,8,1.,900);baby(c,400,700,2.6,dict(mu='schrei',lid=(1.,1.),wein=1,arme='hoch',J=1.3),5);baby(c,1000,700,2.6,dict(pu=1.15,mu='smile',arme='drueck'),5);baby(c,1560,700,2.6,dict(lid=(1.,1.),mu='o',schlaf=1,arme='zu'),18)
    for f in(z1,z2,z3,z4,z5,z6,z7): R.append(cv2.resize(board(f),(640,360),interpolation=3))
    while len(R)%3:R.append(R[0]*0)
    cv2.imwrite('/tmp/meer.jpg',np.vstack([np.hstack(R[i:i+3]) for i in range(0,len(R),3)]),[1,92])
