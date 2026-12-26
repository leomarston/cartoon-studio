"""haus.py: an old house. five landings, a flight of stairs between them, a well in the middle, and outside it rains. python3 haus.py -> /tmp/haus.jpg
FY: the floor, KX,KY: the button on every landing, TR: where the stairs begin, ST: how a step is"""
from wer import *
FY=930;KX,KY=1290.,560.;TR=1560.;ST=(76.,52.);NS=13;BW_=2760
WAND=(('#E2B65E','#C8923E','#9A4A38'),('#D9865A','#B8603E','#5E3A56'),('#86B08A','#5E8E72','#8A4A38'),('#C96A6A','#A04A58','#3E4A6E'),('#9A86C4','#7462A4','#8A5638'))
def treppe(G,x,y,n,L,cl='#A8653E',cd='#6E3A2E',gel=True,rand=None):
    """steps up to the right, a string at their side, a banister"""
    dx,dy=ST;P=[(x,y)]
    for i in range(n): P+=[(x+i*dx,y-(i+1)*dy),(x+(i+1)*dx,y-(i+1)*dy)]
    G.group([(poly(P+[(x+n*dx,y+60),(x-60,y+60)]),cl)],[(poly([(x-60,y+70),(x+30,y),(x+n*dx+40,y-n*dy+34),(x+n*dx+40,y+70)]),cd)]+[(poly([(x+i*dx,y-(i+1)*dy),(x+(i+1)*dx,y-(i+1)*dy),(x+(i+1)*dx,y-(i+1)*dy+12),(x+i*dx,y-(i+1)*dy+12)]),'#E8B070') for i in range(n)]+[(poly([(x+i*dx,y-(i+1)*dy),(x+i*dx+14,y-(i+1)*dy),(x+i*dx+14,y-i*dy),(x+i*dx,y-i*dy)]),mixc(cl,cd,.55)) for i in range(n)])
    [G.line([(x+i*dx+110,y-i*dy+46),(x+i*dx+186,y-i*dy-6)],3.,mixc(cd,'#1A1524',.5),(1,1),sm=False) for i in range(0,n-1,3)]
def gelaender(G,x,y,n,L):
    """the banister, it's nearer than whoever walks there"""
    dx,dy=ST;c1,c2='#3A2A44','#D98A3E'
    G.group([(poly([(x-16,y-196),(x+16,y-196),(x+18,y+10),(x-18,y+10)]),c2),(ell(x,y-212,22,22),c2)],[(poly([(x-40,y-240),(x-4,y-240),(x-4,y+20),(x-40,y+20)]),'#8A4A2E')])
    for i in range(n): xx=x+(i+.5)*dx;G.group([(poly([(xx-6,y-(i+1)*dy-120),(xx+6,y-(i+1)*dy-128),(xx+6,y-(i+1)*dy),(xx-6,y-(i+1)*dy)]),c1)],lw=3.)
    G.group([(poly([(x,y-176),(x+n*dx,y-176-n*dy),(x+n*dx,y-146-n*dy),(x,y-146)]),c2)],[(poly([(x,y-158),(x+n*dx,y-158-n*dy),(x+n*dx,y-140-n*dy),(x,y-140)]),'#8A4A2E')])
def tuer(G,x,y,w=230,h=440,cl='#7E3E3A',spalt=0.,mat=True):
    G.group([(R4(x-w/2-22,y-h-26,w+44,h+26),'#E8D2A0')],[(R4(x-w/2-40,y-h-40,34,h+60),'#A8865A')]);G.group([(R4(x-w/2,y-h,w,h),cl)],[(R4(x-w/2-10,y-h-10,40,h+20),mixc(cl,'#1A1524',.45))]);[G.group([(R4(x-w/2+34,yy,w-68,hh),cl)],[(poly([(x-w/2+20,yy-10),(x+w/2,yy-10),(x-w/2+34,yy+hh)]),mixc(cl,'#1A1524',.35))],lw=3.) for yy,hh in((y-h+36,150),(y-h+222,170))];G.group([(ell(x+w/2-24,y-h/2+20,11,11),'#F2C23A')],lw=3.2);G.group([(ell(x,y-h+74+36,9,9),'#F2C23A')],lw=3.)
