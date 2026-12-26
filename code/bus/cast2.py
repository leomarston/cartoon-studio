"""cast2.py: who and what comes in with the second episode. python3 cast2.py -> /tmp/bus2.jpg
berg: very big, very polite, a cake on his knees. the old lady from the front. the driver, turning his head. the aisle, seen from the front"""
from bg import *
BE,BED,BEL='#F1EEF6','#AFA9D6','#FFFFFF'
Q0=dict(at=(0.,0.),sq=1.,yaw=-.2,nod=0.,lid=(.2,.2),px=0.,py=0.,pr=1.,eye=1.,mouth='zu',backe=0.,rot=0.,hut=(0.,0.,0.),hl=(-70.,-64.),hr=(74.,-64.),brow=0.,lean=0.)
def zottel(P,n=7,d=9.,seed=1,offen=False):
    """an outline with hair: little steps along a smooth line"""
    Q=spline(P+([] if offen else [P[0]]),12.);R=random.Random(seed);o=[];k=0
    for i in range(0,len(Q)-1,2):
        a=Q[i];b=Q[min(len(Q)-1,i+1)];t=(b[0]-a[0],b[1]-a[1]);l=hypot(*t)+1e-6;nx,ny=t[1]/l,-t[0]/l;k+=1
        if k%n==0: o+=[(a[0]+nx*d*R.uniform(.8,1.3)+t[0]*1.3,a[1]+ny*d*R.uniform(.8,1.3)+t[1]*1.3,0),(b[0],b[1])]
        else: o.append((a[0],a[1]))
    return blob(o)
