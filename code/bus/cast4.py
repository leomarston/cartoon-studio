"""cast4.py: what the race needs: the conductor from behind, a driver's place without a driver, a tunnel, a bus nobody ever sat in.
python3 cast4.py -> /tmp/cast4.jpg"""
from wagen import *
from cast2 import *
def misch(A,B,u): return {**{k:(mixc(A[k],B[k],u) if isinstance(A[k],str) else A[k]) for k in A},'bl':u<1 and A is NACHT}
def ruecken(c,q=None,lw=7.):
    """he from behind. (0,0) the floor between his feet, as tall as from the front. wind: -1..1 how his tails fly"""
    q={**dict(hl=(-106.,-262.),hr=(106.,-262.),kl='faust',kr='faust',wind=0.,kopf=0.,dy=0.,cap=(0.,0.,0.),breit=1.,punch=0,po=.4,ar=None,al=None,stache=0.,lang=1.,lvor=0),**(q or {})};S=SETS['rot'];G=Pic(c,lw);w=q['wind'];dy=q['dy'];b=q['breit']
    for sg in(-1,1):
        f=(sg*46*b,0.);k=(sg*(34+10*b),-116+dy*.4);h=(sg*22,-232+dy);G.group([(blob([(f[0]-26,-2,0),(f[0]-24,-24),(f[0],-34),(f[0]+24,-24),(f[0]+26,-2,0)]),S['k'])]);G.group([(tube([h,k,(f[0],-24)],[24,18,15]),S['t'])],[(tube([add(h,(-13,0)),add(k,(-11,0)),(f[0]-10,-24)],[12,9,7]),S['td'])])
    C=(0,-392+dy);P=(0,-236+dy)
    def arm(sg,h,kind,a):
        s=(sg*74,C[1]+12);k_=q['lang'] if sg<0 else 1.;e,w_,_=ik(s,h,98*k_,92*k_,-sg,1.2);aa=atan2(w_[1]-e[1],w_[0]-e[0]) if a is None else a
        if q['punch']==sg: zange(G,polar(w_,aa,14),aa,S,q['po'],lw)
        d=atan2(e[1]-w_[1],e[0]-w_[0]);G.group([(z,S['h']) for z in handp(w_,aa,kind,.98,sg)]+[(tube([polar(w_,d,9),w_],[17,16],False),S['h'])],lw=lw*.92);cf=polar(w_,d,17);G.group([(tube([s,e,cf],[21,17,16],cap=(1,0)),S['j'])],[(tube([add(s,(-6,12)),add(e,(-5,11)),add(cf,(-4,9))],[12,9,8]),S['jd']),(tube([polar(cf,d,8),cf],[17,17],False,(0,0)),S['g'])])
    q['lvor'] or arm(-1,q['hl'],q['kl'],q['al']);arm(1,q['hr'],q['kr'],q['ar'])
    Y=C[1];tl=lambda x,y,k:(x+w*k,y-abs(w)*k*.42)
    G.group([(blob([(-18,Y-20,0),(-62,Y-16),(-94,Y+4),(-88,Y+30),(-54,Y+64),(-38,Y+118),(-54,P[1]+20),(*tl(-66,P[1]+64,50),0),tl(-34,P[1]+62,52),(-4,P[1]+4,0),(*tl(8,P[1]+66,56),0),tl(40,P[1]+66,54),(*tl(66,P[1]+60,50),0),(54,P[1]+20),(38,Y+118),(54,Y+64),(88,Y+30),(94,Y+4),(62,Y-16),(18,Y-20,0)]),S['j'])],[(blob([(-130,Y-40,0),(-52,Y-24),(-40,Y+60),(-16,Y+130),(-30,P[1]+120,0),(-160,P[1]+120,0)]),S['jd']),(tube([(-90,P[1]-28),(90,P[1]-28)],[8,8],False),S['k'])]);G.line([(0,Y+4),(1,P[1]-34)],lw*.6,S['jd'],(.4,.8));[G.fill(ell(sg*16,P[1]-28,5,5),S['g']) for sg in(-1,1)]
    G.line([(-56,Y-6),(14,Y+80),(56,P[1]+16)],9.,S['k'],(1,1));G.group([(rrect(30,P[1]+4,70,60,10),'#8A5638')],[(R4(20,P[1]+36,90,40),'#5E3632'),(R4(20,P[1],90,14),'#A86C44')],lw=lw*.9)
    G.group([(tube([(0,Y-6),(0,Y-60)],[19,19]),S['s'])],[(R4(-40,Y-80,30,90),S['sd'])]);G.group([(tube([(-34,Y-14),(0,Y-4),(34,Y-14)],[11,11,11]),S['j'])])
    c.save();c.translate(q['kopf']*6,-476+dy);c.rotate(q['kopf']*8);c.scale(1.16,1.16)
    st=q['stache'];[G.line([(sg*34,30),(sg*58,26-8*st),(sg*66,8-10*st)],9.,S['k'],(1.,.2)) for sg in(-1,1)]
    for sg in(-1,1): G.group([(ell(sg*48,-4,13,18),S['s'])],lw=lw*.8)
    G.group([(tube([(0,20),(0,62)],[21,18]),S['s']),(blob([(-45,-50,0),(-46,0),(-37,26),(-18,40),(18,40),(37,26),(46,0),(45,-50,0)]),S['s'])],[(blob([(-70,-60,0),(-22,-50),(-22,20),(-6,90,0),(-70,90,0)]),S['sd'])]);G.group([(blob([(-46,-54,0),(-46,2),(-38,20),(-24,26),(-12,20),(0,28),(12,20),(24,26),(38,20),(46,2),(46,-54,0)]),'#3A2A44')])
    x,y,a=q['cap'];c.translate(x,y-13);c.rotate(math.degrees(a));G.group([(blob([(-49,-46,0),(-50,-80),(-62,-108),(-50,-124),(0,-131),(52,-124),(64,-108),(50,-80),(49,-46,0)]),S['j'])],[(blob([(-80,-40,0),(-30,-46),(-26,-90),(-40,-140,0),(-90,-140,0)]),S['jd']),(tube([(-60,-52),(60,-52)],[12,12],False),S['k'])]);c.restore();q['lvor'] and arm(-1,q['hl'],q['kl'],q['al'])