def knopf(c,x,y,L,an=0.,s=1.,druck=0.,kaputt=0):
    """the button. it's the only thing that shines when the light is off"""
    G=Pik(c,4.2*s,L);G.group([(poly([(x-26*s,y-36*s),(x+26*s,y-36*s),(x+26*s,y+36*s),(x-26*s,y+36*s)]),'#F1E4C6')],[(poly([(x-40*s,y-50*s),(x-14*s,y-50*s),(x-14*s,y+50*s),(x-40*s,y+50*s)]),'#B8A078')])
    if kaputt: G.group([(ell(x,y,15*s,15*s),'#3A2A44')]);G.line([(x,y),(x+20*s,y+30*s),(x+6*s,y+74*s),(x+26*s,y+104*s)],5.*s,'#B8323E',(1,1));G.line([(x-4*s,y+4*s),(x-20*s,y+44*s),(x-6*s,y+84*s)],5.*s,'#3E6FC0',(1,1));return
    if L<.5: [G.fill(ell(x,y,k*s,k*s),'#FF8A3A',.14,True) for k in(74,46)]
    G.fill(ell(x,y,18*s,18*s),G.ink,1.,True);G.fill(ell(x,y,(15-2*druck)*s,(15-2*druck)*s),'#FF8A3A' if L<.5 else '#D9502E',1.,True);G.fill(ell(x-4*s,y-5*s,5*s,4*s),'#FFE0A8',1.,True)
