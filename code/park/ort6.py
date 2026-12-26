"""ort6.py: an evening indoors, and what it's like inside the game. python3 ort6.py stube|plan|feld|feldv|haus -> /home/claude/test/<name>.npy
On the board everything's cardboard, and beyond the edge of the board there's still the living room, only a lot bigger"""
from ort5 import *
ROT,BLAU,GELB,GRUEN=('#D9705E','#C75F50','#E48774'),('#7AA4C6','#6690B4','#92B6D2'),('#EBC665','#DDB24C','#F2D688'),('#8DB678','#7AA366','#A2C690');FARB=(ROT,BLAU,GELB,GRUEN);PAPP=('#F3E8CC','#EADBB6','#F8F0DA')
def feld_pos(i):
    """where square i is on the board, seen from above. 26 of them"""
    if i<8: return (300+i*200,980)
    if i==8: return (1700,790)
    if i<17: return (1700-(i-9)*200,600)
    if i==17: return (300,410)
    return (300+(i-18)*200,220)
def felder(b,L,farbe,st=1.,w=2.6,tinte='#4B3829'):
    for k in range(4): P=[p for i,p in enumerate(L) if farbe(i)==k];P and (b.frei(P),b.lasur(P,FARB[k],st,rand=.35,fleck=.22,wolke=200))
    b.feder([zu(p) for p in L],w,tinte,.88)
def zimmer_gross(b,W,H,y,lampe,seed=5):
    """the room, when one's two centimetres tall. y: where the board ends"""
    P=[A((-20,-20),(W+20,-20),(W+20,y),(-20,y))];b.lasur(P,('#8C7A8E','#7A6A82','#9C8A98'),1.15,fleck=.22,wolke=420,rand=0,gr=.12,verlauf=(0,0,0,y,1.3,.8));lx,ly,r=lampe
    # the sofa, far away and enormous
    S=[bogen([(lx-1500,y,0),(lx-1520,y-250),(lx-1440,y-330),(lx-1340,y-250),(lx-1320,y-360),(lx-1180,y-430),(lx-700,y-440),(lx-420,y-420),(lx-340,y-330),(lx-330,y-240),(lx-240,y-320),(lx-150,y-240),(lx-160,y,0)],zu=True)];b.lasur(S,('#6E5C76','#62516A'),.9,fleck=.2,wolke=260,rand=.2,zitter=4);b.feder([bogen([(lx-1330,y-250),(lx-1324,y-60)]),bogen([(lx-330,y-240),(lx-334,y-60)]),bogen([(lx-1300,y-120),(lx-830,y-136),(lx-360,y-120)]),bogen([(lx-830,y-430),(lx-826,y-140)])],2.4,'#453A52',.5)
    # the lamp's the sun here
    M=b.maske([ei(lx,ly+60,r*2.6,r*2.2,3,.05)],8,r*.55);b.heben(None,.42,M=M);M=b.maske([ei(lx,ly+40,r*1.5,r*1.4,4,.05)],6,r*.3);b.heben(None,.5,M=M);D=[bogen([(lx-r*.45,ly-r*.7,0),(lx+r*.45,ly-r*.7,0),(lx+r*.95,ly+r*.42,0),(lx,ly+r*.52),(lx-r*.95,ly+r*.42,0)],zu=True)];b.frei(D,1);b.lasur(D,('#F6DC8C','#F0CC68','#FBEBB4'),.95,rand=.35);b.feder([zu(D[0]),bogen([(lx-r*.2,ly-r*.66),(lx-r*.42,ly+r*.46)]),bogen([(lx+r*.2,ly-r*.66),(lx+r*.42,ly+r*.46)])],2.6,'#7A5C34',.8);b.feder([A((lx,ly+r*.52),(lx+3,y))],7.,'#5B4A44',.7)
