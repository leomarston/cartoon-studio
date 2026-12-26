"""lo2_set.py: Leftovers 2. A flat that gets emptier, a burglar with standards, a bag that has had enough, a very big baby. python3 lo2_set.py -> /tmp/lo2set.jpg"""
from lo_set import *
from math import hypot
toon.HA.update(zwei=((0.,0.,1.),.26,(-.5,.9)),drei=((0.,0.,0.),.34,(-.5,.9)))
MUL=lambda c,cl,a=1.: c.drawPaint(skia.Paint(Color=col(mixc('#FFFFFF',cl,a)),BlendMode=skia.BlendMode.kMultiply))
# ------------------------------------------------------------------ the flat, piece by piece
ALLP=('pic','lamp','fridge','cup','sink','paper','win','floor')
WINB=(1290.,60.,330.,360.)                    # a second window, over the bag
def rooms(c,have=ALLP,hour='tag'):
    H_=set(have);W1,W2='#8DB9A0','#7CA891'
    if 'paper' in H_:
        R_(c,-700,-400,4500,1400,W1);[R_(c,i*140,-400,140,1400,W2) for i in range(-5,28) if i%2]
    else: # what the wallpaper was for
        R_(c,-700,-400,4500,1400,'#C98A6E');R=random.Random(5)
        for j in range(15):
            for i in range(-6,30): x=i*150+(75 if j%2 else 0);y=-400+j*78;R_(c,x+4,y+4,142,70,R.choice(('#BF7D62','#C4866A','#B8745A')),4)
        [R_(c,x,y,w,h,'#E7D6C2',10) for x,y,w,h in((-160,60,170,40),(1010,470,200,34),(1890,120,150,40))]
    if 'floor' in H_: R_(c,-700,FY-120,4500,900,'#C79E68');[Pg(c,[(1600+(i-14)*210,FY-120),(1600+(i-14)*210+100,FY-120),(1600+(i-14)*330+160,1800),(1600+(i-14)*330,1800)],'#B1884F') for i in range(-6,29,2)];R_(c,-700,FY-136,4500,20,'#C9BFA6')
    else: R_(c,-700,FY-120,4500,900,'#A79FB0');R_(c,-700,FY-120,4500,16,'#8C8498');[R_(c,x,y,w,8,'#978FA2',4) for x,y,w in((-200,960,220),(300,1040,160),(900,990,260),(1500,1060,200),(420,860,120),(1180,850,140))]
    # the door. the ninth floor has one too
    R_(c,-352,FY-660,264,540,'#5B2B46',6);R_(c,-332,FY-640,224,524,'#FF9B54',4);R_(c,-306,FY-606,172,190,'#E57F3C',8);R_(c,-306,FY-384,172,220,'#E57F3C',8);F(c,ell(-132,FY-370,13,13),'#FFE9C4')
    x,y,w,h=WINB;SK=dict(tag=('#7ED3F5','#C6F0FA'),abend=('#FFB36B','#FF8A7A'),nacht=('#241C5C','#3C2F80'))[hour]
    if 'win' in H_: R_(c,x-20,y-20,w+40,h+50,'#D4C8A8',8)
    else: Pg(c,[(x-14,y-10),(x+80,y-22),(x+w+16,y-6),(x+w+10,y+h*.5),(x+w+20,y+h+14),(x+120,y+h+20),(x-18,y+h+8),(x-8,y+h*.4)],'#8E5A48')
    R_(c,x,y,w,h*.62,SK[0]);R_(c,x,y+h*.6,w,h*.4,SK[1]);[R_(c,x+8+i*54,y+h-q,44,q,mixc(('#6E4FA8','#B9A0E8','#3A2A78')[('abend','tag','nacht').index(hour)],SK[1],.25 if i%2 else 0.)) for i,q in enumerate((120,190,90,220,140,100))];hour=='nacht' and [R_(c,x+18+i*54+(i%2)*14,y+h-70-(i*37)%60,9,12,'#FFE95C') for i in range(6)]
    if 'win' in H_: R_(c,x+w/2-8,y,16,h,'#D4C8A8');R_(c,x,y+h*.5,w,14,'#D4C8A8')
    if 'cup' in H_:
        for i,x in enumerate((1700,2540,2760)): R_(c,x,110,206,300,'#C9705F',8);R_(c,x+14,124,178,272,'#D6826F',6);F(c,ell(x+(170 if i%2 else 36),270,9,9),'#FFE9C4')
    if 'sink' in H_: R_(c,1700,SKY_,1300,FY-SKY_-70,'#C9705F');[R_(c,1720+i*192,SKY_+50,176,FY-SKY_-150,'#D6826F',6) for i in range(7)];R_(c,1700,FY-90,1300,26,'#5B2B46');R_(c,1670,SKY_-14,1360,36,'#D8CBB0',8);R_(c,1670,SKY_+12,1360,10,'#B7A787')
    if 'fridge' in H_: R_(c,3060,130,300,FY-190,'#B8C2C8',18)
    if 'pic' in H_:
        c.save();c.translate(470,170);c.rotate(-7);R_(c,-150,-110,300,220,'#5B2B46',6);R_(c,-132,-92,264,184,'#FFE9A8');[F(c,q,cl) for q,cl in((ell(-86,30,32,32),'#FF7A3C'),(ell(-26,14,26,40),'#B9A7F2'),(rrect(14,-6,56,56,8),'#8FD36B'),(poly([(98,-20),(74,56),(122,56)]),'#8A3BE8'))];R_(c,-132,60,264,32,'#F2B64A');c.restore()
    elif 'paper' in H_: c.save();c.translate(470,170);c.rotate(-7);R_(c,-150,-110,300,220,'#A8D3BB',4);c.restore();R_(c,466,60,8,14,'#5B2B46')
    if 'lamp' in H_: lampe(c)
    if 'paper' in H_:
        R=random.Random(4)
        for x,y,s,cl in((180,420,.7,'#A8573A'),(1190,560,.6,'#7C9A3E'),(760,120,.8,'#A8573A'),(1500,560,.7,'#8C5A9A')): F(c,blob([polar((x,y),i*pi/6,(58 if i%2 else 34)*s*R.uniform(.8,1.2)) for i in range(12)]),cl,.5);R_(c,x-6*s,y,14*s,110*s,cl,6,.5)
