"""NEXT DOOR: who lives there, and who one meets if one goes the other way"""
import sys; sys.path[:0]=['/home/claude/show/next','/home/claude/show/plug','/home/claude/show/hour','/home/claude/show/worm','/home/claude/show/map','/home/claude/show/shell','/home/claude/show/sock','/home/claude/show/tide']
from pl_cast import *
import pl_cast,hr_cast,wm_cast,mp_cast,s0,h0,td_cast,act,pa_cast as _pc,cast as _cast
from t0 import pic
NXP='/home/claude/show/next/'; _kb5=pl_cast.kb
def kb(k):
    n='nx:'+k
    if n in td_cast._b: return n
    if k.endswith('~m'): td_cast._b[n]=np.ascontiguousarray(tb(kb(k[:-2]))[:,::-1]); return n
    if os.path.exists(NXP+f'bg_{k}.png'): a=cv2.imread(NXP+f'bg_{k}.png',-1); td_cast._b[n]=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA if a.shape[2]==4 else cv2.COLOR_BGR2RGB); return n
    return _kb5(k)
s0.kb=kb; im=lambda k:tb(kb(k)); im3=lambda k:tb(kb(k))[:,:,:3]; s0.im3=im3; h0.im=im; h0.kb=kb; mp_cast.kb=kb; mp_cast.im=im; hr_cast.kb=kb; pl_cast.kb=kb; pl_cast.im=im; pl_cast.im3=im3
def limb(s,P_,c,w=26,ow=8): s.line(P_,w+ow*2,0,0); s.line(P_,w,0,0,c=c)
# ------------------------------------------------------------------ the parcel
BLU,TEA,YEL='#3f78cc','#5f8f8a','#f2bc34'
def bface(s,x,y,k=1.):
    """the man from the label: stripes, glasses"""
    s.ell(x,y,23*k,21*k,'#fbf6ea',4*k); [s.shape([(x+q*6*k,y-20*k),(x+q*17*k,y-13*k),(x+q*16*k,y+5*k),(x+q*8*k,y+8*k)],'#4a4552',0) for q in(-1,1)]; [s.ell(x+q*9*k,y-2*k,7.4*k,7.4*k,'#ffffff',3.2*k) for q in(-1,1)]; [s.ell(x+q*9*k,y-2*k,2*k,2.4*k,INK,0) for q in(-1,1)]; s.ell(x,y+10*k,5*k,3.6*k,'#3a3440',0); [s.ell(x+q*17*k,y-19*k,5*k,5*k,'#4a4552',3*k) for q in(-1,1)]