def flur(c,n,L):
    """a landing. n: which floor"""
    w1,w2,ho=WAND[n%5];G=Pik(c,4.2,L,tief=.87);R=random.Random(n);dk=L<.5;G.fill(R4(0,-900,BW_,2200),w1)
    for i in range(40):                                          # the wallpaper: lozenges that got old
        for j in range(-12,12):
            x=i*72+(36 if j%2 else 0);y=j*76+40
            if y<640: G.fill(poly([(x,y-24),(x+14,y),(x,y+24),(x-14,y)]),w2,.55 if not dk else .5)
    # the light on the wall, a hard cone from the lamp. in the dark: the window
    if not dk: G.fill(poly([(700,-60),(1500,1000),(-120,1000)]),'#FFF0B8',.26);G.fill(poly([(700,-60),(1180,1000),(200,1000)]),'#FFF6D0',.22)
    G.fill(R4(0,640,BW_,300),ho);[G.fill(R4(i*120,668,96,220),mixc(ho,'#1A1524',.18)) for i in range(23)];[G.line([(i*120,668),(i*120+96,668),(i*120+96,888)],3.,mixc(ho,'#FFFFFF',.25),(1,1),sm=False) for i in range(23)];G.group([(R4(-20,628,BW_+40,22),mixc(ho,'#F2C27A',.35))],lw=3.6);G.group([(R4(-20,902,BW_+40,30),mixc(ho,'#1A1524',.35))],lw=3.6)
    if dk:                                                       # the moon comes in
        for a in((0,),): p=[(900,40),(1130,40),(1010,640),(780,640)];G.fill(poly(p),'#3E7FC8',.55,True);G.fill(poly([(780,640),(1010,640),(950,930),(720,930)]),'#3E7FC8',.34,True);[G.fill(poly(z),mixc(w1,NA,.8),1.,True) for z in([(1006,40),(1024,40),(904,640),(886,640)],[(850,300),(1080,300),(1076,318),(846,318)])]
    # floor: tiles towards us
    G.fill(R4(0,FY,BW_,500),'#E8D4A8')
    for i in range(-6,46):
        for j,(y0,y1) in enumerate(((FY,FY+38),(FY+38,FY+92),(FY+92,FY+190))):
            if (i+j)%2==0: k0,k1=1+.0009*(y0-FY),1+.0009*(y1-FY);X=lambda i,k:1380+(i*96-1380)*k;G.fill(poly([(X(i,k0),y0),(X(i+1,k0),y0),(X(i+1,k1),y1),(X(i,k1),y1)]),'#B8573E')
    dk and G.fill(poly([(720,930),(950,930),(880,1200),(640,1200)]),'#3E7FC8',.40,True)
    tuer(G,340 if n%2==0 else 420,FY,cl=('#7E3E3A','#2E5A6E','#5E3A6E','#3E6A4A','#8A4A2E')[n%5])
    # hooks for the coats
    G.group([(R4(640,470,330,26),'#8A5638')],[(R4(620,484,370,20),'#5E3632')]);[G.group([(tube([(x,496),(x,516),(x+14,520)],[5,5,5]),'#F2C23A')],lw=3.2) for x in(690,800,910)]
    # a picture that hangs crooked
    x,y=1110,330;c.save();c.translate(x,y);c.rotate((4,-5,3,-3,6)[n%5]);G.group([(R4(-66,-84,132,168),'#C9963A')],[(R4(-80,-100,30,200),'#8A5A2A')]);G.group([(R4(-48,-66,96,132),('#3E6FC0','#5E8E72','#A04A58','#3A3560','#D9865A')[n%5])],[(poly([(-60,70),(-20,-10),(20,40),(60,0),(60,80),(-60,80)]),'#241F38'),(ell(18,-34,14,14),'#F6EBD8')],lw=3.);c.restore()
    # the lamp
    G.line([(700,-900),(700,-90)],6.,G.ink,(1,1),sm=False);G.group([(poly([(640,-46),(676,-96),(724,-96),(760,-46)]),'#2F8F7A')],[(poly([(620,-30),(620,-110),(690,-110),(676,-40)]),'#1A5A5E')]);G.group([(ell(700,-44,26,16),'#FFF6D0' if not dk else '#5E6A8E')],lw=3.)
    treppe(G,TR,FY,NS,L)
    if not dk: G.fill(poly([(TR+200,FY+0),(BW_,FY-560),(BW_,1300),(TR+200,1300)]),'#1A1524',.0)
    else: [G.line([(TR+i*ST[0],FY-(i+1)*ST[1]),(TR+(i+1)*ST[0],FY-(i+1)*ST[1])],4.,KALT,(1,.4),a=.55,sm=False,hell=True) for i in range(NS)]
FL={}
def flur_(n,L):
    k=(n%5,L>.5)
    if k not in FL: FL[k]=skia.Image.fromarray(surf(BW_,1500,lambda c:(c.translate(0,300),flur(c,n%5,1. if L>.5 else 0.))),skia.kBGRA_8888_ColorType)
    return FL[k]
def ort(c,cam,n,L,leute=(),vorn=(),an=0.,druck=0.,kaputt=0,gel=True,sh=(0,0)):
    """a landing with everybody on it. leute: behind the banister, vorn: in front of it"""
    kam(c,cam,sh);G=Pic(c);G.fill(R4(-3000,-3000,9000,7000),mixc(WAND[n%5][0],NA,.87) if L<.5 else WAND[n%5][0]);im=flur_(n,L);c.drawImageRect(im,skia.Rect.MakeXYWH(1,0,2,1500),skia.Rect.MakeXYWH(-1600,-300,1601,1500),SMP);c.drawImage(im,0,-300,SMP);knopf(c,KX,KY,L,an,1.,druck,kaputt)
    for f in leute: f(c)
    gel and gelaender(Pik(c,4.2,L,KALT if L<.5 else None,(5.,4.)),TR-8,FY,NS,L)
    for f in vorn: f(c)
