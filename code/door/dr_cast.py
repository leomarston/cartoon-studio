"""THE DOOR: everybody. Moose and snail come from Last Chip; new: the man with the pizza, dust bunny, fly, snail from behind, long legs."""
import sys; sys.path.insert(0,'/home/claude/show/last')
import lc; from lc import *
D='/home/claude/show/door/'
_bg={}
def dbg(k):
    if k not in _bg: _bg[k]=cv2.cvtColor(cv2.imread(D+f'bg_{k}.png'),cv2.COLOR_BGR2RGBA)
    return _bg[k]
def comp(s,G,tint=None):
    """characters on a clear sheet -> onto the background, in the light of the place"""
    a=s.a[:,:,3:4].astype(np.uint16); c=s.a[:,:,:3].astype(np.uint16)
    if tint is not None: c=(c*(np.array(tint)*256).astype(np.uint16))>>8
    s.a[:,:,:3]=np.clip((c*a+127)//255+(G[:,:,:3].astype(np.uint16)*(255-a)+127)//255,0,255).astype(np.uint8); s.a[:,:,3]=255; return s
def stage(k,draw,tint=None,lw=.85,cam=None):
    s=Sheet(); s.lw=lw; G=dbg(k)
    if cam:
        z,x,y,px,py=cam; G=cv2.warpAffine(G,np.float32([[z,0,px-x*z],[0,z,py-y*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); s.lw=lw/z**.8; s.c.save(); s.c.translate(px-x*z,py-y*z); s.c.scale(z,z)
    draw(s)
    if cam: s.c.restore()
    return comp(s,G,tint)
def put(s,n,x,y,k=1.,flip=1,r=0,draw=draw_snail,foot=(1400,838)):
    """set a couch pose anywhere: its foot point goes to (x,y). flip=-1 looks to the right"""
    lw=s.lw; s.lw=lw/k**.62
    with s.at(x,y,r,k*flip,k):
        with s.at(-foot[0],-foot[1]): draw(s,n)
    s.lw=lw
def shadow(s,x,y,rx,ry=None,a=70,c='#5a3a24'): ry=ry or rx*.16; s.flat([(x+rx*math.cos(t),y+ry*math.sin(t)) for t in np.linspace(0,6.283,17)[:-1]],c,a)
# ---------------------------------------------------------------- snail on the march: upright, foot rippling
def march(i,**k):
    q=i%4; b=(0,10,16,6)[q]; r=(0,8,14,6)[q]
    B=[(-78,34),(-76,120),(-64,200),(-92,286),(-130,356),(-90,396-r*.3),(20,398),(120,398-r),(230,398),(330,396-r*.6),(440,366,1),(350,332),(250,312),(140,240),(84,160),(70,90),(66,36)]
    n=P(SNAIL,body=[(1330+p[0]+(b*.3 if p[1]<220 else 0),440+p[1]+(b if p[1]<120 else 0))+tuple(p[2:]) for p in B],shell=dict(x=1492,y=606+b*.4,r=(-3,0,3,0)[q]),head=dict(x=1322,y=404+b,r=-4),eyes=dict(px=-.7,py=.15,up=.36,tilt=-6),
        L=((-42,-108),(-70-b*.5,-172)),R=((26,-114),(30-b*.4,-190)),af=dict(sp=[(1284,600),(1220,640+b),(1170,620),(1140,570)],h='fist',a=-100+b,f=1),ab=dict(sp=[(1392,600),(1450,650),(1446,710+b),(1396,744)],h='fist',a=150,f=-1))
    return P(n,**k)
def pick(s,x,y,a,l=230,flag=False,ember=False):
    """a toothpick, for whatever is needed"""
    with s.at(x,y,a):
        s.shape([(-70,-6),(l-30,-5),(l,0,1),(l-30,5),(-70,6),(-78,0)],'#e7c58c',6)
        if flag: s.shape([(l-150,-6),(l-60,-4),(l-52,60),(l-90,84),(l-150,66)],'#7fb7c9',6)
# ---------------------------------------------------------------- snail from behind
def snail_back(s,stk=((-52,-420,0),(54,-430,0)),up=0,knot=0):
    """standing with his back to us. origin = middle of the foot"""
    s.shape([(-230,10),(-210,-40),(-120,-70),(120,-70),(210,-40),(230,10),(150,34),(0,40),(-150,34)],N['skin'],10)
    s.shape([(-70,-120),(-78,-220-up*.6),(-74,-300-up),(-40,-346-up),(40,-346-up),(74,-300-up),(78,-220-up*.6),(70,-120)],N['skin'],10,ink=[(0,7)])
    for x,y,b in stk: s.limb([(x*.6,-330-up),(x*.8+b*.4,(y-330)/2-up*.6),(x+b,y-up+20)],[28,22,22],N['skin'],8); s.ell(x+b,y-up,36,40,N['lid'],9)
    B=[(-84,-296-up),(-76,-322-up),(0,-308-up),(76,-322-up),(84,-296-up),(82,-268-up),(0,-256-up),(-82,-268-up)]
    s.shape(B,N['band'],0)
    with s.inside(B): s.shape([(-100,-300-up),(0,-288-up),(100,-300-up),(100,-286-up),(0,-274-up),(-100,-286-up)],N['bs'],0)
    s.shape(B,None,7)
    s.shape([(-6,-286-up),(-40-knot,-262-up),(-52-knot*1.6,-226-up),(-30-knot,-222-up),(-6,-262-up)],N['band'],7); s.shape([(6,-286-up),(36-knot,-256-up),(40-knot*1.7,-214-up),(20-knot,-216-up),(2,-262-up)],N['band'],7); s.ell(0,-284-up,14,13,N['band'],7)
    O=[(-168,-40),(-184,-130),(-130,-214),(-40,-246),(50,-244),(136,-208),(184,-126),(166,-38),(90,-8),(-90,-8)]
    s.shape(O,N['shell'],0)
    with s.inside(O): s.shape([(70,20),(120,-90),(90,-260),(260,-260),(260,40)],N['shd'],0); s.line([(-168,-60),(-90,-170),(20,-198),(120,-150),(150,-50)],14,0,0); s.line([(-110,-20),(-60,-110),(16,-132),(82,-98),(100,-16)],13,0,0); s.line([(-46,-10),(-20,-58),(14,-66),(44,-48),(50,-10)],12,0,0)
    s.shape(O,None,10.5)
# ---------------------------------------------------------------- the man with the pizza, looking to the left. origin = floor between his feet
G_=dict(skin='#eebd94',dk='#d39a70',uni='#4f9aa3',udk='#3c7d87',trim='#f6ecd2',leg='#5b6283',shoe='#3a3440',box='#ecd6a8',bdk='#cdb07c',beard='#c9c4bb',bd='#9c978f',hair='#7b4a2e')
def guy(s,eyes=dict(),mouth='shut',age=0,arm='box',head=(0,0,0),lean=0,box=(0,0,0),web=0,lid=0):
    e=dict(px=-.4,py=.1,up=.4,lo=0,tilt=0); e.update(eyes); g=dict(G_)
    if age: g.update(uni='#7fa09f',udk='#66868a',skin='#dfb795',trim='#dcd4c2',hair='#b9b4ab')
    hx,hy,hr=head
    for sx,x0 in((-1,-26),(1,34)):
        s.limb([(x0,-330),(x0+sx*8,-180),(x0+sx*10,-20)],[80,64,58],g['leg'],9); s.shape([(x0+sx*10-78,2),(x0+sx*10-72,-28),(x0+sx*10-20,-38),(x0+sx*10+28,-34),(x0+sx*10+32,14),(x0+sx*10-70,16)],g['shoe'],9)
    if arm!='box' : pass
    T=[(-66,-318),(-80+lean*.5,-430),(-62+lean,-528),(-20+lean,-556),(40+lean,-554),(74+lean,-520),(82+lean*.5,-420),(70,-318)]
    s.shape(T,g['uni'],0)
    with s.inside(T):
        for y in(-500,-440,-380): s.shape([(-120,y,1),(120,y+5,1),(120,y+22,1),(-120,y+17,1)],g['trim'],0)
    s.shape(T,None,9.5); s.shape([(-70,-334),(70,-334),(72,-306),(-68,-306)],g['shoe'],7)
    if arm=='offer':
        bx,by,br=box; s.limb([(-44+lean,-500),(-110,-430),(-150+bx,-376+by)],[54,46,40],g['uni'],9,join=1); s.limb([(56+lean,-506),(80,-420),(20+bx,-374+by)],[56,46,40],g['uni'],9,join=1)
    # neck and head
    with s.at(8+lean+hx,-548+hy,hr):
        s.limb([(0,20),(-4,-30)],[50,46],g['skin'],9)
        if age: pass
        jw=28 if mouth=='yawn' else 0
        H_=[(-10,-8+jw),(-50,-20+jw*1.2),(-66,-60+jw*.5),(-64,-110),(-52,-160),(0,-178),(56,-164),(70,-108),(62,-46),(34,-10+jw*.4)]
        s.shape(H_,g['skin'],9.5); s.shape([(44,-116),(64,-128),(82,-108),(72,-78),(50,-76)],g['skin'],8)
        s.shape([(30,-150),(74,-148),(76,-104),(58,-112),(44,-126)],g['hair'],7)
        if age:
            Be=[(-70,-52),(-40,-40),(0,-44),(46,-70),(70,-96),(78,-30),(66,60),(40,170),(10,262),(-14,300),(-30,250),(-60,160),(-84,60)]
            s.shape(Be,g['beard'],9.5)
            for q in([(-40,0),(-36,80),(-26,160)],[(0,-10),(0,90),(-6,220)],[(34,-20),(34,60),(22,150)],[(56,-40),(56,20)]): s.line(q,5,1,1,c=g['bd'])
            s.shape([(-70,-50),(-44,-62),(-16,-52),(8,-58),(26,-40),(0,-30),(-30,-34),(-58,-30)],'#dcd8cf',7)
        elif mouth=='shut': s.line([(-58,-30),(-34,-34),(-14,-28)],7)
        elif mouth=='yawn': s.shape([(-58,-38),(-32,-44),(-10,-36),(-8,-10),(-26,2),(-48,-4)],'#6a2338',6.5)
        elif mouth=='oh': s.ell(-34,-26,10,9,'#6a2338',6)
        s.shape([(-56,-112),(-104,-92),(-128,-66),(-112,-48),(-70,-54),(-50,-66)],g['skin'],9,ink=[(0,5)]); s.line([(-104,-58),(-94,-54)],5)
        eye(s,-40,-124,20,24,e['px'],e['py'],e['up'],e['lo'],g['dk'],-e['tilt'],6.5); eye(s,4,-126,25,28,e['px'],e['py'],e['up'],e['lo'],g['dk'],e['tilt'],7)
        if age: s.shape([(-66,-152),(-40,-164),(-20,-150),(-40,-146)],'#dcd8cf',6); s.shape([(-20,-156),(8,-172),(38,-154),(8,-150)],'#dcd8cf',6); [s.line(q,4,1,1,c='#a87f60') for q in([(34,-100),(48,-92)],[(32,-90),(46,-80)])]
        C_=[(-68,-146),(-66,-196),(-20,-226),(42,-220),(76,-184),(78,-146),(10,-152)]
        s.shape(C_,g['uni'],9.5); s.shape([(-46,-152),(-44,-196),(-14,-208),(14,-196),(14,-154)],g['trim'],7); s.shape([(-60,-150),(-116,-146),(-146,-130),(-110,-126),(-20,-140)],g['udk'],8.5); s.shape([(-36,-172),(-14,-188,1),(6,-170,1),(-12,-164)],'#f4b23a',6)
        if web: s.line([(-140,-130),(-150,-40),(-120,40)],2.5,0,0,c='#efece2'); [s.line([(-138+i*4,-120+i*34),(-104+i*10,-90+i*36)],2.2,0,0,c='#efece2') for i in range(4)]
    bx,by,br=box
    def bx_(z):
        with z.at(-96+bx,-398+by,br):
            if lid: z.shape([(-104,-46,1),(168,-54,1),(176,-54-150*lid,1),(-112,-46-150*lid,1)],g['box'],8)
            z.shape([(-140,-6,1),(-104,-46,1),(168,-54,1),(136,-14,1)],g['box'] if not lid else '#f4d9a0',8.5)
            if not lid: z.shape([(-10,-20,1),(30,-42,1),(66,-26,1)],'#d9695a',5)
            elif age: z.shape([(-104,-12),(-70,-38),(20,-44),(116,-46),(104,-20),(0,-14)],'#a9a59c',6); z.line([(-60,-30),(10,-36),(90,-38)],3,1,1)
            else: z.shape([(-104,-12),(-70,-38),(20,-44),(116,-46),(104,-20),(0,-14)],'#f4b23a',6)
            z.shape([(-140,-8,1),(136,-16,1),(140,14,1),(-136,22,1)],g['bdk'],8.5)
    if arm in('box','bell','watch','sleep'):
        bx_(s); s.limb([(50+lean,-512),(92+lean*.6,-432),(30,-376+by)],[58,48,40],g['uni'],9,join=1); s.limb([(56,-382+by),(0,-370+by),(-44+bx,-372+by)],[36,32,30],g['skin'],8.5,join=1); mitt_g(s,-44+bx,-372+by,178,g['skin'],'flat')
    if arm=='bell': s.limb([(-40+lean,-506),(-110,-474),(-170,-496),(-214,-510)],[52,42,34,30],g['uni'],9,join=1); mitt_g(s,-214,-510,182,g['skin'],'point')
    if arm=='watch': Q_=[(-34,-556),(-96,-548),(-160,-512),(-186,-464),(-164,-434),(-112,-442),(-56,-470),(-56,-510),(-104,-490),(-92,-496),(-40,-500)]; s.shape(Q_,g['uni'],9,ink=[(0,7)]); s.line([(-56,-510),(-92,-498),(-122,-482)],7,1,1); mitt_g(s,-34,-490,4,g['skin'],'fist'); s.shape([(-72,-512),(-40,-510),(-40,-472),(-72,-472)],'#6b4a34',6); s.ell(-56,-491,24,24,WHITE,7); s.line([(-56,-491),(-56,-507)],4.5,0,0); s.line([(-56,-491),(-44,-486)],4.5,0,0)
    if arm=='offer':
        bx_(s); mitt_g(s,-150+bx,-376+by,170,g['skin'],'flat'); mitt_g(s,20+bx,-374+by,178,g['skin'],'flat')
    if arm=='none': [s.limb([(x0+lean,-508),(x0*1.7,-420),(x0*1.8,-330)],[56,46,38],g['uni'],9,join=1) or mitt_g(s,x0*1.8,-330,90,g['skin'],'rest') for x0 in(-46,50)]
def mitt_g(s,x,y,a,c,kind='rest'):
    with s.at(x,y,a,.95):
        if kind=='point': s.shape([(-6,-17),(20,-24),(44,-18),(92,-14),(98,-4),(88,6),(48,4),(56,18),(40,28),(8,24),(-6,17)],c,8.5,ink=[(0,10)])
        elif kind=='fist': s.shape([(-6,-18),(20,-30),(46,-26),(56,-2),(46,22),(20,28),(-6,18)],c,8.5,ink=[(0,6)]); s.line([(52,-2),(30,-2)],5,0,1)
        elif kind=='flat': s.shape([(-6,-16),(26,-20),(74,-14),(80,-2),(70,8),(30,16),(-6,16)],c,8.5,ink=[(0,6)])
        else: s.shape([(-6,-17),(22,-26),(56,-22),(74,-8),(60,2),(76,12),(62,26),(30,30),(-6,17)],c,8.5,ink=[(0,8)])
# ---------------------------------------------------------------- small ones
def fluff(s,x,y,k=1,eyes=dict(),sq=1.0,i=0,mouth=None):
    """dust bunny"""
    with s.at(x,y,0,k,k):
        n=22; R=[]
        for j in range(n):
            a=j/n*6.283; r=(92 if j%2 else 70)+((j*7+i*3)%5)*3; R.append((math.cos(a)*r*1.12,-70+math.sin(a)*r*.86*sq+(1-sq)*50)+((1,) if j%2 else ()))
        s.shape(R,'#b7b3c4',7); 
        for q in([(-40,-20),(-20,-12),(0,-20)],[(30,-30),(50,-20)],[(-60,-90),(-46,-104)],[(40,-110),(58,-98)]): s.line(q,4,1,1,c='#8d889e')
        e=dict(px=0,py=0,up=0,lo=0,tilt=0); e.update(eyes)
        eye(s,-22,-86,20,23,e['px'],e['py'],e['up'],e['lo'],'#9a95aa',0,7); eye(s,24,-86,20,23,e['px'],e['py'],e['up'],e['lo'],'#9a95aa',0,7)
        if mouth=='o': s.ell(2,-48,9,8,'#4a4560',5)
        elif mouth=='smile': s.line([(-12,-50),(2,-42),(16,-50)],5)
def popcorn(s,x,y,k=1):
    with s.at(x,y,-6,k):
        s.shape([(-70,10),(-96,-30),(-70,-72),(-30,-66),(-20,-104),(30,-108),(48,-70),(92,-66),(100,-20),(70,14),(34,20),(20,54),(-16,56),(-26,22)],'#fbf6e6',8); s.ell(-30,-22,17,20,'#5a3a24',0); s.ell(36,-24,16,20,'#5a3a24',0); s.shape([(-2,6),(8,6),(4,20)],'#5a3a24',0)
        s.line([(-60,-56),(-46,-50)],4); s.line([(20,-90),(36,-80)],4); s.line([(-8,34),(-6,50)],4); s.line([(6,34),(8,50)],4)
def fly(s,x,y,i,k=1,flip=1):
    with s.at(x,y,0,k*flip,k):
        w=(1,-1)[i%2]
        s.shape([(0,-10),(36,-40*w-10),(74,-34*w-8),(60,-6),(10,0)],'#e6eef0',5); s.shape([(-46,-6),(-20,-24),(24,-16),(44,4),(10,18),(-34,14)],'#4a4650',7); s.limb([(-40,-2),(-62,8),(-74,-6)],[14,12,12],'#d98d84',5); s.ell(-80,-12,15,14,'#d98d84',6); s.ell(-86,-16,5,6,WHITE,3); s.ell(-88,-16,2,2,INK,0); s.shape([(-92,-8),(-108,0,1),(-90,2)],'#e8c25a',4)
def match(s,x,y,i,k=1):
    with s.at(x,y,0,k):
        for a,l in((-24,150),(18,140),(-4,160)):
            with s.at(0,0,a): s.shape([(-70,-7),(l-80,-7),(l-80,7),(-70,7)],'#c99a62',6)
        f=((0,0,0),(12,-8,-10),(-10,-16,8),(6,4,-6))[i%4]
        s.shape([(-44,-6),(-56+f[2],-60),(-26,-108+f[1]),(f[0],-176+f[1],1),(24,-112),(50+f[2],-64),(44,-6),(0,8)],'#f08a3a',7); s.shape([(-20,-8),(-24,-44),(f[0]*.6,-104+f[1],1),(22,-46),(20,-8)],'#ffd76b',0)
# ---------------------------------------------------------------- moose on his feet (couch coordinates, feet near y=1085)
def stand(s,x,feet,m=None,y=0,head=None,arm=None,eyes=None,chew='shut',carry=False):
    """x = middle of the body; feet = two foot points, as far away as they like"""
    d=x-540; dy=-262+y; m=P(m or MS)
    m['body']=[(a+d,b+dy) for a,b in m['body']]; m['kn']=[]; m['head']['x']+=d; m['head']['y']+=dy; m['mouth']=chew
    if head: m['head'].update(head)
    if eyes: m['eyes'].update(eyes)
    for a in('al','ar'):
        if m.get(a): m[a]['sp']=[(p+d,q+dy) for p,q in m[a]['sp']]
    if arm: m.update({k:v for k,v in arm.items()})
    hipy=640+y
    for (fx,fy),hx in zip(feet,(-86,86)):
        far=abs(fx-x)>500; X=x+hx*(.45 if far else 1); mx,my=(X+fx)/2,(hipy+fy)/2-abs(fx-X)*.10; sg=1 if fx>X else -1
        s.limb([(X,hipy-(70 if far else 40)),(mx,my),(fx-sg*(26 if far else 0),fy-(84 if far else 60)),(fx,fy-28)],[128,112,104,100],M['fur'],9.5)
        t=np.linspace(.12,.88,int(4+abs(fx-X)/140))
        for u in t: px,py=X+(fx-X)*u,hipy+(fy-hipy)*u-abs(fx-X)*.10*(1-(2*u-1)**2)*1.0; s.line([(px-8,py-8),(px-3,py+10)],5,1,1,c='#5f3826')
        s.shape([(fx-58,fy-44),(fx-64,fy-6),(fx-30,fy+16),(fx+60,fy+18),(fx+98,fy+4),(fx+80,fy-26),(fx+54,fy-44)],M['hoof'],9.5); s.line([(fx+92,fy+2),(fx+60,fy-4)],6,0,1)
    if m.get('ar'): draw_moose(s,P(m,ar=None)); sleeve(s,m['ar'])
    else: draw_moose(s,m)

# ---------------------------------------------------------------- snail, face on. origin = middle of the face
def front(s,mouth='grit',e=None,j=0,L=((-66,-112),(-94,-158)),R=((70,-120),(112,-150)),band=0,mus=0):
    e={**dict(px=0,py=0,up=.2,lo=0,tilt=0),**(e or {})}
    stalk(s,34,-60,(R[0][0],R[0][1]+j),(R[1][0]+j,R[1][1]),38,42,{**e,'tilt':-e['tilt']},26)
    Hd=[(-88,150),(-94,66),(-100,0),(-78,-58),(0,-84),(78,-58),(100,0),(94,66),(88,150),(92,260,1),(-92,260,1)]
    s.shape(Hd,N['skin'],10,ink=[(0,8)]); s.shape([(-60,170),(0,150),(60,170),(70,270,1),(-70,270,1)],N['belly'],0)
    b=band
    stalk(s,-36,-60,(L[0][0],L[0][1]-j),(L[1][0]-j,L[1][1]),44,48,e,28)
    Ba=[(-102,-34),(-90,-62),(-40,-46-b*.6),(40,-46-b),(90,-62),(102,-34),(97,-4),(42,16-b*.9),(-42,16-b*.4),(-97,-4)]
    s.shape(Ba,N['band'],0)
    with s.inside(Ba): s.shape([(-120,-36),(-42,-24-b*.6),(42,-24-b),(120,-36),(120,-18),(42,-4-b),(-42,-4-b*.5),(-120,-18)],N['bs'],0)
    s.shape(Ba,None,8)
    if mouth=='grit':
        Mo=[(-66,50),(-30,42),(0,45),(30,42),(66,50),(62,80),(34,92),(-34,92),(-62,80)]; s.shape(Mo,WHITE,8)
        with s.inside(Mo): s.line([(-80,68),(0,72),(80,68)],5,0,0); [s.line([(x,30),(x*1.04,110)],5,0,0) for x in(-48,-24,0,24,48)]
    elif mouth=='yell':
        Mo=[(-68,46),(-30,36),(0,40),(30,36),(68,46),(72,88),(38,122),(-38,122),(-72,88)]; s.shape(Mo,N['mouth'],8)
        with s.inside(Mo): s.shape([(-80,30,1),(80,30,1),(66,58),(0,62),(-66,58)],WHITE,5); s.shape([(-46,130),(-28,92),(0,98),(28,92),(46,130)],N['ton'],5)
    elif mouth=='oh': s.ell(0,70,20,18,N['mouth'],8)
    elif mouth=='smile': s.line([(-44,56),(-20,70),(20,70),(46,54)],8)
    else: s.line([(-30,64),(0,58),(30,64)],8)
    s.shape([(-86,54+mus),(-56,16),(-24,24),(0,14),(24,24),(56,16),(86,54+mus),(42,38),(0,34),(-42,38)],N['mus'],7.5)
    for x in(-52,-30,30,52): s.line([(x,34),(x*.9,24)],4.5,1,1,c='#8a6048')
def lever(s,x,y,a=0,k=1):
    """the door handle: a rose and a lever pointing left"""
    with s.at(x,y,0,k):
        s.ell(0,0,46,52,'#a06a2c',9); s.ell(0,0,26,30,'#c58d42',6)
        with s.at(0,0,-a): s.shape([(16,-18),(-40,-20),(-150,-14),(-216,-20),(-240,2),(-216,24),(-150,16),(-40,18),(16,18)],'#b9813a',9); s.line([(-206,-6),(-120,-3),(-40,-6)],5,1,1,c='#e0b06a')

def hooves(s,m):
    for x,y in m['kn']: s.shape([(x-66,1062),(x-74,1096),(x-34,1114),(x+36,1114),(x+76,1096),(x+66,1062)],M['hoof'],9.5); s.line([(x,1112),(x+1,1090)],6,0,1)
def sitting(s,m): draw_moose(s,m); hooves(s,m)

def slice_(s,x,y,r=0,k=1,bit=0):
    """grey, and older than some of us"""
    with s.at(x,y,r,k):
        P_=[(-16,-66),(18,-70),(48,-60),(20,10),(0,64,1),(-22,6)] if not bit else [(-16,-66),(18,-70),(48,-60),(34,-24,1),(18,-12),(10,-26),(-4,-12),(-22,-22,1)]
        s.shape(P_,'#a9a59c',7); s.shape([(-20,-70),(18,-78),(52,-66),(46,-52),(16,-62),(-14,-54)],'#8d887c',6); s.ell(8,-40,9,8,'#87706b',4); 
        if not bit: s.ell(2,0,8,7,'#87706b',4)
def pizza_open(s,x,y,k=1.15,n=1):
    with s.at(x,y,0,k):
        s.shape([(-104,-46,1),(168,-54,1),(178,-196,1),(-112,-186,1)],G_['box'],8); s.shape([(-140,-6,1),(-104,-46,1),(168,-54,1),(136,-14,1)],'#f4d9a0',8.5)
        s.shape([(-104,-12),(-70,-38),(20,-44),(116,-46),(104,-20),(0,-14)],'#a9a59c',6); s.line([(-60,-30),(10,-36),(90,-38)],3,1,1); s.shape([(-140,-8,1),(136,-16,1),(140,14,1),(-136,22,1)],G_['bdk'],8.5)
def lapbox(s):
    """open on his knees, lid towards us"""
    s.shape([(410,806,1),(434,704,1),(720,694,1),(746,796,1)],G_['box'],8.5); s.shape([(550,768,1),(580,720,1),(614,764,1)],'#d9695a',5)
    s.shape([(408,804,1),(748,794,1),(752,832,1),(412,842,1)],G_['bdk'],8.5)
def slheld(s,ar,M,bit):
    x,y=ar['sp'][-1]; r=math.radians(ar['a']); fx,fy=x+math.cos(r)*62,y+math.sin(r)*62; dx,dy=M[0]-fx,M[1]-fy; L=max(1,math.hypot(dx,dy)); slice_(s,fx+dx/L*52,fy+dy/L*52,math.degrees(math.atan2(-dx,dy)),1.0,bit)
def perched(s,lx,ly,k,a,n,ks,by=0):
    """he sits on the lever and goes where it goes"""
    lever(s,lx,ly,a,k); r=math.radians(-a); vx,vy=-112*k,-20*k; x,y=lx+vx*math.cos(r)-vy*math.sin(r),ly+vx*math.sin(r)+vy*math.cos(r)
    lw=s.lw; s.lw=lw/ks**.6
    with s.at(x,y+by,-a*.86,ks):
        with s.at(-1400,-838): draw_snail(s,n)
    s.lw=lw
def sockflag(s,X,Y,w=0,k=1.0):
    """pole, and what he found on the way"""
    with s.at(X,Y,0,k):
        s.shape([(-5,14,1),(-4,-190,1),(4,-190,1),(5,14,1)],'#e7c58c',5); s.shape([(-26,24),(-16,4),(4,-2),(20,14),(26,34)],'#fbf7ee',0); s.line([(-18,8),(-4,0),(8,2),(20,16)],4,1,1)
        Q=[(4,-188),(60,-192+w),(100,-186-w*.6),(128,-196-w),(146,-172-w),(140,-140-w),(112,-130-w*.6),(60,-140+w),(4,-138)]
        s.shape(Q,'#7fb7c9',0)
        with s.inside(Q): [s.shape([(v,-240,1),(v+15,-240,1),(v+15,-90,1),(v,-90,1)],'#fbf6ea',0) for v in(22,56,90)]
        s.shape(Q,None,6)