def dhouse(s,x,y,k,c): s.shape([(x-24*k,y,1),(x-25*k,y-34*k,1),(x+25*k,y-35*k,1),(x+24*k,y,1)],'#fdf8ec',4*k); s.shape([(x-34*k,y-32*k,1),(x,y-60*k,1),(x+34*k,y-33*k,1)],'#d9b8a0',4*k); s.shape([(x-10*k,y,1),(x-10*k,y-20*k),(x,y-26*k),(x+10*k,y-20*k),(x+10*k,y,1)],c,4*k)
def label(s,x,y,k=1.,kind='blue',wet=0.,new=0.,r=0):
    """what it says on it, for people who don't read"""
    lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,r,k):
        s.shape([(-76,-46,1),(76,-48,1),(77,46,1),(-75,48,1)],'#fffaf0',5)
        if kind=='blue':
            if wet<.98: dhouse(s,-34,32,1.02,BLU); wet<.4 and bface(s,38,2,1.02)
            if wet>.02:                                        # it runs
                for q,(a,b,c) in enumerate(((-34,30,BLU),(-24,34,BLU),(-46,26,BLU),(26,10,'#4a4552'),(38,18,'#4a4552'),(52,8,'#4a4552'),(44,-6,'#4a4552'))): l=min(1.,wet*1.5)*(26+q*5%17); s.line([(a,b),(a+2*math.sin(q),b+l*.6),(a+math.sin(q*2)*3,min(44,b+l))],7,0,1,c=c)
                wet>.4 and s.flat([(20,-20),(56,-22),(62,8),(48,22),(26,18),(16,2)],'#8a8794',int(150*min(1.,(wet-.4)*2)))
            if new>0:                                          # and this is how she remembers him
                s.shape([(4,-40,1),(72,-41,1),(73,42,1),(5,43,1)],'#fffaf0',0); P9=[(38+math.cos(a)*25,4+math.sin(a)*23) for a in np.linspace(-1.6,-1.6+6.283*min(1,new*2.4),max(3,int(24*min(1,new*2.4))))]; s.line(P9,5,0,0); 
                for q in(-1,1): new>.45 and s.line([(38+q*8,-16),(38+q*17,-8),(38+q*15,8)],9,1,1); new>.62 and s.ell(38+q*9,4,8.4,8.4,'#ffffff',4); new>.76 and s.ell(38+q*9,4,2.4,2.8,INK,0); new>.52 and s.ell(38+q*18,-17,5,5,INK,0)
                new>.86 and s.ell(38,15,5.4,4,INK,0); new>.94 and s.line([(28,20),(38,25),(48,20)],4,1,1)
        elif kind=='ours':
            dhouse(s,-34,32,1.02,TEA); s.ell(28,10,15,18,'#8a5a3c',4); s.ell(30,20,14,10,'#d9a878',3.6); [s.line([(28+q*6,-6),(28+q*13,-22),(28+q*22,-28)],4.5,0,0,c='#c9a86a') or s.line([(28+q*13,-22),(28+q*9,-32)],4,0,0,c='#c9a86a') for q in(-1,1)]; [s.ell(28+q*6,3,4.6,5,'#ffffff',2.6) for q in(-1,1)]; [s.ell(28+q*6,4,1.6,2,INK,0) for q in(-1,1)]; s.ell(58,18,13,13,'#8f5a9c',4); s.line([(58+math.cos(a)*(2+a*1.3),18+math.sin(a)*(2+a*1.3)) for a in np.linspace(0,7,20)],2.6,0,0)
        else:
            dhouse(s,-34,32,1.02,YEL); s.ell(38,6,20,21,'#fdf6e8',4); s.shape([(18,-4),(22,-24),(38,-32),(54,-24),(58,-4),(48,-12),(28,-12)],'#e88a9c',4); [s.ell(38+q*8,0,3,3.6,INK,0) for q in(-1,1)]; s.shape([(33,6,1),(43,6,1),(38,15,1)],'#e8903a',3.4); s.line([(28,-12),(48,-12)],3,0,0)
    s.lw=lw
def parcel(s,x,y,k=1.,r=0,m=None,kind='blue',sq=1.,small=0):
    """x,y: the middle of its bottom. m: what it has been through"""
    m=m or {}; lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,r,k):
        G_=lambda a,b:(a/sq**.5,b*sq); A=[(-140,0,1),(-144,-196,1),(142,-200,1),(140,0,1)]
        s.shape([(*G_(p[0],p[1]),1) for p in A],'#cf9f68',9.5); s.shape([(*G_(a,b),1) for a,b in((-144,-196),(-112,-226),(168,-230),(142,-200))],'#e0b880',8.5); s.shape([(*G_(a,b),1) for a,b in((142,-200),(168,-230),(166,-32),(140,0))],'#a97a4c',8.5); m.get('corner') and s.shape([(*G_(a,b),1) for a,b in((92,-199),(142,-200),(168,-230),(167,-176),(141,-150),(124,-178))],'#8f6238',7)
        s.line([G_(-60,2),G_(-62,-197),G_(-30,-228)],9,0,0); s.line([G_(-60,2),G_(-62,-197),G_(-30,-228)],4.6,0,0,c='#f4e4c0'); s.line([G_(-142,-128),G_(140,-131),G_(167,-160)],9,0,0); s.line([G_(-142,-128),G_(140,-131),G_(167,-160)],4.6,0,0,c='#f4e4c0')
        [s.shape([G_(-46,-214),G_(-46+q*44,-240),G_(-46+q*50,-214)],None,8) or s.shape([G_(-46,-214),G_(-46+q*44,-240),G_(-46+q*50,-214)],None,4.4,c='#f4e4c0') for q in(-1,1)]
        label(s,*G_(38,-66),.98,kind,m.get('wet',0),m.get('new',0),-2)
        if m.get('hole'): s.ell(-112,-164,15,15,'#6a4630',6)
        if m.get('st1'): 
            with s.at(-98,-60,-14): s.ell(0,0,33,33,None,6,c='#c8343c'); s.ell(0,0,24,24,None,3.4,c='#c8343c'); s.line([(-12,-6),(0,8),(14,-12)],6,0,0,c='#c8343c')
        if m.get('st2'):
            with s.at(96,-164,10): s.shape([(-34,-22,1),(34,-22,1),(34,22,1),(-34,22,1)],None,5.5,c='#2f6ab0'); s.line([(-24,4),(-12,-7),(0,4),(12,-7),(24,4)],5,0,0,c='#2f6ab0')
        if m.get('cact'): [s.line([(a,b),(a+c,b+d)],4,0,1) for a,b,c,d in((-140,-90,-26,-10),(-141,-76,-30,2),(-140,-104,-20,-20))]; s.ell(-146,-88,12,16,'#7fa87a',5)
        if m.get('bite'): s.shape([(-141,-52,1),(-122,-50),(-116,-34),(-98,-32),(-92,-14),(-78,-1,1),(-140,0,1)],'#6a4630',7)
        if m.get('snow'): s.shape([(-150,-196),(-120,-236),(-60,-246),(10,-240),(80,-248),(150,-240),(174,-226),(150,-196),(120,-184),(80,-196),(30,-182),(-30,-198),(-90,-184)],'#fbfdff',7)
    s.lw=lw