def netz(c,x,y,r,sx=1,sy=1,a=.7):
    """a cobweb in a corner"""
    G=Pic(c);n=5;W=[polar((0,0),i*pi/2/(n-1),r*(1 if i%2==0 else .8)) for i in range(n)];M=lambda p:(x+sx*p[0],y+sy*p[1]);[G.line([M((0,0)),M(w)],3.,'#C9C2E8',(1,.4),a=a,sm=False) for w in W]
    for k in(.3,.55,.8):
        for i in range(n-1): p,q=[(w[0]*k,w[1]*k) for w in(W[i],W[i+1])];m=((p[0]+q[0])*.5*.86,(p[1]+q[1])*.5*.86);G.line([M(p),M(m),M(q)],2.6,'#C9C2E8',(1,1),a=a)
def leer(c,t,a=0.,heb=0.,v=2.2,glut=1.,ped=0.):
    """where the driver of the black bus sits: nobody. a: how far the wheel is turned"""
    scheibe(c,t,v,0.,.5*sin(a*.6));G=Pic(c,8.,ink=IK);G.fill(R4(0,0,1920,1080),'#3A0E3E',.25)
    G.group([(R4(-20,770,1960,330),'#1B1636')],[(R4(-20,770,1960,22),'#4A2A72')]);G.group([(R4(-20,-20,96,820),'#241C40'),(R4(1846,-20,96,820),'#241C40'),(R4(-20,-20,1960,70),'#241C40')]);[G.group([(ell(x,850,36,36),'#FF5A5A' if glut>.5 else '#FFD84A')],[(ell(x-6,862,36,36),'#B8283E' if glut>.5 else '#E8A85A')],lw=6.) for x in(250,350,1600)]
    netz(c,76,50,300);netz(c,1846,50,240,-1)
    lx=lerp(1500,1640,heb);G.line([(1570,800),(lx,610)],22.,'#8894B0',(1,1),sm=False);G.group([(ell(lx,596,36,36),'#FF5A5A')],[(ell(lx-8,606,36,36),'#B8283E')])
    c.save();c.translate(960,740);c.scale(1,.52);c.rotate(math.degrees(a));k=skia.Paint(AntiAlias=True,Color=col(IK),Style=skia.Paint.kStroke_Style,StrokeWidth=74);p=ell(0,0,400,400)
    for w,cl in((74,IK),(50,'#6A5A9C')):
        k.setColor(col(cl));k.setStrokeWidth(w);c.drawPath(p,k);k.setStrokeWidth(w*.8);[c.drawLine(0,0,*map(float,polar((0,0),g,380)),k) for g in(-.15,pi+.15,pi/2)]
    c.drawPath(ell(0,0,96,96),skia.Paint(AntiAlias=True,Color=col(IK)));c.drawPath(ell(0,0,78,78),skia.Paint(AntiAlias=True,Color=col('#8A78C4')));c.restore()
    # the seat: empty, and it has been for a long time
    G.group([(blob([(560,1120,0),(570,960),(640,900),(960,884),(1280,900),(1350,960),(1360,1120,0)]),'#3A2F5E')],[(blob([(500,1130,0),(500,880,0),(700,890),(680,1130,0)]),'#241C40'),(tube([(660,926),(1260,926)],[7,7]),'#5A4E84')]);G.group([(poly([(1040,980),(1090,960),(1120,1000),(1170,980),(1160,1040),(1190,1090),(1060,1090),(1070,1030)]),'#17122C')],lw=5.)
    b=4*sin(t*1.4);G.line([(1110+18*(i%2*2-1)+b*i*.16,1070-i*17) for i in range(9)],8.,'#8894B0',(1,1))