stufe=lambda i:(TR+(i+.5)*ST[0],FY-(i+1)*ST[1])                  # the middle of a step
# ------------------------------------------------------------------ the well: from below or from above
class Schacht:
    """square, stairs round it. yc: where the lens is (0 the ground, up is plus), d: +1 looks up, -1 looks down"""
    R0,R1,HO=300.,760.,640.
    def __init__(s,yc,d=1,f=900.,dreh=0.,cx=960,cy=540): s.y,s.d,s.f,s.a,s.cx,s.cy=yc,d,f,dreh,cx,cy
    def pr(s,x,h,z): t=max(30.,(h-s.y)*s.d);k=s.f/t;x,z=rot((x,z*s.d),s.a);return (s.cx+x*k,s.cy+z*k)
    def ks(s,h): return s.f/max(30.,(h-s.y)*s.d)
    def weg(s,u,r=.5):
        """a point on the stairs. u: storeys from the ground, r: 0 at the well, 1 at the wall"""
        v=(u*4)%4;i=int(v);w=v-i;R=lerp(s.R0,s.R1,r);P=[(-R,R),(R,R),(R,-R),(-R,-R)];a,b=P[i],P[(i+1)%4];return lerp(a[0],b[0],w),u*s.HO,lerp(a[1],b[1],w)
    def malen(s,c,L,n=5,leute=(),licht=None):
        """leute: [(u, f(c,x,y,scale)[, r])]. licht: a function of the storey, 0..1, or None"""
        G=Pik(c,3.4,1. if L>.5 else 0.);dk=L<.5;G.fill(R4(-200,-200,2400,1500),'#1A1524' if not dk else TI,1.,True);m=9;E=[]
        for k in range(n*4*m):
            u0,u1=k/(4*m),(k+1)/(4*m);h=u0*s.HO
            if (h-s.y)*s.d<40: continue
            E.append((h,k,u0,u1))
        top=n*s.HO
        if s.d>0 and (top-s.y)>60: G.fill(poly([s.pr(x,top,z) for x,z in((-s.R1,-s.R1),(s.R1,-s.R1),(s.R1,s.R1),(-s.R1,s.R1))]),'#FFF0B8' if not dk else '#1A2A6E',1.,True);[G.line([s.pr(-s.R1,top,q),s.pr(s.R1,top,q)],5.,G.ink,(1,1),sm=False,hell=True) for q in(-380,0,380)];[G.line([s.pr(q,top,-s.R1),s.pr(q,top,s.R1)],5.,G.ink,(1,1),sm=False,hell=True) for q in(-380,0,380)]
        if s.d<0: G.fill(poly([s.pr(x,0,z) for x,z in((-s.R1,-s.R1),(s.R1,-s.R1),(s.R1,s.R1),(-s.R1,s.R1))]),'#E8D4A8');[G.fill(poly([s.pr(-300+i*150+a,0,-300+j*150+b) for a,b in((0,0),(150,0),(150,150),(0,150))]),'#B8573E') for i in range(4) for j in range(4) if (i+j)%2]
        Q=sorted(E,key=lambda e:-e[0]*s.d);LE=sorted(leute,key=lambda l:-l[0]*s.d);li=0
        for h,k,u0,u1 in Q:
            while li<len(LE) and int(LE[li][0]*4*m)*-s.d<k*-s.d: li+=1
            si=k//m;w=k%m;ec=[(-1,1),(1,1),(1,-1),(-1,-1)];a,b=ec[si%4],ec[(si+1)%4];q=lambda R,v:(lerp(a[0],b[0],v)*R if a[0]!=b[0] else a[0]*R,lerp(a[1],b[1],v)*R if a[1]!=b[1] else a[1]*R)
            v0,v1=w/m,(w+1)/m;hh=(k+1)*s.HO/(4*m) if s.d<0 else h;st=int(u0);cl=WAND[st%5][0]
            i0,i1=q(s.R0,v0),q(s.R0,v1);o0,o1=(q(s.R1,v0),q(s.R1,v1));P=[s.pr(i0[0],hh,i0[1]),s.pr(i1[0],hh,i1[1]),s.pr(o1[0],hh,o1[1]),s.pr(o0[0],hh,o0[1])]
            fern=min(1.,(h-s.y)*s.d/(n*s.HO));col_=mixc('#C97A4A' if (w%2==0) else '#A85E3A','#3A1E3A',.62*fern if not dk else .3) if s.d<0 else mixc('#7A4436' if w%2==0 else '#6A382E','#241030',.55*fern)
            wh=s.pr(o0[0],h+(s.HO*.25 if s.d>0 else -s.HO*.25),o0[1]),s.pr(o1[0],h+(s.HO*.25 if s.d>0 else -s.HO*.25),o1[1]);G.fill(poly([P[3],P[2],wh[1],wh[0]]),mixc(cl,'#3A1E3A',.2+.5*fern));G.group([(poly(P),col_)],lw=max(1.2,min(4.5,3.4*s.ks(hh)*1.4)))
            gh=hh+110;r0=s.pr(i0[0],gh,i0[1]);wd=max(1.6,min(34.,22*s.ks(gh)));(gh-s.y)*s.d>50 and G.line([P[0],r0],max(1.,wd*.34),'#3A2A44',(1,1),sm=False)
            if w==(0 if s.d>0 else m-1):                         # the whole rail of this side, once its steps are there
                A,B_=(a[0]*s.R0,a[1]*s.R0),(b[0]*s.R0,b[1]*s.R0);g0,g1=si*s.HO/4+110,(si+1)*s.HO/4+110;N_=6;K=[(lerp(A[0],B_[0],j/N_),lerp(g0,g1,j/N_),lerp(A[1],B_[1],j/N_)) for j in range(N_+1)];K=[p for p in K if (p[1]-s.y)*s.d>60]
                if len(K)>1:
                    X_=[s.pr(*p) for p in K];Wd=[max(1.6,min(40.,22*s.ks(p[1])))/2 for p in K];c.drawPath(tube(X_,[z+2.2 for z in Wd],False),G.pt(G.ink));c.drawPath(tube(X_,Wd,False),G.pt(G.f('#E8984A')));dk and c.drawPath(tube(X_,[z*.32 for z in Wd],False),G.pt(KALT,.85))
            while li<len(LE) and int(LE[li][0]*4*m)==k: uu,f=LE[li][:2];x,hy,z=s.weg(uu,LE[li][2] if len(LE[li])>2 else .14);X,Y_=s.pr(x,hy+30,z);f(c,X,Y_,s.ks(hy+30));li+=1