def berg(c,q,lw=6.,t=0):
    """he sits on two seats. (0,0) is the middle of them"""
    q={**Q0,**q};G=Pic(c,lw);c.save();c.translate(*map(float,q['at']));s=q['sq'];c.scale(1/s**.6,s);le=q['lean'];S=lambda P:[(x+le*(-y/300.)*90,y)+tuple(r) for x,y,*r in P]
    for sg in(-1,1): G.group([(zottel([(sg*70-44,-20),(sg*76-48,60),(sg*80-46,132),(sg*80+46,132),(sg*78+48,50),(sg*70+44,-20)],5,8.,3+sg),BE if sg>0 else mixc(BE,BED,.5)),(blob([(sg*82-52,156,0),(sg*82-56,128),(sg*82,110),(sg*82+58,124),(sg*82+66,156,0)]),BE if sg>0 else mixc(BE,BED,.5))],[(R4(sg*80-60,140,140,30),BED)]);[G.line([(sg*82+k,140),(sg*82+k,154)],lw*.7) for k in(-14,18)]
    bd=zottel(S([(-168,6),(-184,-80),(-172,-190),(-140,-290),(-96,-370),(0,-404),(96,-370),(140,-290),(172,-190),(184,-80),(168,6),(0,20)]),6,11.,2);G.group([(bd,mixc(BE,'#E8573F',.22*q['rot']))],[(blob(S([(-260,40,0),(-260,-420,0),(-110,-400),(-104,-280),(-120,-130),(-60,-20),(80,0),(240,40,0)])),BED),(blob(S([(118,-300),(150,-200),(158,-110),(138,-150),(126,-230)])),BEL)])
    G.group([(poly(S([(-34,-214),(-34,-186),(-4,-196),(-4,-204)])),'#D9566B'),(poly(S([(34,-214),(34,-186),(4,-196),(4,-204)])),'#D9566B'),(ell(*S([(0,-200)])[0],9,9),'#F2C14E')],lw=lw*.8)
    c.save();x0,y0=S([(0,-286)])[0];c.translate(x0,y0);yw=q['yaw'];X,Y=yw*34,q['nod']*20
    if q['backe']>.05: G.group([(ell(X+sg*62,26+Y,30+26*q['backe'],24+24*q['backe']),mixc(BE,'#F09A8E',.6+.4*q['rot'])) for sg in(-1,1)])
    for i,sg in enumerate((-1,1)):
        x,y=X+sg*40,-22+Y;E=ell(x,y,17*q['eye'],20*q['eye']);G.fill(E,'#FFFDF4')
        def in_(): G.fill(ell(x+q['px']*8,y+q['py']*9,7.5*q['pr'],9*q['pr']),INK);L=q['lid'][i];yy=y-20+40*L;(G.fill(R4(x-40,y-60,80,yy-y+60),BED),G.line([(x-22,yy),(x+22,yy)],lw*.8,taper=(1,1))) if L>.02 else None
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.65));G.line([(x-22,y-34-q['brow']),(x,y-40-q['brow']),(x+22,y-34-q['brow'])],8.,'#6E68A0',(.5,.5))
    m=q['mouth'];mx,my=X*1.1,48+Y
    if m=='zu': G.line([(mx-22,my-2),(mx,my+6),(mx+22,my-2)],lw*.9)
    elif m=='runter': G.line([(mx-24,my+10),(mx,my),(mx+24,my+10)],lw*.9)
    elif m=='o': G.group([(ell(mx,my+8,13,16),'#5A2A4A')],lw=lw*.7)
    elif m=='schrei': G.group([(blob([(mx-44,my-10,0),(mx,my),(mx+44,my-10,0),(mx+34,my+40),(mx,my+58),(mx-34,my+40)]),'#5A2A4A')],[(ell(mx,my+62,30,22),'#D95A62'),(R4(mx-13,my-6,12,17),'#FFFDF4'),(R4(mx+1,my-6,12,17),'#FFFDF4')],lw=lw*.8)
    elif m=='smile': G.group([(blob([(mx-34,my-8,0),(mx,my+2),(mx+34,my-8,0),(mx+20,my+18),(mx,my+24),(mx-20,my+18)]),'#5A2A4A')],[(ell(mx,my+26,18,10),'#D95A62'),(R4(mx-10,my-6,9,13),'#FFFDF4'),(R4(mx+1,my-6,9,13),'#FFFDF4')],lw=lw*.7)
    G.group([(blob([(X*1.3-26,8+Y),(X*1.3,-6+Y),(X*1.3+26,8+Y),(X*1.3+16,28+Y),(X*1.3,34+Y),(X*1.3-16,28+Y)]),'#E88FA6')],[(ell(X*1.3-14,24+Y,24,12),'#C4668A')],lw=lw*.9)
    hx,hy,hr=q['hut'];c.save();c.translate(X*.5+hx,-104+hy);c.rotate(math.degrees(hr));G.group([(blob([(-34,0,0),(-32,-30),(0,-42),(32,-30),(34,0,0)]),'#3A2F5E'),(ell(0,0,54,10),'#3A2F5E')],[(tube([(-36,-9),(36,-9)],[5,5],False),'#D9566B'),(blob([(-60,12,0),(-60,-50,0),(-14,-44),(-16,0,0)]),'#261E44')],lw=lw*.9);c.restore();c.restore();c.restore()
def pranken(c,q,lw=6.):
    """his hands, in front of what they hold"""
    q={**Q0,**q};G=Pic(c,lw);c.save();c.translate(*map(float,q['at']));s=q['sq'];c.scale(1/s**.6,s)
    for sg,k in((-1,'hl'),(1,'hr')):
        h=q[k];sh=(sg*150,-196);e=(sg*188+(h[0]-sg*70)*.2,(sh[1]+h[1])/2+36);G.group([(zottel([(sh[0]-sg*34,sh[1]-20),(sh[0]+sg*24,sh[1]+4),(e[0]+sg*28,e[1]),(h[0]+sg*30,h[1]+28),(h[0]-sg*4,h[1]+26),(e[0]-sg*34,e[1]-10)],6,8.,7+sg),BE)]+[(tube([(h[0]+sg*14,h[1]+6),(h[0]-sg*18,h[1]-12+i*13)],[13,11]),BE) for i in range(3)],[(tube([(sh[0],sh[1]+44),(e[0],e[1]+30),(h[0]+sg*10,h[1]+34)],[16,14,12]),BED)],root=[(sh[0]-sg*8,sh[1]+6,40)])
    c.restore()
