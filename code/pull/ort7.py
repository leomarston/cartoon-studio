"""ort7.py: a harbour that's all sand and mauve, so that red and blue belong to somebody. python3 ort7.py -> /tmp/ort7.jpg"""
from wer7 import *
from weit5 import bahn,ruckeln,striche5,flach
import weit5
H7=('#8D89A5','#AF9DA9','#CFB29F','#E8CC9C','#F5E3B0');M7=('#B4BC9C','#93A590','#748A80');PL,PLD,PLL='#B99B72','#8D7253','#D2B78C';ZI,ZID='#A98573','#7F6156'
def fi(c,S,t,z=1.,**k): return S.draw(c,t,**{'wisch':0.,'lw':3.7/(max(.05,float(S.sc(t)))*z)**.86,**k})
def himmel7(c,t,hz=700,v=0.,sonne=(1180,560,96)):
    G=Pic(c);G.fill(R4(-1200,-1400,4600,3400),H7[0]);[pinsel(c,-1200,hz*k,3400,1700,H7[i+1],i+3) for i,k in enumerate((.20,.42,.64,.84))];sonne and G.fill(ell(sonne[0],sonne[1],sonne[2],sonne[2]),'#FFF6D6')
    [wolke(c,((x-t*v*k+500)%3000)-600,y,w,h,'#F6E2B8',.9,s) for x,y,w,h,s,k in((120,150,420,44,2,1.),(900,90,300,34,5,.7),(1500,240,520,46,8,1.2),(2300,170,340,40,3,.9),(500,330,380,28,6,.8))]
def meer7(c,t,hz=700,sx=1180):
    G=Pic(c);[G.fill(R4(-1200,hz+d,4600,1800),cl) for d,cl in zip((0,60,170),M7)];[G.line([(x,y),(x+l,y+2)],3.6,'#FBEFC8',(.2,.2),.9,sm=False) for i in range(22) for y in(hz+10+i*13,) for l in(50+i*5,) for x in(sx-l/2+34*sin(i*2.1+t*.09)*(1+i*.09),)];[G.line([(x,y),(x+l,y+2)],3.,'#D9DBB8',(.2,.2),.6,sm=False) for i in range(26) for y in(hz+18+((i*i*53)%330),) for l in(44+(y-hz)*.25,) for x in(((i*317+t*.8)%2600)-400,)]
def leuchtturm(c,x,y,s=1.,lw=3.4,an=0.,oben=1):
    c.save();c.translate(x,y);c.scale(s,s);G=P5(c,lw/s**.7);G.group([(blob([(-190,60,0),(-150,-6),(-60,-30),(60,-34),(170,-4),(210,60,0)]),'#857A84')],[(blob([(-230,80,0),(-190,-20,0),(-30,-60,0),(-60,80,0)]),'#665C68')]);G.group([(poly([(-62,-20),(-40,-420),(40,-420),(62,-20)]),'#EFE4C6')],[(poly([(-70,-10),(-50,-430),(-14,-430),(-22,-10)]),'#C9BB98')]+[(poly([(-80,v),(80,v+8),(80,v+66),(-80,v+58)]),'#8F9270') for v in(-150,-300)])
    if oben: G.group([(rrect(-62,-440,124,26,6),EI)]);G.group([(R4(-34,-516,68,78),'#F7E6A8')],[(R4(-40,-520,20,90),'#D9BE78')]);[G.line([(u,-516),(u,-440)],3.2,sm=False) for u in(-10,14)];G.group([(blob([(-48,-512,0),(-30,-552),(0,-572),(30,-552),(48,-512,0)]),EID)]);G.group([(ell(0,-580,8,8),EI)])
    c.restore()
def gitter(G,a,b,w0,w1,cl,n=8,lw=5.):
    """a girder, as cranes have them"""
    a,b=np.array(a,float),np.array(b,float);d=b-a;l=hypot(*d);e=d/l;q=np.array([-e[1],e[0]]);A=[a+d*i/n+q*lerp(w0,w1,i/n) for i in range(n+1)];B=[a+d*i/n-q*lerp(w0,w1,i/n) for i in range(n+1)];[G.line([tuple(p),tuple(o)],lw,cl,(1,1),sm=False) for p,o in((A[0],A[-1]),(B[0],B[-1]))];[G.line([tuple((A if i%2 else B)[i]),tuple((B if i%2 else A)[i+1])],lw*.6,cl,(1,1),sm=False) for i in range(n)]