# ------------------------------------------------------------------ outside
def regnen(c,t,n=90,a=.5,wind=.22,cl='#8FB8E8',y1=1080):
    G=Pic(c);R=random.Random(7)
    for i in range(n): x=R.uniform(-200,2200);v=R.uniform(52,78);y=(R.uniform(0,1300)+t*v)%1300-120;l=R.uniform(40,110);y<y1 and G.line([(x-wind*y,y),(x-wind*(y+l),y+l)],R.uniform(2,4),cl,(.2,1),a=a,sm=False)
def wolken(G,t,cl=('#1E2658','#2A3570','#38468A')):
    for j,(cl_,y,s) in enumerate(zip(cl[::-1],(170,250,120),(1.,1.3,.8))):
        R=random.Random(j+3)
        for i in range(6): x=(R.uniform(0,2400)+t*(1.2+j*.7))%2600-300;yy=y+R.uniform(-70,60);w=R.uniform(180,330)*s;G.fill(poly([(x-w,yy+26),(x-w*.7,yy-10),(x-w*.35,yy-14),(x-w*.2,yy-58),(x+w*.2,yy-64),(x+w*.34,yy-26),(x+w*.8,yy-20),(x+w,yy+26)]),cl_,1.,True)
def hausfront(c,t,k=1.,oben=1.,cx=1180,cy=1010,wank=0.):
    """the house from where she stands: it leans over her. oben: how bright the top window is"""
    G=Pik(c,4.6,1.,None);G.ink=TI
    F=lambda x,h:(cx+(x+90*sin(h*1.9+.4)*h)*(1-.62*h)*k+wank*h*40,cy-(h**.78)*1010*k)      # h: 0..1 up the front
    W_=330;cl='#4A3A78';L_=[F(-W_,h/12) for h in range(13)];R_=[F(W_,h/12) for h in range(13)]
    sd=[(p[0]+150*(1-i/20)*k,p[1]+20) for i,p in enumerate(R_)];G.group([(poly(R_+sd[::-1]),'#2A2050')]);G.group([(poly(L_+R_[::-1]),cl)],[(poly([L_[0]]+L_+[F(-W_+150,1.),F(-W_+190,.5),F(-W_+150,0)]),'#352A5E')])
    a,b=F(-W_-40,1.0),F(W_+40,1.0);tp=((a[0]+b[0])/2+40*k,a[1]-170*k);G.group([(poly([a,b,add(tp,(70*k,30*k)),add(tp,(-60*k,0))]),'#241A44')],[(poly([a,add(tp,(-60*k,0)),add(tp,(-20*k,10*k)),lin2(a,b,.3)]),'#1A1234')]);G.group([(poly([add(tp,(-10*k,30*k)),add(tp,(-14*k,-60*k)),add(tp,(34*k,-66*k)),add(tp,(36*k,40*k))]),'#3A2A5E')])
    for f in range(6):
        h0,h1=.17+f*.142,.25+f*.142
        for j,x in enumerate((-215,-60,95,250)):
            if f==5 and j not in(1,2): continue
            hell=f==5;P=[F(x-46,h0),F(x+46,h0),F(x+46,h1),F(x-46,h1)];G.group([(poly([add(P[0],(-7,6)),add(P[1],(7,6)),add(P[2],(7,-6)),add(P[3],(-7,-6))]),'#6A58A0')],lw=3.2);G.group([(poly(P),mixc('#1A1440','#FFC24A',oben) if hell else '#1A1440')],[(poly([P[3],lin2(P[3],P[2],.5),lin2(P[0],P[1],.2),P[0]]),'#2E2660' if not hell else '#FFDE8A',.8)],lw=3.);m0,m1=lin2(P[0],P[1],.5),lin2(P[3],P[2],.5);G.line([m0,m1],5.,'#6A58A0',(1,1),sm=False);G.line([lin2(P[0],P[3],.55),lin2(P[1],P[2],.55)],4.,'#6A58A0',(1,1),sm=False)
            if hell and oben>.3: [G.fill(ell((P[0][0]+P[2][0])/2,(P[0][1]+P[2][1])/2,r*k,r*k*.8),'#FFC24A',.10*oben,True) for r in(120,80)]
    P=[F(-70,0),F(70,0),F(66,.135),F(-66,.135)];G.group([(poly([add(P[0],(-18,0)),add(P[1],(18,0)),add(P[2],(18,-16)),add(P[3],(-18,-16))]),'#6A58A0')]);G.group([(poly(P),'#7E3E4A')],[(poly([P[0],P[3],lin2(P[3],P[2],.25),lin2(P[0],P[1],.25)]),'#4A2238')]);[G.group([(poly([(P[0][0]-60-24*i,cy+14*i),(P[1][0]+60+24*i,cy+14*i),(P[1][0]+66+24*i,cy+14*i+16),(P[0][0]-66-24*i,cy+14*i+16)]),'#6A6490')],lw=3.4) for i in(0,1,2)];return F