def kirsche(c,x,y,a=0.,s=1.):
    G=Pic(c,5.);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G.line([(0,-10),(6,-26),(18,-36)],5.,'#5E8A4A',(1,.8));G.group([(ell(0,0,14,13),'#D8263C')],[(ell(-6,7,16,11),'#9A1638'),(ell(5,-5,3.4,3),'#FFB9C0')],lw=4.4);c.restore()
def torte(c,x,y,sq=1.,a=0.,teller=True,zu=0.):
    """two storeys and a plate. (x,y): under the plate"""
    G=Pic(c,5.5);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(1/sq**.5,sq);w=zu
    teller and G.group([(ell(0,-6,104,13),'#F6F1E6')],[(ell(0,-1,104,10),'#B9B6CE')])
    for y0,r,h,cl,cd in((-10,82,52,'#F6A8BE','#D3708F'),(-60,54,46,'#FBE3B8','#DDB07A')):
        G.group([(rrect(-r,y0-h,2*r,h,9),cl)],[(R4(-r-9,y0-h-5,r*.62,h+12),cd),(R4(-r-9,y0-h*.5,2*r+20,7),mixc(cl,'#FFFFFF',.5))])
        n=int(r/11);G.group([(ell(0,y0-h,r+4,10),'#FFF8EC')]+[(tube([(-r+6+i*(2*r-12)/(n-1),y0-h+2),(-r+6+i*(2*r-12)/(n-1),y0-h+(16 if i%2 else 25))],[8.5,7]),'#FFF8EC') for i in range(n)],[(tube([(-r+2+i*(2*r-12)/(n-1),y0-h+10),(-r+2+i*(2*r-12)/(n-1),y0-h+(20 if i%2 else 28))],[2.6,2.6]),'#D9CFE0') for i in range(n)],lw=4.8)
    c.restore();return rot((x,y-122*sq),a,(x,y))
def glas(c,x,y,a=0.,voll=1.,s=1.):
    G=Pic(c,5.);c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);p=poly([(-19,-58),(19,-58),(14,0),(-14,0)]);G.group([(p,'#DCEEF6')],[(poly([(-30,-46+46*(1-voll)),(30,-46+46*(1-voll)),(30,10),(-30,10)]),'#6FB9E4')] if voll>0 else [],lw=4.6);G.fill(poly([(6,-52),(12,-52),(8,-8),(4,-8)]),'#FFFFFF',.8);c.restore()
def finger(c,x,y,a,cl,n=3,s=1.,lw=5.):
    """three fingers round something, from the side the hand comes from"""
    G=Pic(c,lw)
    for i in range(n): b=(x-sin(a)*(i-1)*13*s,y+cos(a)*(i-1)*13*s);G.group([(tube([b,polar(b,a,17*s)],[7.4*s,6.6*s]),cl)],root=[(b[0]-cos(a)*6*s,b[1]-sin(a)*6*s,8*s)])
def tropfen(c,x,y,t,n=12,seed=1,cl='#8FD0F0',v=1.,g=.8,r=(5,11)):
    R=random.Random(seed);G=Pic(c,4.)
    for i in range(n):
        a=R.uniform(-2.9,-.25);k=R.uniform(5,15)*v;px,py=x+cos(a)*k*t,y+sin(a)*k*t+.5*g*t*t;s=R.uniform(*r)*(1-t/22.)
        if s>3.2 and t>1.2: d=atan2(sin(a)*k+g*t,cos(a)*k);G.group([(blob([polar((px,py),d+pi,s*1.7)+(0,),polar((px,py),d+pi/2,s*.8),polar((px,py),d,s),polar((px,py),d-pi/2,s*.8)]),cl)],lw=3.6)