def ruck(s,x,y,k=1.,r=0,c='#5f8f6a'):
    lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,r,k): s.shape([(-96,20),(-104,-120),(-70,-190),(20,-190),(50,-110),(44,20)],c,9); s.shape([(-100,-40),(-120,-90),(-88,-110),(-60,-96),(-62,-36)],'#7fa884',7); s.shape([(-108,-190),(-96,-236),(60,-240),(66,-196)],'#c9584a',8); s.line([(-76,-236),(-70,-190)],6,0,0); s.line([(28,-238),(30,-192)],6,0,0); s.line([(-92,-128),(38,-132)],7,0,0)
    s.lw=lw
# ------------------------------------------------------------------ next door
def badger(s,x,y,k=1.,flip=1,i=0,e=None,mouth='smile',R=None,L=None,gown=0,r=0,down=0.,cap_=None,step=0.):
    """he. x,y between his feet. R, L: his hands (in his own size, from the feet up), gown: it's early"""
    e=e or dict(px=0,py=0,up=.2); lw=s.lw; s.lw=lw/k**.6; b=3*math.sin(i*.1)*(not down)
    with s.at(x,y,r,k*flip if 0 else k):
        f=flip; c1=('#c99a4e','#8a5f3a') if not gown else ('#a8506a','#7a3450')
        [s.shape([(q*46-34,2),(q*46-38,-22),(q*46-8,-34),(q*46+34,-22),(q*46+38,2)],'#4a4552' if not gown else '#e88a9c',8) for q in(-1,1)]; [limb(s,[(q*44,-30),(q*42,-84)],'#5a6a8c' if not gown else '#fbf2dc',24) for q in(-1,1)]
        with s.at(0,-70,0 if not down else 0):
            q9=34*down; R=R or (-150,-150+b); L=L or (150,-150+b); R=(R[0],R[1]+70); L=(L[0],L[1]+70)
            s.shape([(-110,20),(-124,-70),(-96,-190+q9),(-50,-232+q9+b),(50,-232+q9+b),(96,-190+q9),(124,-70),(110,20),(0,34)],c1[0],9.5); s.shape([(-34,28),(-30,-120),(-22,-226+q9+b),(22,-226+q9+b),(30,-120),(34,28)],'#fbf2dc',7); [s.ell(0,-150+q*56+q9*.6,7,7,c1[1],5) for q in range(3)] if not gown else (s.line([(-118,-50),(0,-40),(118,-50)],15,0,0),s.line([(-118,-50),(0,-40),(118,-50)],8,0,0,c='#f0c052'),s.line([(4,-42),(18,-4),(14,14)],12,0,0),s.line([(4,-42),(18,-4),(14,12)],6,0,0,c='#f0c052'))
            for sg,P_ in((-1,R),(1,L)): sh=(sg*88,-178+q9+b); mx=(sh[0]+P_[0])/2+sg*34; my=(sh[1]+P_[1])/2+16; limb(s,[sh,(mx,my),P_],c1[0],34); s.ell(P_[0],P_[1],22,21,'#4a4552',7)
        hx,hy=0,-396+34*down+b
        with s.at(hx,hy,4*math.sin(i*.07)*(1-down)):
            [s.ell(q*84,-78,26,26,'#4a4552',8.5) for q in(-1,1)]; [s.ell(q*84,-76,12,12,'#fbf6ea',0) for q in(-1,1)]
            s.shape([(-104,-20),(-92,-84),(-40,-112),(40,-112),(92,-84),(104,-20),(80,44),(40,86),(0,96),(-40,86),(-80,44)],'#fbf6ea',9.5)
            [s.shape([(q*20,-108),(q*62,-104),(q*92,-62),(q*88,10),(q*60,52),(q*40,30),(q*30,-30)],'#4a4552',0) for q in(-1,1)]
            for q in(-1,1):
                eye(s,q*46+4,-14,27,29,e['px'],e['py'],e['up'],e.get('lo',0),'#6a6474',0,6,w=8); s.ell(q*46+4,-14,39,39,None,8.5,c='#8a5a2c'); s.line([(q*46-18,-36),(q*46-8,-44)],5,1,1,c='#ffffff')
            s.line([(-3,-18),(4,-22),(11,-18)],8,0,0,c='#8a5a2c'); s.ell(4,46,22,15,'#2f2a36',6); s.ell(-3,41,6,3.4,'#8a8494',0)
            if mouth=='smile': s.line([(-22,66),(-6,76),(4,66),(14,76),(30,66)],6.5,1,1)
            elif mouth=='o': s.ell(4,76,11,12,'#7a2f3a',6)
            elif mouth=='flat': s.line([(-14,74),(22,72)],6.5,1,1)
            elif mouth=='laugh': s.shape([(-26,64),(4,70),(34,64),(24,86),(4,92),(-16,86)],'#7a2f3a',6)
            if gown: s.shape([(-86,-86),(-60,-140),(10,-176),(96,-190),(130,-150),(112,-146),(86,-88),(0,-112)],'#6f8fc0',8.5); s.ell(130,-146,17,17,'#fbf6ea',6.5); s.shape([(-96,-84),(0,-118),(96,-86),(94,-62),(0,-92),(-94,-60)],'#fbf6ea',7)
    s.lw=lw
