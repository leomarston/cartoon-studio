"""oma.py: the old lady. She doesn't look up. python3 oma.py -> /tmp/oma.jpg"""
from wer import *
HA,HAD='#EDEAF6','#A9A3CC';FL_,FLD='#F3BC93','#C7805F';MA,MAD,MAL='#3F7F6B','#275249','#5FA38B';TU_,TUD='#E9A94A','#B06C2C';STR,STRD='#E9E2F0','#9A92BE';HS,HSD='#7C4FA0','#4B2C6E';CR='#F6EBD2'
# she sits: her feet don't reach the ground. (0,0) is the middle of the seat
O0=dict(kp=(6.,-196.),ti=0.,ya=.35,no=.35,hs=1.,hl=(-6.,-74.),hr=(100.,-78.),el=(-78.,-62.),er=(98.,-34.),pl='griff',pr='griff',wl=-.2,wr=-2.7,fl=(52.,58.),fr=(76.,62.),afl=.1,afr=.1,lid=(1.,1.),glas=1.,px=0.,py=0.,mu='zu',br_=0.,nl=-.42,nr=-2.72,sq=1.,rot=0.,strick=1.,takt=0.,lean=0.,steh=0.,dutt=0.,an=0.,vr=1)
def maschen(G,P,w,h,rows,t=0,streif=1):
    """what she's making. P: where it hangs (left, right), rows: how far she's got"""
    a,b=P;n=max(2,int(rows));o=[];sh=[]
    zz=lambda x,y:(lerp(a[0],b[0],x)+3*sin(t*.2+y*.03)*(y/120.),lerp(a[1],b[1],x)+y)
    B=blob([(*zz(0,0),0),(*zz(.5,3),),(*zz(1,0),0),zz(1.04,h*.5),(*zz(1.,h),0),zz(.5,h+7),(*zz(0,h),0),zz(-.04,h*.5)]);S=[]
    for i in range(int(h/11)+1):
        y=i*11.
        if streif and (i//3)%4==2: S.append((poly([zz(-.1,y),zz(1.1,y),zz(1.1,y+11.5),zz(-.1,y+11.5)]),CR))
        for j in range(int(w/11)+1): x=(j+.5*(i%2))*11/w;S.append((poly([zz(x-3/w,y+2),zz(x,y+8),zz(x+3/w,y+2),zz(x+4.4/w,y+3),zz(x,y+11),zz(x-4.4/w,y+3)]),ROTD,.55))
    G.group([(B,ROT)],S+[(poly([zz(-.2,0),zz(.12,0),zz(.12,h+20),zz(-.2,h+20)]),ROTD,.45)],lw=3.6)
def oma(c,q,t=0,rand='#FFD98A',r=(-5.,4.),lw=4.6,vor=None,hinter=None,stk=None):
    """stk: how long the knitting is"""
    q={**O0,**q};G=Pn(c,lw,rand,r);c.save();c.rotate(math.degrees(q['rot']));c.scale(1/max(.3,q['sq'])**.5,q['sq']);st=q['steh'];out=dict(q);A=lambda p:rot(p,q['lean'])
    def bein(k,near):
        f=q['f'+k];h=(8. if near else -14.,-26.) if not st else (16. if near else -20.,-40.);kn=(f[0]-4,min(-8.,f[1]-62)) if not st else lin2(h,f,.55);cl,cd=(STR,STRD) if near else (mixc(STR,STRD,.6),STRD);G.group([(tube([h,kn,f],[25,20,15]),cl)],[(tube([add(kn,(-9,4)),add(f,(-8,0))],[12,9]),cd)]+[(tube([add(lin2(kn,f,u),(-26,3)),add(lin2(kn,f,u),(26,-3))],[5,5]),HS) for u in(.2,.55,.9)]);a=q['af'+k];s=[(-24,-14),(-26,10),(-18,18,0),(40,18,0),(52,8),(40,-10),(14,-18)];G.group([(move(blob(s),f[0],f[1],a),HS)],[(move(R4(-40,8,110,20),f[0],f[1],a),HSD)]);G.group([(ell(*polar(f,a,34),11,10),CR)],lw=lw*.7)
    bein('l',False);bein('r',True);hinter and hinter(G,q,out)
    def hand(k,near): w=q['h'+k];G.group([(z,FL_ if near else mixc(FL_,FLD,.4)) for z in handp(w,q['w'+k],q['p'+k],1.05,1 if k=='l' else -1)],lw=lw*.9)
    def arm(k,near):
        e,w=q['e'+k],q['h'+k];s=A((54.,-128.) if near else (-46.,-128.));cl,cd=(MA,MAD) if near else (mixc(MA,MAD,.7),MAD);q['strick'] or hand(k,near);m=lin2(e,w,.86);G.group([(tube([s,e,m],[27,26,19]),cl)],[(tube([add(s,(-8,12)),add(e,(-5,12)),add(m,(-2,9))],[18,16,9]),cd)],root=[(s[0],s[1],28)] if near else None);G.group([(tube([lin2(e,w,.80),lin2(e,w,.90)],[20,20],False),CR)],lw=lw*.8)
    # a pear in a coat
    b=blob([(-34,-172),(-66,-110),(-84,-40),(-74,4),(0,14),(80,4),(92,-40),(74,-110),(40,-172)]) if not st else blob([(-34,-172),(-66,-110),(-80,-40),(-78,30),(0,40),(86,30),(88,-40),(74,-110),(40,-172)]);b=move(b,0,0,q['lean'])
    G.group([(b,MA)],[(move(blob([(-140,-200,0),(-30,-200,0),(-44,-100),(-46,-30),(-10,60,0),(-140,60,0)]),0,0,q['lean']),MAD),(move(tube([(8,-160),(14,-70),(10,40)],[3,3,3]),0,0,q['lean']),MAD)]+[(move(ell(26,-120+i*46,8,8),0,0,q['lean']),CR) for i in range(3)])
    # her shawl
    sch=blob([(-40,-180,0),(-76,-128),(-62,-104,0),(-30,-116),(12,-92,0),(48,-114),(76,-102,0),(84,-130),(46,-180,0)]);G.group([(move(sch,0,0,q['lean']),TU_)],[(move(blob([(-140,-200,0),(-28,-200,0),(-34,-140),(-30,-80,0),(-140,-80,0)]),0,0,q['lean']),TUD)]+[(move(ell(-44+i*22,-126+abs(i-3)*-3,5,5),0,0,q['lean']),CR) for i in range(6)])
    arm('l',False)
    N1,N2=q['hl'],q['hr'];tk=q['takt'];w1,w2=q['nl']+.22*sin(tk),q['nr']-.22*sin(tk+.6)*q.get('ruh',1.)
    def nadeln():
        if not q['strick']: return
        cc=Pn(c,3.,None)
        if stk: L,R_=polar(N1,w1,30),polar(N1,w1,96);maschen(cc,(add(L,(0,2)),add(R_,(0,2))) if L[0]<R_[0] else (add(R_,(0,2)),add(L,(0,2))),62.,stk,stk/11.,t)
        for w,a in((N1,w1),(N2,w2))[:2 if q.get('n2',1) else 1]: cc.group([(tube([polar(w,a+pi,44),polar(w,a,120)],[3.4,2.2],False),'#D7DEF2')],lw=2.4);cc.group([(ell(*polar(w,a+pi,46),8,8),'#F0C24E')],lw=2.4)
    kopf_(G,q,t,lw);q['vr'] and arm('r',True);nadeln();q['strick'] and (hand('l',False),q['vr'] and hand('r',True));vor and vor(G,q,out);c.restore();return out
def kopf_(G,q,t,lw):
    c=G.c;c.save();k=rot(q['kp'],q['lean']);c.translate(*map(float,k));c.rotate(math.degrees(q['ti']));c.scale(q['hs'],q['hs']);X,Y=q['ya']*18,q['no']*14
    # the bun, with two more needles in it
    du=q['dutt'];cc=Pn(c,3.,None)
    for a in(-2.35,-.95): cc.group([(tube([(-X*.4,-78),polar((-X*.4,-78),a+du*.1*sin(t),82)],[3.2,2.4],False),'#D7DEF2')],lw=2.4);cc.group([(ell(*polar((-X*.4,-78),a+du*.1*sin(t),84),8,8),'#F0C24E')],lw=2.4)
    G.group([(blob([(-38-X*.4,-72),(-26-X*.4,-108),(6-X*.4,-118),(36-X*.4,-100),(38-X*.4,-68),(0-X*.4,-52)]),HA)],[(blob([(-80,-130,0),(-14-X*.4,-130,0),(-20-X*.4,-80),(-4-X*.4,-40,0),(-80,-40,0)]),HAD),(tube([(-20-X*.4,-86),(2-X*.4,-100),(24-X*.4,-84),(8-X*.4,-74)],[2.5,2.5,2.5,2]),HAD)])
    G.group([(blob([(-62,-30),(-66,6),(-52,36),(-20,50),(20,50),(54,36),(68,6),(62,-32),(30,-60),(-30,-60)]),HA)],[(blob([(-100,-80,0),(-40,-80,0),(-48,0),(-30,60,0),(-100,60,0)]),HAD)])
    G.group([(blob([(-46+X*.6,-26),(-50+X*.5,8),(-36+X*.6,38),(X*.8,52),(38+X*.5,38),(54+X*.3,8),(48+X*.3,-26),(20+X*.5,-38,0),(X*.6,-30),(-22+X*.6,-38,0)]),FL_)],[(blob([(-100,-60,0),(-30+X*.6,-60,0),(-36+X*.7,6),(-14+X*.8,70,0),(-100,70,0)]),FLD),(ell(-28+X*1.2,24+Y,11,8),'#E8837A',.75),(ell(34+X*1.,24+Y,11,8),'#E8837A',.75)],lw=lw*.85)
    mx,my=X*1.3+3,36+Y*.7;m=q['mu']
    if m=='zu': G.line([(mx-10,my),(mx,my+4),(mx+12,my-1)],3.8)
    elif m=='smile': G.line([(mx-16,my-3),(mx,my+6),(mx+18,my-4)],4.2)
    elif m=='spitz': G.line([(mx-5,my+2),(mx+2,my-1),(mx+8,my+2)],4.2)
    elif m=='o': G.group([(ell(mx,my+2,6,7),'#5B1D30')],lw=2.8,rand=False)
    elif m=='streng': G.line([(mx-13,my+4),(mx,my),(mx+14,my+3)],4.2)
    # glasses. two moons, one doesn't see what's behind them
    for sg in(-1,1):
        kx=1-.16*max(0,sg*q['ya']);x,y=X*1.25+sg*25*(1-.08*abs(q['ya'])),2+Y;L=ell(x,y,22*kx,22)
        if q['glas']<1:
            G.fill(L,'#FFFDF6');u,v=x+q['px']*9*kx,y+q['py']*8;l=q['lid'][0 if sg<0 else 1]
            def in_():
                G.fill(ell(u,v,9,10.5),'#3E6FB0');G.fill(ell(u,v,5,6.5),TK);G.fill(ell(u+3,v-4,2.8,2.8),'#FFFFFF');yy=y-24+l*48;G.fill(poly([(x-40,y-60),(x+40,y-60),(x+40,yy-sg*q['an']*24),(x-40,yy+sg*q['an']*24)]),mixc(FL_,FLD,.45))
            G.clip(L,in_)
        if q['glas']>0: G.fill(L,'#E9F6FF',q['glas']);G.clip(L,lambda:G.fill(poly([(x-26,y+16),(x+4,y-26),(x+14,y-26),(x-16,y+24)]),'#FFFFFF',q['glas']))
        c.drawPath(L,skia.Paint(AntiAlias=True,Color=col('#7A4A22'),Style=skia.Paint.kStroke_Style,StrokeWidth=5.4));yb=y-31-q['br_'];G.line([(x-13,yb+3+sg*q['an']*9),(x,yb-2+4*q['an']),(x+13,yb+3-sg*q['an']*9)],6.5,HAD)
    G.line([(X*1.25-5,0+Y),(X*1.25,-3+Y),(X*1.25+5,0+Y)],4.6,'#7A4A22',sm=False);G.group([(blob([(X*1.5-7,10+Y),(X*1.5+4,6+Y),(X*1.5+13,15+Y),(X*1.5+3,23+Y),(X*1.5-7,19+Y)]),FL_)],[(ell(X*1.5-3,21+Y,9,5),FLD)],lw=lw*.7,rand=False);c.restore()
def knaeuel(c,x,y,r=40.,a=0.,rand='#FFD98A',t=0):
    """the ball of wool. r: how much is left"""
    G=Pn(c,4.,rand,(-4.,3.));c.save();c.translate(x,y);c.rotate(math.degrees(a));B=ell(0,0,r,r);S=[(ell(-r*.3,r*.35,r*.95,r*.8),ROTD,.0)]
    for k,(w,n) in enumerate(((.5,4),(-.7,4),(1.7,3))): 
        for i in range(n): u=(i-(n-1)/2)*r*.30;S.append((tube([rot((-r*1.1,u-r*.10*k),w),rot((0,u*1.45-r*.16),w),rot((r*1.1,u-r*.10*k),w)],[1.8,2.2,1.8]),ROTD if (i+k)%3 else ROTH))
    G.group([(B,ROT)],S,rand=False);c.restore();G.group([(B if False else move(ell(0,0,r,r),x,y),ROT)],lw=0) if False else None
def faden(c,P,w=5.,sm=True,hell=ROT):
    """the thread. everything hangs on it"""
    Q_=spline(P,8.) if sm and len(P)>2 else np.array([p[:2] for p in P],float);p=skia.Path();p.moveTo(*map(float,Q_[0]));[p.lineTo(*map(float,z)) for z in Q_[1:]]
    for cl,b in((TK,w+5.),(hell,w)): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl),Style=skia.Paint.kStroke_Style,StrokeWidth=b,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
if __name__=='__main__':
    def go(c):
        G=Pic(c);G.fill(R4(0,0,1920,1080),'#4E63A8');G.fill(R4(0,860,1920,300),'#3C4C8C')
        for i,(q,s) in enumerate(((dict(takt=0.),90),(dict(kp=(26.,-186.),lean=.18,no=1.1,takt=1.5,mu='spitz'),140),(dict(glas=0.,lid=(.35,.35),an=.7,no=-.1,ti=-.05,mu='streng',px=.4,dutt=1),40),(dict(steh=1.,fl=(-20.,96.),fr=(26.,98.),strick=0.,hl=(-40.,-60.),el=(-74.,-90.),hr=(110.,-90.),er=(92.,-100.),pr='offen',wr=-.4,mu='smile'),0))):
            c.save();c.translate(260+i*460,760);c.scale(1.7,1.7);oma(c,q,5,stk=s);c.restore();knaeuel(c,470+i*460,820,46,i*.4)
        faden(c,[(100,980),(400,1020),(900,930),(1500,1040),(1800,960)])
    cv2.imwrite('/tmp/oma.jpg',cv2.resize(np.ascontiguousarray(board(go)),(1600,900),interpolation=3))