def lampe(c,x=1090.): R_(c,x-9,250,18,FY-330,'#5B2B46');Pg(c,[(x-79,250),(x+79,250),(x+43,140),(x-43,140)],'#FFD23C');R_(c,x-59,FY-96,118,18,'#5B2B46',8)
def web(c,a,b,s=1.):
    """between two people who haven't moved"""
    P=[lp(a,b,u) for u in(0,.25,.5,.75,1.)];P=[(x,y+70*s*(1-(2*u-1)**2)) for (x,y),u in zip(P,(0,.25,.5,.75,1.))]
    ln(c,[a,b],3.4,'#FFFFFF',.8);[ln(c,[(lerp(a[0],b[0],u),lerp(a[1],b[1],u)),(p[0],p[1]+46*s*(1-(2*u-1)**2))],3,'#FFFFFF',.75) for u,p in zip((.12,.3,.5,.7,.88),[(lerp(a[0],b[0],u),lerp(a[1],b[1],u)+90*s*(1-(2*u-1)**2)) for u in(.12,.3,.5,.7,.88)])]
    for k in(.35,.7,1.): ln(c,[(lerp(a[0],b[0],u),lerp(a[1],b[1],u)+(90+46)*s*k*(1-(2*u-1)**2)) for u in np.linspace(0,1,13)],3,'#FFFFFF',.7)
def spider(c,x,y,t): F(c,ell(x,y,15,13),INK);[ln(c,[(x+s*8,y+k*5-4),(x+s*24,y+k*8-10+2*sin(t*.7+k)),(x+s*30,y+k*11+4)],3) for s in(-1,1) for k in(-1,0,1,2)];[F(c,ell(x+s*5,y-2,4.5,5),WHI) for s in(-1,1)];[F(c,ell(x+s*5,y-1,2,2.4),INK) for s in(-1,1)]
def fly(c,x,y,t,s=1.,sit=False): F(c,ell(x,y,8*s,6*s),INK);[F(c,ell(x+k*6*s,y-(7 if sit or t%2 else 11)*s,7*s,4*s,k*(.5 if sit else .2)),'#FFFFFF',.8) for k in(-1,1)];F(c,ell(x+6*s,y-2*s,3*s,3*s),'#E93B3B')
def fume(c,P,t,w=22.,a=.8,cl='#A6D64A'):
    """you can see it"""
    n=len(P);Q=[(x+7*sin(i*.9+t*.35),y+9*cos(i*.8+t*.4)) for i,(x,y) in enumerate(P)]
    if n>2: F(c,tube(Q,[max(1.5,w*(i/(n-1.))**.6*(1-.55*(i/(n-1.))**4)) for i in range(n)]),cl,a)