def hen9(s,x,y,k=1.,flip=1,i=0,e=None,wave=0.,mouth=0,r=0,walk=0):
    """the other neighbour"""
    e=e or dict(px=0,py=0,up=.25); lw=s.lw; s.lw=lw/k**.6; b=4*math.sin(i*.13)
    with s.at(x,y,r,k):
        [s.line([(q*30,-60),(q*32,-6)],13,0,0) or s.line([(q*30,-60),(q*32,-6)],6,0,0,c='#e8903a') or [s.line([(q*32,-4),(q*32+d,4)],9,0,0,c=INK) for d in(-22,0,22)] for q in(-1,1)]
        s.shape([(-120,-70),(-176,-190),(-140,-206),(-104,-160),(-60,-210),(-56,-300+b),(60,-300+b),(74,-190),(120,-120),(90,-60),(0,-40)],'#fdf6e8',9.5); s.shape([(-110,-62),(-96,-130),(0,-112),(100,-130),(100,-62),(0,-36)],'#8fb8a8',8); [s.line([(-90+q*60,-70),(-84+q*60,-112)],5,1,1,c='#fdf6e8') for q in range(4)]
        a=wave*math.sin(i*.7)*18; w_=wave>.2; W_=[(66,-196),(150,-300-a),(196,-320-a),(176,-250-a),(120,-150)] if w_ else [(60,-196),(118,-170),(130,-120),(96,-96),(66,-130)]; s.shape(W_,'#f4e8d2',8.5); w_ and [s.line([(168+q*8,-300-a+q*20),(146+q*4,-282-a+q*20)],5,1,1) for q in range(2)]
        with s.at(0,-340+b,3*math.sin(i*.2)):
            s.ell(0,0,62,60,'#fdf6e8',9.5); [s.ell(-16+q*18,-60-6*(q==1),15,20,'#d9443c',7) for q in range(3)]; s.shape([(-74,8),(-78,-40),(-44,-74),(0,-84),(44,-74),(78,-40),(74,8),(58,-22),(30,-40),(0,-44),(-30,-40),(-58,-22)],'#e88a9c',8.5); s.line([(-60,20),(-30,66),(0,72),(30,66),(60,20)],10,0,0); s.line([(-60,20),(-30,66),(0,72),(30,66),(60,20)],5,0,0,c='#e88a9c'); [s.shape([(0,70),(q*34,56),(q*36,86)],'#e88a9c',6) for q in(-1,1)]
            [eye(s,q*22,-8,16,18,e['px'],e['py'],e['up'],0,'#e8d8bc',0,5,w=7) for q in(-1,1)]; s.shape([(-14,12,1),(14,12,1),(0,40 if not mouth else 34,1)],'#e8903a',6.5); mouth and s.shape([(-10,30,1),(10,30,1),(0,48,1)],'#c9702a',5.5); s.shape([(-7,38),(0,58),(8,38)],'#d9443c',5) if 0 else None
    s.lw=lw