def stube(W=2500,H=1250,seed=101):
    """it's raining, so they stay in"""
    b=Blatt(W,H,seed);T='#43301F';r=random.Random(4);P=[A((-20,-20),(W+20,-20),(W+20,860),(-20,860))];b.lasur(P,('#E9CE97','#DDBC7E','#F1DDB2'),1.,fleck=.16,wolke=300,rand=0,gr=.11,verlauf=(0,0,0,860,1.18,.9))
    for x in range(30,W,104): m=[A((x,-20),(x+40,-20),(x+40,650),(x,650))];b.lasur(m,('#D9B777',),.32,rand=.1,zitter=1.5)
    U=[A((-20,650),(W+20,648),(W+20,862),(-20,862))];b.frei(U,1);b.lasur(U,('#7F8F78','#6E7F69','#90A088'),1.,fleck=.2,wolke=200,rand=.3);b.feder([A((-20,650),(W+20,648)),A((-20,672),(W+20,670)),A((-20,836),(W+20,835))]+[A((x,672),(x+1,836)) for x in range(20,W,150)],2.4,T,.8,luecken=.03)
    F=[A((-20,860),(W+20,859),(W+20,H+20),(-20,H+20))];b.frei(F,1);b.lasur(F,('#B98A66','#A87955','#C99E7C'),1.02,fleck=.2,wolke=240,rand=.25,gr=.14);b.feder([A((-20,860),(W+20,859))]+[A((-20,860+k),(W+20,859+k)) for k in(46,110,200,310)]+[A((x,860+k0),(x-20,860+k1)) for x,k0,k1 in((240,46,110),(900,0,46),(1500,110,200),(2100,46,110),(520,110,200),(1240,200,310),(2300,200,310),(1800,0,46))],2.5,T,.78)
    K=[ei(1210,1050,900,150,6,.02,20)];b.frei(K,1);b.lasur(K,('#B4646A','#A3565E','#C27A7E'),1.,rand=.4,fleck=.22);b.feder([zu(K[0]),zu(ei(1210,1050,840,128,6,.02,20)),zu(ei(1210,1050,800,116,6,.02,20))],2.3,'#4B2A2E',.8)
    # the window. it's dark out, and wet
    f=A((660,190),(1120,187),(1122,560),(658,562));tafel(b,f,('#8E6A4C','#7E5C40'),1.,2.8,T)
    for x0,x1 in((686,882),(898,1096)): g=A((x0,214),(x1,213),(x1,536),(x0,537));b.frei([g]);b.lasur([g],('#5E6E94','#4F5F86','#6E7EA2'),1.1,rand=.3,fleck=.3);b.feder([bogen([(x,y),(x-9,y+l*.5),(x-14,y+l)]) for x,y,l in((r.uniform(x0+20,x1-6),r.uniform(220,470),r.uniform(26,60)) for _ in range(17))],2.1,'#E2E8F2',.75);b.feder([zu(g)],2.5,T,.86)
    tafel(b,A((636,556),(1146,554),(1148,586),(634,588)),('#9A7455',),1.,2.7,T)
    for sg,x in((1,600),(-1,1184)): V=bogen([(x,160,0),(x+sg*150,158,0),(x+sg*128,300),(x+sg*70,430),(x+sg*96,560),(x+sg*90,640,0),(x-sg*4,642,0)],zu=True);b.frei([V]);b.lasur([V],('#B9685E','#A6574E','#C87E72'),1.,rand=.35,fleck=.25);b.feder([zu(V)]+[bogen([(x+sg*k,160),(x+sg*k*.8,330),(x+sg*(k*.4+6),450),(x+sg*k*.62,638)]) for k in(36,76,116)],2.4,'#5A2A26',.82)
    b.feder([A((560,152),(1226,150)),A((560,164),(1226,162))],3.,T,.9)
    # the shelf. they've got all of them
    s=A((1660,150),(2290,147),(2292,860),(1658,862));tafel(b,s,('#A27C58','#917048'),1.,2.9,T);bretter=[330,506,682]
    for y0,y1 in((172,322),(344,498),(520,674),(696,846)): g=A((1682,y0),(2268,y0-1),(2269,y1),(1681,y1));b.frei([g]);b.lasur([g],('#6E533C','#5E4632'),1.05,rand=.3);b.feder([zu(g)],2.4,T,.86)
    R=random.Random(8);PA=[ROT,BLAU,GELB,GRUEN,('#B08AA8','#9C7696'),('#E2A06A','#D08E58'),('#8FB4B0','#7CA29E')]
    for j,(y1,voll) in enumerate(((322,1.),(498,.62),(674,1.),(846,1.))):
        x=1690;n=0
        while x<1682+560*voll:
            hoch=R.random()<.45;w=R.uniform(26,44) if hoch else R.uniform(130,176);h=R.uniform(100,138) if hoch else 0
            if hoch: L=[(x,y1-h,x+w,y1)]
            else: L=[];yy=y1;[(L.append((x+R.uniform(-3,6),yy-hh,x+w+R.uniform(-6,3),yy))) or (yy:=yy-hh-1) for hh in [R.uniform(26,40) for _ in range(R.choice((2,3,3)))]]
            if x+w>2262: break
            for q in L: P=rechteck(*q);c_=PA[(n+j*2)%len(PA)];n+=1;b.frei([P]);b.lasur([P],c_,1.,rand=.35,fleck=.22);b.feder([zu(P)],2.2,T,.86);mx,my=(q[0]+q[2])/2,(q[1]+q[3])/2;rr=min(q[2]-q[0],q[3]-q[1])*.26;z=ei(mx,my,rr,rr,n,.05);b.frei([z]);b.lasur([z],PA[(n+3)%len(PA)],.9,rand=.3);b.feder([zu(z)],1.8,T,.8)
            x+=w+R.uniform(3,10)
    # the lamp
    lx,ly=1440,330;M=b.maske([ei(lx,ly+20,250,220,3,.05)],8,60);b.heben(None,.45,M=M);b.feder([A((lx-3,ly+60),(lx-2,1000)),A((lx+5,ly+60),(lx+6,1000))],3.6,T,.9);S=[bogen([(lx-60,1016,0),(lx-40,992),(lx+44,992),(lx+64,1016,0),(lx,1026)],zu=True)];b.frei(S);b.lasur(S,('#7A5C44',),1.,rand=.3);b.feder([zu(S[0])],2.6,T,.9);D=[bogen([(lx-52,ly-110,0),(lx+52,ly-112,0),(lx+118,ly+62,0),(lx,ly+76),(lx-118,ly+62,0)],zu=True)];b.frei(D);b.lasur(D,('#F8E29A','#F2D27A','#FCEFC2'),.95,rand=.3);b.feder([zu(D[0]),bogen([(lx-22,ly-110),(lx-50,ly+72)]),bogen([(lx+22,ly-111),(lx+50,ly+72)])],2.6,T,.86)
    # and a picture
    f=A((270,240),(470,238),(471,470),(269,472));tafel(b,f,('#B98A5A','#A87848'),1.,2.7,T);g=A((292,262),(448,261),(449,448),(291,449));b.frei([g]);b.lasur([g],('#C9DDE2','#B4CDD6'),.8,rand=.3);h=[bogen([(291,400,0),(350,372),(400,392),(449,366,0),(449,448,0),(291,449,0)],zu=True)];b.lasur(h,GRUEN,.95,rand=.3);b.feder([zu(g),bogen([(291,400),(350,372),(400,392),(449,366)])],2.2,T,.85)
    for x,w in((760,260),(1640,240)): M=b.maske([ei(x,1120,w,20,int(x))],6,8);b.lasur(None,('#8A5A46',),.5,M=M,rand=0)
    return b.fertig(.024)
