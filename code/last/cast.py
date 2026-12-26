from ink import *
M=dict(fur='#8a5638',dk='#6b3f29',muz='#d9ac80',ant='#efdba8',lid='#6f442d',hood='#e0563f',hdk='#bb3f31',str='#f8efd6',hoof='#46302c',mouth='#5a1f2a',ton='#e2736b',ear='#c98f77')
N=dict(skin='#f3cd58',dk='#dba93a',lid='#e0b23f',belly='#fbe9a6',shell='#8a5596',shl='#b07fb8',shd='#6b3f78',band='#fbf6ea',bs='#e2483d',mouth='#6a2338',ton='#e8808a',mus='#5b3a2a')
WHITE='#fefdf8'
def eye(s,x,y,rx,ry,px=0,py=0,up=0,lo=0,lid='#754730',tilt=0,pr=8,rot=0,w=8):
    """white ball, small pupil. up/lo = lids closed 0..1, tilt = lid angle"""
    q=s.ell(x,y,rx,ry,WHITE,0,rot); d=math.hypot(px,py)
    if d>.94: px,py=px/d*.94,py/d*.94
    if up>.93:                                    # shut: a lid with one curved crease
        s.shape([(float(a),float(b)) for a,b in q[::max(1,len(q)//14)]],lid,0)
        k=math.tan(math.radians(tilt))*rx; s.brush(q,w*.8,closed=True,cal=.2)
        s.line([(x-rx*.88,y+ry*.26-k),(x-rx*.35,y+ry*.42),(x+rx*.35,y+ry*.42),(x+rx*.88,y+ry*.26+k)],w*1.15); return
    with s.inside(q,raw=True):
        if pr: s.c.drawCircle(x+px*(rx-pr),y+py*(ry-pr),pr,s._paint(INK))
        for v,sg in((up,-1),(lo,1)):
            if v>0:
                yy=y+sg*ry-sg*2*ry*v; dy=math.tan(math.radians(tilt))*rx*1.2*(1 if sg<0 else .3)
                L=[(x-rx*1.3,yy-dy),(x,yy+(5 if sg<0 else -5)),(x+rx*1.3,yy+dy)]
                P=[L[0]+(1,),L[1],L[2]+(1,),(x+rx*1.4,y+sg*ry*1.4,1),(x-rx*1.4,y+sg*ry*1.4,1)]
                s.shape(P,lid,0); s.line(L,w*.95,0,0)
    s.brush(q,w,closed=True,cal=.2)
CHP=[(-34,12,1),(-18,-8),(2,-30,1),(18,-10),(36,8,1),(6,15)]
def crisp(s,w=7):
    s.shape(CHP,'#f4b23a',w); s.line([(-20,8),(4,9),(24,5)],w*.55,1,1,c='#c97f1e')
    for x,y in((-4,-10),(8,-4),(-12,2),(14,3)): s.ell(x,y,2.6,2.2,'#c97f1e',0)
# ================================================================= MOOSE
def antler(s,x,y,r=0,flip=1,k=1.0,sock=None):
    """one paddle, root at 0,0, growing up and out to the LEFT (flip=-1: right)"""
    with s.at(x,y,r,k*flip,k):
        s.shape([(16,10),(8,-34),(-26,-66),(-58,-92),(-74,-138),(-66,-186),(-92,-206),(-116,-184),(-116,-150),(-138,-176),(-164,-172),(-168,-142),(-150,-118),(-182,-124),(-202,-104),(-190,-78),(-150,-66),(-104,-52),(-62,-28),(-34,8)],M['ant'],9)
        s.line([(-64,-74),(-98,-104),(-112,-122)],5)
        if sock is not None:
            with s.at(-196,-100,sock):
                s.shape([(-15,-8),(-17,40),(-15,78),(-34,92),(-38,112),(-18,120),(10,110),(20,86),(18,30),(18,-8)],'#7fb7c9',7)
                with s.inside([(-15,-8),(-17,40),(-15,78),(-34,92),(-38,112),(-18,120),(10,110),(20,86),(18,30),(18,-8)]):
                    for yy in(8,36,64): s.shape([(-40,yy,1),(40,yy-3,1),(40,yy+9,1),(-40,yy+12,1)],'#fbf6ea',0)
                s.shape([(-15,-8),(-17,40),(-15,78),(-34,92),(-38,112),(-18,120),(10,110),(20,86),(18,30),(18,-8)],None,7)
def m_ear(s,x,y,r=0,flip=1):
    with s.at(x,y,r,flip,1):
        P=[(10,-16),(-34,-34),(-92,-30),(-128,-8),(-96,16),(-40,24),(10,16)]
        s.shape(P,M['fur'],8,ink=[(0,6)]); s.shape([(-20,-8),(-58,-16),(-104,-8),(-66,8),(-26,8)],M['ear'],0)
CH={'shut':(0,0),'c1':(-10,10),'c2':(4,26),'c3':(20,14),'c4':(8,2)}    # jaw goes round like a cow's
def moose34(s,eyes=dict(),mouth='shut',ear=0,ant=(0,0),sock=0,brow=0,open=0,bite=None):
    """looking to the right"""
    e=dict(px=.15,py=.0,up=.45,lo=0,tilt=3); e.update(eyes)
    m_ear(s,46,-72,-28,-1)
    antler(s,34,-98,ant[1],-1,.86); antler(s,-30,-100,ant[0],1,1.0,sock)
    jx,jy=CH.get(mouth,(0,0)); J=open
    s.shape([(-30,214),(-46,262+J*.7),(-34,318+J*.7),(-10,326+J*.7),(2,270+J*.7),(20,236)],M['dk'],8)
    s.shape([(-34,190),(-12+jx*.5,250+jy+J*.6),(38+jx,304+jy+J),(110+jx,312+jy+J),(160+jx,284+jy+J*.95),(178,230)],M['muz'],8.5,ink=[(0,5)])
    if J>6:
        mo=[(-4,226),(10,250+J*.62),(50,284+J*.86),(108,290+J*.86),(146,264+J*.8),(160,234),(80,240)]
        if mouth=='sleep': g=J; mo=[(0,300+g*.75),(2,262),(34,240),(84,240),(130,240),(158,262),(156,292+g*.7),(120,284+g*.86),(76,286+g*.9),(34,294+g*.86)]
        if mouth=='teeth': g=J-30; mo=[(-6,318+g),(-8,280+g),(20,240),(80,240),(140,240),(166,268+g),(168,306+g),(150,304+g),(118,292+g),(78,288+g),(38,294+g),(10,310+g)]
        s.shape(mo,WHITE if mouth=='teeth' else M['mouth'],9 if mouth=='sleep' else 7)
        if mouth=='teeth':
            with s.inside(mo):
                s.line([(-12,298+g),(20,282+g),(78,277+g),(130,281+g),(172,292+g)],5,0,0)
                for x in(16,42,68,94,120,144): s.line([(x,236),(x+3,300+J)],5,0,0)
        elif mouth=='sleep':
            with s.inside(mo): s.shape([(20,320+J),(36,272+J*.6),(84,262+J*.55),(128,272+J*.6),(140,320+J)],M['ton'],6)
        else:
          with s.inside(mo): s.shape([(24,300+J),(40,268+J*.55),(84,254+J*.55),(126,270+J*.55),(140,310+J)],M['ton'],6)
    if bite:
        with s.at(bite[0],bite[1],bite[2],bite[3]): crisp(s)
    head=[(-66,16),(-70,-56),(-40,-104),(12,-110),(52,-80),(64,-22),(82,26),(146,56),(204,120),(216,198),(176,254),(98,272),(14,256),(-42,206),(-62,112)]
    s.shape(head,M['fur'],0)
    with s.inside(head): s.shape([(60,52),(90,20),(140,20),(260,60),(260,320),(20,320),(-60,210),(2,200),(26,146),(34,92)],M['muz'],0)
    for a in([(-52,60),(-46,76)],[(-36,84),(-31,100)],[(-54,112),(-48,127)],[(-10,-98),(-6,-84)],[(10,-100),(12,-86)]): s.line(a,5,1,1,c='#5f3826')
    s.shape(head,None,9.5)
    s.ell(118,140,15,20,M['hoof'],0,18); s.ell(186,136,11,18,M['hoof'],0,-4)
    if brow:
        s.line([(-58,-88-brow),(-16,-98-brow),(26,-86-brow*.6)],11); s.line([(44,-90-brow*.6),(66,-98-brow),(86,-84-brow)],10)
    eye(s,50,-32,29,40,e['px'],e['py'],e.get('upf',e['up']),e['lo'],M['lid'],-e['tilt'],7.5)
    eye(s,-14,-28,39,44,e['px'],e['py'],e['up'],e['lo'],M['lid'],e['tilt'],8.5)
def moosefront(s,eyes=dict(),mouth='shut',ear=0,ant=(0,0),sock=0,open=0):
    """staring straight ahead, muzzle hanging in front"""
    e=dict(px=0,py=.1,up=.5,lo=0,tilt=3); e.update(eyes)
    m_ear(s,-52,-60,-6+ear,1); m_ear(s,54,-60,6-ear,-1)
    antler(s,-34,-96,ant[0],1,1.0,sock); antler(s,36,-96,ant[1],-1,1.0)
    jx,jy=CH.get(mouth,(0,0))
    s.shape([(-20,250),(-26,300),(-14,346),(10,348),(22,300),(22,250)],M['dk'],8)
    s.shape([(-84,196),(-62+jx,268+jy+open*.8),(-10+jx,302+jy+open),(44+jx,298+jy+open),(82+jx*.6,254+jy+open*.8),(92,196)],M['muz'],8.5,ink=[(0,5)])
    if open>6: s.shape([(-58,236),(-44,262+open*.7),(0,276+open*.8),(46,268+open*.72),(66,236)],M['mouth'],6)
    head=[(-74,-10),(-66,-74),(-26,-106),(28,-106),(68,-74),(76,-10),(82,58),(112,120),(114,196),(72,250),(2,262),(-68,250),(-110,196),(-108,120),(-80,58)]
    s.shape(head,M['fur'],0)
    with s.inside(head): s.shape([(-140,110),(-72,92),(-20,104),(2,112),(26,104),(76,92),(140,110),(160,320),(-160,320)],M['muz'],0)
    for a in([(-58,40),(-53,56)],[(-40,62),(-36,78)],[(58,38),(54,54)],[(40,62),(37,78)],[(-10,-98),(-8,-84)],[(10,-98),(9,-84)]): s.line(a,5,1,1,c='#5f3826')
    s.shape(head,None,9.5)
    s.ell(-48,146,14,19,M['hoof'],0,-14); s.ell(52,146,14,19,M['hoof'],0,14)
    eye(s,-37,-26,38,44,e['px'],e['py'],e['up'],e['lo'],M['lid'],e['tilt'],8.5)
    eye(s,39,-26,38,44,e['px'],e['py'],e['up'],e['lo'],M['lid'],-e['tilt'],8.5)
# ---- hoof hands: two thick fingers and a thumb. wrist at 0,0, pointing to +x
def hoof(s,x,y,r,kind='rest',flip=1,k=1.0):
    with s.at(x,y,r,k,k*flip):
        c=M['hoof']
        if kind=='rest':
            s.shape([(-6,-24),(26,-32),(64,-28),(82,-10),(66,4),(82,14),(72,32),(38,36),(8,28),(-6,20)],c,8,ink=[(0,9)]); s.line([(66,4),(44,2)],6,0,1)
            s.shape([(12,14),(30,30),(26,50),(8,48),(-2,26)],c,8)
        elif kind=='pinch':
            s.shape([(-6,-22),(22,-40),(58,-46),(86,-28),(82,-10),(56,-18),(38,-6),(66,10),(62,28),(28,32),(-6,20)],c,8,ink=[(0,10)])
        elif kind=='open':
            s.shape([(-6,-24),(26,-38),(62,-48),(90,-38),(96,-16),(72,-6,1),(98,2),(98,24),(72,38),(34,34),(-4,24)],c,8,ink=[(0,10)]); s.line([(74,-6),(54,-6)],6,0,1)
            s.shape([(2,-18),(-8,-50),(6,-68),(26,-60),(30,-26)],c,8,ink=[(0,4)])
        elif kind=='fist':
            s.shape([(-6,-24),(22,-38),(56,-34),(70,-8),(62,22),(32,36),(-6,24)],c,8,ink=[(0,6)]); s.line([(66,-6),(38,-4)],6,0,1)
# ================================================================= SNAIL
def shell(s,x,y,r=0,k=1.0,sx=1,spin=None):
    with s.at(x,y,r,k*sx,k):
        O=[(-118,40),(-128,-26),(-96,-92),(-30,-128),(48,-120),(108,-72),(126,2),(108,72),(54,112),(-20,118),(-84,96)]
        s.shape(O,N['shell'],0)
        with s.inside(O):
            if spin is None:
                s.shape([(-60,150),(10,60),(70,20),(96,-40),(60,-130),(200,-120),(200,150)],N['shd'],0)
                s.line([(-96,98),(-30,96),(44,74),(84,12),(66,-56),(8,-88),(-52,-66),(-78,-8),(-48,44),(8,48),(38,8),(18,-34),(-22,-30),(-28,4),(-4,12)],15,0,1)
            else:
                for i in range(4):
                    a=spin+i*90; s.c.save(); s.c.rotate(a)
                    s.shape([(0,-8),(60,-64),(128,-70),(140,-20),(70,-26)],N['shl'] if i%2 else N['shd'],0); s.line([(6,-4),(58,-52),(126,-60)],8,1,0); s.c.restore()
        s.shape(O,None,9.5)
def stalk(s,x0,y0,bend,ball,rx=33,ry=36,eyes=None,w=22,side=0):
    """eye stalk from (x0,y0) over bend to ball centre"""
    s.limb([(x0,y0),bend,ball],[w+6,w,w],N['skin'],8)
    e=dict(px=0,py=0,up=.35,lo=0,tilt=0); e.update(eyes or {})
    eye(s,ball[0],ball[1],rx,ry,e['px'],e['py'],e['up'],e['lo'],N['lid'],e['tilt'],e.get('pr',8))
def snailhead34(s,eyes=dict(),L=((-36,-110),(-52,-176)),R=((30,-116),(46,-190)),mouth='shut',r=0,el=None,er=None):
    """head end of the body, looking to the left. origin = middle of the face. neck is drawn by the body"""
    e=dict(px=-.1,py=0,up=.38,lo=0,tilt=3); e.update(eyes)
    stalk(s,24,-52,R[0],R[1],32,36,{**e,**(er or {})})
    H=[(-72,34),(-84,-6),(-66,-50),(-14,-74),(42,-64),(68,-20),(70,30),(66,76),(-52,76)]
    s.shape(H,N['skin'],9,ink=[(0,7)])
    # sweatband
    B=[(-80,-24),(-70,-50),(-20,-46),(40,-46),(66,-34),(70,-8),(30,-16),(-24,-14)]
    s.shape(B,N['band'],0); 
    with s.inside(B): s.shape([(-90,-34),(-22,-34),(40,-34),(80,-24),(80,-14),(40,-25),(-22,-24),(-90,-22)],N['bs'],0)
    s.shape(B,None,7)
    stalk(s,-32,-56,L[0],L[1],34,38,{**e,**(el or {})})
    face(s,mouth)
def face(s,mouth):
    MU=[(-66,20),(-44,8),(-26,14),(-8,6),(18,16),(30,34),(4,28),(-24,30),(-52,36)]
    if mouth=='shut': s.line([(-50,48),(-20,44),(14,50)],7)
    elif mouth=='chew': s.shape([(-48,44),(-20,38),(12,46),(6,60),(-22,62),(-46,58)],N['mouth'],7)
    elif mouth=='grit':
        P=[(-66,38),(-22,32),(34,40),(40,62),(-16,72),(-62,64)]
        s.shape(P,WHITE,7); s.line([(-64,50),(-16,52),(38,50)],5,0,0)
        for x in(-44,-22,2,22): s.line([(x,34),(x-1,70)],5,0,0)
    elif mouth=='yell':
        P=[(-68,34),(-20,26),(36,38),(44,86),(10,116),(-36,112),(-68,78)]
        s.shape(P,N['mouth'],7)
        with s.inside(P): s.shape([(-50,116),(-24,84),(10,84),(30,118)],N['ton'],6)
    elif mouth=='pant':
        P=[(-58,40),(-20,34),(24,42),(28,70),(-14,82),(-54,72)]
        s.shape(P,N['mouth'],7); s.shape([(-34,60),(-14,54),(8,60),(10,96),(-10,116),(-32,104)],N['ton'],7); s.line([(-12,66),(-11,92)],4)
    elif mouth=='oh': s.ell(-14,62,25,23,N['mouth'],8)
    elif mouth=='sad': s.line([(-52,60),(-20,46),(16,60)],7)
    if mouth=='oh': MU=[(x,y-8) for x,y in MU]
    s.shape(MU,N['mus'],7)
    d=-8 if mouth=='oh' else 0
    for a in([(-54,24+d),(-46,18+d)],[(-34,24+d),(-30,17+d)],[(-4,22+d),(-6,14+d)],[(14,26+d),(8,19+d)]): s.line(a,4.5,1,1,c='#8a6048')
def mitt(s,x,y,r,kind='rest',flip=1,k=.78):
    """snail hand: three thin fingers. wrist 0,0 -> +x"""
    c=N['skin']
    with s.at(x,y,r,k,k*flip):
        if kind=='rest': s.shape([(-6,-15),(22,-24),(56,-20),(72,-8),(58,2),(74,12),(62,24),(46,22),(30,32),(4,22),(-6,15)],c,9,ink=[(0,10)]); s.line([(56,2),(38,0)],6,0,1)
        elif kind=='open': s.shape([(-6,-14),(12,-22),(18,-56),(34,-62),(42,-44),(40,-24),(74,-48),(90,-40),(80,-22),(56,-4),(92,4),(96,20),(76,26),(44,20),(20,26),(-6,15)],c,9,ink=[(0,15)])
        elif kind=='reach': s.shape([(-6,-14),(16,-26),(60,-40),(104,-40),(112,-26),(68,-18),(122,-10),(126,6),(70,6),(106,26),(98,40),(52,28),(14,26),(-6,15)],c,9,ink=[(0,14)])
        elif kind=='pinch': s.shape([(-6,-15),(16,-32),(50,-40),(80,-24),(76,-10),(50,-18),(34,-4),(60,10),(56,24),(22,26),(-6,15)],c,9,ink=[(0,10)])
        elif kind=='fist': s.shape([(-6,-16),(20,-30),(48,-26),(58,-4),(50,20),(24,28),(-6,16)],c,9,ink=[(0,6)]); s.line([(54,-4),(30,-4)],6,0,1)
if __name__=='__main__':
    s=Sheet(bg=(250,244,214,255))
    with s.at(330,330,0,1.0): moosefront(s)
    with s.at(330,800,0,.75): moose34(s,dict(px=.7,py=.6,up=.12),mouth='c2',sock=8)
    with s.at(860,320,0,1.15): moose34(s)
    shell(s,1590,430)
    body=[(1360,300),(1352,380),(1362,470),(1336,560),(1330,610),(1500,640),(1680,634),(1790,596,1),(1700,570),(1580,540),(1500,470),(1488,380),(1492,300)]
    s.shape(body,N['skin'],9,ink=[(0,12)])
    with s.at(1422,250): snailhead34(s)
    s.limb([(1470,420),(1540,470),(1470,520)],[24,22,22],N['skin'],8); mitt(s,1470,520,170)
    for i,k in enumerate(['rest','open','pinch','fist']): hoof(s,760+i*150,860,0,k)
    for i,k in enumerate(['rest','open','reach','pinch','fist']): mitt(s,760+i*150,980,0,k)
    with s.at(1700,900,0,.9): snailhead34(s,dict(up=0,px=-.7,py=.5),((-60,-90),(-120,-130)),((40,-110),(20,-190)),'grit')
    s.png('/tmp/c1.png')