# ------------------------------------------------------------------ the rubbish
BGC,BGD,BGL='#4A3F78','#332A5A','#7A6CB4'
def sack(c,x,y,q={},t=0,lw=7.):
    """nobody took it out. up: how far it has got up. it has opinions"""
    q={**dict(s=1.,sq=1.,up=0.,eye=0.,lid=0.,px=0.,py=0.,brow=0.,m=None,hl=None,hr=None,kl='ruhe',kr='ruhe',ph=0.,tilt=0.,case=False,face=1,ang=0.,hat=False),**q};c.save();c.translate(x,y);c.scale(q['s']*q['face'],q['s']);G=Pic(c,lw,(1,1.3),INK);up=q['up'];L_=66*up
    if up>.05:
        for k in(-1,1):
            f=(k*46+26*sin(q['ph']+(0 if k<0 else pi)),-14*max(0,cos(q['ph']+(0 if k<0 else pi))));G.group([(one([(k*40,-L_-20),lp((k*40,-L_-20),(f[0],f[1]-12),.5),(f[0],f[1]-12)],[11,9,9]),'#F6F0E0')]);G.group([(blob([(f[0]-16,f[1]-16,0),(f[0]-18,f[1]-4),(f[0]-12,f[1],0),(f[0]+26,f[1],0),(f[0]+32,f[1]-8),(f[0]+20,f[1]-18)]),'#FFD23C')])
    c.translate(0,-L_);c.rotate(q['tilt']*57.3);sq=q['sq'];c.scale(1/sq**.5,sq);G=Pic(c,lw,(1,1.3),INK)
    def glove(k):
        h=q['hl'] if k<0 else q['hr'];kd=q['kl'] if k<0 else q['kr']
        if h is None or up<.05: return
        S=(k*108.,-120.);m=(lerp(S[0],h[0],.5)+k*8,lerp(S[1],h[1],.5)+14);a=atan2(h[1]-m[1],h[0]-m[0]);G.group([(p,'#FF6FA8') for p in handp(h,a,kd,.95,-k)]+[(one([S,m,h],[13,11,11]),'#FF6FA8')],[(rrect(-300,-20,0,0,0),'#D24A86')]);k>0 and q['case'] and koffer(c,h[0]+8,h[1]+18,lw)
    glove(-1)
    # what sticks out
    G.group([(blob([(70,-226),(120,-262),(150,-250),(116,-214),(96,-190)]),'#FFE05C')]);G.group([(rrect(-128,-196,56,34,6),'#E93B3B')],[(rrect(-128,-184,56,10,0),'#FFFFFF')]);ln(c,[(-30,-250),(-58,-316)],7,'#FFFDF6');[ln(c,[(-38-i*7,-268-i*16),(-54-i*5,-262-i*16)],5,'#FFFDF6') for i in range(3)]
    G.group([(blob([(-122,-10),(-146,-90),(-116,-190),(-44,-236),(0,-244),(44,-236),(116,-190),(146,-90),(122,-10),(60,4),(-60,4)]),BGC)],[(blob([(40,-260,0),(70,-150),(40,30,0),(200,30,0),(200,-260,0)]),BGD),(blob([(-112,-120),(-92,-176),(-50,-206),(-70,-170),(-96,-116)]),BGL)])
    [ln(c,P,lw*.6) for P in([(-20,-232),(-34,-196),(-62,-170)],[(16,-234),(26,-200),(20,-176)],[(-118,-40),(-86,-34)],[(98,-60),(124,-74)])]
    G.group([(blob([(-14,-242),(-54,-290,0),(-22,-282),(-4,-306,0),(12,-280),(50,-296,0),(16,-242)]),BGC)]);G.group([(rrect(-24,-256,48,18,8),'#FFD23C')])
    if q['eye']>.02:
        e=q['eye']
        for i,k in enumerate((-1,1)):
            ex,ey=k*38.,-140.;p=ell(ex,ey,30,30*e);F(c,p,'#FFF7C9');c.save();c.clipPath(p,True);F(c,ell(ex+q['px']*15,ey+q['py']*14,9,11),INK);L=q['lid'];(L>.02 or q['ang']) and (F(c,poly([(ex-60,ey-90),(ex+60,ey-90),(ex+60,ey-30+60*L-q['ang']*k*16),(ex-60,ey-30+60*L+q['ang']*k*16)]),BGL),ln(c,[(ex-60,ey-30+60*L+q['ang']*k*16),(ex+60,ey-30+60*L-q['ang']*k*16)],5));c.restore();rd(c,p,lw*.8);b=q['brow'];ln(c,[(ex-24,ey-42-b*12+k*q['ang']*10),(ex+24,ey-42-b*12-k*q['ang']*10)],lw*1.3)
        m=q['m'] or M(24,0,.6)
        if m['o']<.05: ln(c,[(-m['w'],-84-m['c']*8),(0,-84+m['c']*8),(m['w'],-84-m['c']*8)],lw*.9)
        else: G.group([(blob([(-m['w'],-90),(0,-92),(m['w'],-90),(m['w']*.7,-86+34*m['o']),(0,-80+40*m['o']),(-m['w']*.7,-86+34*m['o'])]),'#7A1238')],[(ell(0,-76+40*m['o'],m['w']*.6,14),'#A6D64A')])
    glove(1);c.restore()