# ------------------------------------------------------------------ from the front
def oma_v(c,q,lw=6.,t=0):
    """she looks at us. (0,0): the middle of her head"""
    q={**dict(lid=(1.,1.),px=0.,py=0.,pr=1.,eye=1.,mouth='zu',hop=0.,brow=0.,tilt=0.,backe=0.,rot=0.,hand=0.),**q};G=Pic(c,lw)
    G.group([(blob([(-120,300,0),(-112,150),(-70,96),(0,84),(70,96),(112,150),(120,300,0)]),OM['m'])],[(blob([(-160,310,0),(-160,60,0),(-60,90),(-58,200),(-30,310,0)]),OM['md']),(ell(0,126,11,11),'#F4C04A'),(ell(0,190,9,9),'#F4C04A')]);c.save();c.rotate(math.degrees(q['tilt']))
    sk=mixc(OM['s'],'#E8573F',.45*q['rot']);G.group([(ell(sg*76,-16,38,44),OM['h']) for sg in(-1,1)]+[(ell(sg*62,-56,34,30),OM['h']) for sg in(-1,1)],[(ell(-100,0,40,70),OM['hd'])]);G.group([(blob([(-72,-20),(-62,-62),(0,-80),(62,-62),(72,-20),(60,40),(28,72),(0,78),(-28,72),(-60,40)]),sk)]+([(ell(sg*58,34,20+22*q['backe'],16+20*q['backe']),sk) for sg in(-1,1)] if q['backe']>.05 else []),[(blob([(-110,-90,0),(-40,-84),(-46,-10),(-34,50),(-6,90,0),(-110,100,0)]),OM['sd']),(ell(48,30,15,10),'#EE9A8C'),(ell(-46,30,15,10),'#D9857C')])
    for i,sg in enumerate((-1,1)):
        x,y=sg*30,-12;a,b=23*min(1.1,q['eye']),25*q['eye'];E=ell(x,y,a,b);G.fill(E,'#FFFDF4')
        def in_(): L=q['lid'][i];G.fill(ell(x+q['px']*11,y+q['py']*12,8*q['pr'],9.5*q['pr']),INK);yy=y-b+2*b*L;(G.fill(R4(x-40,y-60,80,yy-y+60),OM['sd'] if sg<0 else sk),G.line([(x-26,yy),(x+26,yy)],lw*.8,taper=(1,1))) if L>.02 else None
        G.clip(E,in_);k=skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.6);c.drawPath(E,k);e=ell(x,y+1,29,29);k.setStrokeWidth(11);c.drawPath(e,k);k.setColor(col('#F4C04A'));k.setStrokeWidth(5.5);c.drawPath(e,k);G.line([(x-17,-52-q['brow']),(x,-58-q['brow']),(x+17,-52-q['brow'])],7.,OM['hd'],(.6,.6))
    G.line([(-3,-14),(3,-14)],7.,'#F4C04A',(1,1));G.group([(ell(0,16,13,12),'#E9A48C')],lw=lw*.8);m=q['mouth']
    if m=='zu': G.line([(-16,46),(0,43),(16,46)],lw*.8)
    elif m=='smile': G.line([(-24,40),(0,54),(24,40)],lw*.9)
    elif m=='hick': G.group([(ell(0,50,17,19),'#7A2A40')],lw=lw*.7)
    else: G.group([(ell(0,48,9,10),'#7A2A40')],lw=lw*.7)
    c.save();c.translate(0,-q['hop']);G.group([(blob([(-60,-62,0),(-56,-112),(0,-132),(56,-112),(60,-62,0)]),'#D9566B'),(ell(0,-62,104,17),'#D9566B')],[(blob([(-120,-30,0),(-120,-150,0),(-24,-134),(-28,-60,0)]),'#9A3352'),(tube([(-60,-79),(0,-72),(60,-79)],[8,8,8]),'#F4C04A')]);c.restore();c.restore()
def kopf_v(c,q,lw=6.):
    """the conductor from the front, only down to the chest. (0,0): his chin"""
    c.save();c.translate(0,476);schaffner(c,{**C0,'yaw':0.,'head':(0.,-476.),'chest':(0.,-392.),'pel':(0.,-236.),**q},lw=lw);c.restore()
