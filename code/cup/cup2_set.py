"""cup2_set.py: Undercup 2. A gap between two hands, and the one they belong to. He loves good football. python3 cup2_set.py -> /tmp/cup2set.jpg"""
from cup_set import *
GX0=2000.;LINE=806.;FY=1060.;S0L=.60                 # the middle of the gap; the goal line; where they play; how small things are on the line
ST0,ST1_,ST2_,ST3='#4B48A6','#373388','#6A68C8','#29246C';MOSS,MOSSD='#2BC4B6','#1C8F88';HD0,HD1,HD2='#6E6BD6','#4F4CB2','#908EEA'
HB=dict(g=1.,gl=None,gr=None,lid=0.,low=0.,px=0.,py=0.,pr=1.,brow=0.,ang=0.,w=1.,cv=.4,o=0.,yawn=0.,love=0.,tear=0.,droop=0.,blush=0.,dead=0,kids=0,tilt=0.,dy=0.,lift=0.,tip=0.,z=0.,flash=0.,lit=1.)
def sky2(c,seed=6):
    F(c,rrect(-1400,-1700,6800,3000,0),'#1A0B38');F(c,ell(GX0,-100,1900,1100),'#2A1258');F(c,ell(GX0,-60,1450,860),'#3A1C74')
    Q=random.Random(seed);x=-1300.
    while x<5300: w=Q.choice((110,150,200));h=Q.uniform(140,420)+abs(x-GX0)*.10;F(c,rrect(x,-1700,w,720+h,0),'#12062A');F(c,poly([(x,-980+h),(x+w,-980+h),(x+w/2,-920+h)]),'#12062A');[F(c,rrect(x+16+j*34,-1010+h-i*52,14,20,1),ORA,.6) for i in range(5) for j in range(int(w//40)) if Q.random()<.35];x+=w+Q.uniform(10,70)
    # the terraces at the sides, full
    R=random.Random(9)
    for sg in(-1,1):
        for r_ in range(6):
            y=430+r_*66.;x0=GX0+sg*(1080+ (5-r_)*70);x1=GX0+sg*3300;a,b=min(x0,x1),max(x0,x1);F(c,rrect(a,y,b-a,500,0),mixc('#1B0C3A','#48248A',r_/6.));line_(c,[(a,y),(b,y)],4,mixc('#6A4FA0',CREAM,r_/8.));[smallskull(c,a+40+i*62+R.uniform(-8,8),y-14+R.uniform(-4,4),24,R,0,lerp(.5,1.,r_/5.)) for i in range(int((b-a)/62))]
def ground(c):
    F(c,rrect(-1400,LINE-30,6800,1500,0),PI0);line_(c,[(-1400,LINE-30),(5400,LINE-30)],6,CREAM)
    for i in range(-9,10,2): F(c,poly([(GX0+i*170,LINE-27),(GX0+(i+1)*170,LINE-27),(GX0+(i+1)*560,2000),(GX0+i*560,2000)]),PI1)
    line_(c,[(GX0-1500,LINE+16),(GX0+1500,LINE+16)],7,CHK);c.drawPath(ell(GX0,FY+30,420,92),skia.Paint(AntiAlias=True,Color=col(CHK),Style=skia.Paint.kStroke_Style,StrokeWidth=8));F(c,ell(GX0,FY+30,18,7),CHK);line_(c,[(-1400,FY+30),(GX0-420,FY+30)],8,CHK);line_(c,[(GX0+420,FY+30),(5400,FY+30)],8,CHK)
def disc(c,x,y,r,on,cl):
    G=Gp(c,6.);G.group([(ell(x,y,r,r),ST3 if not on else cl)],[(ell(x+r*.3,y+r*.3,r,r),ST3 if not on else mixc(cl,DARK,.25),1.)] if on else (),keep=1. if on else 0.)
    if on: F(c,ell(x,y,r*1.9,r*1.9),cl,.16);F(c,ell(x-r*.3,y-r*.35,r*.3,r*.2),'#FFFFFF')
    else: G.line([(x-r*.45,y),(x+r*.45,y)],5,ST2_)
def mount(c,q,t=0):
    """the face"""
    q={**HB,**q};c.save();c.translate(GX0,q['dy']);c.rotate(q['tilt']*57.3);G=Gp(c,8.5)
    # ears with their plugs, hair of agaves
    for sg in(-1,1): G.group([(blob([(sg*700,-190),(sg*860,-230),(sg*930,-60),(sg*880,130),(sg*740,170)]),ST0)],[(ell(sg*840+40,40,120,170),ST1_)]);G.group([(ell(sg*868,170,84,84),MOSS),(ell(sg*868,170,46,46),ORA),(ell(sg*868,170,16,16),'#FFF0CE')],[(ell(sg*868+40,210,84,84),MOSSD)])
    R=random.Random(4)
    for i in range(15): a=-pi/2+(i-7)*.155;b=(780*cos(a),-120+650*sin(a));[G.group([(tube([b,(b[0]+cos(a+k)*90,b[1]+sin(a+k)*90),(b[0]+cos(a+k*1.5)*170,b[1]+sin(a+k*1.5)*(150+R.uniform(0,40)))],[24,19,3]),MOSS if (i+j)%2 else '#23A79C')]) for j,k in enumerate((-.5,.5,-.16,.18))]
    body=blob([(-1250,900,0),(-1010,520),(-860,170),(-810,-180),(-690,-480),(-420,-690),(0,-760),(420,-690),(690,-480),(810,-180),(860,170),(1010,520),(1250,900,0)])
    G.group([(body,ST0)],[(blob([(330,-900,0),(520,-400),(600,60),(760,520),(900,900,0),(1600,900,0),(1600,-900,0)]),ST1_),(blob([(-760,-380),(-560,-600),(-200,-700),(-240,-640),(-520,-540),(-700,-330)]),ST2_),(ell(-520,330,250,120),ST2_,.35)])
    [G.line(P,5,ST3) for P in([(-690,560),(-640,620),(-660,700)],[(610,-560),(560,-500),(590,-440)],[(700,440),(640,500),(680,560)],[(-560,-330),(-600,-280)])]
    # the band: three stones for the ones below, three for whoever dares
    bd=[(-780,-300),(-560,-392),(-280,-440),(0,-456),(280,-440),(560,-392),(780,-300)];G.group([(tube(bd,[60]*7,False),'#5A2A8C')],[(tube([(a,b+34) for a,b in bd],[18]*7,False),'#43206E')])
    for i in range(3): X=-190-i*160.;disc(c,X,-448+abs(X)**2*.00021,42,i<q['dead'],'#FFF0CE');disc(c,-X,-448+abs(X)**2*.00021,42,i<q['kids'],ORA)
    G.group([(poly([(0,-540),(84,-456),(0,-372),(-84,-456)]),ORA)],[(poly([(0,-540),(84,-456),(0,-372)]),ORAD)]);G.group([(ell(0,-456,30,30),'#FFF0CE')])
    # eyes
    for sg in(-1,1):
        ex,ey=sg*270.,-130.;e=blob([(ex-150,ey),(ex-90,ey-104),(ex,ey-128),(ex+90,ey-104),(ex+150,ey),(ex+90,ey+96),(ex,ey+116),(ex-90,ey+96)]);F(c,e,'#FFF6DF');c.save();c.clipPath(e,True);F(c,ell(ex+30,ey+60,160,130),'#F1D9B4',.6)
        X,Y=ex+q['px']*62,ey+q['py']*52;pr=q['pr']
        if q['love']>0:
            u=q['love'];F(c,ell(X,Y,86,92),DARK);[F(c,poly([polar((X+a,Y+b),j*pi/4+t*.05,(r_ if j%2==0 else r_*.36)*u) for j in range(8)]),'#FFFFFF') for a,b,r_ in((-26,-32,44),(34,30,26))];F(c,ell(X+22,Y-40,9*u,9*u),ORAL)
        else: F(c,ell(X,Y,72*pr,78*pr),'#7A3A12');F(c,ell(X,Y,54*pr,60*pr),DARK);F(c,ell(X+18*pr,Y-26*pr,17*pr,17*pr),'#FFFFFF')
        l=q['lid'];a=q['ang']*sg;yl=ey-150+l*262
        if l>.02 or a: F(c,poly([(ex-190,ey-240),(ex+190,ey-240),(ex+190,yl-a*46),(ex-190,yl+a*46)]),ST0);line_(c,[(ex-190,yl+a*46),(ex+190,yl-a*46)],8,CREAM)
        lo=q['low'];lo and (F(c,blob([(ex-190,ey+240,0),(ex-190,ey+126-lo*70,0),(ex,ey+112-lo*120),(ex+190,ey+126-lo*70,0),(ex+190,ey+240,0)]),ST0),line_(c,[(ex-170,ey+118-lo*70),(ex,ey+112-lo*120),(ex+170,ey+118-lo*70)],7,CREAM))
        c.restore();edge(c,e,8.5)
        b=q['brow'];by=ey-190-b*62;G.group([(tube([(ex-sg*170,by+34+q['ang']*56),(ex,by-22),(ex+sg*160,by+26-q['ang']*20)],[22,36,20]),MOSS)],[(tube([(ex-sg*170,by+60+q['ang']*56),(ex,by+10),(ex+sg*160,by+52-q['ang']*20)],[14,20,12]),MOSSD)])
        if q['tear'] and sg==-1: u=q['tear'];G.group([(blob([(ex+88,ey+80+u*330,0),(ex+120,ey+144+u*330),(ex+88,ey+184+u*330),(ex+56,ey+144+u*330)]),'#8FE4F2')],[(ell(ex+100,ey+164+u*330,24,20),'#5CBBD8')],keep=1.)
        q['blush'] and F(c,ell(sg*430,110,110,62),'#E0418C',.45*q['blush'])
    # nose
    G.group([(blob([(-58,-120),(0,-150),(58,-120),(92,40),(168,110),(140,186),(0,206),(-140,186),(-168,110),(-92,40)]),ST0)],[(blob([(24,-170,0),(50,30),(110,110),(60,230,0),(300,230,0),(300,-170,0)]),ST1_),(ell(-40,20,16,90),ST2_)]);[F(c,ell(sg*74,160,30,17),ST3) for sg in(-1,1)]
    # mouth
    w,o,cv=230*q['w'],q['o'],q['cv'];y=372.;yw=q['yawn']
    if o>.03 or yw>0:
        h=60+150*o+190*yw;w2=w*(1-.45*yw);p=blob([(-w2,y-cv*50),(-w2*.5,y-14-yw*60),(0,y-4-yw*80),(w2*.5,y-14-yw*60),(w2,y-cv*50),(w2*.72,y+h*.62),(0,y+h*.86+cv*30),(-w2*.72,y+h*.62)]);G.group([(p,'#2A0A2E')]);c.save();c.clipPath(p,True)
        [G.group([(rrect(-w2+8+j*w2*2/6.,y-90-yw*30,w2*2/6.-8,96 if j not in(2,) else 70,8),'#E9DDF2')],lw=5) for j in range(6)];G.group([(ell(0,y+h*.95,w2*.62,h*.42),'#C24A7A')],lw=5);c.restore();edge(c,p,8.5)
    else: G.line([(-w,y-cv*66),(-w*.5,y+cv*10),(0,y+cv*34),(w*.5,y+cv*10),(w,y-cv*66)],13,DARK if 0 else CREAM);[G.line([(sg*(w+4)-16,y-cv*66-26),(sg*(w+8),y-cv*66),(sg*(w+4)+16,y-cv*66+22)],8,CREAM) for sg in(-1,1)] if cv>.35 else None
    G.line([(-90,560),(0,584),(90,560)],8,ST3);c.restore()
def hand1(c,x,sg,q,t=0):
    """one of them, from the thumb side. x: where its palm is"""
    dr=q['droop'];c.save();c.translate(x,LINE+4-q['lift']);c.scale(-sg*1.,1.);c.rotate(-dr*13);G=Gp(c,8.)
    # its own frame: the palm looks to +x
    def fg(i): # 3 is the furthest
        bx=-64-26*i;k=(1.,1.12,1.06,.84)[i];a=-pi/2+.05-.07*i-dr*(.15+.06*i);L=170*k;P=[(bx,-330)];r=[50,49,45,36]
        for j in range(3): P.append(polar(P[-1],a,L*(1.,.72,.52)[j]));a-=dr*(.55+.1*i)
        if i==0 and q['tip']: P=[P[0]]+[(p[0]+q['tip']*j*16,p[1]) for j,p in enumerate(P[1:],1)]
        return P,r
    for i in(3,2,1,0):
        P,r=fg(i);cl=mixc(HD0,HD1,i*.28);G.group([(tube(P,r),cl)],[(tube([(p[0]-30,p[1]) for p in P],[24,24,22,16]),HD1)] if i==0 else ());G.group([(ell(*lerpp(P[2],P[3],.72),20,24),MOSS)],lw=4.5) if i==0 and 0 else None;[G.line([(lerpp(P[j],P[j],0)[0]-26,P[j][1]+4),(P[j][0]+24,P[j][1]-6)],4.5,ST1_) for j in(1,2)] if i==0 else None
    G.group([(blob([(-250,60,0),(-236,-120),(-222,-300),(-150,-390),(-40,-390),(-2,-330),(0,-180),(-14,-60),(-6,60,0)]),HD0)],[(blob([(-300,80,0),(-300,-420,0),(-190,-400),(-168,-240),(-178,-60),(-160,80,0)]),HD1),(ell(-60,-250,34,90),HD2,.6)])
    G.group([(tube([(-150,-150),(-112,-262),(-70+dr*-30,-360),(-52+dr*-70,-430)],[50,52,44,34]),HD0)],[(tube([(-184,-150),(-146,-262),(-104,-360)],[24,24,18]),HD1)]);G.line([(-128,-300),(-96,-318)],4.5,ST1_)
    # a bracelet, painted once, long ago
    G.group([(blob([(-262,-70,0),(-130,-52),(6,-70,0),(6,14,0),(-130,34),(-262,14,0)]),ORA)],[(blob([(-262,-10,0),(-130,8),(6,-10,0),(6,30,0),(-130,50),(-262,30,0)]),ORAD)]);[G.group([(poly([(-232+j*52,8),(-214+j*52,-44),(-196+j*52,8)]),'#FFF0CE')],lw=3.6) for j in range(5)]
    [G.group([(tube([(-150+a,-56),(-150+a*1.6,-90-b)],[9,2]),MOSS)],lw=4) for a,b in((-60,10),(-46,34),(-30,6))] if sg<0 else None
    c.restore()
def hands(c,q,t=0):
    q={**HB,**q};g=q['g'];gl,gr=(g if q['gl'] is None else q['gl']),(g if q['gr'] is None else q['gr'])
    for sg,k in((-1,gl),(1,gr)): X=GX0+sg*(4+300*k);F(c,ell(X+sg*130,LINE+20,190,26),'#12062A',.55);hand1(c,X,sg,q,t)
def ringout(c,u,x=GX0,y=300.):
    """what a clap does to the air"""
    if 0<u<1:
        for k,w in((1.,26),(.72,14)): r=lerp(200,1500,u**.6)*k;c.drawPath(ell(x,y,r,r*.62),skia.Paint(AntiAlias=True,Color=col('#FFFFFF',(1-u)*.7),Style=skia.Paint.kStroke_Style,StrokeWidth=w*(1-u)+1))
if __name__=='__main__':
    R=[]
    def shot(f,k,cx,cy): S=skia.Surface(1920,1080);c=S.getCanvas();W_(0.);c.translate(960,540);c.scale(k,k);c.translate(-cx,-cy);f(c);R.append(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3])
    def a(q,g=1): 
        def f(c): sky2(c);mount(c,q);ground(c);hands(c,q);kid(c,'tona',dict(at=(1700,FY)));kid(c,'goyo',dict(at=(1500,FY)));dog(c,dict(at=(1300,FY)));[skel(c,n,dict(at=(2300+i*210.,FY+20))) for i,n in enumerate(('lang','kurz','dame'))];ball(c,1800,FY-34,glow=1)
        return f
    shot(a({}),.60,GX0,250);shot(a(dict(love=1.,o=.9,brow=.9,cv=1.,blush=1.,g=1.3,py=.3)),.60,GX0,250);shot(a(dict(g=0.,lid=.0,low=.7,cv=1.,o=0.,blush=1.,dead=1)),.60,GX0,250);shot(a(dict(lid=.62,cv=-.5,w=.8,droop=1.,g=1.15,dead=2,kids=1,py=.4)),.60,GX0,250)
    shot(a(dict(lid=1.,yawn=1.,cv=0.,droop=.8,brow=.6)),.60,GX0,250);shot(a(dict(g=.05,lid=.1,cv=.8,tip=1.,blush=1.,py=.8,brow=.4,kids=3,dead=2)),.60,GX0,250)
    cv2.imwrite('/tmp/cup2set.jpg',np.vstack([np.hstack([cv2.resize(q,(1150,647),interpolation=cv2.INTER_AREA) for q in R[i:i+2]]) for i in range(0,6,2)]),[1,92])