def plan(W=2300,H=1300,seed=102):
    """from above"""
    b=Blatt(W,H,seed);T='#4B3829';P=[A((-20,-20),(W+20,-20),(W+20,H+20),(-20,H+20))];b.lasur(P,('#A87B58','#97694A','#B88D6A'),1.1,fleck=.22,wolke=300,rand=0,gr=.14);b.feder([bogen([(-20,y),(W*.5,y+R_),(W+20,y-4)]) for y,R_ in((90,6),(330,-8),(620,5),(900,-6),(1180,8))],2.4,T,.5)
    M=b.maske([A((140,90),(2210,90),(2210,1160),(140,1160))],2,14);b.lasur(None,('#5E4032',),.55,M=M,rand=0);B_=[A((110,56),(2170,52),(2174,1128),(106,1132))];b.frei(B_,1);b.lasur(B_,PAPP,.95,fleck=.14,wolke=320,rand=.3);b.feder([zu(B_[0]),zu(A((134,80),(2146,76),(2150,1104),(130,1108))),A((1140,54),(1142,1130))],2.6,T,.85)
    Q=[(lambda p:A((p[0]-88,p[1]-84),(p[0]+88,p[1]-86),(p[0]+89,p[1]+84),(p[0]-88,p[1]+86)))(feld_pos(i)) for i in range(26)];felder(b,Q,lambda i:i%4)
    # the ladder, and the house
    x0,y0,x1,y1=1300,900,1420,680;f=lambda u,v:(x0+(x1-x0)*u-v*.88,y0+(y1-y0)*u-v*.48);L=[band([f(0,sg),f(1,sg)],[6,6]) for sg in(-30,30)]+[band([f(u,-30),f(u,30)],[5,5]) for u in(.14,.34,.54,.74,.92)];b.frei(L);b.lasur(L,('#C98F5A',),1.,rand=.3);b.feder([zu(l) for l in L],2.2,T,.88)
    hx,hy=1960,220;h=[A((hx-90,hy-20),(hx+90,hy-22),(hx+90,hy+96),(hx-90,hy+97))];b.frei(h);b.lasur(h,('#F2D9A6','#E8C98C'),1.,rand=.3);d=[A((hx-116,hy-16),(hx,hy-116),(hx+116,hy-18))];b.frei(d);b.lasur(d,ROT,1.,rand=.3);t=[A((hx-28,hy+22),(hx+28,hy+22),(hx+28,hy+96),(hx-28,hy+96))];b.frei(t);b.lasur(t,BLAU,1.,rand=.3);b.feder([zu(h[0]),zu(d[0]),zu(t[0]),zu(ei(hx+14,hy+60,4,4,1,.0))],2.7,T,.9)
    return b.fertig(.024)