def dreher(c,u,lw=8.):
    """the driver from behind, and now he turns his head. u: 0..1, at 1 one would nearly see him"""
    G=Pic(c,lw);x0,y0=960.,900.;hy=y0-250;b=EASE['soft'](u);sh=b*40
    bk=blob([(x0-250,1240,0),(x0-440+sh,1040),(x0-470+sh,890),(x0-380+sh,770),(x0-200,712),(x0,700),(x0+200,712),(x0+380-sh*.5,770),(x0+470-sh,890),(x0+440-sh,1040),(x0+250,1240,0)]);G.group([(bk,'#2E7F86')],[(blob([(x0-520,1250,0),(x0-520,650,0),(x0-250,730),(x0-300,900),(x0-180,1250,0)]),'#1C5B6A'),(blob([(x0+300,745),(x0+410,850),(x0+390,930),(x0+330,850)]),'#4FA8A8')])
    X=lambda v:x0+148*sin(v);ear=lambda v:(X(v),hy-10)               # what's on his head goes round with it
    hd=blob([(x0-140,hy+90),(x0-152,hy-50),(x0-112,hy-148),(x0,hy-176),(x0+112,hy-148),(x0+152,hy-50),(x0+140,hy+90),(x0,hy+130)]);G.group([(tube([(x0,hy+60),(x0,y0-180)],[136,140]),'#F0BC93'),(hd,'#F0BC93')]+([(blob([(x0+128,hy+4),(x0+150+38*b,hy+10),(x0+168+30*b,hy+44),(x0+134,hy+62)]),'#F0BC93')] if b>.5 else [])+([(ell(x0-150+20*b,hy-14,30*(1-b),42),'#F0BC93')] if b<.9 else []),[(blob([(x0-220,hy-220,0),(x0-70,hy-150),(x0-92,hy),(x0-60,y0,0),(x0-260,y0,0)]),'#C98A72')]+[(tube([(x0-96,y0-160+k*32),(x0,y0-146+k*34),(x0+96,y0-162+k*32)],[7,7,7]),'#C98A72') for k in(0,1)])
    G.group([(blob([(x0-146,hy-30,0),(x0-124,hy-128),(x0,hy-152),(x0+124-70*b,hy-134),(x0+146-90*b,hy-40,0),(x0+100-90*b,hy-10),(x0+40-60*b,hy+10),(x0-60,hy+6),(x0-108,hy-10)]),'#4A3040')],[(blob([(x0-190,hy+10,0),(x0-170,hy-170,0),(x0-74,hy-160),(x0-88,hy+30,0)]),'#33202E')])
    ex=x0+150-118*b;G.group([(ell(ex,hy-6,30+4*b,44),'#F0BC93')],[(ell(ex+4,hy-4,15*b+4,25),'#C98A72')])
    G.group([(blob([(x0-190,y0-118,0),(x0-120,y0-92),(x0,y0-82),(x0+120,y0-92),(x0+190,y0-118,0),(x0+216,y0-54),(x0+110,y0-26),(x0,y0-18),(x0-110,y0-26),(x0-216,y0-54)]),'#3A979A')],[(blob([(x0-240,y0-130,0),(x0-120,y0-92),(x0-126,y0-20,0),(x0-240,y0-20,0)]),'#1C5B6A')])
    pk=54*b;G.group([(blob([(x0-104,hy-120,0),(x0-108,hy-168),(x0-120,hy-206),(x0,hy-232),(x0+120,hy-206),(x0+108,hy-168),(x0+104,hy-120,0),(x0,hy-108)]),'#2E7F86')]+([(blob([(x0+60,hy-128),(x0+120+pk,hy-122),(x0+136+pk*1.2,hy-104),(x0+90+pk*.5,hy-98),(x0+40,hy-106)]),'#1E1B33')] if b>.3 else []),[(blob([(x0-140,hy-100,0),(x0-140,hy-250,0),(x0-50,hy-226),(x0-60,hy-110,0)]),'#1C5B6A'),(tube([(x0-120,hy-136),(x0,hy-122),(x0+120,hy-136)],[15,15,15]),'#1E1B33')])
    G.group([(blob([(560,1120,0),(570,1010),(640,972),(960,960),(1280,972),(1350,1010),(1360,1120,0)]),'#C8463F')],[(blob([(500,1130,0),(500,940,0),(700,950),(680,1130,0)]),'#8C2A3E'),(tube([(660,992),(1260,992)],[7,7]),'#E8705A')])