def kran7(c,x,y,s=1.,cl='#5D5564',haken=None,t=0):
    """the one that's asleep hangs here"""
    c.save();c.translate(x,y);c.scale(s,s);G=Pic(c);gitter(G,(0,0),(0,-760),54,40,cl,9,9.);gitter(G,(-260,-760),(620,-800),30,16,cl,10,8.);G.line([(0,-940),(-260,-775)],5.,cl,(1,1),sm=False);G.line([(0,-940),(600,-806)],5.,cl,(1,1),sm=False);gitter(G,(0,-760),(0,-950),34,6,cl,3,7.);G.fill(R4(-300,-770,110,90),cl);G.fill(rrect(20,-750,90,96,8),cl);G.fill(R4(56,-734,44,44),'#F2DA9C');c.restore()
def halde(c,x,y,w,h,t=0,cl='#6F6474',seed=4,n=16,stk=1):
    """everything the town didn't want any more"""
    G=P5(c,3.);R=random.Random(seed);G.fill(blob([(x-w,y+60,0),(x-w*.8,y-h*.3),(x-w*.45,y-h*.72),(x-w*.1,y-h),(x+w*.3,y-h*.82),(x+w*.7,y-h*.4),(x+w,y+60,0)]),cl)
    if stk:
        N_=('fass','reifen','kiste','wasch','rohr','motor','eimer','kuehl','rad','topf','wanne','auto')
        for i in range(n): u=R.uniform(-.86,.86);v=R.uniform(0,1);yy=y+20-(1-abs(u)**1.4)*h*.86*v;teil(c,N_[(i*5+seed)%12],x+u*w,yy,R.uniform(-.8,.8),.62)
def bretter(c,y=880,x0=-400,x1=2400,h=60,cl=(PL,PLD,PLL)):
    """what one's standing on"""
    G=P5(c,3.);G.fill(poly([(x0,y),(x1,y),(x1,y+400),(x0,y+400)]),cl[0]);G.fill(poly([(x0,y+130),(x1,y+130),(x1,y+400),(x0,y+400)]),cl[1]);n=int((x1-x0)/118);[G.line([(960+(x0+i*118-960)*.94,y),(960+(x0+i*118-960)*1.06,y+130)],2.6,TI,(1,1),.55,sm=False) for i in range(n+1)];G.line([(x0,y),(x1,y)],3.2,sm=False,taper=(1,1));G.line([(x0,y+130),(x1,y+130)],3.6,sm=False,taper=(1,1));[G.fill(poly([(x0+i*236,y+6),(x0+i*236+60,y+6),(x0+i*236+66,y+60),(x0+i*236+2,y+60)]),cl[2],.45) for i in range(1,int((x1-x0)/236),2)]
def bank7(c,x=960.,y=930.,a=0.,s=1.,lw=3.4,L=430.):
    """iron. that's going to matter"""
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);G=P5(c,lw);[G.group([(tube([(u-26,0),(u-10,-60),(u+4,-118)],[7,6,7]),EID)]) for u in(-L*.78,L*.78)];[G.group([(tube([(u+30,0),(u+18,-60),(u+10,-118),(u-2,-200),(u-10,-262)],[7,6,7,6,6]),EI)]) for u in(-L*.78,L*.78)];[G.group([(rrect(-L,v,2*L,20,6),EI)],[(R4(-L-10,v+11,2*L+20,20),EID)]) for v in(-262,-222)];G.group([(rrect(-L-10,-128,2*L+20,22,7),EIL)],[(R4(-L-20,-117,2*L+40,20),EI)]);c.restore()
def pflock(c,x,y,s=1.,ring=0.,t=0,lw=3.4):
    """one's supposed to hit it"""
    c.save();c.translate(x,y);c.scale(s,s);G=P5(c,lw/s**.8);G.group([(poly([(-34,0),(34,0),(26,-16),(-26,-16)]),EID)]);G.group([(poly([(-6,-14),(6,-14),(5,-128),(-5,-128)]),EIL)],[(R4(-10,-130,8,120),EI)]);G.group([(ell(0,-130,9,9),EIL)]);c.restore()
def steg(c,t,kran=1,huf_=None,bank=1,pfl=1,turm=1,hal=1,pap=0,sx=1180,vorne=1):
    """the end of the pier"""
    himmel7(c,t,v=.25,sonne=(sx,560,96));meer7(c,t,sx=sx);turm and leuchtturm(c,1640,760,.86);G=P5(c,3.)
    if hal: pinsel(c,-900,700,1130,900,'#8A7D86',4);halde(c,120,760,470,330,t,n=30)
    if kran: kran7(c,-20,790,.86)
    if huf_ is not None: q=dict(huf_);x,y=q.pop('xy',(486,360));ket=q.pop('kette',1);ket and G.line([(486,110),(x,y-10)],6.,'#3E3946',(1,1),sm=False);huf(c,x,y,q.pop('s',.62),q.pop('a',0.),t,**q)
    bretter(c,868);[(G.group([(R4(x,820,34,64),PLD)]),G.group([(rrect(x-6,806,46,20,5),PL)])) for x in(-60,300,1520,1890)];pfl and pflock(c,1500,960,1.);bank and bank7(c,960,940);pap and papier(c,.42)