def roller(c,x,y,s=1.,rad=0.,L=.6,licht=1.,wer=True,t=0,**q):
    """her scooter. it looks to the right"""
    c.save();c.translate(x,y);c.scale(s,s);G=Pik(c,4.4,1.,KALT,(5.,5.));G.ink=TI
    if licht>0: G.fill(poly([(196,-196),(900,-330),(980,60),(210,-150)]),'#FFF0B8',.22*licht,True)
    for X in(-130,170): G.group([(ell(X,-52,52,52),'#241F38')]);G.group([(ell(X,-52,24,24),'#C9CFE0')],lw=3.4,rand=False);[G.line([(X,-52),polar((X,-52),rad+k*2*pi/3,22)],4.,G.ink,(1,1),sm=False) for k in range(3)]
    G.group([(poly([(-236,-300),(-96,-300),(-92,-190),(-236,-190)]),'#F0582E')],[(poly([(-250,-240),(-80,-240),(-80,-180),(-250,-180)]),'#A62A3C'),(ell(-166,-246,26,26),'#F6EBD8')])
    if wer: c.save();c.translate(-10,0);maed(c,{**dict(pel=(-22.,-196.),chest=(2.,-306.),head=(20.,-388.),yaw=.8,hr=(118.,-262.),hl=(108.,-256.),bl=1,br=1,fl=(46.,-60.,0.),fr=(58.,-58.,0.),dl=1,dr=1,schal=(-130.,-10.),mouth='zu',lid=(.2,.2)),**q},4.4,t,.55,KALT,(5.,5.));c.restore()
    G.group([(poly([(-196,-150),(-170,-196),(-20,-196),(10,-150),(20,-76),(90,-76),(128,-196),(150,-268),(176,-268),(186,-120),(150,-60),(-60,-44),(-120,-70),(-196,-70)]),'#26B0A4')],[(poly([(-220,-100),(30,-100),(30,-40),(200,-60),(200,-20),(-220,-20)]),'#147078')]);G.group([(poly([(-176,-210),(-10,-210),(-2,-190),(-184,-190)]),'#2B2636')]);G.line([(158,-268),(136,-300),(112,-296)],14.,G.ink,(1,1),sm=False);G.line([(158,-268),(136,-300),(112,-296)],7.,'#C9CFE0',(1,1),sm=False);G.group([(poly([(150,-226),(196,-216),(196,-170),(154,-164)]),'#F6EBD8')],[(poly([(176,-240),(210,-240),(210,-150),(176,-150)]),'#FFD66A')]);c.restore()