def gasse(c,t=0,v=1.):
    """the aisle, seen from the driver's place backwards. the far end is (960,470)"""
    G=Pic(c,4.6,ink=IT);cx,cy=960,452;P=lambda x,y,z:(cx+x/z,cy+y/z)                       # x left/right, y up/down, z how far
    F=lambda a,b,cl:G.group([(poly([P(*a[0]),P(*a[1]),P(*b[1]),P(*b[0])]),cl)],lw=4.)
    G.fill(R4(0,0,1920,1080),'#2F6F78');N_,Z=.62,3.4;W_=900.
    G.group([(poly([P(-W_,-560,N_),P(W_,-560,N_),P(W_,-560,Z),P(-W_,-560,Z)]),'#E8D9A8')]);G.group([(poly([P(-W_,560,N_),P(W_,560,N_),P(W_,560,Z),P(-W_,560,Z)]),'#7A4A3E')])
    for i in range(-5,6): G.line([P(i*170,560,N_),P(i*170,560,Z)],3.,'#5E3632',(1,1),sm=False)
    for sg in(-1,1):
        G.group([(poly([P(sg*W_,-560,N_),P(sg*W_,560,N_),P(sg*W_,560,Z),P(sg*W_,-560,Z)]),'#2F6F78')],[(poly([P(sg*W_,120,N_),P(sg*W_,560,N_),P(sg*W_,560,Z),P(sg*W_,120,Z)]),'#3B8A8C'),(poly([P(sg*W_,60,N_),P(sg*W_,110,N_),P(sg*W_,110,Z),P(sg*W_,60,Z)]),'#F2C14E')])
        for k in range(4):
            z0,z1=.78+k*.66,1.32+k*.66;p=poly([P(sg*W_,-360,z0),P(sg*W_,20,z0),P(sg*W_,20,z1),P(sg*W_,-360,z1)]);G.group([(p,'#2A2160')],lw=9,ink='#E8D9A8');q=random.Random(k)
            def glas_():
                for j in range(7): u=((j*.31+t*.035*v+k*.1)%1.6)-.2;zz=z1+(z0-z1)*u;zw=zz-.14;y=-60-120*((j*7+k)%3);G.fill(poly([P(sg*W_,y,zz),P(sg*W_,60,zz),P(sg*W_,60,zw),P(sg*W_,y,zw)]),('#4A2A72','#33307E','#5A3078')[j%3]);G.fill(poly([P(sg*W_,y+30,zz-.03),P(sg*W_,y+80,zz-.03),P(sg*W_,y+80,zz-.07),P(sg*W_,y+30,zz-.07)]),'#DDA954')
            G.clip(p,glas_)
        for k in range(4): z=1.+k*.62;G.group([(poly([P(sg*250,-548,z),P(sg*430,-548,z),P(sg*430,-548,z+.3),P(sg*250,-548,z+.3)]),'#FFF3C2')],lw=3.6)
    a,b=P(-W_,-560,Z),P(W_,560,Z);G.group([(R4(a[0],a[1],b[0]-a[0],b[1]-a[1]),'#3F838A')],lw=4.);G.group([(rrect(cx-150,cy-120,300,110,16),'#2A2160')],lw=7,ink='#E8D9A8')
def reihe(c,x,y,s,far=0.):
    """the back of a seat from the front, somebody can sit before it. (x,y): the seat"""
    G=Pic(c,5.,ink='#2A1C36');c.save();c.translate(x,y);c.scale(s,s);a,b=mixc('#C8463F','#5A2A4E',far),mixc('#8C2A3E','#3E2044',far);G.group([(rrect(-120,-300,240,330,44),a)],[(R4(-130,-310,70,360),b)]);G.group([(rrect(-128,-20,256,70,26),a)],[(R4(-140,20,290,50),b)]);G.group([(tube([(-70,-302),(70,-302)],[10,10]),'#F2C14E')]);c.restore()