def lampe7(c,x,y,s=1.,lw=3.4,b=0.):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(b);G=P5(c,lw);G.group([(tube([(0,0),(0,-240),(0,-470),(30,-520),(84,-526)],[11,8,7,7,7]),EID)]);G.group([(R4(-20,-26,40,26),EI)]);G.group([(blob([(66,-520,0),(84,-546),(126,-546),(142,-514,0)]),EI)]);G.group([(blob([(76,-514,0),(132,-514,0),(118,-494),(90,-494)]),'#F9EBB4')]);c.restore()
def haus7(c,x,y,w,h,i,lw=3.):
    """warehouses. nobody's in"""
    G=P5(c,lw);a,b=(('#B4917C','#8C6C5E'),('#A79A8C','#7F7368'),('#C2A586','#977D66'),('#9C8A92','#75656E'))[i%4];d=(0,60,0,90)[i%4];G.group([(poly([(x,y),(x,y-h),(x+w*.5,y-h-d),(x+w,y-h),(x+w,y)]),a)],[(poly([(x-10,y),(x-10,y-h-100),(x+w*.16,y-h-100),(x+w*.16,y)]),b),(R4(x-10,y-h*.12,w+20,h*.2),b)]);n=max(2,int(w/120))
    for k in range(n):
        for v in range(max(1,int(h/190))):
            u=x+w*.2+k*(w*.76/n);o=y-h+44+v*170;an=(i*7+k*3+v*5)%5==0;G.group([(blob([(u,o+96,0),(u,o+20),(u+27,o),(u+54,o+20),(u+54,o+96,0)]),'#F4DFA0' if an else '#6E6370')],lw=lw*.9);G.line([(u+27,o+2),(u+27,o+96)],2.4,sm=False);G.line([(u,o+52),(u+54,o+52)],2.4,sm=False)
def kai7(c,X,t,vorne=1):
    """past the warehouses, and fast"""
    himmel7(c,t,560,sonne=(1500,470,84));G=P5(c,3.);[(gitter(G,(x,640),(x,250),20,14,'#A3919C',7,5.),gitter(G,(x-120,250),(x+260,226),12,7,'#A3919C',7,4.)) for i in range(4) for x in(((i*760-X*.07)%3040)-500,)];pinsel(c,-1500-(X*.12)%800,560,4300,900,'#A3919C',5)
    for i in range(7): W=560;x=((i*W-X*.42)%(7*W))-900;haus7(c,x,800,W-46-(i%3)*40,300+(i*97)%170,i)
    G.fill(R4(-300,796,2700,30),'#75656E');G.fill(R4(-300,820,2700,500),'#B7A78C');G.fill(R4(-300,900,2700,400),'#9A8A73');[G.fill(poly([(x,820),(x+90,820),(x+60,900),(x-34,900)]),'#C9BA9C',.6) for i in range(8) for x in(((i*420-X)%3360)-500,)]
    for i in range(3): lampe7(c,((i*1120-X)%3360)-500,858,.92)
    G.fill(R4(-300,968,2700,16),'#5D5A5E');G.fill(R4(-300,968,2700,6),'#D9D3C2');[G.fill(R4(x,984,60,20),'#6E5C4E') for i in range(22) for x in(((i*150-X)%3300)-400,)]
def wagen7(c,x,y,s,t,L=900.,dach=1,lw=3.4,kipp=0.):
    """a goods tram. iron all round. x: its left end, y: the rail"""
    c.save();c.translate(x,y);c.scale(s,s);c.translate(L*.8,0);c.rotate(kipp);c.translate(-L*.8,0);G=P5(c,lw);[(G.group([(ell(u,-40,42,42),'#3B383F')]),G.group([(ell(u,-40,18,18),GR7)]),G.line([polar((u,-40),t*.8,8),polar((u,-40),t*.8,36)],4.,GR7,sm=False)) for u in(150,L-150)];G.group([(rrect(-10,-122,L+20,62,8),EI)],[(R4(-20,-92,L+40,50),EID)]);[G.group([(ell(u,-104,6,6),EIL)],lw=2.) for u in range(20,int(L),80)]
    G.group([(rrect(0,-330,L,214,10),OL)],[(R4(-10,-190,L+20,90),OLD),(R4(-10,-340,46,240),OLD)]);[G.line([(u,-324),(u,-124)],4.,OLD,(1,1),sm=False) for u in range(110,int(L),110)];G.group([(rrect(-24,-354,L+48,34,8),EIL)],[(R4(-40,-336,L+80,30),EI)]);G.group([(rrect(L*.36,-296,L*.28,150,6),'#6E6370')]);[G.line([(L*.36+k*44,-292),(L*.36+k*44,-150)],3.,sm=False) for k in(1,2,3,4,5)];c.restore()