# ------------------------------------------------------------------ on the way
def peli(s,x,y,k=1.,flip=1,i=0,e=None,open_=0.,W=None,r=0,nod=0,what=None):
    """a customs officer. W: where the wing with the stamp is"""
    e=e or dict(px=-.4,py=.2,up=.5); lw=s.lw; s.lw=lw/k**.6; b=3*math.sin(i*.09)
    with s.at(x,y,r,k):
        with s.at(0,0,0):
            s.a if 0 else None
            f=flip; X=lambda P:[(p[0]*f,p[1],*p[2:]) for p in P]
            for q in(-1,1): s.line(X([(q*30,-70),(q*32,-8)]),15,0,0); s.line(X([(q*30,-70),(q*32,-8)]),7,0,0,c='#e8903a'); s.shape(X([(q*32-10,-8),(q*32+44,0),(q*32+40,8),(q*32-18,8)]),'#e8903a',7)
            s.shape(X([(-140,-150),(-190,-120),(-150,-100),(-110,-66),(0,-48),(84,-72),(116,-160),(90,-270+b),(40,-320+b),(-30,-300+b),(-90,-230)]),'#f4f0ea',9.5); s.shape(X([(-70,-60),(-76,-180),(-20,-250),(60,-250),(108,-170),(84,-72),(0,-48)]),'#34507e',8.5); [s.ell(f*(26),-90-q*48,7,7,'#f0c052',5) for q in range(3)]
            s.shape(X([(-2,-270+b),(-20,-380+b),(4,-450+b),(56,-460+b),(70,-380+b),(64,-280+b)]),'#f4f0ea',9)
            with s.at(f*30,-480+b+nod,f*nod*.6):
                Q=X; s.shape(Q([(30,14),(150,34+4*open_),(250,60+10*open_),(262,72+12*open_),(200,120+40*open_),(110,130+30*open_),(50,90),(20,54)]),'#f0a848',9); s.shape(Q([(26,-8),(120,10),(262,54),(262,68),(120,40),(30,28)]),'#f6c46a',8.5); s.ell(0,0,56,52,'#f4f0ea',9.5); eye(s,f*14,-6,17,19,e['px']*f if 0 else e['px'],e['py'],e['up'],0,'#d8d0c8',0,5.5,w=7); s.shape(Q([(-58,-24),(-62,-74),(0,-96),(66,-78),(60,-26),(0,-38)]),'#34507e',8.5); s.shape(Q([(4,-34),(60,-30),(104,-10),(96,2),(30,-12)]),'#23365c',7.5); s.ell(f*6,-62,13,13,'#f0c052',5.5)
            if W: A=(f*10,-210); limb(s,[A,((A[0]+W[0])/2+f*10,(A[1]+W[1])/2+34),W],'#e4ded6',36); what and what(s,*W)
            else: s.shape(X([(-50,-230),(20,-220),(30,-150),(-10,-96),(-60,-110),(-80,-170)]),'#e4ded6',8)
    s.lw=lw