def feld(W=5200,H=1440,seed=103):
    """on it"""
    b=Blatt(W,H,seed);T='#4B3829';zimmer_gross(b,W,H,700,(3500,250,150));P=[A((-20,700),(W+20,696),(W+20,H+20),(-20,H+20))];b.frei(P,1);b.lasur(P,PAPP,1.,fleck=.14,wolke=380,rand=.2,verlauf=(0,700,0,1300,1.2,.9));b.feder([A((-20,700),(W+20,696)),A((-20,712),(W+20,708))],2.7,T,.85)
    vx=2600;q=lambda x,y:(vx+(x-vx)*(.84+.16*(y-700)/600.),y);L=[]
    for j in range(-12,13): L.append(A(q(vx+j*300,768),q(vx+(j+1)*300,768),q(vx+(j+1)*300,820),q(vx+j*300,820)))
    L=[p for p in L if p[:,0].max()>-20 and p[:,0].min()<W+20];felder(b,L,lambda i:(i*3+1)%4,.7,1.8,'#7A6650');L=[]
    for j in range(-8,9): L.append(A(q(vx+j*430,900),q(vx+(j+1)*430,900),q(vx+(j+1)*430,1210),q(vx+j*430,1210)))
    L=[p for p in L if p[:,0].max()>-20 and p[:,0].min()<W+20];felder(b,L,lambda i:i%4,1.,2.9);R=random.Random(3);b.feder([bogen([(x,y),(x+w*.5,y-3),(x+w,y+2)]) for x,y,w in((R.uniform(0,W),R.choice((740,850,872,1240,1270)),R.uniform(60,200)) for _ in range(46))],1.7,'#B9A67E',.6);return b.fertig(.024)
