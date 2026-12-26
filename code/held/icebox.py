"""icebox.py: Icebox. An old fridge that got ideas. The freezer compartment is his head, the gap under it his mouth.
python3 icebox.py -> /tmp/ice.jpg"""
from kid import *
EM,EMS,EMH='#cfe2e2','#7d9bab','#f3fbf8';CR,CRS='#e6ecf0','#8696a6';IC,ICS,ICH='#8fdcf8','#3f9fd2','#e6fbff';DK,DKS='#39435a','#1f2638';NO='#121a2b';RO='#a8663a'
def hx(c): return [int(c[i:i+2],16) for i in(1,3,5)]
def ueber(a,c,u): A,C=hx(a),hx(c);return '#%02x%02x%02x'%tuple(int(p+(q-p)*u) for p,q in zip(A,C))
def schlauch(b,P,r,warm=0.):
    """a ribbed hose along three points"""
    p=seg(P,False);import skia as sk;m=sk.PathMeasure(p,False);L=m.getLength();n=max(5,int(L/15));Q=[]
    for i in range(n+1): q,t=m.getPosTan(L*i/n);Q.append((q.x(),q.y(),t.x(),t.y()))
    l=[(x+ty*r*(1+.10*(i%2)),y-tx*r*(1+.10*(i%2)),1) for i,(x,y,tx,ty) in enumerate(Q)];k=[(x-ty*r*(1+.10*(i%2)),y+tx*r*(1+.10*(i%2)),1) for i,(x,y,tx,ty) in enumerate(Q)];mi=[(x-ty*r*.15,y+tx*r*.15,1) for x,y,tx,ty in Q];S=k if (k[len(k)//2][0]-l[len(l)//2][0])*.8+(k[len(k)//2][1]-l[len(l)//2][1])>0 else l
    b.fill(l+k[::-1],ueber(DK,'#6a4040',warm),sh=[(mi+S[::-1],DKS)]);[b.line([l[i][:2],k[i][:2]],.6,ends=(1,1)) for i in range(2,n,2)]
def faust(b,x,y,r=0.,k=1.,offen=0):
    """ice, broken off somewhere, three fingers"""
    b.push(x,y,k,r)
    F=[[(-58,26,1),(-78,70,1),(-60,112,1),(-34,92,1),(-22,40,1)],[(-26,38,1),(-36,96,1),(-10,134,1),(12,98,1),(14,40,1)],[(12,38,1),(18,92,1),(48,116,1),(62,76,1),(52,26,1)]] if not offen else [[(-58,16,1),(-120,50,1),(-146,96,1),(-96,96,1),(-26,46,1)],[(-24,40,1),(-44,120,1),(-26,172,1),(8,122,1),(16,40,1)],[(14,36,1),(62,100,1),(108,124,1),(100,72,1),(54,18,1)]]
    for i,Q in enumerate(F): c=Q[2];b.fill(Q,IC,sh=[([Q[2],Q[3],Q[4],((Q[0][0]+Q[4][0])/2,(Q[0][1]+Q[4][1])/2,1)],ICS)])
    b.fill([(-48,-46,1),(34,-56,1),(74,-16,1),(66,44,1),(8,66,1),(-62,46,1),(-78,-6,1)],IC,sh=[([(34,-56,1),(20,6,1),(66,44,1),(80,-16,1)],ICS),([(20,6,1),(-62,46,1),(8,70,1),(70,44,1)],'#5fbfe8'),([(-48,-46,1),(-66,-6,1),(-20,-12,1),(6,-50,1)],ICH)]);b.line([(20,6),(34,-54)],.6,ends=(1,1));b.line([(20,6),(-58,42)],.6,ends=(1,1));b.line([(20,6),(66,42)],.6,ends=(1,1));b.pop()
def auge_e(b,P,x,y,art,s,glut):
    b.fill(P,NO,1.);b.clip(P)
    if art=='boese': b.fill([(x-20*s,y-9,1),(x+20*s,y+2,1),(x+18*s,y+16,1),(x-18*s,y+12,1)],glut,line=0);b.fill([(x-6,y-6,1),(x+7,y-2,1),(x+6,y+13,1),(x-6,y+11,1)],'#ffffff',line=0)
    else: b.oval(x,y,15,17,glut);b.oval(x,y,6,8,'#ffffff')
    b.end()
def zapfen(b,x0,y0,x1,y1,n,L,seed=1,c=IC,hoch=0,ink=1):
    r=random.Random(seed)
    for i in range(n): u=(i+.5)/n;x,y=x0+(x1-x0)*u,y0+(y1-y0)*u;w=abs(x1-x0)/n*.52;l=L*r.uniform(.5,1.1)*(-1 if hoch else 1);b.fill([(x-w,y,1),(x+w*.1,y+l,1),(x+w,y,1)],c,.8*ink,sh=[([(x+w*.1,y+l,1),(x+w*.05,y,1),(x+w,y,1)],ICS if c==IC else '#a9c6cc')])
def ice(b,kopf=0.,maul=0.,auge='boese',arme=None,tuer=0.,beine=None,warm=0.,blick=(0,0),schnee=1.,tropf=0,nahe=0):
    """feet at y=1000, 880 tall, looking to the left. maul 0..1: the lid flaps up. tuer 0..1: how far he's open"""
    e,es=ueber(EM,'#f0a08a',warm*.7),ueber(EMS,'#a85448',warm*.7);arme=arme or (((214,520),(196,680),10.),((800,540),(806,700),-8.));beine=beine or (((396,850),(372,960)),((610,846),(640,960)));gl=ueber('#46e0ff','#ff6a3a',warm)
    # the far arm, the legs
    (eb,ha,r0),(eb2,ha2,r2)=arme[0][:3],arme[1][:3];schlauch(b,[(716,430),(eb2[0],eb2[1]),(ha2[0],ha2[1])],27,warm);faust(b,ha2[0],ha2[1]+26,r2,.92,len(arme[1])>3)
    for (kn,fu),x,d in((beine[1],600,1),(beine[0],420,0)):
        schlauch(b,[(x,730),(kn[0],kn[1]),(fu[0],fu[1]-50)],34,warm);X,Y=fu;b.fill([(X-88,Y+38,1),(X-96,Y+4,1),(X-54,Y-36),(X-34,Y-74,1),(X+42,Y-74,1),(X+56,Y-20),(X+62,Y+38,1)],CR if not d else ueber(CR,CRS,.35),sh=[([(X+6,Y-80,1),(X-6,Y-20,1),(X-30,Y+44,1),(X+80,Y+44,1),(X+70,Y-80,1)],CRS)]);b.line([(X-92,Y+16),(X+60,Y+18)],.9,ends=(1,1));b.line([(X-54,Y-34),(X-10,Y-28),(X+54,Y-30)],.8)
    # the box
    S=[(628,322,1),(738,336,1),(744,712,1),(640,744,1)];b.fill(S,es,sh=[([(690,320,1),(700,720,1),(760,720,1),(760,320,1)],ueber(es,'#3a4a60',.4))]);b.line([(652,700),(732,676)],.8);[b.line([(654,640+i*16),(730,622+i*15)],.8) for i in range(3)]
    V_=[(326,346,1),(340,336,1),(618,322,1),(630,330,1),(642,736,1),(632,746,1),(342,762,1),(330,752,1)]
    if tuer<=0:
        b.fill(V_,e,sh=[([(560,320,1),(520,560,1),(566,760,1),(660,760,1),(660,320,1)],ueber(e,es,.55)),([(340,346,1),(380,344,1),(372,470,1),(344,480,1)],EMH if warm<.2 else ueber(EMH,'#f0a08a',warm*.6))]);b.line([(350,362,1),(354,742,1),(624,726,1)],.7,ends=(1,1));b.line([(350,362,1),(608,346,1),(624,726,1)],.7,ends=(1,1))
        b.fill([(364,420,1),(386,418,1),(390,590,1),(368,592,1)],CR,sh=[([(378,416,1),(380,594,1),(396,594,1),(392,416,1)],CRS)]);b.fill([(358,408,1),(392,406,1),(394,430,1),(360,432,1)],CRS);b.fill([(362,580,1),(396,578,1),(398,602,1),(364,604,1)],CRS)
        for P in([(470,470),(500,500),(490,540)],[(560,620),(590,610),(600,640)]): b.line(P,.8)
        [b.fill([(430+i*2,690+i*15,1),(570+i*2,682+i*15,1),(570+i*2,690+i*15,1),(430+i*2,698+i*15,1)],NO,line=0) for i in range(3)];b.fill([(600,360,1),(618,356,1),(622,470,1),(612,520,1),(606,440,1)],RO,line=0,a=150)
    else:
        b.fill(V_,e);I=[(352,364,1),(606,350,1),(616,720,1),(358,736,1)];b.fill(I,ueber('#0d2a52','#5a1a10',warm),sh=[([(352,364,1),(606,350,1),(570,400,1),(392,410,1)],ueber('#08182f','#30100c',warm))]);b.oval(486,540,92,96,ueber('#1d5fa0','#a8381a',warm),.9);b.oval(486,540,58,60,ueber('#7fe6ff','#ffb04a',warm));b.oval(486,540,30,32,'#ffffff');[b.line([(486+math.cos(a)*62,540+math.sin(a)*64),(486+math.cos(a+.5)*90,540+math.sin(a+.5)*94)],1.4,ends=(1,1)) for a in np.linspace(0,6.283,7)[:-1]]
        [b.line([(358,y),(612,y-12)],1.2,CRS,ends=(1,1)) for y in(440,650)];zapfen(b,356,366,604,352,9,46,4);k=tuer;D_=[(628,324,1),(628+250*k,250-20*k,1),(640+262*k,806,1),(640,742,1)];b.fill(D_,EMH,sh=[([(628,324,1),(660,330,1),(668,744,1),(640,742,1)],EMS)]);[b.fill([(660+18,y,1),(610+236*k,y-26,1),(612+238*k,y+18,1),(662+18,y+40,1)],CR,sh=[([(660,y+20,1),(900,y-4,1),(900,y+40,1),(660,y+50,1)],CRS)]) for y in(420,560,690)]
    # the mouth: the dark between the two, and his head on its hinge
    w=maul*11.;b.fill([(338,340,1),(700,330,1),(704,300,1),(346-maul*4,300-maul*66,1)],NO,.9);
    if maul>.05: zapfen(b,348,340,612,326,8,16+26*maul,7,IC,1)
    b.push(0,0,1.,kopf+w,724,322);hs=[(610,126,1),(716,158,1),(730,322,1),(622,314,1)]
    if maul>.05: zapfen(b,350,322,612,310,9,14+24*maul,9)
    b.fill(hs,es,sh=[([(668,130,1),(680,330,1),(750,330,1),(750,130,1)],ueber(es,'#3a4a60',.4))]);b.fill([(330,162,1),(344,150,1),(600,126,1),(612,134,1),(624,304,1),(616,314,1),(346,328,1),(336,318,1)],e,sh=[([(556,120,1),(536,230,1),(566,330,1),(640,330,1),(640,120,1)],ueber(e,es,.55)),([(344,164,1),(372,160,1),(368,214,1),(346,222,1)],EMH if warm<.2 else ueber(EMH,'#f0a08a',warm*.6))])
    b.fill([(594,248,1),(606,246,1),(610,300,1),(598,302,1)],CR,sh=[([(602,246,1),(606,304,1),(616,304,1),(612,246,1)],CRS)])
    if auge=='boese': Q1,Q2=[(370,204,1),(452,238,1),(448,270,1),(378,258,1)],[(574,192,1),(496,234,1),(502,266,1),(572,246,1)];w1,w2=(414,244),(538,234)
    elif auge=='gross': Q1,Q2=[(374,206,1),(440,200,1),(446,272,1),(380,278,1)],[(504,196,1),(568,188,1),(574,262,1),(510,268,1)];w1,w2=(410,240),(540,230)
    else: Q1,Q2=[(376,240,1),(440,210,1),(446,268,1),(382,276,1)],[(500,206,1),(566,222,1),(570,262,1),(506,266,1)];w1,w2=(412,248),(536,242)
    auge_e(b,Q1,w1[0]+blick[0],w1[1]+blick[1],auge,1,gl);auge_e(b,Q2,w2[0]+blick[0],w2[1]+blick[1],auge,-1,gl)
    if auge=='boese': b.fill([(358,186,1),(462,226,1),(458,244,1),(360,208,1)],DK);b.fill([(586,172,1),(486,222,1),(492,240,1),(586,196,1)],DK)
    elif auge=='traurig': b.fill([(366,226,1),(446,188,1),(450,204,1),(370,244,1)],DK);b.fill([(494,186,1),(576,206,1),(576,224,1),(496,204,1)],DK)
    [b.line([(388+i*34,300-i*1.6),(388+i*34,312-i*1.6)],.8,ends=(1,1)) for i in range(6)]
    # snow for hair
    if schnee>.05: s=schnee;b.fill([(318,168),(322,150-20*s),(372,140-34*s),(420,146-26*s),(480,126-40*s),(560,124-30*s),(620,112-24*s),(690,140-24*s),(730,166),(700,178,1),(668,164,1),(640,196*1.,1),(612,150,1),(572,166,1),(548,150,1),(520,190,1),(494,154,1),(440,172,1),(418,160,1),(392,204,1),(370,166,1),(344,186,1)],'#f4fbff',sh=[([(318,176,1),(420,150,1),(560,136,1),(700,152,1),(740,190,1),(600,220,1),(318,220,1)],'#b4d8e8')])
    b.pop()
    eb1=arme[0];schlauch(b,[(338,424),(eb[0],eb[1]),(ha[0],ha[1])],30,warm);b.oval(338,424,34,36,CR,1.);b.oval(338,424,16,17,CRS,.8);faust(b,ha[0],ha[1]+28,r0,1.06,len(arme[0])>3)
    if tropf:
        r=random.Random(tropf)
        for i in range(9): x=r.uniform(340,620);y=r.uniform(360,760);b.fill([(x-5,y),(x,y-16,1),(x+5,y),(x,y+7)],'#bff0ff',.7)
def neig(b,o=1.,u=1.,hoeh=1000.,cx=540.):
    """look up at him: o how small the top gets, u how big the bottom"""
    M=skia.Matrix();p=(1/o-1/u)/hoeh;M.setAll(1,-cx*0,0,0,1,0,0,-p,1/o if 0 else 1+p*0+(1/o-1));b.c.translate(cx,0);b.c.concat(skia.Matrix.MakeAll(1,0,0,0,1,0,0,-(1/o-1/u)/hoeh,1/o));b.c.translate(-cx,0)
if __name__=='__main__':
    L=[]
    def z(fn): b=Blatt(lw=3.3,ink=INK);b.push(420,0);fn(b);b.pop();bg=np.zeros((1080,1080,3),np.uint8);bg[:]=(70,130,150);L.append(cv2.resize(auf(bg,b.a[:,420:1500]),(640,640),interpolation=3))
    z(lambda b:ice(b));z(lambda b:ice(b,maul=.8,tuer=1.,arme=(((180,420),(90,560),40.,1),((860,400),(950,500),-40.,1))));z(lambda b:ice(b,auge='gross',warm=.8,schnee=.3,tropf=3,maul=.3,arme=(((190,360),(150,220),160.,1),((850,360),(890,230),190.,1))))
    def nah(b): b.push(-520,-120,2.0);ice(b,maul=.45);b.pop()
    z(nah);z(lambda b:(b.push(-440,-110,1.9),ice(b,auge='traurig',warm=.6,schnee=.2,tropf=5),b.pop()));z(lambda b:(b.c.save(),neig(b,.55,1.35),ice(b,kopf=-4.,maul=.2,beine=(((380,800),(330,860)),((610,846),(640,960)))),b.c.restore()))
    cv2.imwrite('/tmp/ice.jpg',np.vstack([np.hstack(L[:3]),np.hstack(L[3:])])[...,::-1],[1,93])