def stampr(s,x,y,k=1.): s.shape([(x-26*k,y+26*k,1),(x-24*k,y+8*k,1),(x+24*k,y+8*k,1),(x+26*k,y+26*k,1)],'#c8343c',6.5); s.shape([(x-9*k,y+8*k,1),(x-8*k,y-18*k),(x+8*k,y-18*k),(x+9*k,y+8*k,1)],'#a8704a',6); s.ell(x,y-24*k,17*k,14*k,'#a8704a',6.5)
def barrier(s,x,y,k=1.,a=0.,flip=-1,L=430):
    """a: how far up"""
    lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,0,k):
        s.shape([(-24,2,1),(-22,-150,1),(22,-150,1),(24,2,1)],'#8a8f9c',8.5)
        with s.at(0,-128,-a*flip):
            f=flip; s.shape([(-f*64,-26,1),(-f*20,-26,1),(-f*20,26,1),(-f*64,26,1)],'#5a6070',8); s.shape([(-f*20,-15,1),(f*L,-12,1),(f*L,12,1),(-f*20,15,1)],'#fbf6ea',8.5); [s.shape([(f*(20+q*88),-14,1),(f*(60+q*88),-14,1),(f*(46+q*88),14,1),(f*(6+q*88),14,1)],'#d9443c',0) for q in range(int(L/88))]; s.shape([(-f*20,-15,1),(f*L,-12,1),(f*L,12,1),(-f*20,15,1)],None,8.5); s.ell(0,0,17,17,'#f0c052',7)
    s.lw=lw
def booth(s,x,y,k=1.):
    lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,0,k): s.shape([(-130,0,1),(-134,-430,1),(134,-434,1),(130,0,1)],'#f4ead6',9.5); s.shape([(-130,-140,1),(130,-140,1),(130,0,1),(-130,0,1)],'#d9604c',8); s.shape([(-86,-380,1),(86,-382,1),(84,-180,1),(-84,-180,1)],'#a9cdd6',8); s.shape([(-160,-424,1),(-90,-500,1),(90,-502,1),(160,-428,1)],'#34507e',9); s.line([(0,-500),(0,-590)],8,0,0); s.shape([(4,-588,1),(76,-576),(4,-544,1)],'#f0c052',7)
    s.lw=lw
def monk(s,x,y,k=1.,flip=1,i=0,R=(-90,-60),L=(90,-60),fR=(-44,120),fL=(44,120),e=None,mouth='grin',r=0,c='#9a6a48',tl=0.):
    """x,y: his belly. hands and feet: from there"""
    e=e or dict(px=.3,py=0,up=.1); lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,r,k):
        f=flip; T_=[(-f*30,40),(-f*100,70),(-f*140,20-20*tl),(-f*120,-50-30*tl),(-f*84,-34-30*tl),(-f*96,-8-24*tl)]; limb(s,T_,c,13,7)
        for P_,sg in((fR,-1),(fL,1)): limb(s,[(sg*24,40),((sg*24+P_[0])/2+sg*26,(40+P_[1])/2),P_],c,19,7); s.ell(P_[0],P_[1],20,13,'#e0b48c',6.5)
        s.shape([(-52,40),(-56,-20),(-34,-64),(34,-64),(56,-20),(52,40),(0,66)],c,9); s.shape([(-26,44),(-30,-10),(0,-34),(30,-10),(26,44),(0,54)],'#e8c49c',6.5)
        for P_,sg in((R,-1),(L,1)): limb(s,[(sg*42,-44),((sg*42+P_[0])/2+sg*24,(-44+P_[1])/2+8),P_],c,18,7); s.ell(P_[0],P_[1],17,16,'#e0b48c',6.5)
        with s.at(f*6,-108,0): [s.ell(q*62,-4,22,24,'#e0b48c',8) for q in(-1,1)]; s.ell(0,0,60,56,c,9); s.shape([(-44,-16),(-24,-34),(0,-22),(24,-34),(44,-16),(46,16),(24,42),(-24,42),(-46,16)],'#e8c49c',6.5); [eye(s,q*18+f*3,-8,14,16,e['px'],e['py'],e['up'],0,'#c99a74',0,5,w=7) for q in(-1,1)]; s.line([(-4,12),(4,12)],5,1,1); (s.shape([(-24,20),(0,26),(24,20),(16,36),(0,40),(-16,36)],'#fbf6ea',6),s.line([(-20,28),(20,28)],3.4,0,0)) if mouth=='grin' else s.ell(0,28,10,11,'#7a2f3a',5.5) if mouth=='o' else s.line([(-14,30),(0,26),(14,30)],5.5,1,1); s.shape([(-14,-54),(-4,-76),(4,-58),(16,-74),(16,-52)],c,6)
    s.lw=lw