def feldv(W=2100,H=1220,seed=104):
    """along it"""
    b=Blatt(W,H,seed);T='#4B3829';vx,vy=1050,410;zimmer_gross(b,W,H,vy+30,(1580,170,80));P=[A((-20,vy+30),(W+20,vy+28),(W+20,H+20),(-20,H+20))];b.frei(P,1);b.lasur(P,PAPP,1.,fleck=.14,wolke=300,rand=.2,verlauf=(0,vy,0,H,1.25,.9));b.feder([A((-20,vy+30),(W+20,vy+28))],2.6,T,.85)
    Y=[H+120,980,820,706,628,574,536,508,488,472,460,452];X=lambda y,sg:vx+sg*(y-vy)*1.02;L=[A((X(b_,-1),b_),(X(b_,1),b_),(X(a,1),a),(X(a,-1),a)) for a,b_ in zip(Y,Y[1:])];felder(b,L,lambda i:i%4,1.,2.7);b.feder([A((X(y0,sg)+sg*(y0-vy)*k,y0),(X(y1,sg)+sg*(y1-vy)*k,y1)) for sg in(-1,1) for k,y0,y1 in((.5,H+20,470),(1.1,900,464))],1.8,'#B9A67E',.6);return b.fertig(.024)
def haus(W=3000,H=2300,seed=105):
    """where one wants to get to, and where one doesn't want to fall"""
    b=Blatt(W,H,seed);T='#4B3829';P=[A((-20,-20),(W+20,-20),(W+20,H+20),(-20,H+20))];zimmer_gross(b,W,H,980,(2420,300,150));U=[A((1300,900),(W+20,900),(W+20,H+20),(1300,H+20))];b.frei(U,0);b.lasur(U,('#6E5E78','#5C4E68','#7E6E86'),1.25,fleck=.22,wolke=420,rand=0,gr=.12,verlauf=(0,900,0,H,.8,1.7))
    K=[bogen([(-20,1000,0),(1640,996,0),(1652,1010,0),(1640,1040),(1650,1400),(1636,1800),(1648,H+20,0),(-20,H+20,0)],zu=True)];b.frei(K,1);b.lasur(K,('#D9C29A','#CDB286','#E4D2B0'),1.05,fleck=.16,wolke=260,rand=.35,verlauf=(0,1000,0,H,.85,1.3));b.feder([zu(K[0])]+[bogen([(-20,y),(800,y+7*sin(y)),(1646,y-3)]) for y in range(1070,H,62)],2.5,T,.72,luecken=.05);S=[A((-20,900),(1560,896),(1644,1000),(-20,1004))];b.frei(S,1);b.lasur(S,PAPP,1.,rand=.25);b.feder([zu(S[0])],2.8,T,.9)
    L=[A((x0,924),(x0+240,922),(x0+262,986),(x0+4,988)) for x0 in(620,876,1132)];felder(b,L,lambda i:(i+1)%4,1.,2.5)
    hx=330;h=[A((hx-250,420),(hx+250,418),(hx+251,962),(hx-251,964))];b.frei(h,1);b.lasur(h,('#F2D9A6','#E8C98C','#F8E8C4'),1.,fleck=.15,wolke=200,rand=.35);d=[A((hx-320,432),(hx,150),(hx+322,430))];s_=A((hx+130,190),(hx+200,189),(hx+200,340),(hx+130,300));tafel(b,s_,ROT,1.05,2.7,T);b.frei(d,1);b.lasur(d,ROT,1.,rand=.35);t=[A((hx-20,600),(hx+170,599),(hx+171,962),(hx-21,962))];b.frei(t);b.lasur(t,('#4E5C88','#445280'),1.,rand=.3);g=[A((hx-200,560),(hx-80,559),(hx-80,700),(hx-200,701))];b.frei(g);b.lasur(g,('#F8E29A','#F2D27A'),.95,rand=.3);b.feder([zu(h[0]),zu(d[0]),zu(t[0]),zu(g[0]),A((hx-140,560),(hx-140,700)),A((hx-200,630),(hx-80,630))]+[bogen([(hx-320+k*.95+20,432-k*.84),(hx,440-k*.84),(hx+322-k*.95-20,431-k*.84)]) for k in(50,100,150,200)],2.8,T,.88);return b.fertig(.024)
if __name__=='__main__':
    for n in sys.argv[1:]: t=time.time();im=globals()[n]();np.save(OUT+n+'.npy',im);cv2.imwrite(f'/tmp/{n}.jpg',cv2.resize(im,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA)[...,::-1]);print(n,im.shape,round(time.time()-t,1),flush=True)