def tunnel(c,t,v=1.,X=960,Y=500):
    """we are in it. the lamps come towards us"""
    G=Pic(c,6.,ink='#120C30');G.fill(R4(0,0,1920,1080),'#3A2560');N_=9;L=sorted((((i-t*.16*v)%N_)/N_,i) for i in range(N_))[::-1]
    for d,i in L:
        z=.16/(d+.075);r=560*z*1.02
        if r<40: continue
        G.group([(ell(X,Y,r*1.18,r),('#4C2F7C','#3A2560')[i%2] if d>0 else '#3A2560')],lw=min(8,3+4*z)) if r<1500 else None
    for d,i in L[::-1]: pass
    # rings, from here to there: paint from outside in
    G.fill(R4(-700,-700,3400,2600),'#4C2F7C');E=[]
    for d,i in sorted(((i-t*.16*v)%N_,i) for i in range(N_)):
        z=1.9/(d+.55);E.append((z,i))
    for z,i in sorted(E,reverse=True): r=430*z;G.fill(ell(X,Y,r*1.2,r),('#5A388E','#46296F')[i%2]);c.drawPath(ell(X,Y,r*1.2,r),skia.Paint(AntiAlias=True,Color=col('#1D1240'),Style=skia.Paint.kStroke_Style,StrokeWidth=max(2.,7*z**.7)))
    G.fill(ell(X,Y,60,50),'#1D1240')
    fl=lambda z:Y+300*z                                         # the road
    G.fill(poly([(X-60,Y+34),(X+60,Y+34),(X+2100,1080+700),(X-2100,1080+700)]),'#2B2552');[G.line([(X+sg*52,Y+30),(X+sg*2000,1720)],9.,'#A79AD0',(.2,1),sm=False) for sg in(-1,1)]
    for i in range(8): d=((i-t*.32*v)%8)+.35;z=1.6/d;y=Y+44+200*z;h=60*z*z+4;w=9*z;y<1100 and G.fill(poly([(X-w,y),(X+w,y),(X+w*1.3,y+h),(X-w*1.3,y+h)]),'#D8CFF0')
    for z,i in sorted(E):
        for sg in(-1,1): a=-pi/2+sg*.95;r=430*z*.96;x,y=X+cos(a)*r*1.2,Y+sin(a)*r;s=34*z;abs(x-960)<1100 and G.group([(move(rrect(-s*1.2,-s*.4,s*2.4,s*.8,s*.3),x,y,a+pi/2),'#FFC25A')],lw=max(1.6,4*z))