def compass(s,x,y,k=1.,nd=0.,r=0,lid=1.):
    lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,r,k):
        if lid>.05: s.ell(0,-46-40*lid,54,54*lid,'#c9963a',8); s.ell(0,-46-40*lid,40,40*lid,'#e8c25a',0)
        s.ell(0,-62,13,13,None,8); s.ell(0,0,58,58,'#e8b84a',9); s.ell(0,0,45,45,'#fffaf0',6); [s.line([(math.cos(a)*36,math.sin(a)*36),(math.cos(a)*42,math.sin(a)*42)],4.5,0,0) for a in np.linspace(0,6.283,9)[:-1]]
        with s.at(0,0,nd): s.shape([(-9,0,1),(0,-34,1),(9,0,1)],'#d9443c',4.5); s.shape([(-9,0,1),(0,34,1),(9,0,1)],'#3f78cc',4.5); s.ell(0,0,5,5,INK,0)
    s.lw=lw
def tub9(s,x,y,k=1.,part='back',i=0):
    lw=s.lw; s.lw=lw/k**.6
    with s.at(x,y,0,k):
        if part=='back': s.ell(0,-190,210,40,'#c9dbe2',9)
        else: s.shape([(-214,-190),(-196,-80),(-120,-16),(0,-4),(120,-16),(196,-80),(214,-190),(150,-160),(0,-146),(-150,-160)],'#f4f8fa',9.5); [s.shape([(q*120-20,-20),(q*120-30,8),(q*120+30,8),(q*120+20,-20)],'#e8b04a',7.5) for q in(-1,1)]; [s.ell(-150+q*62+6*math.sin(i*.1+q),-188+8*math.sin(q*2.),42-6*(q%2),34-5*(q%2),'#ffffff',7) for q in range(6)]
    s.lw=lw
def ticketp(s,x,y,k=1.,a=0.,r=0):
    """the pliers that make the hole"""
    with s.at(x,y,r,k): [s.shape([(0,0),(q*10,-20),(q*(26+14*a),-90),(q*(12+14*a),-96),(q*2,-26)],'#8a94a4',7) for q in(-1,1)]; [s.shape([(q*2,0),(q*(16+16*a),30),(q*(8+16*a),44),(-q*2,12)],'#8a94a4',7) for q in(-1,1)]; s.ell(0,0,8,8,'#c9d2dc',5)
def pbrush(s,x,y,a=0,k=1.): 
    with s.at(x,y,a,k): s.line([(0,0),(0,-110)],13,0,0); s.line([(0,0),(0,-110)],6,0,0,c='#c98a4a'); s.shape([(-9,2,1),(9,2,1),(8,18),(0,36),(-8,18)],'#3a3440',5.5)
if __name__=='__main__':
    G=np.full((1080,1920,3),(214,226,210),np.uint8)
    def A_(s):
        badger(s,240,900,1.,1,10,L=(150,-330)); badger(s,620,900,.9,1,14,dict(px=-.3,py=.1,up=.5),'o',gown=1,L=(60,-200),R=(-60,-200)); hen9(s,930,900,1.,1,12,wave=1.); peli(s,1230,900,1.,-1,8,W=(-150,-230),what=lambda s,x,y:stampr(s,x,y+20)); monk(s,1560,560,1.,1,0,(-150,-160),(120,-60)); monk(s,1800,700,.9,-1,4,mouth='o',c='#7a5a44')
        parcel(s,200,420,1.); parcel(s,600,420,1.,0,dict(hole=1,st1=1,st2=1,cact=1,bite=1,corner=1,wet=1.,new=1.)); parcel(s,980,420,1.,0,dict(snow=1),'ours'); parcel(s,1320,420,.8,0,{},'yellow'); compass(s,1500,240,1.,30); ruck(s,1700,300,1.); ticketp(s,1860,200,1.,.6)
    cv2.imwrite('/tmp/a.jpg',cv2.cvtColor(pic(G,A_).a[:,:,:3],cv2.COLOR_RGB2BGR))