def hof7(c,t,schiff=1,pap=0,tief=0):
    """behind the wharf. plenty of room"""
    himmel7(c,t,600,v=.25,sonne=(980,450,120));G=P5(c,3.)
    if schiff: G.group([(blob([(1330,760,0),(1240,420),(1130,190,0),(2500,130,0),(2500,760,0)]),'#8D7F8C')],[(blob([(1330,770,0),(1300,560),(1500,560),(2500,600,0),(2500,770,0)]),'#6B5E6C'),(blob([(1100,180,0),(1190,186,0),(1330,480),(1420,770,0),(1320,770,0),(1230,420)]),'#A99AA4')]);G.group([(ell(1400,300,26,26),EID)]);G.line([(1400,300),(1392,520),(1410,700)],9.,EID,sm=True)
    [gitter(G,(x,760),(x,y),24,16,'#9A8993',8,5.) for x,y in((120,120),(700,260))];gitter(G,(-60,120),(520,90),16,8,'#9A8993',9,4.);pinsel(c,-900,690,3700,900,'#A08E92',9)
    for x,y,w,h,k in((-120,770,330,130,0),(-120,640,330,130,2),(230,770,300,130,1),(1560,775,330,130,3),(1900,775,330,130,0),(1640,645,330,130,1)):
        a,b=((GR7,GR7D),(BG,BGD),(OL,OLD),(MV,MVD))[k];G.group([(R4(x,y-h,w,h),a)],[(R4(x-5,y-h-5,36,h+10),b),(R4(x-5,y-26,w+10,30),b)]);[G.line([(x+u,y-h+10),(x+u,y-10)],3.,b,(1,1),sm=False) for u in range(50,w-10,26)]
    G.fill(R4(-900,760,3800,900),'#BCA98A');pinsel(c,-900,850,3800,900,'#A7946F' if 0 else '#A89778',13);[G.fill(ell(x,y,w,9),'#8F7F66',.6) for x,y,w in((300,880,170),(1200,840,130),(1600,960,220),(760,990,190))];pap and papier(c,.42)
def staub7(c,x,y,d,n=9,r=60.,cl='#E3D2AC',w=90.,L=22.):
    """dust. no two of them alike"""
    if 0<=d<L:
        G=P5(c,2.4);u=d/L;R=random.Random(n*7+int(r))
        for i in range(n): a=R.uniform(.55,1.45);v=(i-(n-1)/2.)+R.uniform(-.5,.5);h=R.uniform(.2,1.5);k=max(0.,1-u*(.8+.45*R.random()))**.6;k>.05 and G.group([(ell(x+v*w*(.45+1.*u**.5),y-14-52*u*h-R.uniform(0,16),r*a*(.5+.6*u)*k,r*a*(.40+.5*u)*k),cl)],lw=2.6*(1-u)+.4)
if __name__=='__main__':
    R=[]
    def r(go): R.append(cv2.resize(np.ascontiguousarray(board(lambda c:(go(c),papier(c,.42)))),(960,540),interpolation=3))
    def z(c,x,y,s,w,f=1,t=5,**k): c.save();c.translate(x,y);c.scale(s*f,s);kind(c,{**po(w,**k),'wer':w,'lw':3.6/s**.8},t);c.restore()
    SI=dict(hy=-134.,ll=(8,88),lr=(4,84))
    def go(c): steg(c,5,huf_=dict());z(c,620,945,1.12,0,-1,le=6,kr=10,al=(120,100),ar=(80,60),cu=-1.,an=.6,**SI);z(c,1300,945,1.12,1,1,le=4,al=(120,100),ar=(60,60),cu=-1.,an=.6,**SI);moewe(c,960,1010,1.)
    r(go)
    def go(c): kai7(c,300,3);wagen7(c,1000,975,1.05,3);riese(c,330,985,.95,3,roll=1.,ra=.6,lo=(.2,.2),za=1.,an=.6)
    r(go)
    def go(c): hof7(c,3);riese(c,1250,960,.98,3,lo=(.2,.2),M=.6,an=.6);z(c,420,960,.8,0);z(c,580,960,.8,1)
    r(go)
    def go(c): himmel7(c,3);meer7(c,3);leuchtturm(c,1200,900,1.6);huf(c,700,300,1.,20);lampe7(c,300,900);pflock(c,500,900,2.);halde(c,1700,900,300,300)
    r(go);cv2.imwrite('/tmp/ort7.jpg',np.vstack([np.hstack(R[i:i+2]) for i in range(0,4,2)]),[1,92])