def rohr(phi,r=420.,X=960,Y=500): return X+1.2*r*sin(phi),Y+r*cos(phi)
def dunkel(c,cam,L=(),l=0.,t=0,netze=True):
    """inside the black bus. l: 0 nobody ever turned on the light .. 1 warm"""
    kam(c,cam);m=lambda a,b:a+(b-a)*l;G=Pic(c);G.fill(R4(0,180,WL,440),mixc('#17122C','#2A2160',l));q=skia.Paint(AntiAlias=True);q.setColorFilter(skia.ColorFilters.Matrix([m(.26,1),m(.10,0),0,0,m(.03,0), 0,m(.24,1),m(.06,0),0,m(.01,0), 0,m(.10,0),m(.46,1),0,m(.10,0), 0,0,0,1,0]));p=skia.Paint(AntiAlias=True)
    c.save();c.clipRect(skia.Rect.MakeLTRB(0,180,WL,600));[c.drawImage(pic_('nah'),float(-(-cam[1]*.25+9000)%SW-SW+d),20.,SMP,p) for d in(0,SW)];l<.9 and G.fill(R4(0,180,WL,440),'#17122C',.5*(1-l));c.restore();c.drawImage(pic_('innen'),0.,0.,SMP,q);c.drawImage(pic_('sitze'),0.,0.,SMP,q)
    [griff(c,x,.05*sin(t*.05+x)) for x in range(200,2900,140) if abs(x-cam[1])<1100/cam[0]]
    if netze: [netz(c,x,y,r,sx,1,.7*(1-l)) for x,y,r,sx in((130,232,150,1),(1080,232,110,-1),(1660,232,140,1),(2098,232,130,-1),(2610,232,120,-1))]
    for f in L: f(c)
def dampf(c,x,y,u,r=60,seed=1,cl='#E8E2F6',cd='#A79AD0'): staub(c,x,y,u,r,seed,cl,cd)
if __name__=='__main__':
    def a(c):
        c.clear(col('#5E6C9C'));c.save();c.translate(260,900);c.scale(1.3,1.3);ruecken(c);c.restore();c.save();c.translate(800,900);c.scale(1.3,1.3);ruecken(c,dict(wind=1.,breit=1.6,hr=(150.,-300.),punch=1,ar=-.3,stache=1.,dy=12.));c.restore()
        for i,(P,q) in enumerate(((NACHT,dict(lid=.3,ang=-.5,px=.6,py=.7,fahrer=False,backe=.0)),(misch(NACHT,NEU,.5),dict(lid=0.,pup=1,fahrer=False)),(NEU,dict(lid=0.,pup=1,backe=1.,fahrer=False)),(NACHT,dict(lid=.1,ang=.7,maul=1.,fahrer=False)))): c.save();c.translate(1130+(i%2)*400,30+(i//2)*520);c.scale(.5,.55);front(c,P,q);c.restore()
    def b(c): leer(c,20,.7,.6)
    def d(c):
        tunnel(c,7)
        for phi,P,q in((0.05,PAL,dict(pup=1)),(pi*.86,NACHT,dict(ang=.5,lid=.2,fahrer=False))): x,y=rohr(phi,300);c.save();c.translate(x,y);c.rotate(-math.degrees(phi));c.scale(.62,.62);c.translate(-380,-808);front(c,P,q);c.restore()
    def e(c): dunkel(c,(1.1,1300,600),[lambda c:(c.translate(1500,930),c.scale(.8,.8),schaffner(c,{}))],.0)
    z=lambda x:cv2.resize(x,(960,540),interpolation=3);A=[z(board(f)) for f in(a,b,d,e)];cv2.imwrite('/tmp/cast4.jpg',np.vstack([np.hstack(A[:2]),np.hstack(A[2:])]),[1,90])