def koffer(c,x,y,lw=7.): G=Pic(c,lw*.85,(1,1.3),INK);rd(c,(lambda p:(p.addArc(skia.Rect.MakeLTRB(x-20,y-16,x+20,y+22),180,180),p)[1])(skia.Path()),lw*1.1);G.group([(rrect(x-50,y+4,100,68,8),'#C9703C')],[(rrect(x+14,y,60,80,0),'#A85628'),(rrect(x-34,y,8,80,0),'#FFE05C'),(rrect(x+24,y,8,80,0),'#F0B429')]);G.group([(ell(x-6,y+36,13,13),'#8FE3D2')],lw=lw*.5)
# ------------------------------------------------------------------ a professional
FU,FUD,MK='#A3A7C4','#7F83A6','#3A3556'
def ratz(c,q,t=0,lw=7.,hand=None):
    q={**dict(at=(0.,0.),face=1,b=(0.,0.),h=(0.,0.),tilt=0.,yaw=.5,px=.4,py=0.,lid=0.,low=0.,ang=0.,brow=0.,m=M(18,0,.6),hl=(-60.,-74.),hr=(62.,-74.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,fl=(-24.,0.,0.),fr=(26.,0.,0.),green=0.,puff=0.,s=1.,tail=0.,front=None,ex='',pr=1.),**q}
    c.save();c.translate(*map(float,q['at']));c.scale(q['face']*q['s'],q['s']);G=Pic(c,lw,(.8,1.2),INK);bx,by=q['b'];g=q['green'];fu,fd,mz=mixc(FU,'#9CCB52',g),mixc(FUD,'#76A83A',g),mixc('#F4F0FA','#D2EE8C',g);w=6*sin(t*.2)+q['tail']*30
    T=[(bx-22,by-60),(bx-70,by-50),(bx-112,by-84-w),(bx-122,by-140-w*1.6),(bx-98,by-190-w*2)];R=[15,24,30,29,13];tp=one(T,R);G.group([(tp,fu)],[(tube([rot_(lp(T[i],T[i+1],.5),T[i],T[i+1],-40),rot_(lp(T[i],T[i+1],.5),T[i],T[i+1],40)],[9,9]),MK) for i in(1,2,3)])
    for k,f in((-1,q['fl']),(1,q['fr'])): H0=(bx+k*20,by-52);an=(f[0],f[1]-12);m=lp(H0,an,.5);m=(m[0]+(5 if f[1]>-6 else 12),m[1]);G.group([(one([H0,m,an],[15,12,10]),fd if k<0 else fu)]);G.group([(move(blob([(-14,-16,0),(-16,-4),(-12,0,0),(24,0,0),(32,-7),(22,-17),(4,-20,0)]),f[0],f[1],f[2]),MK)])
    S={-1:(bx-34.,by-118.),1:(bx+34.,by-118.)}
    def arm(k):
        h,kd,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if k<0 else (q['hr'],q['kr'],q['ar'],q['br']);e,wr,_=ik(S[k],h,46.,44.,bd,1.7);a=a if a is not None else atan2(wr[1]-e[1],wr[0]-e[0]);out[k]=(wr,a);G.group([(p,MK) for p in handp(wr,a,kd,.8,-k)]+[(one([S[k],e,wr],[12,11,10]),'#FFF6E6')],[(one([lp(S[k],e,u),lp(S[k],e,u+.22)],[16,16]),'#FF5C7A') for u in(.2,.7)]+[(one([lp(e,wr,u),lp(e,wr,u+.2)],[15,15]),'#FF5C7A') for u in(.15,.6)],root=[(S[k][0],S[k][1],16)])
    out={};arm(-1);body=blob([(bx-36,by-136),(bx-50,by-90),(bx-46,by-44),(bx,by-34),(bx+48,by-44),(bx+52,by-90),(bx+36,by-136)]);G.group([(body,'#FFF6E6')],[(rrect(bx-70,by-128+i*27,140,13,0),'#FF5C7A') for i in range(4)]+[(blob([(bx+24,by-150,0),(bx+34,by-90),(bx+20,by-20,0),(bx+80,by-20,0),(bx+80,by-150,0)]),'#6C4A7A',.22)])
    q['front'] and q['front'](c,out)
    hx,hy=bx+q['h'][0],by-194+q['h'][1];c.save();c.translate(hx,hy);c.rotate(q['tilt']*57.3);H=Pic(c,lw,(.8,1.2),INK);X=q['yaw']*24
    [H.group([(blob([(k*36-X*.3,-40),(k*56-X*.3,-84),(k*78-X*.3,-70),(k*70-X*.3,-26)]),fu)],[(ell(k*60-X*.3,-52,10,16),MK)]) for k in(-1,1)]
    pf=q['puff'];hd=blob([(-74-6*pf,4),(-62,-44),(0,-64),(62,-44),(74+6*pf,4),(58+22*pf,38),(0,56),(-58-22*pf,38)]);H.group([(hd,fu)],[(blob([(34+X,-80,0),(52+X,0),(26,70,0),(100,70,0),(100,-80,0)]),fd),(blob([(-84,26),(-56+X,-6),(-20+X,14),(0+X,6),(20+X,14),(56+X,-6),(90,26),(60,70),(-60,70)]),mz)])
    H.group([(blob([(X-72,-2),(X-46,-34),(X-8,-20),(X+8,-20),(X+46,-34),(X+72,-2),(X+40,22),(X+6,6),(X-6,6),(X-40,22)]),MK)],lw=lw*.5)
    for i,k in enumerate((-1,1)):
        x,y=X+k*28,-6.;a,b=20*(1-.12*max(0,k*q['yaw'])),22;L=q['lid'] if not isinstance(q['lid'],(tuple,list)) else q['lid'][i];an=q['ang']*k
        if q['ex']=='>' or L>=.96: ln(c,[(x-k*13,y-9),(x+k*9,y),(x-k*13,y+9)] if q['ex']=='>' else [(x-a*.8,y),(x,y+7),(x+a*.8,y)],lw*.8,WHI);continue
        p=ell(x,y,a,b);F(c,p,WHI);c.save();c.clipPath(p,True);u,v=x+q['px']*(a-8),y+q['py']*(b-9);r=8.5*q['pr'];F(c,ell(u,v,r,r*1.1),INK);F(c,ell(u+3,v-3.5,2.8,2.8),'#FFFFFF')
        if L>.02 or an: yy=y-b+L*2*b;F(c,poly([(x-40,y-80),(x+40,y-80),(x+40,yy-an*16),(x-40,yy+an*16)]),FUD);ln(c,[(x-40,yy+an*16),(x+40,yy-an*16)],lw*.6)
        q['low'] and F(c,poly([(x-40,y+60),(x+40,y+60),(x+40,y+b-q['low']*b),(x-40,y+b-q['low']*b)]),FUD);c.restore();rd(c,p,lw*.6);bw=q['brow'];ln(c,[(x-15,y-b-7-bw*8+an*9),(x+15,y-b-7-bw*8-an*9)],lw,WHI)
    m=q['m'];mx,my=X*1.35+m['x']*8,34.;F(c,ell(X*1.35,14,12,8.5),INK);F(c,ell(X*1.35-3,11,4,2.4),'#FFFFFF',.7)
    if m['sh']: ln(c,[(mx-m['w']+m['w']*2*j/8.,my+(4 if j%2 else -4)) for j in range(9)],lw*.65)
    elif m['o']<.05: ln(c,[(mx-m['w'],my-m['c']*6),(mx-m['w']*.5,my+m['c']*2),(mx,my+m['c']*4),(mx+m['w']*.5,my+m['c']*2),(mx+m['w'],my-m['c']*6)],lw*.7)
    else: o=26*m['o'];H.group([(blob([(mx-m['w'],my-m['c']*6),(mx,my-3),(mx+m['w'],my-m['c']*6),(mx+m['w']*.7,my+o*.7),(mx,my+o),(mx-m['w']*.7,my+o*.7)]),'#7A1238')],[(ell(mx,my+o+3,m['w']*.6,o*.45),'#FF6C8C')],lw=lw*.65)
    H.group([(blob([(-58,-38,0),(-50,-84),(0,-104),(50,-84),(58,-38,0),(0,-52)]),'#2FB59A')],[(blob([(20,-110,0),(36,-70),(30,-30,0),(80,-30,0),(80,-110,0)]),'#1F8A78')]);H.group([(blob([(-64,-34),(-60,-54),(0,-68),(60,-54),(64,-34),(0,-48)]),'#24A08A')]);c.restore();arm(1);hand and hand(c,out);c.restore();return out
def rot_(p,a,b,d):
    n=hypot(b[0]-a[0],b[1]-a[1])+1e-6;return (p[0]-(b[1]-a[1])/n*d,p[1]+(b[0]-a[0])/n*d)
def loot(c,x,y,n,s=1.,lw=7.):
    """n: how much of the flat is in there"""
    c.save();c.translate(x,y);c.scale(s,s);G=Pic(c,lw,(1,1.4),INK);r=70+n*26
    if n>=1: c.save();c.translate(r*.4,-r*1.35);c.rotate(24);c.scale(.62,.62);R_(c,-9,-60,18,300,'#5B2B46');G2=Pic(c,lw,(1,1.4),INK);G2.group([(poly([(-79,-60),(79,-60),(43,-170),(-43,-170)]),'#FFD23C')]);c.restore()
    if n>=3: c.save();c.translate(-r*.5,-r*1.3);c.rotate(-16);G2=Pic(c,lw,(1,1.4),INK);G2.group([(rrect(-54,-110,108,190,12),'#B8C2C8')],[(rrect(20,-120,60,220,0),'#9AA6B0'),(rrect(-54,-50,108,6,0),INK)]);c.restore()
    if n>=2: c.save();c.translate(-r*.05,-r*1.55);c.rotate(8);R_(c,-75,-55,150,110,'#5B2B46',5);R_(c,-64,-44,128,88,'#FFE9A8');[F(c,q,cl) for q,cl in((ell(-40,14,15,15),'#FF7A3C'),(ell(-10,6,12,19),'#B9A7F2'),(rrect(8,-4,26,26,4),'#8FD36B'),(poly([(48,-10),(36,26),(60,26)]),'#8A3BE8'))];c.restore()
    if n>=5: c.save();c.translate(r*.72,-r*1.15);c.rotate(38);G2=Pic(c,lw,(1,1.4),INK);G2.group([(rrect(-26,-150,52,240,20),'#8DB9A0')],[(rrect(4,-160,40,260,0),'#7CA891')]);G2.group([(ell(0,-146,25,13),'#C9E3D2')]);c.restore()
    if n>=6: c.save();c.translate(-r*.9,-r*.95);c.rotate(-34);G2=Pic(c,lw,(1,1.4),INK);G2.group([(rrect(-64,-70,128,140,6),'#D4C8A8')]);R_(c,-50,-56,44,50,'#241C5C');R_(c,6,-56,44,50,'#241C5C');R_(c,-50,6,44,50,'#3C2F80');R_(c,6,6,44,50,'#3C2F80');c.restore()
    G.group([(blob([(-r*.9,-6),(-r*1.12,-r*.7),(-r*.7,-r*1.35),(0,-r*1.55),(r*.7,-r*1.35),(r*1.12,-r*.7),(r*.9,-6),(0,6)]),'#E8C48A')],[(blob([(r*.3,-r*1.7,0),(r*.5,-r*.8),(r*.2,20,0),(r*1.4,20,0),(r*1.4,-r*1.7,0)]),'#C99C5E'),(rrect(-r*.62,-r*.62,r*.42,r*.36,5),'#8FE3D2')]);c.restore()
# ------------------------------------------------------------------ somebody's little darling
BB,BBD,BBL='#7FD6C2','#57B3A2','#B8F0E0'
def fist(c,x,y,a=0.,s=1.,part='all',f=1,open_=0.,lw=10.):
    """three fat fingers and a thumb. part back/front: what it holds goes in between"""
    c.save();c.translate(x,y);c.rotate(a*57.3);c.scale(f*s,s);G=Pic(c,lw/s**.5,(1.4,1.8),INK)
    if part in('all','back'): G.group([(blob([(-120,-60),(-60,-130),(60,-130),(120,-60),(110,90),(70,160),(70,420,0),(-70,420,0),(-70,160),(-110,90)]),BB)],[(blob([(30,-140,0),(60,0),(20,430,0),(160,430,0),(160,-140,0)]),BBD),(ell(-30,30,56,48),BBL)])
    if part in('all','front'):
        for i in range(3): yy=-86+i*66;L_=lerp(196,60,open_);G.group([(tube([(-104,yy+10),(-104+L_*.55,yy-10),(-104+L_,yy+4)],[36,38,33]),BB)],[(tube([(-104,yy+34),(-104+L_*.55,yy+16),(-104+L_,yy+30)],[18,18,16]),BBD)],lw=lw/s**.5);G.group([(ell(-104+L_+10,yy+2,17,20),'#FFF6E6')],lw=lw*.7/s**.5)
    c.restore()
def babs(c,x,y,q={},t=0,lw=11.):
    """(x,y): under the chin"""
    q={**dict(s=1.,px=0.,py=.3,lid=0.,brow=.4,ang=0.,m=M(70,.6,1.),tear=0.,tilt=0.,drool=0.,cheek=.5,yaw=0.,ex='',body=True),**q};c.save();c.translate(x,y);c.scale(q['s'],q['s']);G=Pic(c,lw,(1.4,1.8),INK);X=q['yaw']*60
    if q['body']:
        G.group([(blob([(-150,-60),(-250,120),(-270,420),(-220,700,0),(220,700,0),(270,420),(250,120),(150,-60)]),BB)],[(blob([(90,-80,0),(150,200),(110,720,0),(400,720,0),(400,-80,0)]),BBD),(ell(0,440,170,240),BBL)]);G.group([(blob([(-170,-40,0),(-190,90),(-110,190),(0,214),(110,190),(190,90),(170,-40,0)]),'#FFFDF6')],[(blob([(60,-60,0),(100,80),(40,240,0),(260,240,0),(260,-60,0)]),'#DDE4F2')]);G.group([(ell(0,96,42,34),'#FF9A3C'),(blob([(40,96,0),(84,66,0),(84,126,0)]),'#FF9A3C')],lw=lw*.7);F(c,ell(-18,88,6,7),INK)
    c.save();c.rotate(q['tilt']*57.3);H=Pic(c,lw,(1.4,1.8),INK)
    for k in(-1,1): H.group([(blob([(k*150-X*.4,-420,0),(k*190-X*.4,-500),(k*236-X*.4,-520,0),(k*230-X*.4,-440),(k*214-X*.4,-360,0)]),'#FFE05C')]);H.group([(blob([(k*286,-200),(k*372,-250),(k*380,-170),(k*300,-130)]),BB)],[(ell(k*336,-190,24,28),'#FF9AB5')])
    for i in range(3): H.group([(blob([(-60+i*60,-440,0),(-34+i*60-6,-510+abs(i-1)*16),(-4+i*60,-440,0)]),'#FF9AB5')])
    H.group([(blob([(-300,-150),(-290,-320),(-160,-450),(0,-474),(160,-450),(290,-320),(300,-150),(230,-20),(0,24),(-230,-20)]),BB)],[(blob([(150+X,-500,0),(224+X,-200),(120,50,0),(400,50,0),(400,-500,0)]),BBD),(ell(-170,-390,50,30,-.6),BBL)])
    if q['cheek']: [F(c,ell(X+k*196,-120,46,28),'#FF7A9A',.6*q['cheek']) for k in(-1,1)]
    for k in(-1,1):
        ex,ey=X+k*104,-230.;p=ell(ex,ey,72,82);g=q['ang']*k
        if q['ex']=='zu':
            if q['tear']: H.group([(tube([(ex+k*30,ey+26),(ex+k*(120+14*sin(t*.9)),ey-20),(ex+k*(250+20*sin(t*.7)),ey+90),(ex+k*(330+16*sin(t*.8)),ey+330)],[14,20,26,30]),'#6CD4FF')],[(tube([(ex+k*34,ey+30),(ex+k*126,ey-8),(ex+k*246,ey+100),(ex+k*322,ey+330)],[5,7,9,10]),'#BFEFFF')],lw=lw*.7)
            ln(c,[(ex-54,ey+10),(ex,ey-26),(ex+54,ey+10)],lw*1.3);continue
        F(c,p,WHI);c.save();c.clipPath(p,True);u,v=ex+q['px']*26,ey+q['py']*30;F(c,ell(u,v,48,54),INK);F(c,ell(u-16,v-20,17,19),'#FFFFFF');F(c,ell(u+18,v+18,8,9),'#FFFFFF');L=q['lid'];(L>.02 or g) and (F(c,poly([(ex-120,ey-160),(ex+120,ey-160),(ex+120,ey-82+164*L-g*34),(ex-120,ey-82+164*L+g*34)]),BBD),ln(c,[(ex-120,ey-82+164*L+g*34),(ex+120,ey-82+164*L-g*34)],lw*.8));c.restore();rd(c,p,lw*.9);b=q['brow'];ln(c,[(ex-34,ey-108-b*22+g*18),(ex+34,ey-108-b*22-g*18)],lw*1.7,BBD if 0 else '#2F7F72')
        if q['tear']: u=(t*.09)%1.;H.group([(blob([(ex,ey+70,0),(ex+26,ey+118),(ex,ey+144),(ex-26,ey+118)]),'#6CD4FF')],lw=lw*.6);H.group([(blob([(ex+k*30,ey+80+u*170,0),(ex+k*30+20,ey+118+u*170),(ex+k*30,ey+138+u*170),(ex+k*30-20,ey+118+u*170)]),'#6CD4FF')],lw=lw*.6)
    [F(c,ell(X+k*16,-130,7,5),INK) for k in(-1,1)];m=q['m'];mx,my=X,-86.
    if m['o']<.05: ln(c,[(mx-m['w'],my-m['c']*16),(mx,my+m['c']*12),(mx+m['w'],my-m['c']*16)],lw*1.1)
    else: o=76*m['o'];mp=blob([(mx-m['w'],my-m['c']*14),(mx,my-8),(mx+m['w'],my-m['c']*14),(mx+m['w']*.76,my+o*.7),(mx,my+o),(mx-m['w']*.76,my+o*.7)]);H.group([(mp,'#7A1238')],[(ell(mx,my+o+6,m['w']*.66,o*.5),'#FF6C8C'),(rrect(mx-20,my-30,40,54,8),WHI)],lw=lw*.9)
    if q['drool']: H.group([(blob([(mx+m['w']*.5,my+10,0),(mx+m['w']*.5+12,my+60+70*q['drool']),(mx+m['w']*.5,my+84+80*q['drool']),(mx+m['w']*.5-12,my+60+70*q['drool'])]),'#BFEFFF')],lw=lw*.6)
    c.restore();c.restore()
def karren(c,x,y,t,ph=0.,lw=7.): # what the sofa rolls on
    G=Pic(c,lw,(1,1.4),INK);G.group([(rrect(x-420,y-52,840,26,6),'#B9742E')],[(rrect(x-420,y-38,840,20,0),'#8A5220')]);[(G.group([(ell(x+k,y-18,30,30),'#4A4768')]),[ln(c,[(x+k,y-18),polar((x+k,y-18),ph+i*pi/2,22)],5,'#C6B5FF') for i in range(4)],F(c,ell(x+k,y-18,7,7),'#FFE05C')) for k in(-340,-110,120,350)]
def tonne(c,x,y,lid=0.,lw=7.): G=Pic(c,lw,(1,1.4),INK);G.group([(poly([(x-86,y-190),(x+86,y-190),(x+72,y),(x-72,y)]),'#6FA8A0')],[(poly([(x+26,y-200),(x+100,y-200),(x+90,y+10),(x+20,y+10)]),'#4F857E')]+[(rrect(x-50+i*42,y-170,12,150,5),'#4F857E') for i in range(3)]);c.save();c.translate(x-90,y-192);c.rotate(-70*lid);G2=Pic(c,lw,(1,1.4),INK);G2.group([(rrect(-6,-24,192,26,8),'#8FC9C0')]);G2.group([(rrect(66,-38,48,14,5),'#8FC9C0')]);c.restore()
if __name__=='__main__':
    R=[]
    def shot(f,k,cx,cy): S=skia.Surface(1920,1080);c=S.getCanvas();c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    def a(c): rooms(c);sofa(c);[hero(c,w,dict(at=(250+i*208,FY-92),yaw=.6),7,0) for i,w in enumerate(('gus','paw','blip','mag'))];sofa(c,False);sack(c,1310,FY+30,{},3);fume(c,[(1310,560),(1290,500),(1240,470),(1180,500),(1130,470),(1080,440)],3)
    def b(c): rooms(c,(),'nacht');[sack(c,300+i*380,FY+60,q,3) for i,q in enumerate((dict(up=1.,eye=1.,lid=.3,hl=(-150,-60),hr=(150,-60)),dict(up=1.,eye=1.,px=-.6,ang=-.4,m=M(20,.5,.5),hl=(-170,-200),hr=(30,-110),kr='griff'),dict(up=1.,eye=1.,brow=.6,m=M(30,.6,1.),hl=(-190,-230),kl='offen',hr=(160,-50),case=True,ph=.8)))]
    def d(c): rooms(c,('paper',),'nacht');[ratz(c,dict(q,at=(200+i*330,FY+60)),3) for i,q in enumerate((dict(),dict(lid=.3,ang=.5,m=M(24,0,1.),hr=(100,-190),kr='zeig',br=1),dict(green=1.,puff=1.,m=M(8,0,-1.),brow=.8,ex='',hr=(40,-150),kr='griff',lid=.2),dict(hl=(-70,-200),hr=(70,-200),kl='offen',kr='offen',bl=-1,br=1,m=M(14,.8,-.6),brow=1.)))];loot(c,1650,FY+60,6,1.)
    def e(c): R_(c,-900,-900,3800,3000,'#9BE3F7');babs(c,960,560,{},3);fist(c,420,620,.3,1.,'all',1);fist(c,1520,620,-.3,1.,'all',-1,.8)
    def g(c): R_(c,-900,-900,3800,3000,'#9BE3F7');babs(c,960,560,dict(ang=-.6,m=M(80,.9,-1.),tear=1.,brow=.8),3);karren(c,1700,900,3);tonne(c,300,900,.8)
    shot(a,.86,760,520);shot(b,.9,900,560);shot(d,.86,960,560);shot(e,.8,960,560);shot(g,.8,960,560);shot(lambda c:rooms(c,ALLP,'abend'),.5,1500,450)
    cv2.imwrite('/tmp/lo2set.jpg',np.vstack([np.hstack([cv2.resize(q,(1150,647),interpolation=cv2.INTER_AREA) for q in R[i:i+2]]) for i in range(0,6,2)]),[1,92])