def fenster(c,t,f,v=1.):
    """a window of the bus from outside; f draws what is behind it. The street goes by in the glass"""
    G=Pic(c,7.);G.fill(R4(0,0,1920,1080),'#F0DFB4');G.fill(R4(0,880,1920,200),'#C8333F');G.fill(R4(0,860,1920,26),'#F2C14E');G.line([(0,860),(1920,860)],6.,INK,(1,1),sm=False);G.line([(0,886),(1920,886)],6.,INK,(1,1),sm=False)
    for x in(-560,300,1660): 
        w=1320 if x==300 else 820;p=rrect(x,130,w,640,60);G.group([(p,'#3B6F78')],lw=16)
        def in_():
            G.fill(R4(x,130,w,640),'#C9A96E');G.fill(R4(x,130,w,210),'#E8D9A8');G.fill(R4(x,640,w,130),'#A9793F')
            if x==300: f(c)
            o=(t*34*v)%2400                                      # lights of the street, on the glass
            for k in range(3):
                X=2600-((o+k*800)%2400)*1.25;G.fill(poly([(X,130),(X+90,130),(X-110,770),(X-200,770)]),('#FFF3C2','#FF9AC4','#8FF0E4')[k],.20)
            G.fill(poly([(x+w*.62,130),(x+w*.76,130),(x+w*.52,770),(x+w*.38,770)]),'#FFFFFF',.10)
        G.clip(p,in_);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=9))
def blick(c,w0=1.,w1=.62,h=1080,oben=0.):
    """what comes now is seen from below: narrow at the top, wide at the bottom"""
    a=[skia.Point(0,0),skia.Point(1920,0),skia.Point(1920,1080),skia.Point(0,1080)];b=[skia.Point(960-960*w1,oben),skia.Point(960+960*w1,oben),skia.Point(960+960*w0,1080),skia.Point(960-960*w0,1080)];m=skia.Matrix();m.setPolyToPoly(a,b);c.concat(m)
if __name__=='__main__':
    def a(c):
        c.clear(col('#3B8A8C'));q=dict(at=(260,520));berg(c,q);k=torte(c,260,470);kirsche(c,k[0],k[1]-10);pranken(c,q);q=dict(at=(720,520),backe=1.,rot=1.,yaw=.3,px=.8);berg(c,q);pranken(c,q)
        c.save();c.translate(1080,300);oma_v(c,dict(lid=(0,0)));c.restore();c.save();c.translate(1380,300);oma_v(c,dict(lid=(0.,0.),pr=.5,eye=1.15,mouth='hick',hop=50.,brow=14.));c.restore();c.save();c.translate(1690,300);kopf_v(c,dict(backe=1.,rot=1.,lid=(-.3,-.3),mouth='zu'));c.restore()
        glas(c,1000,800);c.save();c.translate(1200,900);G=Pic(c,5.);G.group([(p,GL) for p in handp((60,-30),pi,'griff',.98,1)]+[(tube([(160,0),(60,-30)],[17,17],cap=(1,0)),GL)]);glas(c,24,-4,0.,.8,1.1);finger(c,36,-30,pi,GL);c.restore()
        c.save();c.translate(1500,1000);nobody(c,dict(ang=.5,mouth='maul',ears=1.4,lid=(.2,.2),px=0.,hl=(-120,-170),hr=(120,-170)));c.restore();c.save();c.translate(1750,1000);nobody(c,dict(backe=1.,rot=1.,px=0.,yaw=0.));c.restore();c.save();c.translate(420,980);c.scale(1.4,1.4);oma(c,dict(lid=(0.,0.),mouth='hick',hop=26.,cap=(0,-30,.1),h=(60,-150),kind='offen',ticket=False));c.restore();c.save();c.translate(760,980);c.scale(1.4,1.4);oma(c,dict(lid=(.2,.2),backe=1.,rot=1.,h=(46,-138),ha=-2.4,kind='flach',ticket=False));c.restore()
    A=[surf(1920,1080,f,'#2A2160')[...,:3] for f in(a,lambda c:(scheibe(c,0),cockpit(c),dreher(c,.7)),lambda c:gasse(c,3),lambda c:fenster(c,20,lambda c:(c.save(),c.translate(800,770),c.scale(2.6,2.6),oma(c,dict(mouth='schnarch')),c.restore())))]
    z=lambda x:cv2.resize(x,(960,540),interpolation=3);cv2.imwrite('/tmp/bus2.jpg',np.vstack([A[0],np.hstack([z(A[1]),z(A[2])]),np.hstack([z(A[3]),z(A[3])*0])]),[1,90])