if __name__=='__main__':
    import time
    def a(c): ort(c,(.72,1360,600),0,1.,[lambda c:(c.translate(1100,FY),c.scale(1.2,1.2),maed(c,dict(box=(60,-216,0.),hr=(96.,-222.),hl=(10.,-210.),kl='flach',kr='flach',al=0.,ar=pi)))])
    def b(c): ort(c,(.72,1360,600),1,0.,[lambda c:(c.save(),c.translate(1100,FY),c.scale(1.2,1.2),maed(c,dict(box=(60,-216,0.),hr=(96.,-222.),hl=(10.,-210.),kl='flach',kr='flach',al=0.,ar=pi),L=0.,rand=WARM,r=(-6.,5.)),c.restore()),lambda c:(c.save(),c.translate(700,FY),c.scale(1.2,1.2),mantel(c,dict(m=1.,auf=.6,hr=(160.,-420.)),L=0.,rand=KALT),c.restore())])
    def d(c): Schacht(-120,1,760,.3).malen(c,1.)
    def e(c): Schacht(5*640+260,-1,900,.5).malen(c,0.,leute=[(2.3,lambda c,x,y,s:Pic(c).fill(ell(x,y,90*s,90*s),'#FF0000')),(3.6,lambda c,x,y,s:Pic(c).fill(ell(x,y,90*s,90*s),'#00FF00'))])
    def f(c): G=Pik(c,4.);c.clear(col('#151B45'));wolken(G,0);hausfront(c,0);G.fill(R4(0,1010,1920,100),'#241C48',1.,True);roller(c,420,1040,.9);regnen(c,3)
    A=[]
    for g in(a,b,d,e,f): T=time.time();A.append(cv2.resize(board(g),(960,540),interpolation=3));print(g.__name__,round(time.time()-T,2))
    A.append(A[0]*0);cv2.imwrite('/tmp/haus.jpg',np.vstack([np.hstack(A[i:i+2]) for i in(0,2,4)]),[1,90])
